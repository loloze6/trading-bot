"""P3's rounding to whole units (live/proof/portfolio_proof.py, `rounding`, `p3`; the operator, 2026-12-08, stage 5).

A run written by hand: one coin, one strategy, two days; the account earns exactly the record's return plus a known
rounding (its position 2 coins above its target while the price moves +1.5 then -1). The proof must measure that
rounding to the cent and leave a residual of zero; without candles (backtest mode) it measures none and the residual
is the raw difference, as before.
"""
import json
import shutil
import sys
from pathlib import Path

import pandas as pd
import pytest

BOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(BOT), str(BOT / "live" / "proof")]

import portfolio_proof as pp  # noqa: E402

D1 = pd.Timestamp("2026-01-02")
H = pd.Timedelta(hours=1)
CONFIG = next((BOT / "portfolios" / "v8_12coins" / "strategies").glob("*_1d.json"))


def _run(tmp_path, candles=True):
    run = tmp_path / "run"
    s = run / "session_01"
    (run / "strategies").mkdir(parents=True)
    shutil.copyfile(CONFIG, run / "strategies" / CONFIG.name)
    (run / "portfolio.json").write_text(json.dumps({"coins": ["AUSD"], "strategies": [
        {"config": f"strategies/{CONFIG.name}", "bar": "1d", "weight": 1.0}]}))
    rec = s / "records" / CONFIG.stem / "AUSD"
    rec.mkdir(parents=True)
    pd.DataFrame({"timestamp": pd.date_range(D1 - pd.Timedelta(days=1), periods=4, freq="D"), "close": 1.0,
                  "postRebalance_total_value": [1010.0, 1000.0, 1020.0, 1020.0]}).to_csv(rec / "record.csv", index=False)
    (s / "session.json").write_text(json.dumps({"mode": "mock", "cutoff": str(D1), "steps": {"AUSD": 1.0}}))
    hours = pd.date_range(D1, D1 + pd.Timedelta(hours=47), freq="h")
    pd.DataFrame({"hour": hours, "coin": "AUSD", "target": 10.0, "position_before": 12.0, "order": 0.0, "price": "",
                  "fee": "", "gap_left": -2.0}).to_csv(s / "coins.csv", index=False)
    if candles:
        (s / "candles").mkdir()
        ts = pd.date_range(D1 - H, D1 + pd.Timedelta(hours=48), freq="h")       # candle starts; it ends 1 h later
        close = [101.5 if D1 + pd.Timedelta(hours=23) <= t < D1 + pd.Timedelta(hours=47) else
                 100.5 if t >= D1 + pd.Timedelta(hours=47) else 100.0 for t in ts]
        pd.DataFrame({"timestamp": ts, "open": close, "high": close, "low": close, "close": close,
                      "volume": 1.0}).to_csv(s / "candles" / "AUSD.csv", index=False)
    # the account: the record's day plus the rounding's USD (+2 x 1.5 on day 1, +2 x -1 on day 2)
    t1 = 1000.0
    t2 = t1 * (1 + (1000 / 1010 - 1)) + 3.0
    t3 = t2 * (1 + 0.02) - 2.0
    pd.DataFrame({"hour": [D1, D1 + pd.Timedelta(days=1), D1 + pd.Timedelta(days=2)],
                  "total": [t1, t2, t3]}).to_csv(s / "account.csv", index=False)
    return run, (3.0 / t1, -2.0 / t2)


def test_rounding_is_the_gap_times_the_price_move(tmp_path):
    run, _ = _run(tmp_path)
    usd = pp.rounding(run / "session_01")
    assert usd[D1] == pytest.approx(3.0) and usd[D1 + pd.Timedelta(days=1)] == pytest.approx(-2.0)


def test_p3_subtracts_the_rounding_and_leaves_no_residual(tmp_path):
    run, (r1, r2) = _run(tmp_path)
    res = pp.p3(run, json.loads((run / "portfolio.json").read_text()))
    b = res["before_costs"]
    assert res["days"] == 2 and res["rounding_measured"]
    assert b["max_daily_difference"] == pytest.approx(max(abs(r1), abs(r2)))      # the raw gap: the rounding
    assert b["residual"]["max_daily_difference"] == pytest.approx(0.0, abs=1e-12)
    assert b["residual"]["cumulative_difference"] == pytest.approx(0.0, abs=1e-12)


def test_without_candles_the_residual_is_the_raw_difference(tmp_path):
    run, _ = _run(tmp_path, candles=False)
    assert pp.rounding(run / "session_01") is None
    res = pp.p3(run, json.loads((run / "portfolio.json").read_text()))
    b = res["before_costs"]
    assert not res["rounding_measured"]
    assert b["residual"]["max_daily_difference"] == b["max_daily_difference"]
    assert b["residual"]["cumulative_difference"] == pytest.approx(b["cumulative_difference"], abs=1e-15)
