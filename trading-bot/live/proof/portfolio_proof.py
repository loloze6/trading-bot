"""The proof of a portfolio run (live_preparation/02_backtest_mode.md, "The two tests").

    python live/proof/portfolio_proof.py RUN_DIR research      # Test 1 (bars own, period windows)
    python live/proof/portfolio_proof.py RUN_DIR engine        # Test 2 (bars 1h, period continuous)
    python live/proof/portfolio_proof.py RUN_DIR replay        # a mock run: the engine on its recorded candles
    python live/proof/portfolio_proof.py RUN_DIR paper         # a paper run: replay, timing, completeness

P1, decisions. `research`: every instance's record, written as the research's chart file writes a record
(strategy_designer_v2/steps_cards/04_backtest/helper/chart_files.py: coin, window, timestamp, close, forecast,
position, value), compared line by line with the research's own common record of that strategy, coin and window.
`engine`: every instance's record (record.csv) compared byte for byte with the backtest engine's own per-bar record
(portfolio_states.csv of core/launcher.py, run_backtest) run on the same coin, bar size, hourly file and span.
P2, positions: after each hour's orders, every coin's position within one exchange step of its target.
P3, return: the account's daily return against the research's rule 6 computed from the same records (each record's
daily return x its weight x the coin's multiplier (the size, the coin scalar, the correlation factor), added per coin, the mean over the coins of that day), before costs on both sides (the
pass, the operator 2026-12-03), and after costs (shown); the tolerances check the residual left after the measured rounding
to whole units (`rounding`; the operator, 2026-12-08), the raw difference shown beside it.
Prints one line per check and a last line PASS or FAIL; writes proof.json in the run folder.
"""
from __future__ import annotations

import csv
import datetime
import gc
import gzip
import json
import os
import re
import sys
import tempfile
from pathlib import Path

import numpy as np
import pandas as pd

BOT = Path(__file__).resolve().parents[2]
STEPS = BOT.parent / "strategy_designer_v2" / "steps_cards"
sys.path.insert(0, str(BOT))
from data import price_series  # noqa: E402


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


def read_hours(path, columns):
    """A run's csv with its time columns as times. The real clock writes fractions of a second (a stop's own row, every
    decision time) and whole hours elsewhere: read as ISO 8601, which takes both."""
    d = pd.read_csv(path)
    for c in columns:
        d[c] = pd.to_datetime(d[c], format="ISO8601")
    return d


def sessions(run_dir):
    """Each start that reached its first decision: a start stopped during its warm-up wrote no session.json and decided
    nothing (03_operations.md, cases 1 to 3), so there is nothing of it to prove."""
    for s in sorted(Path(run_dir).glob("session_*")):
        if (s / "session.json").is_file():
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
    path, bar, coin, start, end, rec, window, name, coin_list = task
    iv = {"1h": 3600, "4h": 14400, "1d": 86400}
    with tempfile.TemporaryDirectory() as tmp:
        rd = run_backtest(config_path=str(path), symbol=coin, start=start, end=end, results_root=tmp,
                          trades_log_file=str(Path(tmp) / "t.json"), interval_seconds=iv[bar],
                          warmup_prefetch=True, exchange="kraken", market_type="futures",
                          fetch_interval_seconds=3600, coin_list=coin_list)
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
            tasks.append((*cfg[name], coin, start, end, str(rec.resolve()), info["window"], name,
                          list(portfolio["coins"])))     # the run's list: the portfolio's coins
    with ProcessPoolExecutor(max_workers=workers or os.cpu_count()) as pool:
        return list(pool.map(_engine_one, tasks))


