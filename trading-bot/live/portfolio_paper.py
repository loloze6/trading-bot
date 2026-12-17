"""Modes `paper` (live_preparation/02_paper_mode.md) and `live` (03_live_mode.md): the portfolio on the real clock, the
exchange's candles fetched every hour, the real account read; in `paper` the orders are computed and recorded, NOT
sent; `live` is the same code plus one step: each order is sent to Kraken and its fill recorded (`fills.csv`).

    python main.py run_portfolio --portfolio PORTFOLIO_JSON --run NAME --mode paper
    python main.py run_portfolio --portfolio PORTFOLIO_JSON --run NAME --mode live --orders on

At launch: the run folder (its copies of the portfolio, a new session per start: 02_stop_restart.md); each coin's
hourly history fetched once from the exchange; every instance warmed with exactly its warm-up and starting at the bar
of its size forming at launch (02_warm_up.md); a run with any instance not warmed is refused. Then one cycle per hour
(02_clock.md): a few seconds after the hour, each coin's candles completed since the last one fed (one retry if the
last hour's is missing), the instances whose bar closed decide on their records, at 00:00 the real account's total is
read and the scales set, each coin's order computed against the real account's position and recorded, the summary
rewritten. At a stop (Ctrl+C, or SIGTERM: a host's stop) the records close and the closing orders are recorded
(02_stop_restart.md). The safety stop (03_safety_stop.md), when the portfolio gives `stop_fall`: checked every hour on
the account's total; when it trips, the same stop, and the run is marked stopped (a restart is refused). One process
per run: a lock in the run folder (03_operations.md, case 14; live/safety.py).

Everything that touches the outside world is passed in (exchange, account reader, clock, sleep), so a test replays
recorded candles on a simulated clock; live, they are Kraken, the real account, the wall clock.

Why this cannot leak: only candles whose whole hour has passed at the clock's time are fetched; a bar is decided once
all of it is in; the account is read after the decisions.
"""
from __future__ import annotations

import csv
import datetime
import json
import logging
import shutil
from pathlib import Path

import pandas as pd

from live import kraken, portfolio as pf, safety
from live.portfolio_run import (LIVE_RUNS, RunRefused, Fed, Slot, _commit, _with_end, market_coins, market_rows,
                               reads_market, warmup_start)

HOUR = datetime.timedelta(hours=1)
FIRST_TRY = datetime.timedelta(seconds=3)     # Kraken publishes an hour's candle within 2 s (live/validation)
RETRY = 5                                     # seconds before the one retry
logger = logging.getLogger("trading_bot")


def prepare_run(portfolio_json, name, root=LIVE_RUNS):
    """The run folder: created with its copies at the first start; read back at a restart, refused if the given
    portfolio differs from the copy (02_portfolio_config.md)."""
    run_dir = Path(root) / name
    given = pf.load(portfolio_json)
    if run_dir.exists():
        safety.refuse_if_stopped(run_dir)
        copy = pf.load(run_dir / "portfolio.json")
        same = Path(portfolio_json).read_bytes() == (run_dir / "portfolio.json").read_bytes() and all(
            a.config.read_bytes() == b.config.read_bytes() for a, b in zip(given.strategies, copy.strategies))
        if not same:
            raise RunRefused(f"run {name!r} exists with another portfolio: give a new name")
        return run_dir, copy
    run_dir.mkdir(parents=True)
    shutil.copyfile(portfolio_json, run_dir / "portfolio.json")
    for s in given.strategies:
        dest = run_dir / s.config.resolve().relative_to(given.folder.resolve())
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(s.config, dest)
    return run_dir, pf.load(run_dir / "portfolio.json")


