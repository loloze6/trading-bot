"""The portfolio run: several strategies on several coins in one account (stage 2, live_preparation/02_*.md).

    python main.py run_portfolio --portfolio PORTFOLIO_JSON --run NAME --mode backtest \
        --bars own|1h --period windows|continuous --windows wA-wB --start-value 10000

The hourly cycle (02_clock.md), the same in every mode:
  1. candles: each instance receives its coin's completed candles up to this hour (02_market_data.md);
  2. decisions: each instance whose bar closed decides on its own record, exactly as its backtest (02_target_per_coin.md);
  3. at 00:00 UTC (and at the start): the account's total is read and every record's scale is set;
  4. orders: per coin, target - position, rounded to the exchange's step; a market order when not zero (02_execution.md);
  5. records (02_records.md).
At the end of a start: every record closes its position and the account follows (02_stop_restart.md).

Mode `backtest` (02_backtest_mode.md) is built here: the research's price files (local_data/kraken_<COIN>_<bar>.csv),
a clock as fast as the machine, a simulated exchange account (live/sim_account.py). Its settings: bars `own` (each
instance reads its own bar size, the research's input) or `1h` (every instance builds its bar from the hourly file, as
live); period `windows` (the research's windows, each a start and a stop) or `continuous` (one start).
Mode `mock` (02_mock_mode.md): the same, with the exchange's candles fetched once at the start (run_mock_mode).
`paper`: live/portfolio_paper.py; `live`: 03_live_mode.md (to build).
The safety stop (03_safety_stop.md, live/safety.py), when the portfolio gives `stop_fall`: checked every hour on the
account's total after the orders; when it trips, every record closes at that hour and the run ends.

Why this cannot leak: an instance receives a candle only once its whole period has passed (hour h feeds the candles
ending at or before h); the portfolio reads the records after their decisions and fills at the hour's close.
"""
from __future__ import annotations

import copy
import csv
import datetime
import json
import logging
import shutil
import subprocess
from pathlib import Path

import pandas as pd

from data import price_series
from data.data_manager import DataManager
from live import portfolio as pf
from live.instance import RECORD_START, Instance
from live.safety import SafetyStop
from live.sim_account import SimulatedAccount

BOT = Path(__file__).resolve().parents[1]
REPO = BOT.parent
LIVE_RUNS = BOT / "live_runs"
WINDOWS_FILE = REPO / "strategy_designer_v2" / "steps_cards" / "04_backtest" / "windows" / "research_2016.json"
HOUR = datetime.timedelta(hours=1)
logger = logging.getLogger("trading_bot")


class RunRefused(RuntimeError):
    """The run cannot start: every cause is listed."""


# ---- the period -------------------------------------------------------------------------------------------------
def research_windows(spec: str, path=WINDOWS_FILE):
    """'w27-w30' -> [(label, start, end), ...] from the research's windows file (named by number, never by date)."""
    wins = json.loads(Path(path).read_text(encoding="utf-8"))
    a, _, b = spec.partition("-")
    lo, hi = int(a.lstrip("w")), int((b or a).lstrip("w"))
    if not 1 <= lo <= hi <= len(wins):
        raise RunRefused(f"windows {spec!r}: the file has w1 to w{len(wins)}")
    return [(f"w{k}", wins[k - 1]["test"]["start"], wins[k - 1]["test"]["end"]) for k in range(lo, hi + 1)]


def starts(period: str, wins):
    """windows: each window is a start; continuous: one start from the first window's start to the last's end."""
    if period == "windows":
        return wins
    if period == "continuous":
        return [(f"{wins[0][0]}-{wins[-1][0]}", wins[0][1], wins[-1][2])]
    raise RunRefused(f"period {period!r}: windows or continuous")


# ---- the candles of the backtest mode ----------------------------------------------------------------------------
def warmup_start(cutoff: pd.Timestamp, required_bars: int, interval: int) -> str:
    """The day the warm-up is loaded from, computed as the backtest computes it (core/launcher.py, run_backtest:
    2 x required_bars bars before the start, as a day)."""
    return (cutoff - datetime.timedelta(seconds=2 * required_bars * interval)).strftime("%Y-%m-%d")


