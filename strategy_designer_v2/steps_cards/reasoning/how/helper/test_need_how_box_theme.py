"""Tests of the need, how, box and theme steps (cards: ../../need|how|box|theme/card.md) on the why's toy frames,
whose answer is known."""
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
R = HERE.parents[1]
for p in ("why", "need", "how", "box", "theme"):
    sys.path.insert(0, str(R / p / "helper"))
import why as W  # noqa: E402
import test_why as T  # noqa: E402
import need as N  # noqa: E402
import how as H  # noqa: E402
import box as B  # noqa: E402
import theme as TH  # noqa: E402

ELEMENTS = {"a": {"components": {"comp": {"class": "SomeComponent"}}}, "b": {"components": {}}}


def chain_of(x):
    import chain as C
    x = C.with_groups(x)
    return W.build(x, ELEMENTS)


def with_regime(x):
    """Coin AAA in 'rising calm', the others in 'choppy calm'; one coin-day unknown."""
    x = x.copy()
    x["box_regime"] = np.where(x.coin == "AAA", "rising calm", "choppy calm")
    x.loc[x.index[0], "box_regime"] = None
    return x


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


def test_the_how_has_one_line_per_measured_part_and_filters_nothing():
    x = T.toy(hold=True)
    c = chain_of(x)
    need = N.build(c, x)
    how = H.build(c, need)
    assert [l["element"] for l in how["lines"]][0] == "the side held"
    assert sorted(l["element"] for l in how["lines"][1:]) == sorted(N.KINDS)      # every part, nothing filtered
    assert how["lines"][0]["because"].startswith(c[0]["claim"])


def test_a_part_adding_no_loss_asks_nothing():
    x = T.toy()                                        # no holding period: its part carries 0 points
    c = chain_of(x)
    how = H.build(c, N.build(c, x))
    hold = next(l for l in how["lines"] if l["element"] == "holding periods")
    assert hold["so"].startswith("no requirement") and hold["checked by"] == "none"


def test_the_how_guesses_nothing_and_names_no_signal():
    x = T.toy()                                        # the signals carry the loss
    c = chain_of(x)
    how = H.build(c, N.build(c, x))
    text = " ".join(l["so"] for l in how["lines"])
    assert "SomeComponent" not in text and "information other" not in text
    assert any("did not measure" in o for o in how["open"]) and "its side" in how["open"]
    assert all(l["checked by"] == "none" or "worst falls" in l["checked by"] for l in how["lines"])


def test_the_box_split_adds_up_to_the_why_and_never_chooses_unknown():
    x = with_regime(T.toy())
    c = chain_of(x)
    need = N.build(c, x)
    ex = need["explained by"]
    rows = B.split(x.assign(box_regime=x.box_regime.fillna(B.UNKNOWN)), ex["costly"], ex["opposite"])
    total = ex["exposure by kind"]["total"]
    assert abs(sum(r["gap"] for r in rows) - (total["before the opposite moves"] - total["before the costly moves"])) < 2e-4
    assert B.choose([{"regime": "unknown", "side points in the costly moves": -50},
                     {"regime": "rising calm", "side points in the costly moves": -10}]) == "rising calm"


def test_the_box_gives_both_sides_when_the_how_leaves_the_side_open(monkeypatch):
    x = with_regime(T.toy())
    c = chain_of(x)
    need = N.build(c, x)
    how = H.build(c, need)
    monkeypatch.setattr(B.W, "falls_days", lambda x: list(x.day.unique()[:20]))   # the toy's own falls are not needed
    b = B.build(x, how, need)
    assert len(b["boxes"]) == 2 and b["boxes"][0].endswith("long") and b["boxes"][1].endswith("short")


def test_the_theme_names_the_box_and_no_threshold():
    x = with_regime(T.toy())
    c = chain_of(x)
    need = N.build(c, x)
    how = H.build(c, need)
    row = {"side points in the costly moves": -10.0, "exposure before the costly moves": 0.1,
           "exposure before the opposite moves": 0.12}
    t = TH.text("rising calm, short", how, need, row)
    assert "rising calm" in t and "short strategy" in t
    assert not any(ch.isdigit() for ch in t.split("The research looks for")[1].split("(")[0])
