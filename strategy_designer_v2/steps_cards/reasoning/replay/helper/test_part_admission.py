"""The part `admission` (parts/admission.py): its rules on small inputs (no record), and today reproduced on the live
file's held strategies (the records on this machine; skipped without them)."""
import json, sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "parts"))
import admission as ad  # noqa: E402


def test_same_reads_the_weights_as_a_file_shows_them():
    assert ad.same({"a": 1 / 3, "b": 0.2}, {"a": 0.3333, "b": 0.2})
    assert not ad.same({"a": 1 / 3}, {"a": 0.3333, "b": 0.2})
    assert ad.differences({"a": 0.25}, {"a": 0.2}) == [{"strategy": "a", "today_rules": 0.25, "live_file": 0.2}]


def test_a_threshold_is_set_for_the_call_then_given_back():
    old = ad.cb.LOSING_T
    with ad.constants(LOSING_T=-1.75, other=3):
        assert ad.cb.LOSING_T == -1.75
    assert ad.cb.LOSING_T == old


def test_rule_4_on_other_days_uses_combines_measure_and_bars(monkeypatch):
    days = pd.date_range("2020-01-01", periods=400)
    ix = lambda c: pd.MultiIndex.from_product([days, [c]], names=["day", "coin"])
    x = np.sin(np.arange(400.0))
    frames = {"a": pd.DataFrame({"ret": x, "regime": "rising calm"}, index=ix("BTCUSD")),
              "b": pd.DataFrame({"ret": 2 * x, "regime": "falling calm"}, index=ix("BTCUSD"))}
    monkeypatch.setattr(ad.cb, "coin_day_regimes", lambda r, records="", data=None: frames[r])
    rows = {"a": "a", "b": "b"}
    pairs = []
    # every day kept: 400 days, correlation 1, every regime kept (the boxes' regimes no longer filter)
    assert ad.related_on_days(rows, days, pairs)("a", "b", {"rising calm"})
    assert pairs[0]["days"] == 400 and pairs[0]["correlation"] == 1.0
    # fewer days than MIN_DAYS: not comparable, so not the same bet (combine's own bar)
    pairs = []
    assert not ad.related_on_days(rows, days[:100], pairs)("a", "b", {"rising calm"})
    assert pairs[0]["days"] == 100


def test_step6_record_cuts_days_and_trades(tmp_path, monkeypatch):
    rec = tmp_path / "rec"
    rec.mkdir()
    pd.DataFrame({"coin": "BTCUSD", "window": "w1", "timestamp": [f"2021-12-{d:02d}" for d in range(28, 32)] + ["2022-01-01"],
                  "close": 1.0, "forecast": 0.0, "position": 1.0, "value": [1, 1.1, 1.2, 1.3, 1.4]}).to_csv(rec / "chart_bars.csv.gz", index=False)
    pd.DataFrame({"coin": "BTCUSD", "window": "w1", "entry_time": ["2021-12-28", "2021-12-30"], "exit_time": ["2021-12-29T00:00:00", "2022-01-01T00:00:00"],
                  "direction": "LONG", "entry_price": 1, "exit_price": 1, "realized_return": 0}).to_csv(rec / "chart_trades.csv.gz", index=False)
    monkeypatch.setattr(ad.up, "record_dir", lambda r, records="common": rec)
    monkeypatch.setattr(ad.R, "with_columns", lambda g, coin, record, data=None: g.assign(regime_trend="rising", regime_agitation="calm"))
    monkeypatch.setattr(ad.cp, "idea_regime", lambda record: None)
    out = tmp_path / "out"
    assert ad.step6_record({}, out, None, "2021-12-31") is None
    b = pd.read_csv(out / "BTCUSD" / "w1" / "bars.csv.gz")
    assert list(b.timestamp) == ["2021-12-28", "2021-12-29", "2021-12-30", "2021-12-31"]
    assert list(b.columns[:4]) == ["timestamp", "close", "postRebalance_total_value", "postRebalance_current_allocation"]
    import gzip
    with gzip.open(out / "BTCUSD" / "w1" / "trades.json.gz", "rt") as f:
        assert json.load(f) == [{"exit_time": "2021-12-29T00:00:00"}]
    assert ad.step6_record({}, tmp_path / "none", "2023-01-01", None) is False