def _register_other_coins(dm, strategy, candles_dir, coin, coin_list, interval, day, data):
    """For a strategy that reads the other coins of its run's list (the portfolio's coins): their columns registered on
    the replay's DataManager as the backtest registers them (BacktestEngine.load_data: a family column by column), built
    by the same OtherCoinsFetcher from the session's recorded candles of each coin (candles/<COIN>.csv; a coin without
    a file has none)."""
    from data.feed_registry import BAR, FEED_AGG, FEED_DELAY_SECONDS, FEED_FAMILIES, FEED_FILL, FEED_REGISTRY, \
        FEED_SCOPE, FEED_WINDOW_SECONDS
    from data.fetchers import OtherCoinsFetcher
    needed = [n for n in FEED_REGISTRY if n in strategy.required_feeds and n in FEED_FAMILIES]
    if not needed:
        return

    def recorded(symbol, cache={}):
        if (candles_dir, symbol) not in cache:
            f = Path(candles_dir) / f"{symbol}.csv"
            cache[(candles_dir, symbol)] = (pd.read_csv(f, parse_dates=["timestamp"], float_precision="round_trip")
                                                if f.exists() else None)
        return cache[(candles_dir, symbol)]

    rows_of = lambda m: data if m == coin else recorded(m)
    for name in needed:
        window = FEED_WINDOW_SECONDS[name]
        fetcher = OtherCoinsFetcher(day, str(data["timestamp"].max()), [coin], "kraken", interval, coin_list=coin_list,
                                    rows_of=rows_of)
        for column in fetcher.columns:
            dm.register_feed(column, fetcher, window_seconds=interval if window == BAR else window,
                             agg=FEED_AGG[name], fill=FEED_FILL[name], delay_seconds=FEED_DELAY_SECONDS[name],
                             required=True, scope=FEED_SCOPE[name])


def without_commit_mark():
    """For a process that only proves (called where this file and daily.py start): the engine marks its manifest with the
    commit and a `git status` of the whole repository (1.87 million files: 1 GB and 6 s, beside the running bot); a
    proof's manifests are thrown away with their folder, so the question is not asked (2026-12-24)."""
    from reporting import run_artifact
    run_artifact._RUN_GIT_SHA.setdefault(os.getcwd(), "proof")


def p1_replay(run_dir, portfolio):
    """The backtest engine on the session's recorded candles (as the removed one-strategy path's replay did for one pair):
    the same warm-up start (the backtest's day), cut-off and costs; its per-bar record against record.csv, byte for
    byte. A `paper` or `live` session still running (no `stopped_utc` in session.json; its records are written as they
    decide, live_preparation/06_live.md, case 5; a session stopped before 2026-12-08 has none either and is read as
    running): every bar but the last, whose position only a stop closes (as the backtest's end closes it); the same
    number of bars; on the columns both records have, by name (`_on_our_columns`): the engine's end closes the
    position, and a closing changes how the record's diagnostic columns are laid out (found live, 2026-12-10: its
    `debug_approve_allocation_change` written as one column where a running record has it in sub-columns), so a
    column only one of them has is not compared, except the decision columns (DECISION: time, price, forecast,
    position, value), which must be in both; and without the balance columns (`balances.*`, `postRebalance_balances.*`): the record holds the account's balances by
    reference, so every row shows them as they are when the file is written (the stopped record and the engine's both
    at their end; a running record now, the engine's after its closing). They carry no decision."""
    import logging
    from core.backtester import BacktestEngine
    from live.portfolio_run import warmup_start
    from live.instance import RECORD_START
    from live.instance import build_book
    cfg = {Path(s["config"]).stem: (Path(run_dir) / s["config"], s["bar"]) for s in portfolio["strategies"]}
    iv = {"1h": 3600, "4h": 14400, "1d": 86400}
    rows = []
    for s, info in sessions(run_dir):
        for rec in sorted((s / "records").glob("*/*/record.csv")):
            name, coin = rec.parent.parent.name, rec.parent.name
            path, bar = cfg[name]
            cutoff = pd.Timestamp(info["cutoffs"][bar] if "cutoffs" in info else info["cutoff"])   # paper: per bar size
            # read exactly (round_trip): the default reading moves the last digit of a long number (a volume), and a
            # record would differ from the engine's by it (found 2026-12-23: v28's rehearsal, 405 of 864 records)
            candles = pd.read_csv(s / "candles" / f"{coin}.csv", parse_dates=["timestamp"], float_precision="round_trip")
            # the backtest closes the last bar of its data; a run never closes an unfinished one: its candles left out
            start = candles["timestamp"].dt.floor(f"{iv[bar]}s")
            if candles["timestamp"].iloc[-1] + datetime.timedelta(hours=1) < start.iloc[-1] + datetime.timedelta(seconds=iv[bar]):
                candles = candles[start < start.iloc[-1]]
            with tempfile.TemporaryDirectory() as tmp:
                parts = build_book(path, coin, iv[bar], 3600, RECORD_START, tmp, mode="backtest")
                day = warmup_start(cutoff, parts["strategy"].required_bars, iv[bar])
                data = candles[candles["timestamp"] >= pd.Timestamp(day)].reset_index(drop=True)
                dm = parts.pop("data_manager")
                _register_other_coins(dm, parts["strategy"], s / "candles", coin, list(portfolio["coins"]), iv[bar],
                                      day, data)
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
            running = info.get("mode") in ("paper", "live") and "stopped_utc" not in info   # mock, backtest: run to their end
            if running and len(ours) == len(theirs):
                ours, theirs = _on_our_columns(ours[:-1], theirs[:-1])
            first = next((i for i, (x, y) in enumerate(zip(ours, theirs)) if x != y),
                         None if len(ours) == len(theirs) else min(len(ours), len(theirs)))
            rows.append({"window": "mock", "session": s.name, "strategy": name, "coin": coin, "running": running,
                         "bars": len(ours),
                         "engine_bars": len(theirs), "identical": ours == theirs,
                         "first_difference": None if first is None else {"ours": ours[first][:200] if first < len(ours) else None,
                                                                         "engine": theirs[first][:200] if first < len(theirs) else None}})
            gc.collect()      # an engine's objects refer to each other: freed now, the check stays at 0.27 GB (v28)
    return rows


