"""The judge's rules on hand-made books (fast; no record, no price file): no modifier reads past day d-1, the band's
rule, the verdict needs every setting, remove's weights by rule 5."""
from types import SimpleNamespace

import numpy as np
import pandas as pd
import pytest

import judge as jg
import modifiers as md

DAYS = pd.date_range("2020-01-01", periods=120, freq="D")
COINS = ["AAA", "BBB"]
KEYS = ["s1", "s2"]


def toy(seed=0):
    """A book of two strategies on two coins over 120 days, and the coins' closes."""
    rng = np.random.default_rng(seed)
    ix = pd.MultiIndex.from_product([DAYS, [c + "USD" for c in COINS]], names=["day", "coin"])
    pos = np.sign(np.sin(np.arange(len(ix))[:, None] / np.array([7.0, 11.0]))) * rng.uniform(0.5, 1.5, (len(ix), 2))
    R = pd.DataFrame(rng.normal(0, 0.02, (len(ix), 2)), index=ix, columns=KEYS)
    P = pd.DataFrame(pos, index=ix, columns=KEYS)
    closes = pd.DataFrame(100 * np.exp(np.cumsum(rng.normal(0, 0.03, (len(DAYS), 2)), axis=0)), index=DAYS, columns=COINS)
    return SimpleNamespace(R=R, P=P), closes


def changed_from(book, closes, d, seed=1):
    """The same book with every datum not known at day d-1's close changed: closes and record returns from day d on,
    positions at the previous close from day d+1 on (the position of day d is the one held at close d-1)."""
    rng = np.random.default_rng(seed)
    day = book.R.index.get_level_values("day")
    R, P, C = book.R.copy(), book.P.copy(), closes.copy()
    R.loc[day >= d] = rng.normal(0, 0.05, R.loc[day >= d].shape)
    P.loc[day > d] = -P.loc[day > d] * 2
    C.loc[C.index >= d] = C.loc[C.index >= d] * rng.uniform(0.5, 1.5, C.loc[C.index >= d].shape)
    return SimpleNamespace(R=R, P=P), C


@pytest.mark.parametrize("name,setting", [("keep_gain", 0.5), ("own_results", 5), ("fast_vol", 3), ("stretch", 1.0)])
def test_a_scale_for_day_d_uses_only_data_to_day_d_minus_1(name, setting):
    book, closes = toy()
    fn = md.MODIFIERS[name]["fn"]
    K = fn(book, closes, setting, KEYS)
    assert (K < 1).to_numpy().sum() > 0, "the toy must make the modifier act"
    for d in (DAYS[70], DAYS[90]):
        b2, c2 = changed_from(book, closes, d)
        K2 = fn(b2, c2, setting, KEYS)
        upto = K.index.get_level_values("day") <= d
        pd.testing.assert_frame_equal(K[upto], K2[upto])
        assert not K.equals(K2), "the change after day d must be seen by the later scales"


@pytest.mark.parametrize("name,setting", [("keep_gain", 0.5), ("own_results", 5), ("fast_vol", 3), ("stretch", 1.0)])
def test_a_modifier_touches_only_its_strategies(name, setting):
    book, closes = toy()
    K = md.MODIFIERS[name]["fn"](book, closes, setting, ["s1"])
    assert (K["s2"] == 1.0).all() and (K["s1"] < 1).any()


def test_the_band_rule():
    assert md.band("length", 60) == [40, 60, 90]
    assert md.band("length", 10) == [7, 10, 15]
    assert md.band("share", 0.5) == [1 / 3, 1 / 2, 2 / 3]
    assert md.band("share", 1 / 3) == [1 / 3, 1 / 2]          # the scale's end: one neighbour
    assert md.band("share", 2 / 3) == [1 / 2, 2 / 3]
    assert md.band("threshold", 2) == [1.75, 2.0, 2.25]                 # change.md: a quarter of a standard deviation either side
    with pytest.raises(ValueError):
        md.band("share", 0.4)                                 # not on the scale