def _records_here():
    try:
        live, version = ad.live_weights({})
        rows = {r["key"]: r for r in json.loads((ad.cb.REG / "books.json").read_text())}
        return all(k in rows and ad.up.has_common_record(rows[k]) for k in live)
    except (FileNotFoundError, KeyError):
        return False


@pytest.mark.skipif(not _records_here(), reason="the held strategies' common records are not on this machine")
def test_today_reproduced_on_the_held_strategies():
    """Card rule 2: at today's setting, the rules give the live file's strategies and weights (held only)."""
    live, _ = ad.live_weights({})
    rows = {r["key"]: r for r in json.loads((ad.cb.REG / "books.json").read_text())}
    keys = list(live)
    cells = ad.up.cells(rows, keys)
    w, log, _ = ad.decide({}, {}, keys, rows, cells, {})
    assert ad.same(w, live), ad.differences(w, live)


def test_settings_are_declared_with_their_kind():
    """Each setting declares its kind in its text (the replay is the operator's tool since R4, no longer planned by
    plan_test)."""
    import re
    kinds = [re.search(r"kind:\s*(length|share|threshold|none)", str(v)) for v in ad.SETTINGS.values()]
    assert ad.SETTINGS and all(k and k.group(1) in ("threshold", "none") for k in kinds)


def test_a_setting_not_taken_or_reading_past_chosen_on_is_refused():
    spec = lambda setting, end="2021-12-31": {"setting": setting, "chosen_on": ["2016-01-01", end]}
    with pytest.raises(SystemExit):
        ad.check_spec(spec({"losing": -2}))
    with pytest.raises(SystemExit):
        ad.check_spec(spec({"step6_on": ["2022-01-01", "2023-12-31"]}))
    with pytest.raises(SystemExit):
        ad.check_spec(spec({"added_bar": "up_windows_vs_holding", "before": "2022-06-01"}))
    with pytest.raises(SystemExit):
        ad.check_spec(spec({"LOSING_T": -2.0}))                     # t reads the whole record
    ad.check_spec(spec({"added_bar": "up_windows_vs_holding", "before": "2022-01-01"}))
    ad.check_spec(spec({"rule4_days": "deepest_falls", "falls": 5, "falls_on": ["2016-01-01", "2021-12-31"]}))
    ad.check_spec(spec({"step6_on": ["2022-01-01", "2023-12-31"]}, "2023-12-31"))


def test_the_proofs_specs_are_taken():
    V = HERE.parent / "validation" / "admission"
    for f in ("h005.json", "h015.json", "h004_h008.json"):
        ad.check_spec(json.loads((V / f).read_text()))


def _frame(days, regime, position, value, close, coin="BTCUSD", window="w1"):
    b = pd.DataFrame({"coin": coin, "window": window, "day": pd.to_datetime(days), "regime": regime,
                      "position": position, "value": value, "close": close})
    g = b.groupby(["coin", "window"])
    b["next_return"] = g.value.shift(-1) / b.value - 1
    b["next_hold"] = g.close.shift(-1) / b.close - 1
    b["next_day"] = g.day.shift(-1)
    return b


def test_box_holding_bar_reads_every_day_of_the_regime_and_the_side():
    """E2: holding in a box is every coin-day of the record in the box's regime (held or not), the coin's next-day
    return, minus it on the short side; the input's is its return on its days held in that box; days whose next day
    is not before `before` are not read."""
    d = ["2021-12-27", "2021-12-28", "2021-12-29", "2021-12-30", "2021-12-31", "2022-01-01"]
    # the coin rises 10 % a day; the input holds 0.5 on two of the five rising days: +5 % a day held, holding +10 %
    close = [100 * 1.1 ** i for i in range(6)]
    value = [1000, 1000, 1050, 1102.5, 1102.5, 1102.5]
    b = _frame(d, "rising calm", [0, 0.5, 0.5, 0, 0, 0], value, close)
    r = ad.box_holding_bar({}, [("rising calm", "long")], "2022-01-01", frame=b)
    x = r["boxes"]["rising calm long"]
    assert r["passed"] is False and x["days_held"] == 2 and x["market_days"] == 4
    assert abs(x["return"] - 0.05) < 1e-12 and abs(x["holding"] - 0.10) < 1e-12 and abs(x["mean_position"] - 0.5) < 1e-12
    # on the short side holding is minus the coin's return: a short book losing 5 % a day beats -10 %
    b2 = _frame(d, "rising calm", [0, -0.5, -0.5, 0, 0, 0], [1000, 1000, 950, 902.5, 902.5, 902.5], close)
    r2 = ad.box_holding_bar({}, [("rising calm", "short")], "2022-01-01", frame=b2)
    assert r2["passed"] is True and abs(r2["boxes"]["rising calm short"]["holding"] + 0.10) < 1e-12
    # a box with no day held before `before` is not read: the input has no box read
    r3 = ad.box_holding_bar({}, [("rising calm", "long")], "2021-12-28", frame=b)
    assert r3["passed"] is None