BALANCES = ("balances.", "postRebalance_balances.")
DECISION = ("timestamp", "close", "forecast", "postRebalance_current_allocation", "postRebalance_total_value")


def _moment(cell):
    """A date alone is that day's midnight, written as such; any other cell as it is."""
    return cell + " 00:00:00" if re.fullmatch(r"\d{4}-\d\d-\d\d", cell) else cell


def _on_our_columns(ours, theirs):
    """A running record's lines and the engine's, both on the columns both have but the balances, in our order, by
    name (see p1_replay); a decision column missing from either shows as `<absent>`, a difference. A moment is compared
    as a moment: a column of dates is written without the hour when all of it is at midnight, and the open last bar is
    in one of the two only (found 2026-12-24: v28's hourly strategy that trades at 00:00, 4 of 864)."""
    o, t = list(csv.reader(ours)), list(csv.reader(theirs))
    if not o or not t:
        return ours, theirs
    both = set(o[0]) & set(t[0])
    cols = [c for c in o[0] if c in both and not c.startswith(BALANCES)] + [c for c in DECISION if c not in both]

    def view(rows):
        at = {c: i for i, c in enumerate(rows[0])}
        head = ",".join(c if c in at else "<absent>" for c in cols)
        return [head] + [",".join(_moment(r[at[c]]) if c in at and at[c] < len(r) else "<absent>" for c in cols)
                         for r in rows[1:]]
    return view(o), view(t)


def timing(run_dir):
    """Paper and live: every cycle's decision time after its hour, and the hours missing between two cycles."""
    worst, missing = 0.0, 0
    for s, info in sessions(run_dir):
        a = read_hours(s / "account.csv", ["hour", "decided_utc"])
        cyc = a.iloc[:-1] if len(a) > 1 else a          # the last row is the stop's
        worst = max(worst, float((cyc["decided_utc"] - cyc["hour"]).dt.total_seconds().max()))
        missing += int(((cyc["hour"].diff().dt.total_seconds() / 3600).fillna(1) - 1).clip(lower=0).sum())
    return {"latest_decision_seconds_after_the_hour": worst, "hours_missing": missing}


def p2(run_dir, portfolio_steps):
    """After each hour's orders, every coin's gap to its target is at most half a step, or no order could close it:
    the order closing it would be worth less than Kraken's minimum order value at the hour's price (every mode whose
    account applies the minimum, i.e. all but `backtest`: live_preparation/02_execution.md). A gap whose hour has no
    recorded price is not excused (its value is unknown): it counts. Returns each coin's largest gap in steps among
    the gaps an order could close, and the gaps left by the minimum (count, largest USD)."""
    from live import kraken, portfolio as pf
    worst, held = {}, {"gaps": 0, "largest_usd": 0.0}
    for s, info in sessions(run_dir):
        c = pd.read_csv(s / "coins.csv")
        minimum = 0.0 if info.get("mode") == "backtest" else kraken.MIN_ORDER_VALUE
        for coin, g in c.groupby("coin"):
            step = info["steps"][coin]
            gaps = g["gap_left"].abs() / step
            if minimum:
                price = _hour_closes(s, coin).reindex(pd.to_datetime(g["hour"], format="ISO8601")).to_numpy()
                by_minimum = (gaps > 0.5 + 1e-9) & np.array([pf.order(gap, 0.0, step, p, minimum) == 0
                                                    for gap, p in zip(g["gap_left"], price)], dtype=bool)
                held["gaps"] += int(by_minimum.sum())
                if by_minimum.any():
                    held["largest_usd"] = max(held["largest_usd"],
                                              float((g["gap_left"].abs() * price)[by_minimum.to_numpy()].max()))
                gaps = gaps[~by_minimum.to_numpy()]
            worst[coin] = max(worst.get(coin, 0.0), float(gaps.max()) if len(gaps) else 0.0)
    worst["_held_by_minimum"] = held
    return worst


