"""The run report (live/tools/run_report.py; live_preparation/05_mock_paper_trading.md, "The report").

A small run folder written by hand (two coins, one strategy, three days, a simulated account's fills), so every number
of the report can be checked against a hand value: the account's return, the coins' earnings adding up to it, holding
the coins, the contribution, the cap, the stop; and the tool writes report.md and nothing else.
"""
import json
import sys
from pathlib import Path

import pandas as pd
import pytest

BOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BOT))

from live.tools import run_report as rr  # noqa: E402

START = pd.Timestamp("2026-01-01 00:00")
FEE = 0.001


def _run(tmp_path, cap_rows=(), stopped=None, scaling=False):
    run = tmp_path / "run"
    s = run / "session_01"
    (s / "candles").mkdir(parents=True)
    p = {"research_version": "vT", "size": 2.0 if scaling else 1.0, "stop_fall": 0.4, "max_leverage": 3,
         "coins": ["AUSD", "BUSD"], "strategies": [{"config": "strategies/s1.json", "bar": "1h", "weight": 1.0}]}
    if scaling:
        p["coin_scaling"] = {"on": True, "correlation_factor": 1.5, "coin_scalar": {"AUSD": 0.5}, "default_scalar": 1.0}
    (run / "portfolio.json").write_text(json.dumps(p))
    hours = pd.date_range(START - pd.Timedelta(hours=1), START + pd.Timedelta(hours=71), freq="h")
    # A rises 1 % a day in steps at each day's last hour, B is flat then falls 10 % on day 2
    close = {"AUSD": [], "BUSD": []}
    for t in hours:
        end = t + pd.Timedelta(hours=1)
        day = (end - START).days if end > START else 0
        close["AUSD"].append(10.0 * 1.01 ** max(day, 0))
        close["BUSD"].append(20.0 if end < START + pd.Timedelta(days=2) else 18.0)
    for c, v in close.items():
        pd.DataFrame({"timestamp": hours, "open": v, "high": v, "low": v, "close": v, "volume": 1.0}).to_csv(
            s / "candles" / f"{c}.csv", index=False)
    mark = {c: pd.Series(v, index=hours + pd.Timedelta(hours=1)) for c, v in close.items()}
    # the account: buy 5 A at the first hour, 2 B at the first hour; sell all at the end (hour 72)
    cash, pos = 100.0, {"AUSD": 0.0, "BUSD": 0.0}
    acc, coins = [], []
    orders = {START + pd.Timedelta(hours=1): {"AUSD": 5.0, "BUSD": 2.0}}
    end = START + pd.Timedelta(hours=72)
    orders[end] = {"AUSD": -5.0, "BUSD": -2.0}
    h = START + pd.Timedelta(hours=1)
    while h <= end:
        for c in ("AUSD", "BUSD"):
            q = orders.get(h, {}).get(c, 0.0)
            before = pos[c]
            if q:
                px = mark[c][h] * (1.002 if q > 0 else 0.998)
                fee = abs(q) * px * FEE
                cash -= q * px + fee
                pos[c] += q
            else:
                px, fee = "", ""
            coins.append([h, c, pos[c], before, q, px, fee, 0.0])
        acc.append([h, cash + sum(pos[c] * mark[c][h] for c in pos)])
        h += pd.Timedelta(hours=1)
    pd.DataFrame(acc, columns=["hour", "total"]).to_csv(s / "account.csv", index=False)
    pd.DataFrame(coins, columns=["hour", "coin", "target", "position_before", "order", "price", "fee", "gap_left"]).to_csv(
        s / "coins.csv", index=False)
    if cap_rows:
        pd.DataFrame(cap_rows, columns=["hour", "total", "leverage_before", "max_leverage", "factor"]).to_csv(
            s / "cap.csv", index=False)
    if stopped:
        (run / "stopped.json").write_text(json.dumps(stopped))
    (run / "highest.json").write_text(json.dumps({"highest": 101.0, "hour": str(START)}))
    (s / "session.json").write_text(json.dumps({"mode": "mock", "cutoff": str(START), "total_at_start": 100.0,
                                                "commit": "abc"}))
    # one record per coin: value 1000 -> +1 % a day on A, 0 then -10 % on B
    for c, vals in (("AUSD", [1000, 1010, 1020.1, 1030.301]), ("BUSD", [1000, 1000, 900, 900])):
        r = s / "records" / "s1" / c
        r.mkdir(parents=True)
        days = pd.date_range(START - pd.Timedelta(days=1), periods=4, freq="D")
        pd.DataFrame({"timestamp": days, "postRebalance_total_value": vals,
                      "postRebalance_current_allocation": [0, 1, 1, 0],
                      "succcess_execute_portfolio_rebalance": [False, True, False, True]}).to_csv(r / "record.csv",
                                                                                                   index=False)
    return run, acc