def read_candles(coin, interval, fetch_interval, start_day, end_day):
    """The research's file for this coin, read as the backtest reads it (DataManager.fetch_historical_data, Kraken
    cache, local file only)."""
    dm = DataManager(symbols=[coin], interval_seconds=interval, mode="backtest", fetch_interval_seconds=fetch_interval)
    rows = dm.fetch_historical_data(coin, start_day, end_day, exchange="kraken")
    if rows is None or rows.empty:
        raise RunRefused(f"{coin}: no candles of {fetch_interval} s from {start_day} to {end_day} in local_data")
    return _with_end(rows, fetch_interval)


# ---- one start ---------------------------------------------------------------------------------------------------
class Slot:
    """What an instance needs: its strategy, its coin, the size of the candles it is fed, its folder, its candles,
    and, for a strategy that reads the other coins of its run's list, those coins' rows (other_coins_rows; None
    otherwise) and the list (the portfolio's coins)."""

    def __init__(self, strategy, coin, fetch, out_dir, rows, feeds=None, coin_list=None):
        self.strategy, self.coin, self.fetch, self.out_dir, self.rows = strategy, coin, fetch, Path(out_dir), rows
        self.feeds, self.coin_list = feeds, coin_list


# ---- the other coins of the run's list (data/other_coins.py) -------------------------------------------------------
def reads_other_coins(strategy) -> bool:
    """Whether a strategy reads the other coins of its run's list (a feed family in its components' consumes_feeds)."""
    from data.feed_registry import FEED_FAMILIES
    from strategies.main_strategy import AdvancedStrategy
    return bool(set(AdvancedStrategy(config_path=str(strategy.config)).required_feeds) & set(FEED_FAMILIES))


def other_coins_rows(coin, coin_list, interval, rows_of, start, end):
    """The other coins' columns for `coin` at the bar `interval`, from start's bar to end: the backtest's own frame
    (data/other_coins.other_coins_frame) built from the completed candles the run already holds for its coins
    (`rows_of(symbol)`: a coin's candles, or None when it has none): no other fetch. Rows are given to an instance only
    once their bar has ended (Fed.advance).
    Why this can't leak: each row holds the coins' bars of its time only, built from their candles (data/other_coins.py)."""
    from data.other_coins import other_coins_frame
    return other_coins_frame(coin, coin_list, start, end, interval, "kraken", rows_of=rows_of)


class Fed:
    """An instance fed hour by hour: the live shape of the cycle."""

    def __init__(self, slot, cutoff):
        self.strategy, self.coin, self.rows, self.k = slot.strategy, slot.coin, slot.rows, 0
        self.feeds, self.f = slot.feeds, 0
        self.inst = Instance(slot.strategy, slot.coin, slot.fetch, cutoff, slot.out_dir, slot.coin_list)

    units = property(lambda self: self.inst.units)
    value = property(lambda self: self.inst.value)

    def advance(self, h):
        """Feed the candles that ended by `h`; return the last one fed (None if none)."""
        n = int(self.rows["_end"].searchsorted(h, side="right"))
        if n <= self.k:
            return None
        part = self.rows.iloc[self.k:n]
        feed_rows = None
        if self.feeds is not None:            # the other coins' rows of the bars that have ended by h, not pushed yet
            ends = self.feeds["timestamp"] + datetime.timedelta(seconds=self.strategy.interval)
            m = int(ends.searchsorted(h, side="right"))
            feed_rows, self.f = self.feeds.iloc[self.f:m], max(self.f, m)
        self.inst.feed(part.drop(columns="_end"), feed_rows)
        self.k = n
        return part.iloc[-1]

    def drop_fed(self):
        """Forget the candles already fed but the last (paper and live: a run's candles are on disk, and every instance
        holds its own copy). Not for a strategy reading the other coins: its rows' first day is read again."""
        if self.feeds is None and self.k > 1:
            self.rows, self.k = self.rows.iloc[self.k - 1:].reset_index(drop=True), 1

    def not_ready(self):
        strategy = self.inst.parts["strategy"]
        if copy.deepcopy(strategy).is_ready():
            return None
        return (f"{self.strategy.name} on {self.coin}: not ready after {strategy.data_buffer.size} warm-up bars "
                f"(required {self.inst.required_bars})")

    def stop(self):
        self.inst.stop()