def _hour_closes(session_dir, coin):
    """The close of the hour that ended at each hour (the mark the cycle of that hour used), from the recorded
    candles: indexed by the hour's end."""
    d = pd.read_csv(Path(session_dir) / "candles" / f"{coin}.csv", usecols=["timestamp", "close"])
    d["end"] = pd.to_datetime(d["timestamp"], format="ISO8601") + datetime.timedelta(hours=1)
    return d.drop_duplicates("end", keep="last").set_index("end")["close"]


def rounding(session_dir):
    """The account's gain or loss from holding whole exchange units instead of its exact targets, per day, in USD: each
    coin-hour's (position after the hour's order - target) x the price's move over the next hour (the close of the hour
    ending at h+1 minus that of the hour ending at h), summed over the hours of day d (00:00 to 23:00, the positions
    the total at d+1 00:00 closes). The prices are the session's recorded candles (mock, paper): None when it has none
    (backtest mode: the rounding is not measured there and P3 reads the raw difference, as before).
    Why this is P3's to subtract (the operator, 2026-12-08, stage 5): the records hold exact fractions of a coin, the
    account whole units; at a small account one unit is a large share of a coin's money (538 USD: one BTC unit is 5 to
    8 USD of a coin's 22), and this gap is measured, not a tolerance."""
    s = Path(session_dir)
    if not (s / "candles").is_dir():
        return None
    c = read_hours(s / "coins.csv", ["hour"]).drop_duplicates(["hour", "coin"], keep="last")
    marks = {}
    for f in (s / "candles").glob("*.csv"):
        d = pd.read_csv(f, usecols=["timestamp", "close"])
        d["end"] = pd.to_datetime(d["timestamp"], format="ISO8601") + datetime.timedelta(hours=1)
        marks[f.stem] = d.drop_duplicates("end", keep="last").set_index("end")["close"].astype(float)
    hour = datetime.timedelta(hours=1)
    move = [marks[k].get(h + hour, float("nan")) - marks[k].get(h, float("nan")) if k in marks else float("nan")
            for k, h in zip(c["coin"], c["hour"])]
    usd = ((c["position_before"] + c["order"] - c["target"]) * pd.Series(move, index=c.index)).fillna(0.0)
    return usd.groupby(c["hour"].dt.normalize()).sum()


