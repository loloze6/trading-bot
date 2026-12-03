"""The proof of a portfolio run (live_preparation/02_backtest_mode.md, "The two tests").

    python live/proof/portfolio_proof.py RUN_DIR research      # Test 1 (bars own, period windows)
    python live/proof/portfolio_proof.py RUN_DIR engine        # Test 2 (bars 1h, period continuous)
    python live/proof/portfolio_proof.py RUN_DIR replay        # a mock run: the engine on its recorded candles

P1, decisions. `research`: every instance's record, written as the research's chart file writes a record
(strategy_designer_v2/steps_cards/04_backtest/helper/chart_files.py: coin, window, timestamp, close, forecast,
position, value), compared line by line with the research's own common record of that strategy, coin and window.
`engine`: every instance's record (record.csv) compared byte for byte with the backtest engine's own per-bar record
(portfolio_states.csv of core/launcher.py, run_backtest) run on the same coin, bar size, hourly file and span.
P2, positions: after each hour's orders, every coin's position within one exchange step of its target.
P3, return: the account's daily return against the research's rule 6 computed from the same records (each record's
daily return x its weight, added per coin, the mean over the coins of that day).
Prints one line per check and a last line PASS or FAIL; writes proof.json in the run folder.
"""
from __future__ import annotations

import datetime
import gzip
import json
import sys
import tempfile
from pathlib import Path

import pandas as pd

BOT = Path(__file__).resolve().parents[2]
STEPS = BOT.parent / "strategy_designer_v2" / "steps_cards"
sys.path.insert(0, str(BOT))


def g6(x):
    return "" if x is None or x != x else f"{float(x):.6g}"


def chart_lines(record_csv, coin, window):
    """A record's lines as the research's chart file holds them: the engine writes bars.csv rounded to 6 decimals
    (reporting/run_artifact.py, write_bars_csv), then chart_files.py writes each value to 6 significant digits."""
    d = pd.read_csv(record_csv, usecols=["timestamp", "close", "forecast", "postRebalance_current_allocation",
                                         "postRebalance_total_value"])
    d = d[["timestamp", "close", "forecast", "postRebalance_current_allocation", "postRebalance_total_value"]].round(6)
    return [f"{coin},{window},{t},{g6(c)},{'' if fc != fc else f'{float(fc):.2f}'},{g6(p)},{g6(v)}"
            for t, c, fc, p, v in d.itertuples(index=False)]


def research_lines(key, coin, window, cache={}):
    run, rid = key.split("__", 1)
    if key not in cache:
        f = STEPS / "04_backtest" / run / "common" / "backtests" / rid / "chart_bars.csv.gz"
        cache[key] = gzip.decompress(f.read_bytes()).decode().splitlines() if f.exists() else None
    lines = cache[key]
    if lines is None:
        return None
    pre = f"{coin},{window},"
    return [",".join(x.split(",")[:7]) for x in lines[1:] if x.startswith(pre)]


def sessions(run_dir):
    for s in sorted(Path(run_dir).glob("session_*")):
        yield s, json.loads((s / "session.json").read_text(encoding="utf-8"))


def p1_research(run_dir, portfolio):
    keys = {Path(s["config"]).stem: s.get("research", {}).get("key") for s in portfolio["strategies"]}
    rows = []
    for s, info in sessions(run_dir):
        for rec in sorted((s / "records").glob("*/*/record.csv")):
            name, coin = rec.parent.parent.name, rec.parent.name
            ours = chart_lines(rec, coin, info["window"])
            theirs = research_lines(keys[name], coin, info["window"])
            first = None if theirs is None else next((i for i, (a, b) in enumerate(zip(ours, theirs)) if a != b),
                                                     None if len(ours) == len(theirs) else min(len(ours), len(theirs)))
            rows.append({"window": info["window"], "strategy": name, "coin": coin, "bars": len(ours),
                         "research_bars": None if theirs is None else len(theirs),
                         "identical": theirs is not None and ours == theirs,
                         "first_difference": None if first is None else {"ours": ours[first] if first < len(ours) else None,
                                                                         "research": theirs[first] if first < len(theirs) else None}})
    return rows