def test_return_and_coins_add_up(tmp_path):
    run, acc = _run(tmp_path)
    text = rr.build(run)
    end = acc[-1][1]
    assert f"| End | {end:,.2f} USD |" in text
    assert f"**{(end / 100 - 1) * 100:.2f} %**" in text
    # the coins' earnings add up to the account's change, to the cent
    assert f"against {end - 100:,.4f} USD" in text
    line = next(x for x in text.splitlines() if x.startswith("The coins' sums"))
    a, b = [float(v.split()[0].replace(",", "")) for v in line.split("change: ")[1].split(" USD against ")]
    assert a == pytest.approx(b, abs=1e-9)


def test_holding_is_the_coins_mean_daily_return_chained(tmp_path):
    run, _ = _run(tmp_path)
    text = rr.build(run)
    # A: +1 % every day; B: 0, -10 %, 0 (the fall at day 2's 00:00 closes day 1)
    hold = (1 + (0.01 + 0) / 2) * (1 + (0.01 - 0.10) / 2) * (1 + (0.01 + 0) / 2) - 1
    row = next(x for x in text.splitlines() if x.startswith("| Return |"))
    assert row.split("|")[3].strip() == f"{hold * 100:.2f} %"


def test_contribution_is_weight_times_multiplier_times_return_over_coins(tmp_path):
    run, _ = _run(tmp_path, scaling=True)
    text = rr.build(run)
    # A: multiplier 2 x 0.5 x 1.5 = 1.5; B: 2 x 1 x 1.5 = 3; over 2 coins; days 01-01..01-03
    a = sum(0.01 for _ in range(3)) * 1.5 / 2
    b = (0 - 0.10 + 0) * 3 / 2
    row = next(x for x in text.splitlines() if x.startswith("| s1 |"))
    assert float(row.split("|")[3]) == pytest.approx((a + b) * 100, abs=0.005)


def test_cap_and_stop_are_reported(tmp_path):
    run, _ = _run(tmp_path, cap_rows=[[START + pd.Timedelta(hours=5), 100, 3.5, 3, 0.857]],
                  stopped={"hour": "2026-01-03 00:00:00", "fall": 0.41})
    text = rr.build(run)
    assert "acted on 1 hours" in text and "x0.857" in text
    assert "**tripped** at 2026-01-03 00:00:00" in text


def test_expected_range_is_shown(tmp_path):
    run, _ = _run(tmp_path)
    q = {"p10": -0.03, "median": 0.07, "p90": 0.33}
    span = {"stretches": 10, "return": q, "sharpe": q, "worst_fall": q, "share_negative": 0.2}
    ex = {"days_per_stretch": 3, "account": 100, "columns": {k: {"all years": span, "from 2022": span}
                                                           for k in ("after measured costs", "after the engine's costs")}}
    f = tmp_path / "expected.json"
    f.write_text(json.dumps(ex))
    text = rr.build(run, f)
    assert "## Against the expected range" in text and "| **this run** | 3 days |" in text


def test_writes_report_md_and_nothing_else(tmp_path):
    run, _ = _run(tmp_path)
    before = {p: p.read_bytes() for p in run.rglob("*") if p.is_file()}
    rr.main([str(run)])
    after = {p: p.read_bytes() for p in run.rglob("*") if p.is_file()}
    assert set(after) - set(before) == {run / "report.md"}
    assert all(after[p] == b for p, b in before.items())