def p3(run_dir, portfolio):
    """The account's daily return against rule 6 on the same records (day d is decided at d+1 00:00), compared
    BEFORE costs on both sides (the operator, 2026-12-03): the account nets the strategies' orders per coin and so
    pays less than the records do (Tests 1 and 2: about 1.1 % over 16 months); taking each side's own costs out leaves
    only rounding to the step. A record's cost per trade: quantity x filled price x the fee + quantity x |filled price
    - the bar's close| (the slippage); the account's: its fee + quantity x |filled price - the hour's close|. A record's
    quantity is the whole change of its position, as the account reads an instance's position (live/instance.py,
    `_read`: allocation x value / close): |allocation after x value after - allocation before x value before| / close
    (2026-12-20: the logged trade quantity holds one leg of a flip between long and short, so the closing leg's cost
    was missing from the records' side; the same as the logged quantity on every other trade, to 5 basis points).
    The comparison after costs is reported too.
    The rounding to whole units (`rounding`, measured from the recorded candles) is subtracted from the account's day:
    what is left, the residual, is what the tolerances check (the operator, 2026-12-08); the raw difference is kept
    beside it. Without candles (backtest mode) the residual is the raw difference."""
    from config.cost_model import resolve_cost_model
    fee = resolve_cost_model("kraken", "futures")[0] / 10000
    from live import portfolio as pf
    w = {Path(s["config"]).stem: s["weight"] for s in portfolio["strategies"]}
    # each record's weight x the coin's multiplier, as the account sizes it (Portfolio.multiplier: the size, and with
    # coin scaling the coin's scalar and the correlation factor; 1 for a file with neither): stage 5, 2026-12-08
    m = pf.load(Path(run_dir) / "portfolio.json").multiplier
    out = []
    for s, info in sessions(run_dir):
        net, gross = [], []
        for rec in (s / "records").glob("*/*/record.csv"):
            name, coin = rec.parent.parent.name, rec.parent.name
            cols = ["timestamp", "close", "total_portfolio_value", "postRebalance_total_value", "previous_allocation",
                    "postRebalance_current_allocation", "succcess_execute_portfolio_rebalance",
                    "debug_execute_portfolio_rebalance.price"]
            d = pd.read_csv(rec, usecols=lambda c: c in cols).reindex(columns=cols)   # a record that never traded
                                                                                       # has no trade columns
            d["day"] = pd.to_datetime(d["timestamp"]).dt.normalize()
            traded = d["succcess_execute_portfolio_rebalance"] == True  # noqa: E712
            q = ((d["postRebalance_current_allocation"] * d["postRebalance_total_value"]
                  - d["previous_allocation"] * d["total_portfolio_value"]).abs() / d["close"]).where(traded, 0.0).fillna(0.0)
            # a stop closes the position on the last bar's row (PortfolioStateTracker, replace_if_same_bar): that row shows the
            # closing only; what the bar itself traded before is the change from the coins held after the bar before
            held = (d["postRebalance_current_allocation"] * d["postRebalance_total_value"] / d["close"]).shift(1)
            last = d.index[-1]
            if traded[last] and len(d) > 1:
                q[last] += abs(d["previous_allocation"][last] * d["total_portfolio_value"][last] / d["close"][last] - held[last])
            px = d["debug_execute_portfolio_rebalance.price"].fillna(d["close"])
            d["cost"] = q * px * fee + q * (px - d["close"]).abs()
            v = d.groupby("day")["postRebalance_total_value"].last()
            c = d.groupby("day")["cost"].sum()
            r = v.pct_change()
            net.append((r * (w[name] * m(coin))).rename((name, coin)))
            gross.append(((r + c / v.shift(1)) * (w[name] * m(coin))).rename((name, coin)))
        rule6 = {k: pd.concat(x, axis=1).T.groupby(level=1).sum(min_count=1).T.mean(axis=1, skipna=True).dropna()
                 for k, x in (("net", net), ("gross", gross))}
        acc = read_hours(s / "account.csv", ["hour"]).drop_duplicates("hour", keep="last")
        acc = acc[acc["hour"].dt.hour == 0].set_index("hour")["total"]
        coins = read_hours(s / "coins.csv", ["hour"])
        coins = coins[coins["order"] != 0].copy()
        slip = {c: resolve_cost_model("kraken", "futures", symbol=c)[1] / 10000 for c in coins["coin"].unique()}
        coins["price"] = coins["price"].astype(float)
        mark = [p / (1 + slip[c]) if o > 0 else p / (1 - slip[c]) for p, c, o in zip(coins["price"], coins["coin"], coins["order"])]
        coins["cost"] = coins["fee"].astype(float) + coins["order"].abs() * (coins["price"] - mark).abs()
        coins["day"] = (coins["hour"] - datetime.timedelta(hours=1)).dt.normalize()
        acc_cost = coins.groupby("day")["cost"].sum()
        acc_ret = acc.pct_change()
        acc_ret.index = acc_ret.index - datetime.timedelta(days=1)   # the total at d+1 00:00 closes day d
        prev = acc.shift(1)
        prev.index = prev.index - datetime.timedelta(days=1)
        acc_gross = acc_ret + acc_cost.reindex(acc_ret.index).fillna(0.0) / prev
        rnd_usd = rounding(s)
        measured = rnd_usd is not None
        rnd = (rnd_usd.reindex(acc_ret.index).fillna(0.0) if measured else pd.Series(0.0, index=acc_ret.index)) / prev
        j = pd.concat([acc_ret.rename("account"), rule6["net"].rename("rule6"), acc_gross.rename("account_gross"),
                       rule6["gross"].rename("rule6_gross")], axis=1, join="inner").dropna()
        j["rounding"] = rnd.reindex(j.index).fillna(0.0)
        j["measured"] = measured
        out.append(j)
    j = pd.concat(out)
    res = {"days": len(j), "rounding_measured": bool(j["measured"].all()),
           "rounding": {"max_daily": float(j["rounding"].abs().max()), "cumulative": float(j["rounding"].sum())}}
    for k, a, b in (("before_costs", "account_gross", "rule6_gross"), ("after_costs", "account", "rule6")):
        diff = (j[a] - j[b]).abs()
        left = (j[a] - j["rounding"] - j[b]).abs()
        cum = {"account": float((1 + j[a]).prod() - 1), "rule6": float((1 + j[b]).prod() - 1)}
        res[k] = {"max_daily_difference": float(diff.max()), "mean_daily_difference": float(diff.mean()),
                  "cumulative": cum, "cumulative_difference": cum["account"] - cum["rule6"],
                  "residual": {"max_daily_difference": float(left.max()), "mean_daily_difference": float(left.mean()),
                               "cumulative_difference": float((1 + j[a] - j["rounding"]).prod() - (1 + j[b]).prod())}}
    return res


