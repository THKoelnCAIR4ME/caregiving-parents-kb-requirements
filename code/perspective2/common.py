"""Shared helpers: config, .env loading, hashing and the input-preparation rules."""

from __future__ import annotations

import hashlib
import io
import os
import re
import unicodedata
from pathlib import Path

import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parents[1]  # export root; relative paths in the config refer to it


class PipelineError(RuntimeError):
    """Expected, user-fixable error (message is shown without traceback)."""


# ---------------------------------------------------------------------------- config / env
def load_dotenv(path: Path | None = None) -> None:
    """Minimal .env loader (KEY=VALUE lines). Existing environment variables win. Never prints."""
    path = path or ROOT / ".env"
    if not path.exists():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        value = value.strip().strip('"').strip("'")
        if value and key.strip() not in os.environ:
            os.environ[key.strip()] = value


def load_config(path: str | Path | None = None) -> dict:
    p = Path(path) if path else ROOT / "config.yaml"
    if not p.is_absolute():
        p = Path.cwd() / p
    if not p.exists():
        raise PipelineError(f"Config not found: {p}")
    with open(p, encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    if cfg.get("extends"):  # layered config: values of this file override the base file (deep merge)
        base = load_config(resolve(cfg["extends"]))
        cfg = _deep_merge(base, {k: v for k, v in cfg.items() if k != "extends"})
    cfg["_path"] = str(p)
    return cfg


def _deep_merge(base: dict, over: dict) -> dict:
    out = dict(base)
    for k, v in over.items():
        out[k] = _deep_merge(out[k], v) if isinstance(v, dict) and isinstance(out.get(k), dict) else v
    return out


def resolve(p: str | Path) -> Path:
    p = Path(p).expanduser()
    return p if p.is_absolute() else ROOT / p


def workdir(cfg: dict) -> Path:
    d = resolve(cfg["paths"]["workdir"])
    d.mkdir(parents=True, exist_ok=True)
    return d


def model_name(spec: dict) -> str:
    """Model name: the environment variable named in `model_env` (if set) overrides `model`."""
    env = spec.get("model_env")
    return (os.environ.get(env) if env else None) or spec["model"]


# ---------------------------------------------------------------------------- hashing
def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def sha256_file(p: Path) -> str:
    return sha256_bytes(Path(p).read_bytes())


def ids_hash(ids: list[str]) -> str:
    """Hash of a sample: sorted IDs joined by newline."""
    return sha256_bytes("\n".join(sorted(ids)).encode("utf-8"))


# ---------------------------------------------------------------------------- input rules
def normalise(text: str) -> str:
    """casefold, collapse whitespace, remove punctuation."""
    t = unicodedata.normalize("NFKC", str(text)).casefold()
    t = "".join(ch for ch in t if not unicodedata.category(ch).startswith("P"))
    return re.sub(r"\s+", " ", t).strip()


def read_input(path: Path, sheet: str | None = None) -> pd.DataFrame:
    """Read the input as strings. .xlsx/.xlsm or UTF-8 CSV; '#'-comment lines in CSV are skipped."""
    if not path.exists():
        raise PipelineError(f"Input file not found: {path}")
    if path.suffix.lower() in (".xlsx", ".xlsm"):
        return pd.read_excel(path, sheet_name=sheet or 0, dtype=str, keep_default_na=False)
    lines = [ln for ln in path.read_text(encoding="utf-8").splitlines(True) if not ln.startswith("#")]
    return pd.read_csv(io.StringIO("".join(lines)), dtype=str, keep_default_na=False)


def build_context(sessions, questions, n_ctx: int) -> list[list[str]]:
    """Up to n_ctx preceding questions of the same session (file order, blank questions skipped)."""
    ctx: list[list[str]] = []
    history: dict[str, list[str]] = {}
    for sid, q in zip(sessions, questions):
        prev = history.setdefault(sid, [])
        ctx.append(prev[-n_ctx:] if n_ctx > 0 else [])
        if q.strip():
            prev.append(q.strip())
    return ctx


def find_duplicates(questions, contexts, empty) -> list[int | None]:
    """Exact duplicates: normalised text + normalised context. For each row the index of the first
    occurrence if the row is a copy, else None. Empty rows are never copies."""
    first: dict[tuple[str, str], int] = {}
    out: list[int | None] = []
    for i, (q, c, is_empty) in enumerate(zip(questions, contexts, empty)):
        if is_empty:
            out.append(None)
            continue
        key = (normalise(q), "\u241f".join(normalise(x) for x in c))
        out.append(first.get(key))
        first.setdefault(key, i)
    return out


def make_question_ids(n: int) -> list[str]:
    """Q0001... in file order; width at least 4."""
    width = max(4, len(str(n)))
    return [f"Q{i:0{width}d}" for i in range(1, n + 1)]
