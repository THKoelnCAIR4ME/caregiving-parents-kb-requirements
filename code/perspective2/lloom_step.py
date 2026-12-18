"""Step 3: concept induction with LLooM (text_lloom 0.8.2.1): operators Distill (summarize), Cluster,
Synthesize and Review; the Score operator is not used.

Distill runs once; its bullets are stored in <workdir>/lloom/distill_bullets.csv and re-used by one
Cluster + Synthesize + Review pass for each minimum cluster size (config `lloom.min_cluster_sizes`).
Questions are sent without session context. LLooM's own stdout goes to <workdir>/lloom/lloom_console.log
(it may echo raw model answers); the console shows counts only. LLooM's `submit()` is never called.

Outputs per minimum cluster size in <workdir>/lloom/min<N>/: concepts.json, concepts.csv,
cluster_assignments.csv, manifest.json. They contain text derived from the questions and stay local.
"""

from __future__ import annotations

import asyncio
import contextlib
import csv
import importlib.metadata
import json
import random
import time

import numpy as np
import pandas as pd

from . import llm
from .common import PipelineError, load_dotenv, model_name, workdir
from .mock import mock_embed_model, mock_lloom_fn
from .prepare import load_prepared
from .sample import load_sample_ids


@contextlib.contextmanager
def seeded_umap(ci, seed: int):
    """Give LLooM's UMAP a fixed random_state without touching the package.

    cluster_helper() calls `umap.UMAP(...)` through the module global `umap` of concept_induction;
    inside the block that name points to a proxy that adds random_state=seed (all other arguments stay
    as LLooM sets them). HDBSCAN has no randomness. Side effect: UMAP runs single-threaded.
    """
    real = ci.umap

    class _SeededUmap:
        @staticmethod
        def UMAP(**kwargs):
            return real.UMAP(random_state=seed, **kwargs)

    ci.umap = _SeededUmap
    try:
        yield
    finally:
        ci.umap = real


def failure_guard(stats: dict, operators: tuple[str, ...], max_share: float) -> list[str]:
    """LLooM swallows failed calls (missing bullets/concepts); abort instead of continuing silently."""
    problems = []
    for op in operators:
        s = stats.get(op)
        if s and s["calls"] and s["failed"] / s["calls"] > max_share:
            problems.append(f"{op}: {s['failed']} of {s['calls']} calls finally failed "
                            f"({100 * s['failed'] / s['calls']:.1f} % > {100 * max_share:.1f} %); "
                            f"errors: {s.get('errors', {})}")
    return problems


def build_embed_model(cfg: dict):
    """Local sentence-transformers model as LLooM EmbedModel (no data leaves the machine)."""
    from text_lloom.llm import EmbedModel

    e = cfg["embedding"]

    def setup_fn(api_key):
        from sentence_transformers import SentenceTransformer
        return SentenceTransformer(e["name"], device=e.get("device"))

    def embed_fn(model, texts):
        arr = model.client.encode([str(t) for t in list(texts)], batch_size=e["batch_size"],
                                  show_progress_bar=False, convert_to_numpy=True)
        return arr.tolist(), 0

    m = EmbedModel(name=e["name"], setup_fn=setup_fn, fn=embed_fn, api_key=None, batch_size=e["batch_size"])
    m.cost = (0.0, 0.0)
    return m


