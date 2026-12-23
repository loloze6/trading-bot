"""One instance: one strategy on one coin, deciding on its own record exactly as its backtest does
(live_preparation/02_warm_up.md, 02_target_per_coin.md).

An instance is the backtest's own pieces, built by build_book below (the strategy on its config, the
decision code TradingBot, the simulated account MockPortfolioInfo with Kraken futures costs, the band, the gap rule,
the bar builder): nothing is rewritten. Its record is that simulated account. It is fed completed candles of its
coin (at its own bar size, or hourly candles it builds its bar from) through the same path as the live mode
(DataManager.ingest_completed_rows); bars before its cut-off only warm it up; from its cut-off it decides.

What the portfolio reads from it after each of its decided bars: the coins its record holds (its allocation x its
value / the bar's close: constant until its next trade) and its record's value.

A strategy that reads the other coins of its run's list (data/other_coins.py; the list: the portfolio's coins) is
also given, before each bar it decides, that bar's row of the other coins' candles, built by the run from the
completed candles it already fetched for its coins (live/portfolio_run.py, other_coins_rows) and attached by its
DataManager through the backtest's feed transform and causality guard, one registered column per other coin and field,
as BacktestEngine.load_data registers them.

Why this cannot leak: it is fed only candles whose whole period has passed; a bar is decided once all of it is in; a
row of the other coins is pushed only once its bar has ended.
"""
from __future__ import annotations

import logging
import os
from pathlib import Path

import pandas as pd

from config.cost_model import resolve_cost_model
from config.settings import ConfigManager
from core.launcher import DEFAULT_INITIAL_BALANCE, build_risk_and_forecast_managers, default_gap_policy
from core.trading_bot import TradingBot
from data.data_manager import DataManager
from data.feed_registry import (BAR, FEED_AGG, FEED_DELAY_SECONDS, FEED_FAMILIES, FEED_FILL, FEED_REGISTRY,
                                FEED_SCOPE, FEED_WINDOW_SECONDS)
from data.other_coins import columns as other_columns, others
from execution.execution_handler import MockExecutionHandler
from execution.portfolio_info import MockPortfolioInfo, PortfolioStateTracker
from live.compact_states import CompactStates
from performance.metrics import EnhancedPerformanceTracker
from strategies.main_strategy import AdvancedStrategy

RECORD_START = DEFAULT_INITIAL_BALANCE   # 1000, as every research backtest starts (the same number, written the same way)
# The step-4 backtest's venue (Kraken, perpetual): its fee and slippage price each record.
VENUE = ("kraken", "futures")
logger = logging.getLogger("trading_bot")


def build_book(strategy_path, symbol, interval, fetch_interval, start_value, out_dir, mode):
    """The strategy and the local book, exactly as run_backtest builds them for the step-4 backtest: the same
    classes, costs, risk controls and gap rule. Used by every instance (mode 'live': candles fed
    as they complete)."""
    strategy = AdvancedStrategy(config_path=str(strategy_path), candle_interval_seconds=interval,
                                ignore_max_bars=None)
    risk_manager, forecast_manager, risk_gate = build_risk_and_forecast_managers(
        ConfigManager("config.json"), strategy.min_allocation_change_override, strategy.sizing)
    fee_bps, _ = resolve_cost_model(*VENUE)
    commission_rate = fee_bps / 10000
    performance_tracker = EnhancedPerformanceTracker(commission_rate, initial_capital=start_value,
                                                     log_file=str(Path(out_dir) / "local_trades.json"))
    portfolio_info = MockPortfolioInfo(initial_balance={"USDT": {"free": start_value, "locked": 0}},
                                       commission_rate=commission_rate)
    return dict(
        strategy=strategy,
        data_manager=DataManager(symbols=[symbol], interval_seconds=interval, mode=mode,
                                 fetch_interval_seconds=fetch_interval),
        execution_handler=MockExecutionHandler(performance_tracker=performance_tracker,
                                               portfolio_info=portfolio_info, exchange=VENUE[0],
                                               market_type=VENUE[1]),
        portfolio_info=portfolio_info,
        portfolio_state_tracker=PortfolioStateTracker(output_dir=str(out_dir)),
        forecast_manager=forecast_manager, risk_manager=risk_manager, performance_tracker=performance_tracker,
        risk_gate=risk_gate, gap_detection=True, gap_policy=default_gap_policy(interval),
    )