def _compute(job):
    """Pass 1 of a parallel start (backtest and mock only): one instance through its whole start, in a worker
    process. It decides exactly as when fed hour by hour (the same rows, in the same order); what it returns is each
    decision's hour (the end of the candle that closed its bar), the coins its record holds and its value then, and
    its state after the stop."""
    import os
    os.chdir(BOT)                    # build_book reads config.json from the bot's folder
    logging.getLogger("trading_bot").setLevel(logging.ERROR)
    slot, cutoff = job
    fed = Fed(slot, cutoff)
    fed.advance(cutoff)
    why = fed.not_ready()
    if why:
        return {"refused": why}
    decisions, ends = [], slot.rows["_end"]
    for i in range(fed.k, len(slot.rows)):
        fed.advance(ends.iat[i])
        if fed.inst.decided:
            decisions.append((ends.iat[i], fed.units, fed.value))
    fed.stop()
    return {"decisions": decisions, "final": (fed.units, fed.value)}


class Replayed:
    """Pass 2 of a parallel start: an instance's computed decisions, read back hour by hour as Fed would give them."""

    def __init__(self, slot, result):
        self.strategy, self.coin, self.rows, self.k = slot.strategy, slot.coin, slot.rows, 0
        self.decisions, self.final, self.d = result["decisions"], result["final"], 0
        self.units, self.value = 0.0, RECORD_START

    def advance(self, h):
        while self.d < len(self.decisions) and self.decisions[self.d][0] <= h:
            _, self.units, self.value = self.decisions[self.d]
            self.d += 1
        n = int(self.rows["_end"].searchsorted(h, side="right"))
        if n <= self.k:
            return None
        self.k = n
        return self.rows.iloc[n - 1]

    def stop(self):
        self.units, self.value = self.final


