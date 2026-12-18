import asyncio
import hashlib
from pathlib import Path
from types import SimpleNamespace

import pytest

from perspective2 import coding, llm
from perspective2.codebook import codebook_for_prompt, load_codebook
from perspective2.common import PipelineError, build_context, find_duplicates, ids_hash, load_config, make_question_ids
from perspective2.metrics import alpha_binary, domain_metrics, macro_f1, rate
from perspective2.sample import draw

ROOT = Path(__file__).resolve().parents[1]
THR = {"alpha_reliable": 0.80, "alpha_provisional": 0.667, "min_positives": 5}


def test_alpha_binary_perfect_and_chance():
    assert alpha_binary(10, 6, 0) == 1.0           # identical coding
    assert alpha_binary(10, 0, 0) is None          # no positive value: undefined


def test_domain_metrics_and_rating():
    ref = {f"Q{i}": ({"D01"} if i < 6 else set()) for i in range(10)}
    mod = {f"Q{i}": ({"D01"} if i < 6 else set()) for i in range(10)}
    r = domain_metrics("D01", ref, mod, sorted(ref), THR)
    assert (r["tp"], r["fp"], r["fn"], r["f1"], r["alpha"], r["rating"]) == (6, 0, 0, 1.0, 1.0, "reliable")
    few = domain_metrics("D01", {"Q0": {"D01"}}, {"Q0": {"D01"}}, ["Q0"], THR)
    assert few["rating"] == "not assessable"       # fewer than 5 positive reference codes
    assert rate(0.7, 5, THR) == "provisional" and rate(0.5, 5, THR) == "unreliable"
    n, mf1 = macro_f1([r, few])
    assert n == 1 and mf1 == 1.0                   # only assessable domains count


def test_duplicates_context_and_ids():
    qs = ["Wie geht das?", "Wie geht das?", " wie geht DAS ", "Und dann?"]
    sess = ["a", "b", "a", "a"]
    ctx = build_context(sess, qs, 3)
    assert ctx[2] == ["Wie geht das?"] and ctx[1] == []
    dup = find_duplicates(qs, ctx, [False] * 4)
    assert dup == [None, 0, None, None]            # copy only with identical context
    assert make_question_ids(3) == ["Q0001", "Q0002", "Q0003"]


def test_validation_draw_one_per_session_and_seeded():
    import pandas as pd
    cand = pd.DataFrame({"question_id": [f"Q{i:03d}" for i in range(30)],
                         "session_id": [f"S{i // 3}" for i in range(30)]})
    a, b = draw(cand, 20261128, 5), draw(cand, 20261128, 5)
    assert a == b and len(a) == 5
    sess = [cand.set_index("question_id").at[q, "session_id"] for q in a]
    assert len(set(sess)) == 5
    assert ids_hash(a) == ids_hash(list(reversed(a)))


def test_prompt_file_is_verbatim_and_renders():
    text = (ROOT / "prompts" / "code_prompt_de.md").read_text(encoding="utf-8")
    assert hashlib.sha256(text.encode("utf-8")).hexdigest().startswith("18415d8dbcdc")  # same as the original
    system, user = coding.split_prompt(text)
    assert "RULES:START" not in system and "{{" not in system
    out = coding.render_user(user, "[CB]", ["vorher"], "Q0001", "Frage {{QUESTION}}?")
    assert "Frage Q0001:" in out and "1. vorher" in out and "[CB]" in out
    assert "Frage {{QUESTION}}?" in out            # single-pass: inserted text is not substituted again


def test_codebook_template_is_refused_and_example_loads():
    cfg = load_config(ROOT / "config.yaml")
    with pytest.raises(PipelineError, match="template"):
        load_codebook(cfg)
    cb = load_codebook(cfg, ROOT / "example_data" / "codebook_example_de.yaml")
    items = codebook_for_prompt(cb)
    assert list(items[0]) == ["id", "name", "definition", "include", "exclude"]   # no examples


def test_validate_output_rules():
    ids = {"D01", "D02"}
    ok = '{"question_id":"Q1","domains":["D01"],"no_knowledge_question":false,"none_proposal":null,"rationale":"x"}'
    assert coding.validate_output(ok, "Q1", ids)[0] is not None
    assert coding.validate_output(ok.replace("D01", "D09"), "Q1", ids)[0] is None
    assert coding.validate_output(ok, "Q2", ids)[0] is None


def test_real_call_function_sends_expected_parameters(monkeypatch):
    """The API path cannot run offline; check the arguments sent to the (fake) client."""
    sent = {}

    async def create(**kw):
        sent.update(kw)
        msg = SimpleNamespace(content='{"ok": true}')
        return SimpleNamespace(choices=[SimpleNamespace(message=msg)], model="reported-x",
                               usage=SimpleNamespace(prompt_tokens=3, completion_tokens=2))

    fake = SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(create=create)))
    cfg = load_config(ROOT / "config.yaml")
    s = coding.run_settings(cfg, "main")
    client = llm.LLMClient.__new__(llm.LLMClient)
    monkeypatch.setenv("OPENAI_API_KEY", "dummy-for-test")
    client.__init__(s, s["model_name"], "SYSTEM", True)
    client.model.client = fake
    comp = asyncio.run(client.complete("USER"))
    assert comp.text == '{"ok": true}' and comp.reported_model == "reported-x"
    assert sent["reasoning_effort"] == "low" and sent["max_completion_tokens"] == 4000
    assert "temperature" not in sent and sent["response_format"] == {"type": "json_object"}
    assert sent["messages"][0] == {"role": "system", "content": "SYSTEM"}