class NotReady(RuntimeError):
    """The instance is not ready at its cut-off (02_warm_up.md: the run refuses to start)."""


class Instance:
    def __init__(self, strategy, coin: str, fetch_interval: int, cutoff: pd.Timestamp, out_dir, coin_list=None):
        """`coin_list`: the run's list of coins (the portfolio's coins), read by a strategy reading the other coins."""
        self.strategy, self.coin, self.cutoff = strategy, coin, pd.Timestamp(cutoff)
        self.out_dir = Path(out_dir)
        self.out_dir.mkdir(parents=True, exist_ok=True)
        self.parts = build_book(strategy.config, coin, strategy.interval, fetch_interval, RECORD_START,
                                self.out_dir, mode="live")
        self.parts["portfolio_state_tracker"].states = CompactStates()     # the same rows, packed in memory
        self.data_manager = self.parts["data_manager"]
        self.bot = TradingBot(
            data_manager=self.data_manager, logger=logger, candle_interval_seconds=strategy.interval,
            test_mode=True, symbols=[coin], warmup_cutoff_timestamp=self.cutoff.to_pydatetime(),
            **{k: v for k, v in self.parts.items() if k != "data_manager"},
        )
        self.data_manager.candle_builder.candle_completion_callback = self._on_bar
        self.units, self.value, self.close, self.decided = 0.0, RECORD_START, None, False
        # The feeds its strategy reads (only the other coins are accepted live: live/portfolio.py), registered as
        # BacktestEngine.load_data registers them (in the registry's order; a family column by column); their rows
        # are pushed by the run (feed()).
        needed = self.parts["strategy"].required_feeds
        self.feeds = []
        for name in (n for n in FEED_REGISTRY if n in needed):
            if name in FEED_FAMILIES and coin_list is None:
                raise ValueError(f"{strategy.name} on {coin}: reads '{name}' and the instance was given no list of "
                                 "coins")
            window = FEED_WINDOW_SECONDS[name]
            for column in (other_columns(len(others(coin, coin_list))) if name in FEED_FAMILIES else [name]):
                self.data_manager.register_feed(
                    name=column, fetcher=None, window_seconds=strategy.interval if window == BAR else window,
                    agg=FEED_AGG[name], fill=FEED_FILL[name], delay_seconds=FEED_DELAY_SECONDS[name], required=True,
                    scope=FEED_SCOPE[name])
                self.feeds.append(column)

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

    def feed(self, rows: pd.DataFrame, feed_rows: pd.DataFrame = None) -> int:
        """Completed candles, in time order; the bars they close are decided inside. `feed_rows`: the rows of the
        feeds its strategy reads (timestamp = a bar's start, one column per registered feed: the other coins'
        columns) for the bars these candles close, pushed first, so a bar's values are there when it is decided."""
        self.decided = False
        if feed_rows is not None and len(feed_rows):
            for name in self.feeds:
                self.data_manager.push_feed_rows(name, feed_rows)
        return self.data_manager.ingest_completed_rows(self.coin, rows) if len(rows) else 0

    def stop(self):
        """Close the record's position at its last decided bar, as a backtest's end does (02_stop_restart.md)."""
        self.bot.stop()
        tracker = self.parts["portfolio_state_tracker"]
        if tracker.states and self.close:
            self._read(self.close)
        self.write()

    def write(self):
        """record.csv, written whole then renamed: a reader (the replay proof during a run) never sees half a file."""
        if self.parts["portfolio_state_tracker"].to_csv("record.csv.part"):
            os.replace(self.out_dir / "record.csv.part", self.out_dir / "record.csv")
