"""The part `regime` (parts/regime.py): its setting, its relabelling and its admission, on a small made-up record
(no data of the repository read)."""
import json, sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import replay as rp  # noqa: E402

rg = rp.part_module("regime")
R, up = rg.R, rg.up


def test_a_setting_regime_py_does_not_take_stops():
    with pytest.raises(SystemExit) as e:
        rg.method_of({"history": "capped"})
    assert "not one regime.py takes" in str(e.value) and "operator" in str(e.value)


def test_the_lengths_are_regime_py_s_own_method():
    assert rg.method_of({}) == R.standard_method()
    m = rg.method_of({"agitation_year": 243})
    assert m["settings"]["agitation"]["year"] == 243 and m["settings"]["trend"] == R.standard_method()["settings"]["trend"]
    assert R.history_bars("calm", 1, m) == 90 + 243 + 20 and R.history_bars("calm", 1) == 475


@pytest.fixture()
def one_book(tmp_path):
    """One paying book with a common record of one coin, 900 days, and the coin's price file."""
    rng = np.random.default_rng(1)
    days = pd.date_range("2016-01-01", periods=900, freq="D")
    close = 100 * np.exp(np.cumsum(rng.normal(0, 0.03, len(days))))
    data = tmp_path / "data"
    data.mkdir()
    pd.DataFrame({"timestamp": days.strftime("%Y-%m-%dT%H:%M:%S+00:00"), "close": close}).to_csv(
        data / "kraken_TESTUSD_1d.csv", index=False)
    run = tmp_path / "x_run"
    rec = run / "common" / "backtests" / "001_test_1d"
    rec.mkdir(parents=True)
    pos = np.where(rng.random(len(days)) < 0.5, 1.0, 0.0)
    value = 1000 * np.cumprod(1 + np.r_[0, pos[:-1] * np.diff(close) / close[:-1]])
    pd.DataFrame({"coin": "TESTUSD", "window": "w1", "timestamp": days.strftime("%Y-%m-%d %H:%M:%S"),
                  "position": pos, "value": value}).to_csv(rec / "chart_bars.csv.gz", index=False)
    (rec / "run.md").write_text("# Backtest\n\n- Data: TEST as TESTUSD; 1d bars; windows w1\n")
    (run / "001_test_1d.json").write_text(json.dumps({"step5": {"status": "confirmed"}}))
    row = {"key": "x_run__001_test_1d", "run": str(run), "id": "001_test_1d", "kind": "paying", "made_utc": "1"}
    return {row["key"]: row}, data


def test_today_s_lengths_give_what_the_readers_read(one_book):
    rows, data = one_book
    rec = rg.Records(rows, list(rows), data)
    try:
        got = rec.admission("t", R.standard_method())
        assert rg.labels_differing(rec, got["labels"]) == 0
        _, w, _, _, log = up.select(list(rows), rows, data)
        assert got["weights"] == w and got["left_out"] == log
        assert got["unlabelled"]["x_run__001_test_1d"] >= 475 - 1    # the agitation's history: day 475 is the first known
    finally:
        rec.close()


def test_chosen_on_cuts_the_days_and_a_shorter_year_labels_more_days(one_book):
    rows, data = one_book
    rec = rg.Records(rows, list(rows), data)
    try:
        span = ["2016-01-01", "2017-06-30"]
        today = rec.write("a", R.standard_method(), span)
        short = rec.write("b", rg.method_of({"agitation_year": 243}), span)
        b = today[2]["x_run__001_test_1d"]
        assert b.day.max() == pd.Timestamp("2017-06-30") and len(b) == 547
        assert 90 + 243 + 20 - 1 <= short[1]["x_run__001_test_1d"] < today[1]["x_run__001_test_1d"]
    finally:
        rec.close()
