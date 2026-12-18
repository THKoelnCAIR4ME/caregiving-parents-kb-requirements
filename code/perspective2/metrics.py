"""Agreement metrics per domain (binary): precision, recall, F1, Krippendorff's alpha and the rating."""

from __future__ import annotations

NOT_ASSESSABLE, UNRELIABLE, PROVISIONAL, RELIABLE = "not assessable", "unreliable", "provisional", "reliable"


def alpha_binary(n_units: int, n1: int, d_units: int) -> float | None:
    """Krippendorff's alpha, nominal, two coders, binary, no missing values.

    n = 2N values, n1 = all ones of both coders, n0 = n - n1, D = units with disagreement.
    alpha = 1 - (n - 1) * D / (n0 * n1); undefined (None) if n0 * n1 = 0.
    """
    n = 2 * n_units
    n0 = n - n1
    if n0 * n1 == 0:
        return None
    return 1 - (n - 1) * d_units / (n0 * n1)


def rate(alpha: float | None, positives_reference: int, thr: dict) -> str:
    if positives_reference < thr["min_positives"] or alpha is None:
        return NOT_ASSESSABLE
    if alpha >= thr["alpha_reliable"]:
        return RELIABLE
    if alpha >= thr["alpha_provisional"]:
        return PROVISIONAL
    return UNRELIABLE


def domain_metrics(domain_id: str, reference: dict[str, set], model: dict[str, set], base: list[str],
                   thr: dict) -> dict:
    """reference/model: question_id -> set of domain IDs (empty for no domain / no knowledge question)."""
    tp = fp = fn = 0
    for q in base:
        a, m = domain_id in reference[q], domain_id in model[q]
        tp += a and m
        fp += (not a) and m
        fn += a and (not m)
    pos_ref, pos_model = tp + fn, tp + fp
    precision = tp / (tp + fp) if tp + fp else None
    recall = tp / (tp + fn) if tp + fn else None
    if pos_ref >= thr["min_positives"] and tp == 0:
        f1 = 0.0
    elif precision is not None and recall is not None and precision + recall > 0:
        f1 = 2 * precision * recall / (precision + recall)
    else:
        f1 = None
    alpha = alpha_binary(len(base), pos_ref + pos_model, fp + fn)
    return {"domain_id": domain_id, "positives_reference": pos_ref, "positives_model": pos_model,
            "tp": tp, "fp": fp, "fn": fn, "precision": precision, "recall": recall, "f1": f1,
            "alpha": alpha, "rating": rate(alpha, pos_ref, thr)}


def macro_f1(rows: list[dict]) -> tuple[int, float | None]:
    """(number of assessable domains, macro-F1 over them)."""
    judged = [r for r in rows if r["rating"] != NOT_ASSESSABLE]
    f1s = [r["f1"] for r in judged if r["f1"] is not None]
    return len(judged), (sum(f1s) / len(f1s) if f1s else None)