def row(setting, acc_all, acc_judge, fall=0.20):
    return {"setting": setting, "yearly_accepted_all": acc_all, "yearly_accepted_judge": acc_judge, "factors_fall": fall}


def test_the_verdict_needs_every_setting():
    base = row("none", 0.40, 0.25)
    good = [row(40, 0.41, 0.26), row(60, 0.45, 0.28), row(90, 0.42, 0.27)]
    assert jg.verdict(good, base) == ("helps", "every setting")
    one_bad = good[:2] + [row(90, 0.42, 0.24)]               # the judge part fails at 90 only
    v, by = jg.verdict(one_bad, base)
    assert v == "does not help" and by["setting"] == 90 and len(by["failed"]) == 1
    assert jg.verdict([row(60, 0.40, 0.26)], base)[0] == "does not help"      # an equal return is not higher
    assert jg.verdict([row(60, 0.45, 0.28, fall=0.23)], base)[0] == "helps"   # a deeper fall that still pays more helps


def test_remove_gives_the_weights_by_rule_5():
    cells = pd.DataFrame([
        ("a", "up calm", "long", True), ("b", "up calm", "long", True), ("b", "down wild", "short", True),
        ("c", "down wild", "short", True), ("c", "flat calm", "long", True),
        ("c", "up wild", "long", False),                      # not in a box: not counted
        ("a", None, "long", True),                            # regime not known: not counted
        ("d", "up wild", "long", False),                      # no box at all
    ], columns=["key", "regime", "box_side", "in_boxes"])
    assert jg.rule5(cells, ["a", "b", "c", "d"]) == {"a": 0.5, "b": 0.5, "c": 0.5}
    assert jg.rule5(cells, ["a", "c"]) == {"a": 1.0, "c": 1.0}          # b removed: its boxes' crowds fall
    assert jg.rule5(cells, ["a", "b"]) == {"a": 0.5, "b": 0.5}          # c removed: b's worst box is still shared


def test_the_frame_sizes_today_as_the_live_file():
    """change.md, the frame (2026-12-10): today's weights, sized as a version, give the live file's figures, on the
    records the live file was made on (common/live_file_records.py; the operator's option B, 2026-12-20)."""
    import live_file_records
    import portfolio_book as pb
    with live_file_records.pinned():
        B = pb.Book(jg.ACCOUNT, pb.LIVE)
    r = jg.evaluate(B, dict(B.weights), None, pb)
    assert abs(r["size"] - B.file["size"]) < 1e-3
    assert abs(r["correlation_factor"] - B.file["coin_scaling"]["correlation_factor"]) < 1e-4
    assert abs(r["yearly_accepted_all"] - 0.4672) < 5e-4 and abs(r["yearly_accepted_judge"] - 0.2624) < 5e-4


def test_the_judge_weighs_by_the_rules_of_the_version_it_is_given(monkeypatch):
    """2026-12-21 (session F's clean-up): the judge re-weighted by rule 5 whatever the version. It weighs by the
    version's own rules: v27 (distinct_bets: equal risk contribution) gives v27's stored weights; v24 (brief order:
    rule 5) gives v24's. Reads the repository's common records (about a minute), as they were when these versions were
    built, holes included (2026-12-29: not asked to be complete by today's rule, common/completeness.py)."""
    import completeness
    import json
    monkeypatch.setattr(completeness, "require", lambda *a, **k: None)
    import update as up
    rows = {r["key"]: r for r in json.loads((up.cb.REG / "books.json").read_text())}
    for v in ("v27", "v24"):
        p = json.loads((up.PORTFOLIOS / v / "portfolio.json").read_text())
        stored = {b["key"]: b["weight"] for b in p["books"]}
        keys = list(stored)
        w = jg.weights(up.cells(rows, keys), keys, rows, v)
        assert set(w) == set(stored) and all(abs(w[k] - stored[k]) < 1e-3 for k in stored), v
