"""LLM access: one OpenAI-compatible async client (used for coding and, via LLooM's model class, for
the LLooM operators) and a deterministic mock for offline tests.

Calls are paced (minimum interval between request starts, shared cooldown after rate-limit answers)
and retried with capped exponential backoff on rate-limit, 5xx, connection errors and empty answers.
No prompt content is logged. API credentials come from environment variables only.
"""

from __future__ import annotations

import asyncio
import contextvars
import os
import random
import time
from collections import defaultdict
from dataclasses import dataclass

from .common import PipelineError

# reported model name of the current call (set by the caller in its own task context)
RESPONSE_META: contextvars.ContextVar[dict | None] = contextvars.ContextVar("response_meta", default=None)


class LLMCallError(RuntimeError):
    """Raised after the last failed attempt. The message never contains prompt content."""


class EmptyResponseError(RuntimeError):
    pass


class CallStats:
    """Call statistics per operator (calls, failures, retries, tokens)."""

    def __init__(self) -> None:
        self.ops: dict[str, dict] = defaultdict(lambda: {"calls": 0, "failed": 0, "retries": 0,
                                                         "in_tokens": 0, "out_tokens": 0, "errors": {}})

    def record(self, op: str, attempts: int, ok: bool, tokens: tuple[int, int], error: str | None = None) -> None:
        s = self.ops[op]
        if error:
            s["errors"][error] = s["errors"].get(error, 0) + 1
        s["calls"] += 1
        s["failed"] += 0 if ok else 1
        s["retries"] += attempts - 1
        s["in_tokens"] += tokens[0]
        s["out_tokens"] += tokens[1]


STATS = CallStats()


def _is_retryable(exc: Exception) -> bool:
    import openai

    if isinstance(exc, (openai.RateLimitError, openai.APIConnectionError, openai.APITimeoutError)):
        return True
    if isinstance(exc, openai.APIStatusError):
        return exc.status_code >= 500 or exc.status_code == 429
    return isinstance(exc, EmptyResponseError)


def _retry_after(exc: Exception) -> float | None:
    try:
        v = exc.response.headers.get("retry-after")  # type: ignore[attr-defined]
        return float(v) if v else None
    except Exception:  # noqa: BLE001
        return None


async def _pace(a: dict) -> None:
    pace = a["_pace"]
    async with pace["lock"]:
        wait = max(pace["next_start"], pace["cooldown_until"]) - time.monotonic()
        if wait > 0:
            await asyncio.sleep(wait)
        pace["next_start"] = time.monotonic() + a["min_interval_seconds"]


async def call_llm_fn(model, prompt):
    """LLooM-compatible call function: returns (text, (in_tokens, out_tokens))."""
    a = model.args
    prompt = model.truncate_fn(model, prompt, out_token_alloc=1500)
    start_err = "unknown"
    for attempt in range(1, a["max_retries"] + 1):
        try:
            async with a["_semaphore"]:
                await _pace(a)
                kw = {}
                if a.get("max_tokens"):
                    kw[a.get("max_tokens_param") or "max_tokens"] = a["max_tokens"]
                if a.get("response_format"):
                    kw["response_format"] = a["response_format"]
                if a.get("reasoning_effort"):
                    kw["reasoning_effort"] = a["reasoning_effort"]
                if a["temperature"] is not None:  # None = omit (model only accepts its default)
                    kw["temperature"] = a["temperature"]
                res = await model.client.chat.completions.create(
                    model=model.name,
                    messages=[{"role": "system", "content": a["system_prompt"]},
                              {"role": "user", "content": prompt}], **kw)
            text = res.choices[0].message.content if res and res.choices else None
            if not text or not text.strip():
                raise EmptyResponseError("empty response")
            meta = RESPONSE_META.get()
            if meta is not None:
                meta["reported_model"] = getattr(res, "model", None)
            usage = getattr(res, "usage", None)
            tokens = (usage.prompt_tokens, usage.completion_tokens) if usage else (0, 0)
            STATS.record(a["_operator"], attempt, True, tokens)
            return text, tokens
        except Exception as exc:  # noqa: BLE001 - classified below
            start_err = type(exc).__name__ + (f" {exc.status_code}" if hasattr(exc, "status_code") else "")
            if getattr(exc, "status_code", None) == 400:  # keep the API's reason (shortened)
                start_err += f" ({' '.join(str(getattr(exc, 'message', '')).split())[:300]})"
            if attempt < a["max_retries"] and _is_retryable(exc):
                delay = _retry_after(exc) or (a["backoff_base_seconds"] ** attempt)
                delay = min(delay, a["backoff_max_seconds"]) + random.uniform(0, 1)
                pace = a["_pace"]
                pace["cooldown_until"] = max(pace["cooldown_until"], time.monotonic() + delay)
                await asyncio.sleep(delay)
                continue
            STATS.record(a["_operator"], attempt, False, (0, 0), start_err)
            raise LLMCallError(f"{a['_operator']} call failed after {attempt} attempt(s): {start_err}") from None
    raise LLMCallError("unreachable")


