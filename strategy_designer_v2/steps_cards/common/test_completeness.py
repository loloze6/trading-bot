"""Tests of common/completeness.py: the three states of a (coin, window), what makes a record out of date, who is refused."""
import datetime as dt
import json

import pandas as pd
import pytest

import coins as co
import completeness as cp
import lib

WINDOWS = [{"label": f"p{k}", "test": {"start": f"2020-{m:02d}-01", "end": f"2020-{m + 1:02d}-01"}} for k, m in ((1, 1), (2, 2), (3, 3))]


@pytest.fixture
def world(tmp_path, monkeypatch):
    """Coin A priced since 2018, coin B since 2019-11-20 (its first 90 days end in February 2020)."""
    data = tmp_path / "data"; data.mkdir()
    for c, first in (("A", "2018-01-01"), ("B", "2019-11-20")):
        d = pd.date_range(first, "2020-12-31", freq="D")
        pd.DataFrame({"timestamp": d.strftime("%Y-%m-%d"), "close": range(100, 100 + len(d))}).to_csv(data / f"kraken_{c}USD_1d.csv", index=False)
    monkeypatch.setattr(co, "DATA", data); monkeypatch.setattr(cp, "series_folder", lambda name: data)
    rec = tmp_path / "04_backtest" / "x_run" / "common" / "backtests" / "001_1d"; rec.mkdir(parents=True)
    config = tmp_path / "001_1d_config.json"; config.write_text("{}")
    return tmp_path, data, rec, config


def made(world, done, failed=None):
    _, data, rec, config = world
    asked = cp.coin_windows(WINDOWS, ["A", "B"], usable=lambda c, s: co.usable(c, s, data=data), warmup_seconds=30 * 86400, data=data, bar="1d")
    return cp.write(rec, asked, done, failed, "1d", WINDOWS, config, 30 * 86400, data)


def test_every_coin_and_window_is_done_impossible_with_its_reason_or_missing(world):
    d = made(world, {"A": [1, 3], "B": [3]}, {"A": {2: "the engine stopped"}})
    assert d["state"] == "incomplete"
    assert d["coins"]["AUSD"] == {"done": [1, 3], "impossible": {}, "missing": {"the engine stopped": [2]}}
    assert d["coins"]["BUSD"] == {"done": [3], "impossible": {co.FIRST_DAYS: [1, 2]}, "missing": {}}
    assert cp.why_not(world[2]).startswith("incomplete: 1 coin-windows not run, e.g. AUSD w2 (the engine stopped)")
    with pytest.raises(cp.Incomplete):
        cp.require(world[2])


def test_what_nobody_could_run_does_not_make_a_record_incomplete(world):
    assert made(world, {"A": [1, 2, 3], "B": [3]})["state"] == "complete" and cp.why_not(world[2]) is None


def test_a_window_run_that_the_rule_leaves_out_today_is_refused(world):
    made(world, {"A": [1, 2, 3], "B": [2, 3]})
    assert "1 coin-windows run that today's rule leaves out, e.g. BUSD w2" in cp.why_not(world[2])


def test_a_corrected_price_puts_it_out_of_date_and_a_day_added_after_its_last_window_does_not(world):
    made(world, {"A": [1, 2, 3], "B": [3]})
    f = world[1] / "kraken_AUSD_1d.csv"; text = f.read_text()
    f.write_text(text + "2021-01-01,5\n"); assert cp.why_not(world[2]) is None
    f.write_text(text.replace("2020-02-10,", "2020-02-10,9")); assert cp.why_not(world[2]) == "out of date: the prices of AUSD changed since"
    f.write_text(text); assert cp.why_not(world[2]) is None
    f.unlink(); assert "the prices of AUSD" in cp.why_not(world[2])


def test_another_config_or_another_rule_puts_it_out_of_date(world, monkeypatch):
    made(world, {"A": [1, 2, 3], "B": [3]})
    world[3].write_text('{"a": 1}'); assert cp.why_not(world[2]) == "out of date: its config changed"
    world[3].write_text("{}"); assert cp.why_not(world[2]) is None
    monkeypatch.setattr(cp, "RULE", cp.RULE + 1); assert cp.why_not(world[2]).startswith("out of date: made under rule")


def test_the_rows_a_reader_finds_are_the_ones_the_file_lists(world):
    made(world, {"A": [1, 2, 3], "B": [3]})
    all_ = {("AUSD", "w1"), ("AUSD", "w2"), ("AUSD", "w3"), ("BUSD", "w3")}
    assert cp.why_not(world[2], all_) is None and "1 coin-windows absent" in cp.why_not(world[2], all_ - {("AUSD", "w2")})


def test_a_portfolio_record_without_the_file_is_refused_and_an_old_research_record_is_not(world):
    assert "no completeness file" in cp.why_not(world[2])
    old = world[0] / "04_backtest" / "x_run" / "backtests" / "001_1d"; old.mkdir(parents=True)
    assert cp.why_not(old) is None


def test_the_one_reader_of_the_portfolio_s_tools_refuses_a_record_with_a_hole(world):
    rows = pd.DataFrame([("AUSD", f"w{k}", w["test"]["start"], 0.5, 1000.0) for k, w in enumerate(WINDOWS, 1)] + [("BUSD", "w3", "2020-03-01", 0.5, 1000.0)],
                        columns=["coin", "window", "timestamp", "position", "value"])
    rows.to_csv(world[2] / "chart_bars.csv.gz", index=False)
    made(world, {"A": [1, 2, 3], "B": [3]}); assert len(lib.coin_days(world[2])) == 4
    made(world, {"A": [1, 3], "B": [3]})
    with pytest.raises(cp.Incomplete):
        lib.coin_days(world[2])