def _engine_one(task):
    """One instance against the engine (run in a worker process)."""
    import os
    os.chdir(BOT)
    from core.launcher import run_backtest
    path, bar, coin, start, end, rec, window, name = task
    iv = {"1h": 3600, "4h": 14400, "1d": 86400}
    with tempfile.TemporaryDirectory() as tmp:
        rd = run_backtest(config_path=str(path), symbol=coin, start=start, end=end, results_root=tmp,
                          trades_log_file=str(Path(tmp) / "t.json"), interval_seconds=iv[bar],
                          warmup_prefetch=True, exchange="kraken", market_type="futures",
                          fetch_interval_seconds=3600)
        theirs = (Path(rd) / "portfolio_states.csv").read_text(encoding="utf-8").splitlines()
    ours = Path(rec).read_text(encoding="utf-8").splitlines()
    first = next((i for i, (x, y) in enumerate(zip(ours, theirs)) if x != y),
                 None if len(ours) == len(theirs) else min(len(ours), len(theirs)))
    return {"window": window, "strategy": name, "coin": coin, "bars": len(ours), "engine_bars": len(theirs),
            "identical": ours == theirs,
            "first_difference": None if first is None else {"ours": ours[first][:200] if first < len(ours) else None,
                                                            "engine": theirs[first][:200] if first < len(theirs) else None}}


def p1_engine(run_dir, portfolio, workers=None):
    """Every instance against the engine, one worker process per core (the instances are independent)."""
    import os
    from concurrent.futures import ProcessPoolExecutor
    from live.portfolio_run import research_windows
    cfg = {Path(s["config"]).stem: (Path(run_dir).resolve() / s["config"], s["bar"]) for s in portfolio["strategies"]}
    tasks = []
    for s, info in sessions(run_dir):
        a, _, b = info["window"].partition("-")
        start, end = research_windows(a)[0][1], research_windows(b or a)[0][2]
        for rec in sorted((s / "records").glob("*/*/record.csv")):
            name, coin = rec.parent.parent.name, rec.parent.name
            tasks.append((*cfg[name], coin, start, end, str(rec.resolve()), info["window"], name))
    with ProcessPoolExecutor(max_workers=workers or os.cpu_count()) as pool:
        return list(pool.map(_engine_one, tasks))


def p1_replay(run_dir, portfolio):
    """The backtest engine on the session's recorded candles (as live/proof/replay_session.py does for one pair):
    the same warm-up start (the backtest's day), cut-off and costs; its per-bar record against record.csv, byte for
    byte."""
    import logging
    from core.backtester import BacktestEngine
    from live.portfolio_run import warmup_start
    from live.instance import RECORD_START
    from live.runner import build_book
    cfg = {Path(s["config"]).stem: (Path(run_dir) / s["config"], s["bar"]) for s in portfolio["strategies"]}
    iv = {"1h": 3600, "4h": 14400, "1d": 86400}
    rows = []
    for s, info in sessions(run_dir):
        cutoff = pd.Timestamp(info["cutoff"])
        for rec in sorted((s / "records").glob("*/*/record.csv")):
            name, coin = rec.parent.parent.name, rec.parent.name
            path, bar = cfg[name]
            candles = pd.read_csv(s / "candles" / f"{coin}.csv", parse_dates=["timestamp"])
            with tempfile.TemporaryDirectory() as tmp:
                parts = build_book(path, coin, iv[bar], 3600, RECORD_START, tmp, mode="backtest")
                day = warmup_start(cutoff, parts["strategy"].required_bars, iv[bar])
                data = candles[candles["timestamp"] >= pd.Timestamp(day)].reset_index(drop=True)
                dm = parts.pop("data_manager")
                engine = BacktestEngine(data_manager=dm, logger=logging.getLogger("trading_bot"),
                                        candle_interval_seconds=iv[bar], test_mode=True, symbols=[coin],
                                        initial_capital=RECORD_START, exchange="kraken",
                                        warmup_cutoff_timestamp=cutoff, **parts)
                engine.historical_data = {coin: data}
                dm.historical_data = engine.historical_data
                dm.initialize()
                engine.simulate_on_loaded_data()
                tracker = parts["portfolio_state_tracker"]
                tracker.output_dir = tmp
                theirs = Path(tracker.to_csv("replay.csv")).read_text(encoding="utf-8").splitlines()
            ours = rec.read_text(encoding="utf-8").splitlines()
            first = next((i for i, (x, y) in enumerate(zip(ours, theirs)) if x != y),
                         None if len(ours) == len(theirs) else min(len(ours), len(theirs)))
            rows.append({"window": "mock", "strategy": name, "coin": coin, "bars": len(ours),
                         "engine_bars": len(theirs), "identical": ours == theirs,
                         "first_difference": None if first is None else {"ours": ours[first][:200] if first < len(ours) else None,
                                                                         "engine": theirs[first][:200] if first < len(theirs) else None}})
    return rows