def _token_helpers(chars_per_token: float):
    """Heuristic token functions (no tokenizer download)."""

    def count_tokens_fn(model, text):
        return max(1, int(len(text) / chars_per_token))

    def truncate_fn(model, text, out_token_alloc=1500):
        return text[: int((model.context_window - out_token_alloc) * chars_per_token)]

    def cost_fn(model, tokens):
        return None if model.cost is None else (tokens[0] * model.cost[0], tokens[1] * model.cost[1])

    return count_tokens_fn, truncate_fn, cost_fn


def build_model(m: dict, operator: str, name: str, fn=None, **extra):
    """Create a LLooM OpenAIModel from one model settings dict (see config.yaml `api` + model blocks).

    `fn` replaces the call function (mock mode). `extra` are call arguments such as response_format.
    """
    from text_lloom.llm import OpenAIModel

    real = fn is None
    api_key = os.environ.get(m["api_key_env"]) if real else "mock"
    if not api_key:
        raise PipelineError(f"Environment variable {m['api_key_env']} is not set (see .env.example).")

    def setup_fn(key):
        if not real:
            return None
        from openai import AsyncOpenAI
        return AsyncOpenAI(api_key=key, base_url=os.environ.get(m["base_url_env"]) or None,
                           timeout=m.get("timeout_seconds", 180), max_retries=0)

    model = OpenAIModel(
        name=name, api_key=api_key, setup_fn=setup_fn, fn=fn or call_llm_fn,
        rate_limit=tuple(m["rate_limit"]), context_window=m["context_window"], cost=(0.0, 0.0),
        temperature=m["temperature"], system_prompt=m["system_prompt"], max_retries=m["max_retries"],
        backoff_base_seconds=m["backoff_base_seconds"], backoff_max_seconds=m["backoff_max_seconds"],
        max_tokens=m.get("max_tokens"), max_tokens_param=m.get("max_tokens_param"),
        reasoning_effort=m.get("reasoning_effort"), _operator=operator,
        min_interval_seconds=m["min_interval_seconds"],
        _semaphore=asyncio.Semaphore(m["max_concurrency"]),
        _pace={"lock": asyncio.Lock(), "next_start": 0.0, "cooldown_until": 0.0}, **extra)
    count_fn, trunc_fn, cost_fn = _token_helpers(m["chars_per_token"])
    model.count_tokens_fn, model.cost_fn, model.truncate_fn = count_fn, cost_fn, trunc_fn
    return model


# ---------------------------------------------------------------------------- coding client
@dataclass
class Completion:
    text: str
    tokens_in: int
    tokens_out: int
    reported_model: str | None


class LLMClient:
    """Coding client. `complete` raises LLMCallError after the last failed attempt."""

    def __init__(self, settings: dict, name: str, system_prompt: str, json_mode: bool) -> None:
        self.model_name = name
        self.json_mode = json_mode
        s = {**settings, "system_prompt": system_prompt}
        self.model = build_model(s, "coding", name)
        self.set_json_mode(json_mode)

    def set_json_mode(self, on: bool) -> None:
        self.json_mode = on
        self.model.args["response_format"] = {"type": "json_object"} if on else None

    async def complete(self, user: str) -> Completion:
        meta: dict = {}
        RESPONSE_META.set(meta)  # own task context: concurrent calls do not share it
        text, (tin, tout) = await self.model.fn(self.model, user)
        return Completion(text, tin, tout, meta.get("reported_model"))


async def probe_json_mode(client) -> bool:
    """json_mode 'auto': one synthetic call with JSON mode on; HTTP 400 means not supported."""
    client.set_json_mode(True)
    try:
        await client.complete('Antworte mit dem JSON-Objekt {"ok": true}. Dies ist ein ausgedachter Test.')
        return True
    except LLMCallError as exc:
        if "BadRequestError" in str(exc):
            client.set_json_mode(False)
            return False
        raise
