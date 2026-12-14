"""Tests of step 4, rank (../card.md): the placement (target_box.failed_tries's), the finds, the chance's range, what a
find adds (with minus without, the smaller of the two gains), the draw reproduced by its seed, the fallback pool, and
the order. No records read, no judge run."""
import sys
from pathlib import Path

import numpy as np
import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import rank as rk  # noqa: E402
import target_box as TB  # noqa: E402  (on the path through rank)


def idea(run, pid, regime, side, verdict="confirmed"):
    return {"run": run, "id": pid, "regime": regime, "side": side, "verdict": verdict}


TRIED = [idea("r1", "a_1d", "rising calm", "long"),
         idea("r1", "b_1d", "rising calm", "long", "rejected"),
         idea("r1", "c_1d", "falling agitated", "both"),
         idea("r2", "d_1d", "falling agitated", "long", "inconclusive"),
         idea("r2", "e_1d", None, "long"),                  # no regime named: not placed
         idea("r2", "f_1d", "rising", "long"),              # a wider regime: not placed (exactly the box's regime)
         idea("r2", "g_1d", "choppy calm", None)]           # side unknown: not placed
CANDS = {"r1__a_1d", "r1__c_1d", "r2__e_1d", "r1__b_1d"}   # b is a candidate but not confirmed: not a find


PLACEMENT = {"r1__a_1d": ["rising calm, long"], "r1__b_1d": ["rising calm, long"],
             "r1__c_1d": ["falling agitated, long", "falling agitated, short"], "r2__d_1d": ["falling agitated, long"],
             "r2__e_1d": [], "r2__f_1d": ["rising agitated, long"]}          # g: not in the register
NOT_IN_REGISTER = ["r2__g_1d"]


def test_the_placement_is_rule_1_s_whatever_the_plan_names():
    by_box, apart = rk.placed(TRIED, PLACEMENT)
    assert [x["id"] for x in by_box["rising calm, long"]] == ["a_1d", "b_1d"]
    assert [x["id"] for x in by_box["falling agitated, long"]] == ["c_1d", "d_1d"]
    assert [x["id"] for x in by_box["falling agitated, short"]] == ["c_1d"]
    assert [x["id"] for x in by_box["rising agitated, long"]] == ["f_1d"]       # its plan names "rising": rule 1 places it
    assert [x["id"] for x in apart] == ["e_1d", "g_1d"]                           # no box; not in the register


def test_the_history_counts_tried_and_finds_and_the_laplace_rate():
    h = rk.history(TRIED, CANDS, PLACEMENT, NOT_IN_REGISTER)
    assert h["boxes"]["rising calm, long"] == {"tried": 2, "finds": ["r1__a_1d"]}
    assert h["boxes"]["falling agitated, long"]["finds"] == ["r1__c_1d"] and h["boxes"]["falling agitated, short"]["finds"] == ["r1__c_1d"]
    assert h["placements"] == 6 and h["find_placements"] == 3                    # per box: rule-1 placements
    assert h["tried"] == 7 and h["finds"] == 3 and h["overall_rate"] == pytest.approx(4 / 9)   # all tried ideas (A6)
    assert h["not_placed"] == 2 and h["not_placed_finds"] == 1 and h["not_in_register"] == 1 and h["in_register_no_box"] == 1
    assert len(h["boxes"]) == 12
    empty = rk.history([], set(), {})
    assert empty["overall_rate"] == 0.5                                           # defined before any find (A3)


def test_a_find_adds_with_minus_without_the_smaller_of_its_two_gains():
    res = {"rows": [{"yearly_accepted_all": 0.4672, "yearly_accepted_judge": 0.2624},
                    {"yearly_accepted_all": 0.4774, "yearly_accepted_judge": 0.2555}]}
    g, g_all, g_judge = rk.gain_of(res, "add")                          # 127-03.e1 on 2026-12-11: +1.02 and -0.69
    assert g == pytest.approx(-0.69) and g_all == pytest.approx(1.02) and g_judge == pytest.approx(-0.69)
    g, g_all, g_judge = rk.gain_of(res, "remove")                       # held: with = none, without = the row
    assert g == pytest.approx(-1.02) and g_judge == pytest.approx(0.69)


def history_and_gains():
    h = rk.history(TRIED, CANDS, PLACEMENT, NOT_IN_REGISTER)
    gains = {"finds": {"r1__a_1d": {"gain": -2.0}, "r1__c_1d": {"gain": 3.0}}}
    return h, gains


def test_the_draw_is_reproduced_by_its_seed_and_follows_the_ranges():
    h, gains = history_and_gains()
    per, every = rk.box_gains(h, gains)
    assert per["rising calm, long"] == [-2.0] and per["falling agitated, short"] == [3.0] and sorted(every) == [-2.0, 3.0]
    a = rk.draw(h, per, every, np.random.default_rng(7))
    b = rk.draw(h, per, every, np.random.default_rng(7))
    assert a == b
    rc = a["rising calm, long"]
    assert rc["beta"] == [4, 5]                                         # all tried ideas: finds + 1, tried - finds + 1 (A6)
    assert rc["gain"] == -2.0 and rc["gain_from"] == "the box's finds" and rc["expected"] < 0
    untried = a["choppy agitated, short"]
    assert untried["beta"] == [4, 5] and untried["chance"] == rc["chance"]   # one chance for every box, drawn once
    assert untried["gain_from"] == "every box's finds" and untried["gain"] in (-2.0, 3.0)
    assert rk.draw(h, per, every, np.random.default_rng(8)) != a


def test_directions_by_their_box_s_draw_ties_to_the_oldest():
    draws = {b: {"expected": 0.0} for b in rk.boxes()}
    draws["rising calm, long"]["expected"] = -1.0
    draws["falling agitated, long"]["expected"] = 2.0
    dirs = [{"hypothesis": "H003", "box": "rising calm, long"}, {"hypothesis": "H002", "box": "choppy calm, short"},
            {"hypothesis": "H001", "box": "choppy calm, short"}, {"hypothesis": "H004", "box": "falling agitated, long"}]
    assert [d["hypothesis"] for d in rk.order(dirs, draws)] == ["H004", "H001", "H002", "H003"]
    assert rk.box_order(draws)[0] == "falling agitated, long" and rk.box_order(draws)[-1] == "rising calm, long"


def test_a_box_whose_finds_lose_ranks_low_on_average():
    h, gains = history_and_gains()
    per, every = rk.box_gains(h, gains)
    m = rk.mean_ranks(h, per, every, 300, 0)
    assert m["rising calm, long"] > 6.5                                 # its only find lowers the portfolio
    assert m["rising calm, long"] > m["falling agitated, long"]         # (one chance for all, A6: equal gains tie by the fixed order)
    assert m["falling agitated, long"] < 6.5                            # its find strengthens it
