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


def test_p2_accepts_a_gap_no_order_could_close_under_the_minimum(tmp_path):
    """P2 (portfolio_proof.p2): a gap above half a step passes only when the order closing it would be worth less than
    Kraken's minimum order value (mock applies it, as live; backtest has none: 02_execution.md)."""
    import json
    import pandas as pd
    from live.proof.portfolio_proof import p2
    for mode in ("mock", "backtest"):
        s = tmp_path / mode / "session_01"
        (s / "candles").mkdir(parents=True)
        (s / "session.json").write_text(json.dumps({"mode": mode, "steps": {"SHIBUSD": 1000.0, "BTCUSD": 0.0001}}))
        pd.DataFrame({"timestamp": ["2026-12-18 09:00:00", "2026-12-18 09:00:00"], "close": [3.153e-06, 3.153e-06]}) \
            .iloc[:1].to_csv(s / "candles" / "SHIBUSD.csv", index=False)
        pd.DataFrame({"timestamp": ["2026-12-18 09:00:00"], "close": [100_000.0]}).to_csv(s / "candles" / "BTCUSD.csv", index=False)
        pd.DataFrame({"hour": ["2026-12-18 10:00:00"] * 2, "coin": ["SHIBUSD", "BTCUSD"], "target": [-476754, 0.01],
                      "position_before": [-475000, 0.01], "order": [0.0, 0.0], "price": ["", ""], "fee": ["", ""],
                      "gap_left": [-1754.0, 0.0]}).to_csv(s / "coins.csv", index=False)
    mock = p2(tmp_path / "mock", None)
    assert mock.pop("_held_by_minimum")["gaps"] == 1 and max(mock.values()) == 0.0     # 0.0055 USD: no order could close it
    back = p2(tmp_path / "backtest", None)
    assert back.pop("_held_by_minimum")["gaps"] == 0 and max(back.values()) > 0.5    # no minimum in backtest: a P2 failure


def test_the_replay_reads_the_candles_exactly(tmp_path):
    """A volume with 17 digits comes back as the run used it (2026-12-23: the default reading moved its last digit)."""
    import inspect

    from live.proof import portfolio_proof
    values = [346.9699999999999, 11446.643412209998, 10955187.250620915, 1652646.7367015798, 0.1 + 0.2]
    pd.DataFrame({"timestamp": pd.date_range("2026-01-01", periods=5, freq="h"), "volume": values}).to_csv(tmp_path / "c.csv", index=False)
    assert list(pd.read_csv(tmp_path / "c.csv", float_precision="round_trip").volume) == values
    reads = [x for x in inspect.getsource(portfolio_proof.p1_replay).split("\n") if "read_csv" in x and "candles" in x]
    reads += [x for x in inspect.getsource(portfolio_proof._register_other_coins).split("\n") if "read_csv" in x]
    assert reads and all("round_trip" in x for x in reads)


def test_a_midnight_written_without_its_hour_is_the_same_moment():
    """2026-12-24: a diagnostic date column all at midnight is written without the hour; another moment still differs."""
    head = "timestamp,close,forecast,postRebalance_current_allocation,postRebalance_total_value,debug.time"
    ours = [head, "2026-12-23 00:00:00,1.0,2.0,0.1,1000.0,2026-12-23 00:00:00"]
    a, b = pp._on_our_columns(ours, [head, "2026-12-23 00:00:00,1.0,2.0,0.1,1000.0,2026-12-23"])
    assert a == b
    a, b = pp._on_our_columns(ours, [head, "2026-12-23 00:00:00,1.0,2.0,0.1,1000.0,2026-12-23 01:00:00"])
    assert a != b
    a, b = pp._on_our_columns(ours, [head, "2026-12-23 00:00:00,1.0,2.0,0.1,1000.0,2026-12-24"])
    assert a != b


def test_a_proof_does_not_ask_git_about_the_whole_repository(monkeypatch):
    from reporting import run_artifact as ra
    monkeypatch.setattr(ra, "_RUN_GIT_SHA", {})
    monkeypatch.setattr(ra, "_get_git_sha", lambda: pytest.fail("git asked"))
    pp.without_commit_mark()
    assert ra.run_git_sha() == "proof"