async def _induce(cfg: dict, mock: bool, corpus: pd.DataFrame, sizes: list[int], out_root) -> int:
    import nltk
    nltk.download = lambda *a, **k: True  # LLooM calls nltk.download at import; no network wanted
    import text_lloom.workbench as wb
    from text_lloom import concept_induction as ci

    lc = cfg["lloom"]
    seed, seed_text = int(cfg["seed"]), lc["seed_term"]
    params = {"filter_n_quotes": int(lc["filter_n_quotes"]), "summ_n_bullets": int(lc["summ_n_bullets"]),
              "synth_n_concepts": int(lc["synth_n_concepts"])}
    settings = {**cfg["api"], **lc["call"], "system_prompt": lc["system_prompt"]}
    name = model_name(lc)
    fn = mock_lloom_fn if mock else None
    if mock:
        settings = {**settings, "rate_limit": [1000, 0], "min_interval_seconds": 0}
    distill = llm.build_model(settings, "distill", name, fn=fn)
    synth = llm.build_model(settings, "synthesize", name, fn=fn)
    embed = mock_embed_model() if mock else build_embed_model(cfg)
    # score_model is required by the constructor but the Score operator is never called
    l = wb.lloom(df=corpus[["question_id", "text"]], text_col="text", id_col="question_id",
                 distill_model=distill, cluster_model=embed, synth_model=synth, score_model=synth, debug=False)

    lloom_dir = out_root
    console = open(lloom_dir / "lloom_console.log", "a", encoding="utf-8")
    bullets_path = lloom_dir / "distill_bullets.csv"
    t0 = time.time()
    with contextlib.redirect_stdout(console), contextlib.redirect_stderr(console):
        # ---- Distill (once). filter_n_quotes == 1: LLooM's gen() skips the filter step.
        l.df_filtered = l.in_df[[l.doc_id_col, l.doc_col]]
        meta_path = lloom_dir / "distill_meta.json"
        if bullets_path.exists():
            old = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.exists() else {}
            if old.get("mock") != mock or old.get("model") != name:
                raise PipelineError(
                    f"{bullets_path} comes from an earlier run with different settings (mock={old.get('mock')}, "
                    f"model={old.get('model')}). Delete the folder {lloom_dir} and run again.")
            bullets = pd.read_csv(bullets_path, dtype=str, keep_default_na=False)
            reused = True
        else:
            bullets = await ci.distill_summarize(
                text_df=l.df_filtered, doc_col=l.doc_col, doc_id_col=l.doc_id_col, model=distill,
                n_bullets=params["summ_n_bullets"], prompt_template=l.show_prompt("distill_summarize"),
                seed=seed_text, sess=l)
            reused = False
    problems = failure_guard(dict(llm.STATS.ops), ("distill",), float(lc["max_failed_share"]))
    if problems:
        raise PipelineError("Distill incomplete, nothing written: " + "; ".join(problems))
    if not reused:
        bullets.to_csv(bullets_path, index=False)
        meta_path.write_text(json.dumps({"mock": mock, "model": name}), encoding="utf-8")
    l.df_bullets = bullets
    print(f"  distill: {len(bullets)} bullets for {len(corpus)} questions"
          f"{' (re-used from an earlier call)' if reused else ''}")

    # ---- Cluster + Synthesize + Review for each minimum cluster size
    n_failed = 0
    for size in sizes:
        d = lloom_dir / f"min{size}"
        d.mkdir(parents=True, exist_ok=True)
        l.concepts = {}
        with contextlib.redirect_stdout(console), contextlib.redirect_stderr(console):
            with seeded_umap(ci, seed):
                df_cluster = await ci.cluster(
                    text_df=l.df_bullets, doc_col=l.doc_col, doc_id_col=l.doc_id_col,
                    embed_model=l.cluster_model, min_cluster_size=int(size), sess=l)
                await ci.synthesize(
                    cluster_df=df_cluster, doc_col=l.doc_col, doc_id_col=l.doc_id_col, model=l.synth_model,
                    concept_col_prefix="concept", n_concepts=params["synth_n_concepts"],
                    pattern_phrase="unique topic", prompt_template=l.show_prompt("synthesize"),
                    seed=seed_text, sess=l, return_logs=True)
            n_before = len(l.concepts)
            review_log = ""
            if n_before > 0:
                # In text_lloom 0.8.2.1 gen() runs the review only with debug=True (interactive);
                # calling the package function directly gives the identical review.
                try:
                    _, _, review_log = await ci.review(
                        concepts=l.concepts, concept_df=None, concept_col_prefix="concept",
                        model=l.synth_model, seed=seed_text, sess=l, return_logs=True)
                except Exception as exc:  # noqa: BLE001
                    review_log = f"auto_review FAILED: {type(exc).__name__}"
        n_after = len(l.concepts)
        sizes_series = df_cluster["cluster_id"].value_counts()
        real = sizes_series[sizes_series.index != -1]
        df_cluster[["question_id", "cluster_id"]].to_csv(d / "cluster_assignments.csv", index=False)
        concepts = {cid: c.to_dict() for cid, c in l.concepts.items()}
        (d / "concepts.json").write_text(json.dumps(
            {"n_before_review": n_before, "n_after_review": n_after, "concepts": concepts},
            indent=2, ensure_ascii=False), encoding="utf-8")
        with open(d / "concepts.csv", "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(["min_cluster_size", "concept_id", "name", "criterion", "example_ids"])
            for cid, c in concepts.items():
                w.writerow([size, cid, c["name"], c["prompt"], ";".join(sorted(map(str, c["example_ids"])))])
        problems = failure_guard(dict(llm.STATS.ops), ("synthesize",), float(lc["max_failed_share"]))
        if review_log.startswith("auto_review FAILED"):
            problems.append(review_log)
        (d / "manifest.json").write_text(json.dumps({
            "min_cluster_size": size, "n_clusters": int(len(real)), "n_outliers": int(sizes_series.get(-1, 0)),
            "n_concepts_before_review": n_before, "n_concepts_after_review": n_after, "params": params,
            "seed_term": seed_text, "seed": seed, "umap_random_state": seed, "model": name,
            "embedding_model": cfg["embedding"]["name"], "mock": mock, "lloom_version": lloom_version(),
            "problems": problems, "call_stats": dict(llm.STATS.ops)}, indent=2, default=str), encoding="utf-8")
        print(f"  min_cluster_size {size}: {len(real)} clusters (+{int(sizes_series.get(-1, 0))} outlier bullets), "
              f"concepts {n_before} -> {n_after}" + (f"  PROBLEMS: {problems}" if problems else ""))
        n_failed += bool(problems)
        if n_after == 0:
            print(f"  WARNING: no concepts for min_cluster_size {size}")
    console.close()
    print(f"lloom: wrote {lloom_dir.name}/min<N>/ ({time.time() - t0:.0f} s)")
    return 1 if n_failed else 0


def lloom_version() -> str:
    return importlib.metadata.version("text_lloom")


def run(cfg: dict, mock: bool = False, sizes: list[int] | None = None) -> int:
    if not mock:
        load_dotenv()
    lc = cfg["lloom"]
    if lloom_version() != lc["expected_version"]:
        print(f"WARNING: text_lloom {lloom_version()} installed, {lc['expected_version']} expected.")
    sizes = sizes or [int(x) for x in lc["min_cluster_sizes"]]
    prep = load_prepared(cfg)
    val_ids = load_sample_ids(cfg)
    # induction input: originals only (no exact copies), validation sample excluded, no session context
    corpus = prep[(prep["duplicate_of"] == "") & (~prep["question_id"].isin(val_ids))][["question_id", "text"]]
    corpus = corpus.reset_index(drop=True)
    if corpus.empty:
        raise PipelineError("Induction corpus is empty.")
    print(f"  induction corpus: {len(corpus)} questions ({len(val_ids)} validation questions excluded)")
    random.seed(int(cfg["seed"]))
    np.random.seed(int(cfg["seed"]))
    out_root = workdir(cfg) / "lloom"
    out_root.mkdir(parents=True, exist_ok=True)
    try:
        return asyncio.run(_induce(cfg, mock, corpus, sizes, out_root))
    except RuntimeError as exc:
        if "already running" in str(exc):
            import nest_asyncio
            nest_asyncio.apply()
            return asyncio.get_event_loop().run_until_complete(_induce(cfg, mock, corpus, sizes, out_root))
        raise