def p2(run_dir, portfolio_steps):
    worst = {}
    for s, info in sessions(run_dir):
        c = pd.read_csv(s / "coins.csv")
        for coin, g in c.groupby("coin"):
            step = info["steps"][coin]
            worst[coin] = max(worst.get(coin, 0.0), float((g["gap_left"].abs() / step).max()))
    return worst


def p3(run_dir, portfolio):
    """Each day's account return against rule 6 on the same records; day d is decided at d+1 00:00."""
    w = {Path(s["config"]).stem: s["weight"] for s in portfolio["strategies"]}
    out = []
    for s, info in sessions(run_dir):
        parts = []
        for rec in (s / "records").glob("*/*/record.csv"):
            name, coin = rec.parent.parent.name, rec.parent.name
            d = pd.read_csv(rec, usecols=["timestamp", "postRebalance_total_value"])
            d["day"] = pd.to_datetime(d["timestamp"]).dt.normalize()
            v = d.groupby("day")["postRebalance_total_value"].last()
            parts.append((v.pct_change() * w[name]).rename((name, coin)))
        r = pd.concat(parts, axis=1)
        per_coin = r.T.groupby(level=1).sum(min_count=1).T
        rule6 = per_coin.mean(axis=1, skipna=True).dropna()
        acc = pd.read_csv(s / "account.csv", parse_dates=["hour"]).drop_duplicates("hour", keep="last")
        acc = acc[acc["hour"].dt.hour == 0].set_index("hour")["total"]
        acc_ret = acc.pct_change()
        acc_ret.index = acc_ret.index - datetime.timedelta(days=1)   # the total at d+1 00:00 closes day d
        j = pd.concat([acc_ret.rename("account"), rule6.rename("rule6")], axis=1, join="inner").dropna()
        j["window"] = info["window"]
        out.append(j)
    j = pd.concat(out)
    diff = (j["account"] - j["rule6"]).abs()
    cum = {"account": float((1 + j["account"]).prod() - 1), "rule6": float((1 + j["rule6"]).prod() - 1)}
    return {"days": len(j), "max_daily_difference": float(diff.max()), "mean_daily_difference": float(diff.mean()),
            "cumulative": cum, "cumulative_difference": cum["account"] - cum["rule6"]}


def main(run_dir, kind, max_daily=None, max_cum=None):
    run_dir = Path(run_dir)
    portfolio = json.loads((run_dir / "portfolio.json").read_text(encoding="utf-8"))
    p1 = {"research": p1_research, "engine": p1_engine, "replay": p1_replay}[kind](run_dir, portfolio)
    n_ok = sum(r["identical"] for r in p1)
    print(f"P1 decisions ({kind}): {n_ok} of {len(p1)} records identical")
    for r in [r for r in p1 if not r["identical"]][:10]:
        print(f"   differs: {r['window']} {r['strategy']} {r['coin']}: {r['first_difference']}")
    worst = p2(run_dir, None)
    p2_ok = all(x <= 0.5 + 1e-9 for x in worst.values())
    print(f"P2 positions: the largest gap left is {max(worst.values()):.3f} of a step (pass: at most 0.5)")
    r3 = p3(run_dir, portfolio)
    print(f"P3 return: {r3['days']} days; daily difference max {r3['max_daily_difference']:.6f}, mean "
          f"{r3['mean_daily_difference']:.6f}; cumulative account {r3['cumulative']['account']:.4%} vs rule 6 "
          f"{r3['cumulative']['rule6']:.4%}")
    p3_ok = (max_daily is None or r3["max_daily_difference"] <= max_daily) and \
            (max_cum is None or abs(r3["cumulative_difference"]) <= max_cum)
    ok = n_ok == len(p1) and p2_ok and p3_ok
    (run_dir / "proof.json").write_text(json.dumps({"kind": kind, "p1": p1, "p2_worst_gap_in_steps": worst,
                                                     "p3": r3, "tolerance": {"max_daily": max_daily,
                                                                             "max_cumulative": max_cum},
                                                     "pass": ok}, indent=1, default=str) + "\n", encoding="utf-8")
    print("PASS" if ok else "FAIL")
    return ok


if __name__ == "__main__":
    if len(sys.argv) not in (3, 5):
        sys.exit(__doc__)
    tol = [float(x) for x in sys.argv[3:5]] if len(sys.argv) == 5 else [None, None]
    sys.exit(0 if main(sys.argv[1], sys.argv[2], *tol) else 1)