class Start:
    """One start of the portfolio: instances warmed, then the hourly cycle until the end, then the stop.

    run(workers=1): every instance fed hour by hour inside the cycle (the shape live uses).
    run(workers>1), backtest and mock only: pass 1 computes every instance through the whole start in parallel worker
    processes (an instance never reads the account, so its decisions do not depend on the cycle); pass 2 runs the
    same cycle on their decisions. The two give the same files (live_preparation/02_build.md, the proof)."""

    def __init__(self, portfolio, account, steps, session_dir, cutoff, candles, bars, safety=None, min_order_value=0.0):
        """`candles(coin, interval, fetch_interval, start_day)`: the completed candles of the coin from that day to
        the start's end (backtest: the research's files; mock: the exchange's, fetched at the start).
        `min_order_value`: an order worth less is not filled (mock: Kraken's, as live; backtest: none; the operator,
        2026-12-18, on the design session's recommendation: live_preparation/02_execution.md)."""
        from strategies.main_strategy import AdvancedStrategy
        self.p, self.account, self.steps, self.dir = portfolio, account, steps, Path(session_dir)
        self.cutoff, self.bars = pd.Timestamp(cutoff), bars
        self.safety, self.tripped, self.min_order_value = safety, None, min_order_value
        self.dir.mkdir(parents=True, exist_ok=True)
        self.slots, self.instances = [], []
        self.marks, self.mark_time, self.scales = {}, {}, {}
        required = {s.name: AdvancedStrategy(config_path=str(s.config)).required_bars for s in self.p.strategies}
        refusals, cache = [], {}
        for s in self.p.strategies:
            reads = reads_other_coins(s)
            for c in self.p.coins:
                fetch = s.interval if bars == "own" else 3600
                key = (c, s.interval, fetch, warmup_start(self.cutoff, required[s.name], s.interval))
                try:
                    if cache.get(key) is None:     # not read yet, or read as another coin's and missing: asked again
                        cache[key] = candles(c, s.interval, fetch, key[3])
                except Exception as e:   # a missing file or coverage: listed, the run refused below
                    refusals.append(f"{s.name} on {c}: {e}")
                    continue
                feeds = None
                if reads:                # the other coins' rows over the slot's candles, from those coins' own candles
                    def rows_of(m, iv=s.interval, fetch=fetch, day=key[3]):
                        k = (m, iv, fetch, day)
                        if k not in cache:
                            try:
                                cache[k] = candles(m, iv, fetch, day)
                            except Exception:   # a coin of the list with no candles then: it has no values
                                cache[k] = None
                        return cache[k]
                    feeds = other_coins_rows(c, list(self.p.coins), s.interval, rows_of, key[3],
                                             cache[key]["_end"].iloc[-1])
                self.slots.append(Slot(s, c, fetch, self.dir / "records" / s.name / c, cache[key], feeds,
                                       list(self.p.coins)))
        if refusals:
            raise RunRefused("data missing:\n  " + "\n  ".join(refusals))
        self.required = {f"{sl.strategy.name}/{sl.coin}": required[sl.strategy.name] for sl in self.slots}

    def _feed_until(self, h):
        for u in self.instances:
            last = u.advance(h)
            if last is not None and (self.mark_time.get(u.coin) is None or last["_end"] > self.mark_time[u.coin]):
                self.mark_time[u.coin], self.marks[u.coin] = last["_end"], float(last["close"])

    @property
    def last_hour(self):
        return max(sl.rows["_end"].iloc[-1] for sl in self.slots)

    # the cycle -------------------------------------------------------------------------------------------------
    def set_scales(self, h):
        total = self.account.total(self.marks)
        for inst in self.instances:
            self.scales[id(inst)] = pf.scale(inst.strategy.weight, total, self.p.n_coins, inst.value, self.p.multiplier(inst.coin))
            self._write("scales.csv", ["hour", "total", "strategy", "coin", "record_value", "scale"],
                        [h, total, inst.strategy.name, inst.coin, inst.value, self.scales[id(inst)]])

    def trade(self, h):
        targets = {c: pf.target((self.scales[id(i)], i.units) for i in self.instances if i.coin == c)
                   for c in self.p.coins if c in self.marks}
        total = self.account.total(self.marks)
        targets, leverage, factor = pf.cap(targets, self.marks, total, self.p.max_leverage)
        if factor != 1.0:                         # the cap acted (topic 70)
            self._write("cap.csv", ["hour", "total", "leverage_before", "max_leverage", "factor"],
                        [h, total, leverage, self.p.max_leverage, factor])
        for c, tgt in targets.items():
            before = self.account.position(c)
            qty = pf.order(tgt, before, self.steps[c], self.marks[c], self.min_order_value)
            fill = self.account.fill(c, qty, self.marks[c]) if qty else {"price": "", "fee": ""}
            self._write("coins.csv", ["hour", "coin", "target", "position_before", "order", "price", "fee",
                                      "gap_left"],
                        [h, c, tgt, before, qty, fill["price"], fill["fee"], tgt - self.account.position(c)])
        total = self.account.total(self.marks)
        self._write("account.csv", ["hour", "total"], [h, total])
        return total

    def run(self, workers=1):
        if workers > 1:
            import multiprocessing
            from concurrent.futures import ProcessPoolExecutor
            with ProcessPoolExecutor(max_workers=workers, mp_context=multiprocessing.get_context("fork")) as pool:
                results = list(pool.map(_compute, [(sl, self.cutoff) for sl in self.slots]))
            refused = [r["refused"] for r in results if "refused" in r]
            if refused:
                raise RunRefused("not warmed:\n  " + "\n  ".join(refused))
            self.instances = [Replayed(sl, r) for sl, r in zip(self.slots, results)]
            self._feed_until(self.cutoff)
        else:
            self.instances = [Fed(sl, self.cutoff) for sl in self.slots]
            self._feed_until(self.cutoff)               # warm-up: every candle that ended by the cut-off
            refused = [w for w in (u.not_ready() for u in self.instances) if w]
            if refused:
                raise RunRefused("not warmed:\n  " + "\n  ".join(refused))
        self.set_scales(self.cutoff)
        h, end = self.cutoff + HOUR, self.last_hour
        while h <= end:
            self._feed_until(h)
            if h.hour == 0:
                self.set_scales(h)
            total = self.trade(h)
            if self.safety is not None and self.safety.check(h, total):
                self.tripped, end = h, h         # the safety stop: the run ends at this hour
                break
            h += HOUR
        for inst in self.instances:          # the stop: every record closes; the account follows
            inst.stop()
        self.trade(end)

    def _write(self, name, header, row):
        path = self.dir / name
        new = not path.exists()
        with open(path, "a", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh)
            if new:
                w.writerow(header)
            w.writerow(row)


