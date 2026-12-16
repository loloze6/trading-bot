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


def test_the_need_splits_its_gap_into_parts_that_add_up():
    need = N.build(chain_of(T.toy(hold=True)))
    s = need["split"]
    assert abs(sum(s[k]["gap"] for k in N.KINDS) - s["total"]["gap"]) < 2e-4
    assert need["held side"] == "long"


def test_the_need_is_the_opposite_of_the_why_in_the_same_quantity():
    need = N.build(chain_of(T.toy()))
    assert need["target"]["today"] == need["split"]["total"]["gap"]
    assert "lower before the market falls" in need["sentence"]


def test_a_portfolio_that_steps_aside_has_a_wider_gap():
    a = N.build(chain_of(T.toy(seed=1)))["split"]["total"]["gap"]
    b = N.build(chain_of(T.toy(seed=1, step_aside=True)))["split"]["total"]["gap"]
    assert b > a


def test_a_constant_exposure_added_leaves_the_gap_unchanged_but_moves_the_share_kept():
    ek = {"total": {"before the costly moves": 0.121, "before the opposite moves": 0.161, "kept": 0.75, "t": -4.2}}
    shifted = {"total": {"before the costly moves": 0.071, "before the opposite moves": 0.111, "kept": 0.64, "t": -4.2}}
    assert N.gap(ek["total"]) == N.gap(shifted["total"])


def test_the_how_has_one_line_per_because_and_filters_nothing():
    x = T.toy(hold=True)
    c = chain_of(x)
    need = N.build(c)
    how = H.build(c, need, ELEMENTS)
    assert len(how["lines"]) == 2 + 3                     # level 1, level 2, then each of the three kinds
    assert [l["because"] for l in how["lines"][:2]] == [c[0]["claim"], c[1]["claim"]]
    assert "its side" in how["open"]


def test_a_part_holding_no_exposure_asks_nothing():
    v = {"share of the exposure before the costly moves": -0.01, "before the costly moves": -0.001,
         "before the opposite moves": -0.002}
    assert H.kind_line("the trade gate", v, [])["so"].startswith("no requirement")


def test_the_how_lists_the_held_components_and_names_no_signal():
    c = chain_of(T.toy())
    how = H.build(c, N.build(c), ELEMENTS)
    assert how["held components"] == ["comp (SomeComponent)"]
    sig = next(l for l in how["lines"] if l["element"] == "signals")
    assert "comp (SomeComponent)" in sig["so"]


def test_the_box_split_adds_up_to_the_why_and_never_chooses_unknown():
    x = with_regime(T.toy())
    c = chain_of(x)
    need = N.build(c)
    rows = B.split(x.assign(box_regime=x.box_regime.fillna(B.UNKNOWN)), need["costly"], need["opposite"])
    assert abs(sum(r["gap"] for r in rows) - need["split"]["total"]["gap"]) < 2e-4
    assert B.choose([{"regime": "unknown", "side points in the costly moves": -50},
                     {"regime": "rising calm", "side points in the costly moves": -10}]) == "rising calm"


def test_the_box_gives_both_sides_when_the_how_leaves_the_side_open(monkeypatch):
    x = with_regime(T.toy())
    c = chain_of(x)
    need = N.build(c)
    how = H.build(c, need, ELEMENTS)
    monkeypatch.setattr(B.W, "falls_days", lambda x: list(x.day.unique()[:20]))   # the toy's own falls are not needed
    b = B.build(x, how, need)
    assert len(b["boxes"]) == 2 and b["boxes"][0].endswith("long") and b["boxes"][1].endswith("short")


def test_the_theme_names_the_box_and_no_threshold():
    x = with_regime(T.toy())
    c = chain_of(x)
    need = N.build(c)
    how = H.build(c, need, ELEMENTS)
    row = {"side points in the costly moves": -10.0, "exposure before the costly moves": 0.1,
           "exposure before the opposite moves": 0.12}
    t = TH.text("rising calm, short", how, need, row)
    assert "rising calm" in t and "short strategy" in t and "SomeComponent" in t
    assert not any(ch.isdigit() for ch in t.split("The research looks for")[1].split("(")[0])