def show_p3(r3):
    for k in ("before_costs", "after_costs"):
        x = r3[k]
        print(f"P3 return {k.replace('_', ' ')}: {r3['days']} days; daily difference max {x['max_daily_difference']:.6f}, "
              f"mean {x['mean_daily_difference']:.6f}; cumulative account {x['cumulative']['account']:.4%} vs rule 6 "
              f"{x['cumulative']['rule6']:.4%}")
        y = x["residual"]
        print(f"   after the rounding ({'measured' if r3['rounding_measured'] else 'not measured: no candles'}; at most "
              f"{r3['rounding']['max_daily']:.6f} a day): residual daily max {y['max_daily_difference']:.6f}, mean "
              f"{y['mean_daily_difference']:.6f}; cumulative {y['cumulative_difference']:+.4%}"
              f"{' (the pass)' if k == 'before_costs' else ' (shown)'}")


def main(run_dir, kind, max_daily=None, max_cum=None):
    run_dir = Path(run_dir)
    portfolio = json.loads((run_dir / "portfolio.json").read_text(encoding="utf-8"))
    if portfolio.get("price_series"):        # the engine reads the run's own series (data/price_series.py)
        price_series.use(portfolio["price_series"])
    p1 = {"research": p1_research, "engine": p1_engine, "replay": p1_replay, "paper": p1_replay}[kind](run_dir, portfolio)
    n_ok = sum(r["identical"] for r in p1)
    print(f"P1 decisions ({kind}): {n_ok} of {len(p1)} records identical")
    for r in [r for r in p1 if not r["identical"]][:10]:
        print(f"   differs: {r['window']} {r['strategy']} {r['coin']}: {r['first_difference']}")
    if kind == "paper":      # no order is sent: positions and return are not paper's to prove (02_paper_mode.md)
        t = timing(run_dir)
        print(f"Timing: the latest decision {t['latest_decision_seconds_after_the_hour']:.0f} s after its hour "
              f"(pass: at most 60); hours missing: {t['hours_missing']} (pass: 0)")
        ok = n_ok == len(p1) and t["latest_decision_seconds_after_the_hour"] <= 60 and t["hours_missing"] == 0
        (run_dir / "proof.json").write_text(json.dumps({"kind": kind, "p1": p1, "timing": t, "pass": ok}, indent=1,
                                                       default=str) + "\n", encoding="utf-8")
        print("PASS" if ok else "FAIL")
        return ok
    worst = p2(run_dir, None)
    held = worst.pop("_held_by_minimum")
    p2_ok = all(x <= 0.5 + 1e-9 for x in worst.values())
    print(f"P2 positions: the largest gap left is {max(worst.values()):.3f} of a step (pass: at most 0.5); "
          f"gaps no order could close (under the minimum order value): {held['gaps']}, at most {held['largest_usd']:.4f} USD")
    worst["_held_by_minimum"] = held
    r3 = p3(run_dir, portfolio)
    show_p3(r3)
    b = r3["before_costs"]["residual"]       # the residual after the measured rounding (the operator, 2026-12-08)
    p3_ok = (max_daily is None or b["max_daily_difference"] <= max_daily) and \
            (max_cum is None or abs(b["cumulative_difference"]) <= max_cum)
    ok = n_ok == len(p1) and p2_ok and p3_ok
    (run_dir / "proof.json").write_text(json.dumps({"kind": kind, "p1": p1, "p2_worst_gap_in_steps": worst,
                                                     "p3": r3, "tolerance": {"max_daily": max_daily,
                                                                             "max_cumulative": max_cum},
                                                     "pass": ok}, indent=1, default=str) + "\n", encoding="utf-8")
    print("PASS" if ok else "FAIL")
    return ok


if __name__ == "__main__":
    without_commit_mark()
    if len(sys.argv) not in (3, 5):
        sys.exit(__doc__)
    tol = [float(x) for x in sys.argv[3:5]] if len(sys.argv) == 5 else [None, None]
    sys.exit(0 if main(sys.argv[1], sys.argv[2], *tol) else 1)