# ---- the run -------------------------------------------------------------------------------------------------------
def _commit():
    r = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True, cwd=BOT)
    return r.stdout.strip()


def prepare(portfolio_json, name, root=LIVE_RUNS):
    """The run folder with its copies of the portfolio and its strategy configs (02_portfolio_config.md). A backtest
    run is made once: an existing name is refused."""
    p = pf.load(portfolio_json)
    run_dir = Path(root) / name
    if run_dir.exists():
        raise RunRefused(f"run {name!r} exists: give a new name")
    run_dir.mkdir(parents=True)
    shutil.copyfile(portfolio_json, run_dir / "portfolio.json")
    for s in p.strategies:                      # each config at the same place relative to portfolio.json
        dest = run_dir / s.config.resolve().relative_to(p.folder.resolve())
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(s.config, dest)
    return run_dir, pf.load(run_dir / "portfolio.json")


def run_backtest_mode(portfolio_json, name, bars, period, windows, start_value, steps, root=LIVE_RUNS,
                      windows_file=WINDOWS_FILE, workers=1):
    if bars not in ("own", "1h"):
        raise RunRefused(f"bars {bars!r}: own or 1h")
    plan = starts(period, research_windows(windows, windows_file))
    run_dir, p = prepare(portfolio_json, name, root)
    missing = [c for c in p.coins if c not in steps]
    if missing:
        raise RunRefused(f"no exchange step for {missing}")
    if p.price_series is not None:              # the portfolio's own series; absent: the setting PRICE_SERIES, spot by default
        price_series.use(p.price_series)
    account = SimulatedAccount(start_value, p.coins)
    safety = SafetyStop(run_dir, p.stop_fall) if p.stop_fall else None
    summary, tripped = [], None
    for n, (label, start, end) in enumerate(plan, 1):
        session = run_dir / f"session_{n:02d}"
        st = Start(p, account, steps, session, pd.Timestamp(start),
                   lambda c, iv, fetch, day, end=end: read_candles(c, iv, fetch, day, end), bars, safety)
        info = {"mode": "backtest", "bars": bars, "period": period, "window": label, "commit": _commit(),
                "started_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
                "total_at_start": account.total(st.marks),
                "instances": len(st.slots), "steps": {c: steps[c] for c in p.coins},
                "warm_up_bars": {k: 2 * v for k, v in st.required.items()}, **p.sizing_record()}
        (session / "session.json").write_text(json.dumps(info, indent=1) + "\n", encoding="utf-8")
        st.run(workers)
        total = account.total(st.marks)
        summary.append(f"| {label} | session_{n:02d} | {len(st.instances)} | {total:.2f} |")
        logger.warning(f"PORTFOLIO {label}: {len(st.instances)} instances, total {total:.2f}")
        if st.tripped is not None:
            tripped = st.tripped
            break
    (run_dir / "summary.md").write_text(
        f"# Portfolio run {name} (mode backtest)\n\n- Portfolio: {len(p.strategies)} strategies on {p.n_coins} coins; {p.sizing_line()}\n"
        f"- Bars: {bars}; period: {period} ({windows}); start value: {start_value}\n\n"
        "| Start | Session | Instances | Total at its end |\n|---|---|---|---|\n" + "\n".join(summary) + "\n"
        + _stopped_line(tripped), encoding="utf-8")
    return run_dir