@pytest.mark.skipif(not _records_here(), reason="the held strategies' common records are not on this machine")
def test_the_bars_return_in_a_box_is_combines():
    """The input's return per day held in a box, read on every day, equals combine's own (boxes.read_book)."""
    live, _ = ad.live_weights({})
    rows = {r["key"]: r for r in json.loads((ad.cb.REG / "books.json").read_text())}
    k = sorted(live)[0]
    rec = ad.up.record_dir(rows[k])
    own = ad.cb.bx.read_book(rec)
    res = ad.box_holding_bar(rows[k], own["boxes"], "2100-01-01")
    for (p, s) in own["boxes"]:
        assert abs(res["boxes"][f"{p} {s}"]["return"] - own["cells"][(p, s)]["return"]) < 1e-12


def test_the_e2_spec_is_taken():
    ad.check_spec(json.loads((HERE.parent / "validation" / "box_change_e2" / "e2.json").read_text()))


def test_box_peers_bar_compares_with_todays_chosen_others_in_each_box(monkeypatch):
    """E1: in each box, the input's return at least the mean of today's chosen others placed there (itself left out);
    a box with no peer sets no bar; the pool is today's chosen, so a weak input outside it cannot lower the bar."""
    row = lambda k, p, s, x, n=50, inb=True: {"key": k, "regime": p, "box_side": s, "return": x, "days": n, "in_boxes": inb}
    whole = pd.DataFrame([row("a", "rising calm", "long", 0), row("b", "rising calm", "long", 0),
                          row("c", "rising calm", "long", 0), row("w", "rising calm", "long", 0),
                          row("c", "falling calm", "short", 0), row("d", "falling calm", "short", 0)])
    cut = pd.DataFrame([row("a", "rising calm", "long", 0.0010), row("b", "rising calm", "long", 0.0020),
                        row("c", "rising calm", "long", 0.0016), row("w", "rising calm", "long", -0.0100),
                        row("c", "falling calm", "short", 0.0001), row("d", "falling calm", "short", None, 0)])
    monkeypatch.setattr(ad.up, "cells", lambda rows, keys, data=None: cut)
    res = ad.box_peers_bar(["a", "b", "c", "d", "w"], whole, ["a", "b", "d"], {}, "2022-01-01", {})
    assert res["a"]["passed"] is False                  # 10 bp under b's 20
    assert res["b"]["passed"] is True                   # 20 bp over a's 10
    assert res["c"]["passed"] is True                   # 16 bp over (10 + 20) / 2 = 15; w (not chosen) is no peer
    assert res["c"]["boxes"][1]["passed"] is None       # falling calm short: d, its peer, has no day there
    assert res["d"]["passed"] is None                   # no day before the date: not read
    assert res["w"]["passed"] is False


def test_days_before_cuts_the_box_readers_days_then_gives_them_back():
    old = ad.cb.bx.coin_days
    b = pd.DataFrame({"day": pd.to_datetime(["2021-12-31", "2022-01-01"]), "value": [1.0, 1.1]})
    ad.cb.bx.coin_days = lambda record: b
    try:
        with ad.days_before("2022-01-01"):
            assert list(ad.cb.bx.coin_days(None).day) == [pd.Timestamp("2021-12-31")]
        assert len(ad.cb.bx.coin_days(None)) == 2
    finally:
        ad.cb.bx.coin_days = old