class PaperRun:
    def __init__(self, portfolio_json, name, exchange, read_account, steps, clock=kraken.utc_now,
                 sleep=None, root=LIVE_RUNS, send=None):
        """`send(coin, qty)`: None in `paper` (nothing sent); in `live`, sends a market order and returns its fill
        (kraken.send_market_order: filled quantity, average price, fee, order id, or the refusal's reason)."""
        import time
        self.ex, self.read_account, self.steps, self.send = exchange, read_account, steps, send
        self.mode = "live" if send is not None else "paper"
        self.unfilled = {}                    # live: per coin, the hours in a row with an order not fully filled
        self.clock, self.sleep = clock, sleep or time.sleep
        self.run_dir, self.p = prepare_run(portfolio_json, name, root)
        missing = [c for c in self.p.coins if c not in steps]
        if missing:
            raise RunRefused(f"no exchange step for {missing}")
        n = 1 + len(list(self.run_dir.glob("session_*")))
        self.dir = self.run_dir / f"session_{n:02d}"
        self.marks, self.mark_time, self.scales = {}, {}, {}
        self.cycles, self.stopped, self.tripped = 0, False, None
        self.safety = safety.SafetyStop(self.run_dir, self.p.stop_fall) if self.p.stop_fall else None

    # ---- launch ---------------------------------------------------------------------------------------------------
    def launch(self):
        from strategies.main_strategy import AdvancedStrategy
        now = pd.Timestamp(self.clock())
        self.launched = now
        self.cutoffs = {s.name: now.floor(f"{s.interval}s") for s in self.p.strategies}
        required = {s.name: AdvancedStrategy(config_path=str(s.config)).required_bars for s in self.p.strategies}
        first_day = min(warmup_start(self.cutoffs[s.name], required[s.name], s.interval) for s in self.p.strategies)
        (self.dir / "candles").mkdir(parents=True)
        reads = {s.name: reads_market(s) for s in self.p.strategies}
        # the market's other coins, fetched and recorded like the traded ones, only when a strategy reads the market
        self.extra = [m for m in market_coins() if m not in self.p.coins] if any(reads.values()) else []
        hourly = {c: self._fetch(c, pd.Timestamp(first_day), now) for c in list(self.p.coins) + self.extra}
        self.extra_rows = {m: _with_end(hourly[m].copy(), 3600) for m in self.extra}
        self.instances, refusals = [], []
        for s in self.p.strategies:
            day = pd.Timestamp(warmup_start(self.cutoffs[s.name], required[s.name], s.interval))
            for c in self.p.coins:
                rows = hourly[c][hourly[c]["timestamp"] >= day]
                if rows.empty:
                    refusals.append(f"{s.name} on {c}: no candles from the exchange from {day.date()}")
                    continue
                feeds = None
                own = _with_end(rows.copy(), 3600)
                if reads[s.name]:     # up to the end of the coin's own last candle, as in each cycle
                    feeds = self._market(c, s.interval, hourly, day, min(now, own["_end"].iloc[-1]))
                slot = Slot(s, c, 3600, self.dir / "records" / s.name / c, own, feeds)
                self.instances.append(Fed(slot, self.cutoffs[s.name]))
        if refusals:
            raise RunRefused("data missing:\n  " + "\n  ".join(refusals))
        self._feed(now)
        refusals = [w for w in (u.not_ready() for u in self.instances) if w]
        if refusals:
            raise RunRefused("not warmed:\n  " + "\n  ".join(refusals))
        info = {"mode": self.mode, "launched_utc": str(now), "commit": _commit(),
                "cutoffs": {s.bar: str(self.cutoffs[s.name]) for s in self.p.strategies},
                "instances": len(self.instances), "steps": {c: self.steps[c] for c in self.p.coins},
                "warm_up_bars": {f"{s.name}/{c}": 2 * required[s.name] for s in self.p.strategies for c in self.p.coins},
                **self.p.sizing_record()}
        (self.dir / "session.json").write_text(json.dumps(info, indent=1) + "\n", encoding="utf-8")
        account = self.read_account()
        self._set_scales(now, account["total"])           # at once, not waiting for 00:00 (02_stop_restart.md)
        self._summary(account)
        logger.warning(f"PAPER launched: {len(self.instances)} instances, first cycle at {now.ceil('h')}")

    def _market(self, coin, interval, rows, start, h):
        """The market's rows for `coin` at `interval` from start's bar, for the bars that have ended by `h` only
        (portfolio_run.market_rows, on the candles fetched so far: `rows`, coin -> its hourly candles)."""
        new = market_rows(coin, interval, lambda m: rows.get(m), start, h)
        return new[new["timestamp"] + datetime.timedelta(seconds=interval) <= h].reset_index(drop=True)

    def _fetch(self, coin, since, now):
        rows = kraken.fetch_completed_candles(self.ex, coin, 3600, since, now)
        path = self.dir / "candles" / f"{coin}.csv"
        rows.to_csv(path, mode="a", header=not path.exists(), index=False, date_format="%Y-%m-%d %H:%M:%S")
        return rows

    def _feed(self, h):
        for u in self.instances:
            last = u.advance(h)
            if last is not None and (self.mark_time.get(u.coin) is None or last["_end"] > self.mark_time[u.coin]):
                self.mark_time[u.coin], self.marks[u.coin] = last["_end"], float(last["close"])

    # ---- the hourly cycle -----------------------------------------------------------------------------------------
    def cycle(self, h):
        """One cycle for the hour that ended at `h`."""
        for c in list(self.p.coins) + self.extra:
            last = self.mark_time.get(c) if c in self.p.coins else (
                self.extra_rows[c]["_end"].iloc[-1] if len(self.extra_rows[c]) else None)
            since = last if last is not None else h - HOUR
            rows = self._fetch(c, since, pd.Timestamp(self.clock()))
            if rows.empty or rows["timestamp"].iloc[-1] + HOUR < h:          # the last hour's candle not there yet
                self.sleep(RETRY)
                more = self._fetch(c, since if rows.empty else rows["timestamp"].iloc[-1] + HOUR,
                                   pd.Timestamp(self.clock()))
                rows = pd.concat([rows, more]) if not more.empty else rows
            if not rows.empty:
                new = _with_end(rows.copy(), 3600)
                if c in self.extra:
                    old = self.extra_rows[c]
                    self.extra_rows[c] = new if old.empty else pd.concat(
                        [old, new[new["_end"] > old["_end"].iloc[-1]]], ignore_index=True)
                for u in self.instances:
                    if u.coin == c:
                        u.rows = pd.concat([u.rows, new[new["_end"] > u.rows["_end"].iloc[-1]]], ignore_index=True)
        self._extend_market(h)
        self._feed(h)
        account = self.read_account()
        if h.hour == 0:
            self._set_scales(h, account["total"])
        self._orders(h, account)
        if self.safety is not None and self.safety.check(h, account["total"]):
            self.tripped = h                      # the run loop stops after this cycle (03_safety_stop.md)
        self.cycles += 1
        self._summary(account, h)

    def _extend_market(self, h):
        """Each market-reading instance's market rows, extended with the bars that have ended by `h` and by the end of
        the instance's own last candle (a bar whose own last hour is still missing gets its row when that candle comes,
        as the instance decides it then), computed on the candles fetched so far. A market coin whose candles are late
        counts with its bar as known at `h` (closed at its last candle in), as an hour without a trade is read: live
        cannot tell the two apart; the paper proof's replay, on every recorded candle, shows such a late candle."""
        readers = [u for u in self.instances if u.feeds is not None]
        if not readers:
            return
        rows = dict(self.extra_rows)
        for u in self.instances:
            rows.setdefault(u.coin, u.rows)
        for u in readers:
            iv = u.strategy.interval
            start = u.feeds["timestamp"].iloc[-1] + datetime.timedelta(seconds=iv) if len(u.feeds) else u.rows[
                "timestamp"].iloc[0]
            new = self._market(u.coin, iv, rows, start, min(h, u.rows["_end"].iloc[-1]))
            if len(u.feeds):
                new = new[new["timestamp"] > u.feeds["timestamp"].iloc[-1]]
            if len(new):
                u.feeds = pd.concat([u.feeds, new], ignore_index=True)

    def _set_scales(self, h, total):
        for u in self.instances:
            self.scales[id(u)] = pf.scale(u.strategy.weight, total, self.p.n_coins, u.value, self.p.multiplier(u.coin))
            self._write("scales.csv", ["hour", "total", "strategy", "coin", "record_value", "scale"],
                        [h, total, u.strategy.name, u.coin, u.value, self.scales[id(u)]])

    def _orders(self, h, account):
        decided = pd.Timestamp(self.clock())
        self.last_orders = {}
        targets = {c: pf.target((self.scales[id(u)], u.units) for u in self.instances if u.coin == c) for c in self.p.coins}
        targets, leverage, factor = pf.cap(targets, self.marks, account["total"], self.p.max_leverage)
        if factor != 1.0:                         # the cap acted (topic 70)
            self._write("cap.csv", ["hour", "decided_utc", "total", "leverage_before", "max_leverage", "factor"],
                        [h, decided, account["total"], leverage, self.p.max_leverage, factor])
        for c, tgt in targets.items():
            pos = account["positions"].get(c, 0.0)
            qty = pf.order(tgt, pos, self.steps[c])
            self.last_orders[c] = (tgt, pos, qty)
            sent = self.send is not None and qty != 0
            self._write("coins.csv", ["hour", "decided_utc", "coin", "target", "position", "order", "mark", "sent"],
                        [h, decided, c, tgt, pos, qty, self.marks.get(c, ""), sent])
            if sent:
                self._fill(h, c, qty)
        self._write("account.csv", ["hour", "decided_utc", "total"], [h, decided, account["total"]])

    def _fill(self, h, coin, qty):
        """`live`: send the order, record what Kraken did; an order refused or partly filled needs no special case
        (the next hour orders the rest), it is counted (`summary.md`) so a coin that keeps failing is seen."""
        try:
            fill = self.send(coin, qty)
        except Exception as e:                    # a refusal: recorded; the next hour orders the difference again
            fill = {"filled": 0.0, "price": "", "fee": "", "order_id": "", "error": f"{type(e).__name__}: {e}"}
        whole = abs(float(fill.get("filled") or 0.0) - abs(qty)) < 1e-12 and not fill.get("error")
        self.unfilled[coin] = 0 if whole else self.unfilled.get(coin, 0) + 1
        self._write("fills.csv", ["hour", "sent_utc", "coin", "order", "filled", "price", "fee", "order_id", "error"],
                    [h, pd.Timestamp(self.clock()), coin, qty, fill.get("filled"), fill.get("price"), fill.get("fee"),
                     fill.get("order_id"), fill.get("error", "")])

    def run(self, max_cycles=None):
        """Launch, then a cycle a few seconds after each hour until Ctrl+C or SIGTERM, the safety stop (or max_cycles,
        for tests); then the stop. One process per run (the lock)."""
        safety.stop_on_sigterm()
        with safety.RunLock(self.run_dir):
            self._run(max_cycles)

    def _run(self, max_cycles):
        self.launch()
        try:
            while self.tripped is None and (max_cycles is None or self.cycles < max_cycles):
                h = pd.Timestamp(self.clock()).floor("h") + HOUR
                wait = (h + FIRST_TRY - pd.Timestamp(self.clock())).total_seconds()
                if wait > 0:
                    self.sleep(wait)
                try:
                    self.cycle(h)
                except Exception as e:            # a failed cycle: recorded; the next hour catches up (02_execution.md)
                    logger.error(f"PAPER cycle {h} failed: {e}", exc_info=True)
        except KeyboardInterrupt:
            logger.warning("stop requested")
        finally:
            self.stop()

    def stop(self):
        """Every record closes; the closing orders are computed and recorded (`paper`) or sent (`live`)
        (02_stop_restart.md)."""
        for u in self.instances:
            u.stop()
        account = self.read_account()
        self._orders(pd.Timestamp(self.clock()), account)
        self.stopped = True
        self._summary(account)

    # ---- records ---------------------------------------------------------------------------------------------------
    def _write(self, name, header, row):
        path = self.dir / name
        new = not path.exists()
        with open(path, "a", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh)
            if new:
                w.writerow(header)
            w.writerow(row)

    def _summary(self, account, h=None):
        sent = "sent" if self.mode == "live" else "not sent"
        title = "Live run" if self.mode == "live" else "Paper run"
        lines = [f"# {title} {self.run_dir.name} (orders computed, {sent})", "",
                 f"- Portfolio: {len(self.p.strategies)} strategies on {self.p.n_coins} coins; {self.p.sizing_line()}; "
                 f"{len(self.instances)} instances",
                 f"- Session: {self.dir.name}, launched {self.launched} UTC",
                 f"- Cycles: {self.cycles}; last hour: {h}",
                 f"- Account total (read from the exchange): {account['total']:.2f}"]
        if getattr(self, "last_orders", None):
            lines += ["", f"| Coin | Target | Position | Order ({sent}) |", "|---|---|---|---|"]
            lines += [f"| {c} | {t:.6g} | {p:.6g} | {q:.6g} |" for c, (t, p, q) in self.last_orders.items()]
        failing = {c: n for c, n in self.unfilled.items() if n}
        if failing:
            lines.append("\n- **Orders not fully filled, hours in a row:** "
                         + ", ".join(f"{c} {n}" for c, n in sorted(failing.items())) + " (`fills.csv`)")
        closing = "sent" if self.mode == "live" else "recorded, not sent"
        if self.tripped is not None:
            lines.append(f"\n- **Stopped by the safety stop** at {self.tripped} (`stopped.json`): the records closed, the "
                         f"closing orders {closing}; the run cannot be restarted")
        elif self.stopped:
            lines.append(f"\n- Stopped: the records closed; the closing orders {closing}")
        (self.run_dir / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def start(portfolio_json, name):
    """The real paper run: Kraken Futures, the account read with the key in the environment (never in git)."""
    if not kraken.keys_present():
        raise RunRefused(f"paper reads the real account: set {kraken.KEY_VAR} and {kraken.SECRET_VAR} (read only)")
    ex = kraken.make_exchange("real")
    p = pf.load(portfolio_json)
    steps = kraken.instrument_steps(p.coins, ex)
    run = PaperRun(portfolio_json, name, ex, lambda: kraken.account(ex, p.coins), steps)
    run.run()
    return run.run_dir


def start_live(portfolio_json, name):
    """The live run (03_live_mode.md): the same as `paper`, each order sent to Kraken Futures with the trading key in
    the environment (never in git). The command's `--orders on` is checked by main.py before this is called."""
    if not kraken.keys_present():
        raise RunRefused(f"live trades the real account: set {kraken.KEY_VAR} and {kraken.SECRET_VAR} (a trading key, "
                         "no withdrawal)")
    ex = kraken.make_exchange("real")
    p = pf.load(portfolio_json)
    steps = kraken.instrument_steps(p.coins, ex)
    run = PaperRun(portfolio_json, name, ex, lambda: kraken.account(ex, p.coins), steps,
                   send=lambda coin, qty: kraken.send_market_order(ex, coin, qty))
    run.run()
    return run.run_dir