def _stopped_line(tripped):
    return "" if tripped is None else (f"\n- **Stopped by the safety stop** at {tripped} (`stopped.json`): every "
                                       "position closed; the run cannot be restarted\n")


def _with_end(rows, fetch_interval):
    rows = rows.sort_values("timestamp").reset_index(drop=True)
    rows["_end"] = pd.to_datetime(rows["timestamp"]) + datetime.timedelta(seconds=fetch_interval)
    return rows


def run_mock_mode(portfolio_json, name, days, start_value, steps, exchange, now=None, root=LIVE_RUNS, workers=1,
                  spot=None):
    """Mode `mock` (02_mock_mode.md): the last `days` completed days before `now`; every coin's completed hourly
    candles fetched once through the live source (live/candles.py) from the earliest warm-up start,
    recorded in candles/<COIN>.csv, then served hour by hour on a simulated clock; a simulated account."""
    from live import candles as series, kraken
    from strategies.main_strategy import AdvancedStrategy
    now = pd.Timestamp(now if now is not None else kraken.utc_now())
    end = now.floor("D")
    cutoff = end - datetime.timedelta(days=int(days))
    run_dir, p = prepare(portfolio_json, name, root)
    missing = [c for c in p.coins if c not in steps]
    if missing:
        raise RunRefused(f"no exchange step for {missing}")
    session = run_dir / "session_01"
    (session / "candles").mkdir(parents=True)
    first_day = min(warmup_start(cutoff, AdvancedStrategy(config_path=str(s.config)).required_bars, s.interval)
                    for s in p.strategies)
    source, hourly = series.source(p, exchange, spot, Path(portfolio_json).parent), {}
    for c in p.coins:
        rows = source.history(c, pd.Timestamp(first_day), end)
        rows.to_csv(session / "candles" / f"{c}.csv", index=False, date_format="%Y-%m-%d %H:%M:%S")
        hourly[c] = rows

    def candles(c, interval, fetch, day):
        rows = hourly[c][hourly[c]["timestamp"] >= pd.Timestamp(day)]
        if rows.empty:
            raise RunRefused(f"{c}: no candles from the exchange from {day}")
        return _with_end(rows.copy(), fetch)

    account = SimulatedAccount(start_value, p.coins)
    st = Start(p, account, steps, session, cutoff, candles, "1h",
               SafetyStop(run_dir, p.stop_fall) if p.stop_fall else None, min_order_value=kraken.MIN_ORDER_VALUE)
    info = {"mode": "mock", "window": f"last {int(days)} days", "days": int(days), "cutoff": str(cutoff), "end": str(end), "commit": _commit(),
            "started_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
            "total_at_start": float(start_value), "instances": len(st.slots), "steps": {c: steps[c] for c in p.coins},
            "warm_up_bars": {k: 2 * v for k, v in st.required.items()}, **p.sizing_record()}
    (session / "session.json").write_text(json.dumps(info, indent=1) + "\n", encoding="utf-8")
    st.run(workers)
    total = account.total(st.marks)
    (run_dir / "summary.md").write_text(
        f"# Portfolio run {name} (mode mock)\n\n- Portfolio: {len(p.strategies)} strategies on {p.n_coins} coins; {p.sizing_line()}\n"
        f"- Period: the last {days} completed days; start value: {start_value}\n- Instances: {len(st.instances)}\n"
        f"- Total at the end: {total:.2f}\n" + _stopped_line(st.tripped), encoding="utf-8")
    return run_dir
