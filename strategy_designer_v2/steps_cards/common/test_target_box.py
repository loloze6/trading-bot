"""Tests of the target box (common/target_box.md): the rule, the run's file, the theme note, the brief's check, the
visibility field."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import target_box as tb  # noqa: E402


def test_a_box_is_one_of_twelve():
    assert tb.parse_box("rising agitated, long") == ("rising agitated", "long")
    assert tb.parse_box("Agitated rising market, SHORT") == ("rising agitated", "short")
    for bad in ("rising, long", "rising agitated", "rising agitated, long and short", "calm agitated, long", ""):
        assert tb.parse_box(bad) is None, bad
    assert len(tb.BOXES) == 12


def test_the_rule_counts_exact_names_divides_the_share_and_breaks_ties_by_the_map():
    shares = {p: 0.1 for p in tb.REGIMES} | {"rising agitated": 0.2, "falling calm": 0.3}
    strategies = [{"named": "agitated", "side": "long"}, {"named": "rising", "side": "long"},          # not exact
                  {"named": "falling calm", "side": "long"}, {"named": "falling calm", "side": "both"},
                  {"named": None, "side": "long"}]
    c = tb.choose(strategies=strategies, shares=shares)
    rows = {(r["regime"], r["side"]): r for r in c["table"]}
    assert rows[("rising agitated", "long")]["named_exactly"] == 0 and rows[("rising agitated", "long")]["in_map"] == 2
    assert rows[("falling calm", "long")]["named_exactly"] == 2 and rows[("falling calm", "short")]["named_exactly"] == 1
    assert rows[("falling calm", "short")]["score"] == pytest.approx(0.15)
    # rising agitated: 0.2 on both sides; the tie goes to the side with fewer strategies acting there at all (short: 0)
    assert c["box"] == ("rising agitated", "short")
    assert (c["table"][1]["regime"], c["table"][1]["side"]) == ("rising agitated", "long")
    c = tb.choose(strategies=[], shares=shares)
    assert c["box"][0] == "falling calm"


def write_box(root, run, regime="falling calm", side="long"):
    f = tb.box_file(run, root)
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps({"regime": regime, "side": side}))


def test_the_theme_note_is_empty_without_a_box_and_names_the_box_with_one(tmp_path):
    assert tb.theme_note("a_run", tmp_path) == ""
    write_box(tmp_path, "a_run")
    n = tb.theme_note("a_run", tmp_path)
    assert "falling calm markets, long positions" in n and "`regime: falling calm`" in n and "off the brief's theme" in n


def test_a_boxed_run_s_brief_names_a_regime_and_a_side_holding_the_box():
    box = {"regime": "falling calm", "side": "long"}
    ok = ("---\nregime: falling calm\nside: long only\n---\nx", "---\nregime: falling\nside: long and short\n---\nx",
          "---\nregime: calm\nside: long only\n---\nx")
    for t in ok:
        assert tb.brief_refusal(t, box) is None, t
    assert "no regime" in tb.brief_refusal("---\nside: long only\n---\nx", box)
    assert "does not hold" in tb.brief_refusal("---\nregime: rising calm\nside: long only\n---\nx", box)
    assert "no side" in tb.brief_refusal("---\nregime: falling calm\n---\nx", box)
    assert "not long" in tb.brief_refusal("---\nregime: falling calm\nside: short only\n---\nx", box)


def test_whether_an_idea_acts_in_the_box_is_read_from_its_own_regime_and_side(tmp_path):
    box = {"regime": "rising agitated", "side": "long"}
    idea = lambda prof, side="long": ("---\nbrief: 003_b\n" + (f"regime: {prof}\n" if prof else "")
                                      + (f"side: {side}\n" if side else "") + "---\nIdea: x.\n")
    for prof, inside in (("rising agitated", True), ("rising", True), ("agitated", True), ("rising calm", False),
                         ("choppy", False), (None, False)):
        assert tb.in_box(idea(prof), "a_run", box, tmp_path) is inside, prof
    for side in ("short", "both", None, "long only"):                 # not the box's side, or unknown: outside
        assert not tb.in_box(idea("rising", side), "a_run", box, tmp_path), side


def test_an_idea_s_side_is_its_own_line_else_its_brief_s_only(tmp_path):
    d = tmp_path / "01_brief" / "b_run" / "briefs"
    d.mkdir(parents=True)
    (d / "003_short.md").write_text("---\nside: short only\n---\nA theory.\n")
    (d / "004_both.md").write_text("---\nside: long and short\n---\nA theory.\n")
    (d / "005_none.md").write_text("---\n---\nA theory.\n")
    idea = lambda brief, side=None: f"---\nbrief: {brief}\n" + (f"side: {side}\n" if side else "") + "---\nIdea: x.\n"
    assert tb.idea_side(idea("003_short", "long"), "b_run", tmp_path) == "long"        # its own line first
    assert tb.idea_side(idea("004_both", "both"), "b_run", tmp_path) == "both"
    assert tb.idea_side(idea("003_short"), "b_run", tmp_path) == "short"               # written before the line: the brief's "only"
    assert tb.idea_side(idea("003_short", "short only"), "b_run", tmp_path) == "short"  # a brief's line copied by step 2, before
    assert tb.idea_side(idea("004_both"), "b_run", tmp_path) is None                   # "long and short": unknown
    assert tb.idea_side(idea("005_none"), "b_run", tmp_path) is None                   # no side line: unknown
    assert tb.idea_side(idea("009_missing"), "b_run", tmp_path) is None                # no brief found: unknown


def test_the_earlier_ideas_sides_file_is_read_third_and_unknown_stays_unknown(tmp_path):
    d = tmp_path / "01_brief" / "b_run" / "briefs"
    d.mkdir(parents=True)
    (d / "003_short.md").write_text("---\nside: short only\n---\nA theory.\n")
    (d / "004_both.md").write_text("---\nside: long and short\n---\nA theory.\n")
    (tmp_path / "common").mkdir()
    rec = lambda side: {"side": side}
    (tmp_path / "common" / "earlier_idea_sides.json").write_text(json.dumps({"ideas": {
        "i1": rec("long"), "i2": rec("long"), "i3": rec("unknown"), "i4": rec("long"), "i5": rec("maybe")}}))
    idea = lambda brief, side=None: f"---\nbrief: {brief}\n" + (f"side: {side}\n" if side else "") + "---\nIdea: x.\n"
    s = lambda text, i: tb.idea_side(text, "b_run", tmp_path, i)
    assert s(idea("004_both"), "i1") == "long"                        # 3. the file, when the line and the brief say nothing
    assert s(idea("004_both", "short"), "i1") == "short"              # 1. the idea's own line beats the file
    assert s(idea("003_short"), "i2") == "short"                      # 2. the brief's "only" beats the file
    assert s(idea("004_both"), "i3") is None                          # unknown stays unknown
    assert s(idea("004_both"), "i5") is None                          # a word outside the three: unknown
    assert s(idea("004_both"), "i9") is None and s(idea("004_both"), None) is None   # not in the file / no id
    box = {"regime": "falling calm", "side": "long"}
    text = "---\nbrief: 004_both\nregime: falling calm\n---\nIdea: x.\n"
    assert tb.in_box(text, "b_run", box, tmp_path, "i4") is True and tb.in_box(text, "b_run", box, tmp_path, "i3") is False


def test_the_run_s_box_is_written_once_and_kept(tmp_path, monkeypatch):
    assert tb.start("a_run", None, tmp_path) is None and not tb.box_file("a_run", tmp_path).exists()
    b = tb.start("a_run", "rising agitated, long", tmp_path)
    assert b["regime"] == "rising agitated" and b["side"] == "long" and b["chosen_by"] == "the operator"
    assert json.loads(tb.box_file("a_run", tmp_path).read_text()) == b
    assert tb.start("a_run", None, tmp_path) == b and tb.start("a_run", "auto", tmp_path) == b      # resumed: kept
    with pytest.raises(SystemExit):
        tb.start("a_run", "falling calm, short", tmp_path)            # another box: refused
    with pytest.raises(SystemExit):
        tb.start("b_run", "rising, long", tmp_path)                   # not one of the twelve
    monkeypatch.setattr(tb, "choose", lambda steps: {"box": ("falling calm", "long"), "table": [], "strategies": 3,
                                                     "shares_from": "v3", "candidates_read": 3})
    b = tb.start("c_run", "auto", tmp_path)
    assert (b["regime"], b["side"]) == ("falling calm", "long") and b["chosen_by"].startswith("the rule")


# --- the run's direction (common/direction.md; topic 59, the operator 2026-11-30) ---------------------------------

def test_a_direction_has_each_part_optional():
    p = tb.parse_direction
    assert p("auto") == {"box": "auto", "kinds": "auto"}
    assert p("auto box") == {"box": "auto", "kinds": None} and p("auto kinds") == {"box": None, "kinds": "auto"}
    assert p("falling calm, long") == {"box": ("falling calm", "long"), "kinds": None}
    assert p("falling calm, long; source: trend, carry; horizon: weeks") == {
        "box": ("falling calm", "long"), "kinds": {"source_of_return": ["trend", "carry"], "horizon": ["weeks"]}}
    assert p("horizon: weeks") == {"box": None, "kinds": {"horizon": ["weeks"]}}
    assert p("source: rumours") is None and p("falling, long") is None and p("horizon: years") is None


def fake_analysis(tmp_path, monkeypatch, d, failed=None):
    f = tmp_path / "orchestration" / "portfolio_analysis" / "v9" / "direction.json"
    f.parent.mkdir(parents=True)
    f.write_text(json.dumps(d))
    monkeypatch.setattr(tb, "direction_file", lambda steps=None: (d, "v9"))
    monkeypatch.setattr(tb, "failed_tries", lambda steps=None: dict(failed or {}))


TABLE = [{"regime": "falling calm", "side": "long", "need": 10.0, "supply": 1.0, "score": 9.0},
         {"regime": "rising calm", "side": "short", "need": 8.0, "supply": 2.0, "score": 6.0},
         {"regime": "choppy calm", "side": "long", "need": 3.0, "supply": 4.0, "score": -1.0}]
DIRECTION = {"regime": "falling calm", "side": "long", "need_from": {"version": "v9", "weak_windows": [3]}, "table": TABLE,
             "kinds": {"source_of_return": {"values": ["carry", "value"]}, "horizon": {"values": ["weeks"]}}}


def test_auto_fills_what_the_analysis_recommends_and_each_part_can_be_left_out(tmp_path, monkeypatch):
    fake_analysis(tmp_path, monkeypatch, DIRECTION)
    b = tb.start("a_run", "auto", tmp_path)
    d = tb.run_direction("a_run", tmp_path)
    assert (b["regime"], b["side"]) == ("falling calm", "long") and d["kinds"] == {"source_of_return": ["carry", "value"], "horizon": ["weeks"]}
    assert tb.start("k_run", "auto kinds", tmp_path) is None                       # kinds only: no box
    assert tb.run_direction("k_run", tmp_path)["kinds"]["horizon"] == ["weeks"] and tb.run_box("k_run", tmp_path) is None
    tb.start("b_run", "auto box", tmp_path)
    assert "kinds" not in tb.run_direction("b_run", tmp_path)
    n = tb.theme_note("k_run", tmp_path)                                            # the writer is told the kinds
    assert "[THE KINDS OF IDEA" in n and "carry (a position is paid to be held" in n and "weeks (held 7 to 29 days)" in n
    assert "[THE MARKET AND SIDE" not in n
    both = tb.theme_note("a_run", tmp_path)
    assert both.index("[THE MARKET AND SIDE") < both.index("[THE KINDS OF IDEA")
    assert tb.theme_note("b_run", tmp_path) == tb.box_note(tb.run_box("b_run", tmp_path))


def test_auto_gives_no_box_when_the_analysis_recommends_none(tmp_path, monkeypatch):
    fake_analysis(tmp_path, monkeypatch, {"regime": None, "side": None, "none": "every box's money left is 0 or less",
                                          "need_from": {"version": "v9"}, "table": [], "kinds": {}})
    assert tb.start("n_run", "auto", tmp_path) is None                              # no box, no brief check, no box note
    d = tb.run_direction("n_run", tmp_path)
    assert d["box_from"].startswith("none: the analysis of portfolio v9 recommends no box") and d["kinds"] == {}
    assert tb.theme_note("n_run", tmp_path) == ""


def test_an_idea_of_the_kinds_is_recorded_not_enforced():
    kinds = {"source_of_return": ["trend"], "horizon": ["weeks"]}
    assert tb.in_kinds({"source_of_return": "trend + seasonality", "horizon": "weeks"}, kinds) is True
    assert tb.in_kinds({"source_of_return": "reversal", "horizon": "weeks"}, kinds) is False
    assert tb.in_kinds(None, kinds) is None


# --- the failed tries (common/direction.md, "The failed tries"; topic 60) -------------------------------------------

def tried(run, pid, regime, side):
    return {"run": run, "id": pid, "regime": regime, "side": side}


def test_a_box_s_failed_tries_are_its_tried_ideas_that_did_not_become_candidates():
    t = [tried("a_run", "001-01_x_1d", "falling calm", "long"),          # failed, long
         tried("a_run", "001-02_x_1d", "falling calm", "long"),          # became a candidate: not counted
         tried("b_run", "002-01_x_1d", "falling calm", "both"),          # both: counted on each side
         tried("b_run", "002-02_x_1d", "falling", "long"),               # a wider regime: not placed (exact names only)
         tried("b_run", "002-03_x_1d", None, "long"),                    # no regime: not placed
         tried("b_run", "002-04_x_1d", "rising calm", None)]             # side unknown: not placed
    f = tb.failed_tries(tried=t, candidates={"a_run__001-02_x_1d"})
    assert f[("falling calm", "long")] == 2 and f[("falling calm", "short")] == 1
    assert sum(f.values()) == 3 and len(f) == 12


def test_the_ranking_divides_the_money_left_by_one_plus_the_failed_tries():
    r = tb.ranking(TABLE, {("falling calm", "long"): 2})                 # 9 / 3 = 3 < 6
    assert [(x["regime"], x["side"]) for x in r][:2] == [("rising calm", "short"), ("falling calm", "long")]
    assert r[1]["ranked"] == 3.0 and r[1]["failed"] == 2 and r[0]["ranked"] == 6.0 and r[0]["failed"] == 0
    assert r[-1]["ranked"] == -1.0                                       # a sign never changes


def test_with_no_failed_try_the_ranking_is_the_money_s_order():
    need = {("falling calm", "long"): 10.0, ("rising calm", "short"): 8.0, ("falling calm", "short"): 8.0}
    sup = {("falling calm", "long"): 1.0, ("rising calm", "short"): 2.0, ("falling calm", "short"): 2.0}
    m = tb.by_money(need, sup)
    r = tb.ranking(m["table"], {})
    assert [(x["regime"], x["side"]) for x in r] == [(x["regime"], x["side"]) for x in m["table"]]
    assert all(x["ranked"] == x["score"] for x in r)


def test_ranked_ties_go_to_the_larger_need_then_the_map_s_order():
    t = [{"regime": "rising calm", "side": "long", "need": 4.0, "supply": 0.0, "score": 4.0},
         {"regime": "falling calm", "side": "long", "need": 8.0, "supply": 0.0, "score": 8.0},
         {"regime": "choppy calm", "side": "long", "need": 4.0, "supply": 0.0, "score": 4.0}]
    r = tb.ranking(t, {("falling calm", "long"): 1})                     # 8 / 2 = 4: a tie of three at 4
    assert [x["regime"] for x in r] == ["falling calm", "rising calm", "choppy calm"]


def test_auto_takes_the_ranking_s_first_box_and_the_kinds_only_for_the_analysis_s_box(tmp_path, monkeypatch):
    fake_analysis(tmp_path, monkeypatch, DIRECTION, failed={("falling calm", "long"): 2})
    b = tb.start("f_run", "auto", tmp_path)
    d = tb.run_direction("f_run", tmp_path)
    assert (b["regime"], b["side"]) == ("rising calm", "short")
    assert d["kinds"] == {} and d["kinds_from"].startswith("none: the analysis of portfolio v9 names kinds for its box falling calm, long")
    assert d["table"][0]["ranked"] == 6.0 and d["table"][1]["failed"] == 2 and "failed_from" in d


def test_auto_gives_no_box_when_no_divided_score_is_above_zero(tmp_path, monkeypatch):
    t = [{"regime": "falling calm", "side": "long", "need": 1.0, "supply": 1.0, "score": 0.0}]
    fake_analysis(tmp_path, monkeypatch, {**DIRECTION, "regime": None, "side": None, "table": t, "kinds": {}},
                  failed={("falling calm", "long"): 3})
    assert tb.start("z_run", "auto box", tmp_path) is None
    assert tb.run_direction("z_run", tmp_path)["box_from"].startswith("none")


# --- a variety run: the kinds the portfolio lacks (common/direction.md; topic 61, the operator 2026-12-04) ------------

def test_the_kinds_lacked_are_the_standard_values_no_strategy_holds(monkeypatch):
    import types
    cats = {"k1": {"information": "price + calendar", "source_of_return": "trend + seasonality"},
            "k2": {"information": "price + volume", "source_of_return": "none named by the config"}}
    ap = types.SimpleNamespace(version=lambda v, steps: (None, {k: k for k in cats}, {k: 1 for k in cats}),
                               category_of=lambda r, steps: cats[r],
                               values=lambda c, q: [x for x in c.get(q, "").split(" + ") if x])
    monkeypatch.setitem(sys.modules, "analyse_portfolio", ap)
    lk = tb.lacking_kinds("v1")
    assert lk["information"] == ["trades and the order book", "derivatives", "on-chain", "sentiment and news",
                                 "macro and other markets"]
    assert lk["source_of_return"] == ["reversal", "carry", "value", "volatility", "flow and liquidity",
                                      "relative value between assets", "event"]


def test_a_variety_run_is_given_the_kinds_lacked_and_its_note_names_them_beside_the_box(tmp_path):
    lk = {"information": ["derivatives", "macro and other markets"], "source_of_return": ["carry"]}
    part = tb.lacking_part(lk)
    assert part == "lacking information: derivatives, macro and other markets; lacking source: carry"
    assert tb.parse_direction("falling calm, long; " + part) == {"box": ("falling calm", "long"), "kinds": None,
                                                                "lacking": lk}
    assert tb.parse_direction("lacking source: rumours") is None and tb.parse_direction("lacking colour: red") is None
    assert tb.lacking_part({"information": [], "source_of_return": []}) == ""
    tb.start("v_run", "falling calm, long; " + part, tmp_path)
    d = tb.run_direction("v_run", tmp_path)
    assert d["lacking"] == lk and d["lacking_from"].startswith("given at the run's launch")
    n = tb.theme_note("v_run", tmp_path)
    assert n == tb.box_note(d) + tb.lacking_note(lk)
    assert "This research looks for ideas of these kinds, which none of the portfolio's strategies has:" in n
    assert "derivatives (what futures and options say: funding rate" in n and "carry (a position is paid to be held" in n
    assert "Example" not in n and "the perpetual's funding rate" not in n               # definitions only, no example
    tb.start("n_run", "falling calm, long", tmp_path)                                    # a normal run: as before
    assert tb.theme_note("n_run", tmp_path) == tb.box_note(tb.run_box("n_run", tmp_path))
    assert tb.lacking_note({"information": [], "source_of_return": []}) == ""


def test_the_kinds_kept_are_those_the_data_provides(tmp_path):
    (tmp_path / "kraken_AAAUSD_1d.csv").write_text("timestamp,open,high,low,close,volume,taker_buy_base_asset_volume,ignore\n"
                                                   "2020-01-01,1,1,1,1,5,,0\n")
    avail, unclassed = tb.available_information(tmp_path)
    assert avail == ["price", "volume", "calendar"] and unclassed == []            # one asset: no other markets
    (tmp_path / "kraken_BBBUSD_1d.csv").write_text("timestamp,close,odd\n2020-01-01,1,7\n")
    avail, unclassed = tb.available_information(tmp_path)
    assert "macro and other markets" not in avail and unclassed == ["odd"]         # two assets' files: no strategy
    #                                                                              reads another asset (2026-12-06)
    lacked = {"information": ["derivatives", "macro and other markets"],
              "source_of_return": ["carry", "value", "volatility", "flow and liquidity", "relative value between assets",
                                   "event", "reversal"]}
    assert tb.kept_kinds(lacked, avail) == {"information": [], "source_of_return": ["reversal"]}
    assert tb.kept_kinds(lacked, avail + ["macro and other markets"]) == {
        "information": ["macro and other markets"], "source_of_return": ["relative value between assets", "reversal"]}
    assert tb.kept_kinds(lacked, ["price"])["information"] == []


def test_the_market_counts_as_provided_on_the_bots_own_files():
    """Since 2026-12-18 a strategy reads the other coins of its run's list, raw (trading-bot/data/other_coins.py, the
    family other_coins), built from the bot's files: on them, "macro and other markets" is provided; on any other folder
    (above) it is not."""
    avail, unclassed = tb.available_information()
    assert "macro and other markets" in avail and unclassed == []

