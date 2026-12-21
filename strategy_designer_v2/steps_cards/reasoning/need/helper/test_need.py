"""Tests of the need step (card: ../card.md) on the why's toy frames, whose answer is known. (Moved verbatim from
how/helper/test_need_how_box_theme.py on 2026-12-18, the clean-up: the need's tests beside the need.)"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
R = HERE.parents[1]
for p in ("why", "need"):
    sys.path.insert(0, str(R / p / "helper"))
import why as W  # noqa: E402
import test_why as T  # noqa: E402
import need as N  # noqa: E402

ELEMENTS = {"a": {"components": {"comp": {"class": "SomeComponent"}}}, "b": {"components": {}}}


def chain_of(x):
    import chain as C
    x = C.with_groups(x)
    return W.build(x, ELEMENTS)


def test_the_need_splits_its_metric_into_parts_that_add_up():
    x = T.toy(hold=True)
    m = N.build(chain_of(x), x)["metric"]
    assert abs(sum(m["by kind"].values()) - m["points"]) < 0.2
    assert abs(sum(f["points"] for f in m["by fall"]) - m["points"]) < 0.2
    assert abs(sum(r["points"] for r in m["by strategy"]) - m["points"]) < 0.2


def test_the_need_is_the_why_level_1_loss_in_the_worst_falls():
    x = T.toy()
    need = N.build(chain_of(x), x)
    assert need["term"] == "side" and need["held side"] == "long"
    assert need["target"]["today"] == need["metric"]["points"] < 0
    assert "worst falls" in need["sentence"]


def test_a_portfolio_that_steps_aside_loses_less_in_its_worst_falls():
    a, b = T.toy(seed=1), T.toy(seed=1, step_aside=True)
    assert N.build(chain_of(b), b)["metric"]["points"] > N.build(chain_of(a), a)["metric"]["points"]


def test_a_why_without_a_position_term_gives_no_need():
    chain = [{"claim": "its costs carry the loss", "term": "costs and within-day", "stop": "costs: hypothesis"}]
    assert N.build(chain, T.toy())["target"] is None


def test_the_validation_passes_a_metric_that_separates_and_fails_one_that_does_not():
    sys.path.insert(0, str(R.parent / "runs" / "reasoning_e2e"))
    import validate_need_metric as V
    rows = [{"helps": h, "m": m} for h, m in [(True, 1)] * 8 + [(False, 1)] * 2 + [(True, -1)] * 2 + [(False, -1)] * 30]
    assert V.table(rows, lambda r: r["m"] > 0, "m")["passes"]
    assert not V.table(rows, lambda r: True, "everything says reduces")["passes"]
