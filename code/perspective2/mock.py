"""Deterministic offline stand-ins for the LLM and the embedding model (--mock-llm).

They return syntactically valid, meaningless answers so that the whole workflow can be tested
without API access. Nothing here is used in real runs.
"""

from __future__ import annotations

import hashlib
import json
import re

import numpy as np

from .llm import Completion


def _h(s: str) -> int:
    return int(hashlib.sha256(s.encode("utf-8")).hexdigest()[:8], 16)


class MockCodingClient:
    """Same interface as llm.LLMClient. Picks 0-2 domains per question from a hash of the question ID."""

    def __init__(self, model_name: str, domain_ids: list[str]) -> None:
        self.model_name = f"mock:{model_name}"
        self.domain_ids = domain_ids
        self.json_mode = True

    def set_json_mode(self, on: bool) -> None:
        self.json_mode = on

    async def complete(self, user: str) -> Completion:
        qid = re.search(r"Frage (\S+):", user).group(1)
        h = _h(qid + self.model_name)
        if h % 9 == 0:
            obj = {"question_id": qid, "domains": [], "no_knowledge_question": True,
                   "none_proposal": None, "rationale": "Mock: keine Wissensfrage."}
        elif h % 11 == 0:
            obj = {"question_id": qid, "domains": [], "no_knowledge_question": False,
                   "none_proposal": "fehlendes Wissensgebiet", "rationale": "Mock: keine Domäne passt."}
        else:
            doms = [self.domain_ids[h % len(self.domain_ids)]]
            if h % 5 == 0:
                doms.append(self.domain_ids[(h // 7) % len(self.domain_ids)])
            obj = {"question_id": qid, "domains": sorted(set(doms)), "no_knowledge_question": False,
                   "none_proposal": None, "rationale": "Mock: Zuordnung nach Hashwert."}
        return Completion(json.dumps(obj, ensure_ascii=False), 0, 0, f"mock-{self.model_name}")


# ---------------------------------------------------------------------------- LLooM
async def mock_lloom_fn(model, prompt):
    """Stands in for the LLooM LLM call: answers the four prompt types of Distill-summarize,
    Synthesize and Review with valid JSON derived from the prompt."""
    if "TEXT EXAMPLE:" in prompt:  # Distill-summarize: the bullet is the first words of the example
        ex = prompt.split("TEXT EXAMPLE:\n", 1)[1].split("\n\nPlease summarize", 1)[0]
        out = {"bullets": [" ".join(ex.split()[:6])]}
    elif "set of bullet point summaries" in prompt:  # Synthesize: one pattern per cluster
        ex = prompt.split("text examples:\n", 1)[1].split("\n\nPlease write", 1)[0]
        items = json.loads(ex.replace("{{", "{").replace("}}", "}"))
        ids = [i["example_id"] for i in items][:2]
        tag = _h("".join(sorted(ids)))
        out = {"patterns": [{"name": f"Mock concept {tag % 1000}",
                             "prompt": "Mock criterion: the question matches this pattern.",
                             "example_ids": ids}]}
    elif "REMOVED" in prompt or "DO NOT relate to the THEME" in prompt:
        out = {"remove": []}
    elif "MERGED" in prompt:
        out = {"merge": []}
    else:
        raise RuntimeError("mock LLooM function: unknown prompt type")
    return json.dumps(out), (0, 0)


def mock_embed_model(batch_size: int = 64, dim: int = 128):
    """Hashed character-3-gram bag of words: similar texts get similar vectors."""
    from text_lloom.llm import EmbedModel

    def embed_fn(model, texts):
        vecs = np.zeros((len(texts), dim))
        for i, t in enumerate(texts):
            s = f"  {str(t).casefold()}  "
            for j in range(len(s) - 2):
                vecs[i, _h(s[j:j + 3]) % dim] += 1.0
        norms = np.linalg.norm(vecs, axis=1, keepdims=True)
        return (vecs / np.where(norms == 0, 1, norms)).tolist(), 0

    m = EmbedModel(name="mock-embedding", setup_fn=lambda k: None, fn=embed_fn, api_key=None,
                   batch_size=batch_size)
    m.cost = (0.0, 0.0)
    return m
