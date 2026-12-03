"""One instance: one strategy on one coin, deciding on its own record exactly as its backtest does
(live_preparation/02_warm_up.md, 02_target_per_coin.md).

An instance is the backtest's own pieces, built by live/runner.py's build_book (the strategy on its config, the
decision code TradingBot, the simulated account MockPortfolioInfo with Kraken futures costs, the band, the gap rule,
the bar builder): nothing is rewritten. Its record is that simulated account. It is fed completed candles of its
coin (at its own bar size, or hourly candles it builds its bar from) through the same path as the live mode
(DataManager.ingest_completed_rows); bars before its cut-off only warm it up; from its cut-off it decides.

What the portfolio reads from it after each of its decided bars: the coins its record holds (its allocation x its
value / the bar's close: constant until its next trade) and its record's value.

Why this cannot leak: it is fed only candles whose whole period has passed; a bar is decided once all of it is in.
"""
from __future__ import annotations

import logging
from pathlib import Path

import pandas as pd

from core.launcher import DEFAULT_INITIAL_BALANCE
from core.trading_bot import TradingBot
from live.runner import build_book

RECORD_START = DEFAULT_INITIAL_BALANCE   # 1000, as every research backtest starts (the same number, written the same way)
logger = logging.getLogger("trading_bot")


class NotReady(RuntimeError):
    """The instance is not ready at its cut-off (02_warm_up.md: the run refuses to start)."""


class Instance:
    def __init__(self, strategy, coin: str, fetch_interval: int, cutoff: pd.Timestamp, out_dir):
        self.strategy, self.coin, self.cutoff = strategy, coin, pd.Timestamp(cutoff)
        self.out_dir = Path(out_dir)
        self.out_dir.mkdir(parents=True, exist_ok=True)
        self.parts = build_book(strategy.config, coin, strategy.interval, fetch_interval, RECORD_START,
                                self.out_dir, mode="live")
        self.data_manager = self.parts["data_manager"]
        self.bot = TradingBot(
            data_manager=self.data_manager, logger=logger, candle_interval_seconds=strategy.interval,
            test_mode=True, symbols=[coin], warmup_cutoff_timestamp=self.cutoff.to_pydatetime(),
            **{k: v for k, v in self.parts.items() if k != "data_manager"},
        )
        self.data_manager.candle_builder.candle_completion_callback = self._on_bar
        self.units, self.value, self.close, self.decided = 0.0, RECORD_START, None, False

    @property
    def required_bars(self) -> int:
        return self.parts["strategy"].required_bars

    def _on_bar(self, symbol, candle):
        self.bot._process_symbol_candle_completion(symbol, candle)
        if pd.Timestamp(candle.start_time) < self.cutoff:
            return
        if self.bot.warmup_not_ready:
            raise NotReady(f"{self.strategy.name} on {self.coin}: {self.bot.warmup_not_ready}")
        self._read(candle.close)

    def _read(self, close):
        state = self.parts["portfolio_state_tracker"].states[-1]
        self.value = float(state["postRebalance_total_value"])
        self.close = float(close)
        self.units = float(state["postRebalance_current_allocation"]) * self.value / self.close
        self.decided = True

    def feed(self, rows: pd.DataFrame) -> int:
        """Completed candles, in time order; the bars they close are decided inside."""
        self.decided = False
        return self.data_manager.ingest_completed_rows(self.coin, rows) if len(rows) else 0

    def stop(self):
        """Close the record's position at its last decided bar, as a backtest's end does (02_stop_restart.md)."""
        self.bot.stop()
        tracker = self.parts["portfolio_state_tracker"]
        if tracker.states and self.close:
            self._read(self.close)
        self.write()

    def write(self):
        self.parts["portfolio_state_tracker"].to_csv("record.csv")
