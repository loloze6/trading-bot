import json
import os
import time
from typing import Any, Dict, List, Optional, Union, Tuple
from datetime import datetime

from performance.metrics import CompletedTrade, EnhancedPerformanceTracker
import pandas as pd
from core.trading_bot import TradingBot
from data.fetchers import CcxtFetcher
from data.fetchers import FundingRateFetcher, FearGreedFetcher
from data.feed_registry import (
    BAR, FEED_AGG, FEED_DELAY_SECONDS, FEED_FAMILIES, FEED_FILL, FEED_SCOPE, FEED_WINDOW_SECONDS,
    build_daily_funding_series, build_funding_accrual, funding_venue,
)
from data.data_manager import Candle


def _funding_by_accrual(exchange) -> bool:
    """True when the run's funding file is not Binance's 8-hour file: funding is then accrued per bar from the venue's
    own file (feed_registry.FundingAccrual), any bar size."""
    return funding_venue(exchange) != "binance"
from execution.portfolio_info import flatten_dict_columns
from reporting.run_artifact import (
    new_run_dir, write_manifest, write_bars_csv, write_trades_json,
    write_metrics_json, write_forecast_distribution,
    build_core, build_per_regime, build_forecast_bins, build_dynamic, build_regime_validity,
    build_bar_equity,
    _get_git_sha, run_git_sha,
)
"""
Backtesting Engine
=================
Engine for backtesting trading strategies against historical data.
"""


def _source_provenance_config(strategy, default_config_path):
    """Source the config that drives run identity (dir-hash + manifest.config_sha256).

    Prefer the dict the strategy parsed at construction (CUL-27: a mid-run rewrite of
    the file must not change what run identity certifies); fall back to the disk read
    by path for strategy-less engines (strategy=None, or a strategy without .config).
    """
    config = getattr(strategy, 'config', None)
    if config is None:
        config_path = getattr(strategy, '_config_path', None)
        if config_path is None:
            config_path = default_config_path
        with open(config_path) as f:
            config = json.load(f)
    return config


class FeedRequirementError(RuntimeError):
    """Raised by BacktestEngine.load_data when a strategy's required aux feed
    (AdvancedStrategy.required_feeds) is absent from extra_feeds at registration
    time -- see FORK_CHANGES.md / feed-dependency-safety-architecture.md.
    required_feeds is also (D-146) the set of feeds load_data registers when a
    strategy is attached: a feed outside it is not registered."""


def nan_forecast_block(bot):
    """CUL-274: the metrics.json "nan_forecast" block -- bars whose NaN forecast
    was held (no trade) -- or None when there were none, so the key is never
    written and metrics.json stays byte-identical."""
    nan_bars = getattr(bot, "nan_forecast_bars", {}) or {}
    if sum(nan_bars.values()) == 0:
        return None
    return {
        "policy": "hold",
        "bars": sum(nan_bars.values()),
        "bars_by_symbol": dict(nan_bars),
        "samples": list(getattr(bot, "nan_forecast_samples", [])),
    }


class BacktestEngine:
    def __init__(self,
                 data_manager =None,
                 strategy=None,
                 execution_handler=None,
                 logger=None,
                 portfolio_info=None,
                 portfolio_state_tracker=None,
                 forecast_manager=None,
                 risk_manager=None,
                 performance_tracker=None,
                 price_fetch_interval: int=60,
                 candle_interval_seconds: int = 300,
                 test_mode: bool = True,
                 symbols: List[str] = None,
                 initial_capital: float = 10000.0,
                 commission_rate: float = 0.001,
                 human_reports: bool = False,
                 warmup_cutoff_timestamp=None,
                 bar_equity: bool = False,
                 exchange: str = "binance",
                 drop_feeds: list[str] | None = None,
                 model_funding: bool = False,
                 risk_gate=None,
                 gap_detection: bool = False,
                 gap_policy: dict | None = None,
                 cost_model_provenance: dict | None = None,
                 coin_list: List[str] | None = None,
                 ):
        if symbols is None: symbols = ["BTCUSDT"]
        # 2026-12-18: the run's list of coins (common/run_coins.md: "the market of a run is the coins of the run's own
        # list"), given by the run's caller; read only by a feed family (data/feed_registry.py, FEED_FAMILIES: the
        # other coins of the list). None: the run has no list; a strategy reading a family is then refused at load.
        self.coin_list = None if coin_list is None else list(coin_list)
        self.feed_family_coins = {}   # family -> {k: coin}, for the manifest (which coin each column k is)
        self.feed_family_columns = {}  # family -> its registered columns
        # 2026-07-07: bars with timestamp < warmup_cutoff_timestamp still update the
        # strategy (see TradingBot._process_symbol_candle_completion) but never trade
        # or touch portfolio state -- used to silently warm up indicator history from
        # data fetched before the real scoring window (see launcher.run_backtest's
        # warmup_prefetch). Default None preserves exact prior behavior: every bar
        # trades, as before this parameter existed.
        self.warmup_cutoff_timestamp = warmup_cutoff_timestamp
        # 2026-07-31: off-by-default bar-level equity metrics (fix/metrics-bar-equity).
        # When True, _end_of_backtest adds a "bar_equity" block to metrics.json computed
        # from the full per-bar portfolio_states series instead of core's trade-exit
        # curve -- see performance/bar_equity.py and reporting/run_artifact.py::
        # build_bar_equity. Default False: build_bar_equity is never called, so
        # write_metrics_json never receives the key and metrics.json is byte-identical
        # to before this parameter existed (see tests/test_bar_equity_bit_identical.py).
        self.bar_equity = bar_equity
        # 2026-08-06: CCXT exchange id this backtest's price cache comes from
        # (fix/kraken-cache-engine-reachability). "binance" is the value
        # fetch_historical_data already applied when no exchange was passed, so
        # an engine built without it reads the same unqualified BTCUSDT_1h.csv
        # as before; "kraken" reaches the exchange-qualified kraken_*_1h.csv
        # caches (see CcxtFetcher.cache_key).
        self.exchange = exchange
        # 2026-08-11: campaign-tooling feed-drop provenance
        # (fix/feed-dependency-safety, Step 2). This engine never filters
        # FEED_REGISTRY itself -- core/launcher.py::run_backtest does that before
        # calling load_data -- self.drop_feeds is stored purely so
        # _end_of_backtest can attach a "feeds" provenance block (registered/
        # dropped/required) to the run's manifest.json. Default None: no block
        # is added, manifest.json stays byte-identical to before this parameter
        # existed.
        self.drop_feeds = drop_feeds
        self.data_manager = data_manager
        self.strategy = strategy 
        self.execution_handler = execution_handler
        self.logger = logger
        self.portfolio_info = portfolio_info
        self.portfolio_state_tracker = portfolio_state_tracker
        self.forecast_manager = forecast_manager
        self.risk_manager = risk_manager
        self.performance_tracker = performance_tracker
        self.price_fetch_interval = price_fetch_interval
        self.candle_interval_seconds = candle_interval_seconds
        # 2026-07-24: off-by-default perpetual-funding accrual wiring (design
        # 2026-07-24 §5). When True, simulate_on_loaded_data builds the daily-summed
        # funding COST series and threads it into TradingBot, whose per-bar hook then
        # accrues funding on the held position (see core/trading_bot.py::
        # _process_symbol_candle_completion and execution/portfolio_info.py::
        # apply_funding). Requires DAILY bars: the series sums each calendar day's
        # settlements, so on a sub-daily bar it would charge the whole day's funding on
        # every intraday bar AND charge settlements not yet occurred at the bar's
        # decision time (look-ahead) -- hence the guard below. Default False: no funding
        # series is built and the hook is never entered, so output is byte-identical to
        # before this parameter existed (see tests/test_model_funding_bit_identical.py).
        # 2026-12-17: on a venue whose funding file is not Binance's 8-hour file (Kraken: the hourly file of
        # FundingRateFetcher), funding is accrued per bar from the rates in force (feed_registry.FundingAccrual), so
        # any bar size is sound; the daily-bar rule below stays for the Binance file's daily-summed series.
        if model_funding and candle_interval_seconds != 86400 and not _funding_by_accrual(exchange):
            raise ValueError(
                "model_funding requires daily bars (candle_interval_seconds=86400); got "
                f"{candle_interval_seconds}. The daily-summed funding series would "
                "otherwise multiple-charge each intraday bar AND charge settlements not "
                "yet occurred at the bar's decision time (look-ahead). Pass "
                "interval_seconds=86400 or omit model_funding."
            )
        self.model_funding = model_funding
        # 2026-08-29: off-by-default portfolio risk gate (fix/risk-layer, PR-1).
        # None (default) -> no gate is threaded into TradingBot, no provenance fold,
        # no metrics.json risk_controls block: output byte-identical to before this
        # parameter existed. A gate (built from config.json's
        # risk_management.portfolio_controls or a run_backtest risk_controls override)
        # is threaded per-bar into TradingBot and folded into run identity by
        # _end_of_backtest. See risk/portfolio_risk_gate.py and
        # tests/test_risk_layer_bit_identical.py.
        self.risk_gate = risk_gate
        # CUL-261 / E-039: off-by-default gap detection, threaded straight through to
        # TradingBot (see core/trading_bot.py for the actual per-candle check).
        # CUL-271: gap_policy replaces suppress_allocation_after_gap -- see
        # trading_bot.py's constructor docstring for the tier design and why the
        # per-indicator alternative was rejected. Both default None/False -> the
        # detection/policy hooks are never entered, byte-identical to before these
        # parameters existed. Stored here too so _end_of_backtest can decide
        # whether to add a "data_quality" block without re-deriving the flag from bot.
        self.gap_detection = gap_detection
        self.gap_policy = gap_policy
        # 2026-09-10 (E-010 S3): the effective (exchange, market_type, fee_bps,
        # slippage_bps table) cost model actually used for this run's fills --
        # folded into run identity by _end_of_backtest below, same CUL-55-class
        # defect class as model_funding above (#54): two runs sharing
        # config_sha256/data_sha256/git_sha could otherwise return different
        # economics purely because cost_model.json (or a cost_model_override)
        # differed between them, with no way to tell from the manifest. UNLIKE
        # model_funding/risk_gate, this is not an optional off-by-default toggle
        # -- a cost model is resolved for every run, always -- so the fold in
        # _end_of_backtest is unconditional on self.cost_model_provenance being
        # non-None, not gated behind a separate enable flag. None (a caller that
        # doesn't pass it, e.g. a test-only engine construction) skips the fold
        # entirely -- manifest.json unchanged for that caller.
        self.cost_model_provenance = cost_model_provenance

        # Initialize Binance client
        self.symbols = symbols
        self.test_mode = test_mode

        # Initialize BT data
        self.initial_capital = initial_capital
        self.commission_rate = commission_rate
        self.human_reports = human_reports
        self.historical_data = {}
        self.data_loaded = {}

        # Trading data
        self.open_trades: Dict[str, CompletedTrade] = {}
        self.closed_trades: List[CompletedTrade] = []
        self.equity_curve: List[Dict[str, Any]] = []
        self._last_run_dir = None

        logger.debug("Backtest bot initialized")


    def load_data(self, start_date='2025-01-01',end_date='2025-01-10', extra_feeds=None,
                  feed_local_storage: bool = True):
        # feed_local_storage (default True — bit-identical: the historical
        # write-through-on-read behaviour) controls the aux-feed caches. Pass
        # False for a pure read: it threads localStorage=False into every aux-feed
        # factory below, so a gapped aux-feed read cannot mutate a tracked cache
        # (the same opt-out CUL-26 added for OHLCV, extended to the feed path —
        # CUL-161). It does NOT gate the OHLCV fetch above, which carries its own
        # localStorage knob on DataManager.fetch_historical_data.
        self.logger.debug("BT - Loading data...")

        if not self.historical_data:
            self.logger.debug("BT - Fetch historical data...")
            self.historical_data[self.symbols[0]] = self.data_manager.fetch_historical_data(self.symbols[0], start_date, end_date, exchange=self.exchange)

            data_folder = os.path.dirname(os.path.abspath(__file__))
            project_folder = os.path.dirname(data_folder)
            data_storage_dir = os.path.join(project_folder, "local_data")

            # V1 -- registration completeness. No strategy (self.strategy is None)
            # means no requirements: BacktestEngine.__init__ defaults strategy=None,
            # and several tests drive load_data on a strategy-less engine (e.g.
            # tests/test_aux_feed_venue.py, tests/test_exchange_selection.py) -- this
            # exemption is their regression coverage, not defensive bloat.
            required_feeds = self.strategy.required_feeds if self.strategy is not None else {}
            missing = set(required_feeds) - set((extra_feeds or {}).keys())
            if missing:
                details = "; ".join(
                    f"'{feed}' (required by: {', '.join(required_feeds[feed])})"
                    for feed in sorted(missing)
                )
                raise FeedRequirementError(
                    f"Strategy requires aux feed(s) not present in extra_feeds: {details}. "
                    "Was the feed dropped via drop_feeds? Reserved feeds need explicit "
                    "RESERVED_FEED_REGISTRY opt-in."
                )

            # Register before initialize() so the pre-merge picks it up.
            # window_seconds is looked up by name, not defaulted — a feed
            # missing from FEED_WINDOW_SECONDS is a KeyError here, not a
            # merge that silently trusts an undeclared window.
            # localStorage is passed ONLY on the opt-out path so a factory
            # predating the flag (the fixed (symbols, start, end, data_dir,
            # exchange=...) contract in the aux-feed tests) is still called
            # byte-identically on the default write-through path.
            feed_opt_out = {} if feed_local_storage else {"localStorage": False}
            # D-146 -- register only the feeds the strategy reads. extra_feeds is the
            # caller's menu (core/launcher.py passes every FEED_REGISTRY entry); a feed
            # outside the strategy's required_feeds is not read by any component or
            # block gate, so fetching and merging it only adds an unread column to
            # bars.csv and manifest feeds.registered. With no strategy (the exemption
            # above) there is no read-set to filter by: register everything, as before.
            # A feed on the run's bar (window BAR: the market's columns) is computed for a strategy that reads it;
            # with no strategy it is not registered (before 2026-12-17 the menu held none: unchanged).
            feeds_to_register = {
                name: factory for name, factory in (extra_feeds or {}).items()
                if (self.strategy is None and FEED_WINDOW_SECONDS.get(name) != BAR) or name in required_feeds
            }
            for feed_name, factory in feeds_to_register.items():
                # A feed on the run's bar (window BAR, data/feed_registry.py) is told the run's bar, and its window is
                # one bar of the run; every other feed is called and declared exactly as before. A feed family
                # (FEED_FAMILIES: the other coins of the run's list) is also given the run's list, and each column its
                # fetcher names is registered as a feed, with the family's declarations.
                on_bar = FEED_WINDOW_SECONDS[feed_name] == BAR
                bar_opt = {"bar_seconds": self.candle_interval_seconds} if on_bar else {}
                family = feed_name in FEED_FAMILIES
                if family:
                    if self.coin_list is None:
                        raise FeedRequirementError(
                            f"feed '{feed_name}' (required by: {', '.join(required_feeds.get(feed_name, []))}) reads "
                            "the run's list of coins, and this run was given none (run_backtest coin_list=...)")
                    bar_opt["coin_list"] = self.coin_list
                    # the other coins are read at the traded coin's own file bar (the same candles, summed the same way)
                    bar_opt["file_bar_seconds"] = getattr(self.data_manager, "fetch_interval_seconds", None)
                fetcher = factory(self.symbols, start_date, end_date, data_dir = data_storage_dir, exchange = self.exchange, **feed_opt_out, **bar_opt)
                # A backtest reads local data only, never an exchange (operator 2026-11-18, data/coverage.py): a feed
                # fetched from outside (funding, fear & greed) is read from its stored file, inside its coverage, as
                # the price is (2026-12-17, the data map); a feed computed from local files is read as before.
                if getattr(fetcher, "outside_source", False):   # a BaseFetcher declares it; anything else is left as is
                    fetcher.remote = False
                    fetcher.localStorage = True   # read the file; with `remote` off nothing is ever written to it
                if family:
                    self.feed_family_coins[feed_name] = dict(fetcher.coins)
                    self.feed_family_columns[feed_name] = list(fetcher.columns)
                for column in (fetcher.columns if family else [feed_name]):
                    self.data_manager.register_feed(
                        name           = column,
                        fetcher        = fetcher,
                        window_seconds = self.candle_interval_seconds if on_bar else FEED_WINDOW_SECONDS[feed_name],
                        agg            = FEED_AGG[feed_name],
                        fill           = FEED_FILL[feed_name],
                        delay_seconds  = FEED_DELAY_SECONDS[feed_name],
                        required       = feed_name in required_feeds,
                        scope          = FEED_SCOPE[feed_name],
                    )
            self.logger.debug(f"Registered feeds before initialize: {list(self.data_manager._aux_feeds.keys())}")

        else: 
            self.logger.debug("BT - Data was already loaded...")

        # Load data manager with historical data and initialize indexes
        if self.historical_data:
            self.logger.debug("BT - Initialize DataManager...")
            self.data_manager.historical_data = self.historical_data
            self.data_manager.initialize()
        else: 
            self.logger.error("BT - Cannot load data manager with historical data")

    # ------------------------------------------------------------------
    # Simulation loop
    # ------------------------------------------------------------------

    def simulate_on_loaded_data(self):
        self.logger.debug("BT - Starting backtest...")
        
        """Run the backtest."""
        if not self.data_manager.historical_data:
            self.logger.error("BT - No data in DataManager cannot run backtest.")
            return
        
        self.logger.debug("Initiate Trading bot...")
        funding_daily = None
        if self.model_funding and _funding_by_accrual(self.exchange):
            # 2026-12-17: the venue's own funding file, accrued per bar (feed_registry.build_funding_accrual: local file,
            # inside its coverage). Its window is the traded bars only: warm-up bars never touch the portfolio
            # (TradingBot returns before the funding hook), so the file need not cover them.
            core_dir = os.path.dirname(os.path.abspath(__file__))
            frames = self.data_manager.historical_data.values()
            first_bar = min(df["timestamp"].min() for df in frames)
            if self.warmup_cutoff_timestamp is not None:
                first_bar = max(first_bar, pd.Timestamp(self.warmup_cutoff_timestamp))
            funding_daily = build_funding_accrual(
                self.symbols, os.path.join(os.path.dirname(core_dir), "local_data"),
                start=first_bar,
                end=max(df["timestamp"].max() for df in frames), exchange=self.exchange,
            )
            self._funding_accrual = funding_daily
        elif self.model_funding:
            core_dir = os.path.dirname(os.path.abspath(__file__))
            project_dir = os.path.dirname(core_dir)
            frames = self.data_manager.historical_data.values()
            bt_start = min(df["timestamp"].min() for df in frames)
            bt_end = max(df["timestamp"].max() for df in frames)
            funding_daily = build_daily_funding_series(
                self.symbols, os.path.join(project_dir, "local_data"),
                start=bt_start, end=bt_end,
            )
            missing = [s for s in self.symbols if not funding_daily.get(s)]
            if missing:
                raise ValueError(
                    f"model_funding is on but no daily funding series is available for "
                    f"{missing} (expected {{symbol}}_funding_8h.csv under local_data, with "
                    f"settlements overlapping the backtest window). A "
                    f"silent zero-accrual run would report fee-only economics as if "
                    f"funding-costed -- fetch the funding cache or omit model_funding."
                )
        bot = TradingBot(
            data_manager=self.data_manager,
            strategy=self.strategy,
            execution_handler=self.execution_handler,
            logger=self.logger,
            portfolio_info= self.portfolio_info,
            portfolio_state_tracker= self.portfolio_state_tracker,
            forecast_manager = self.forecast_manager,
            risk_manager=self.risk_manager,
            performance_tracker= self.performance_tracker,
            price_fetch_interval= self.price_fetch_interval,
            candle_interval_seconds=self.candle_interval_seconds,
            test_mode=True,
            symbols=self.symbols,
            warmup_cutoff_timestamp=self.warmup_cutoff_timestamp,
            model_funding=self.model_funding,
            funding_daily=funding_daily,
            risk_gate=self.risk_gate,
            gap_detection=self.gap_detection,
            gap_policy=self.gap_policy,
        )

        # Wire the candle callback now that bot exists
        self.data_manager.candle_builder.candle_completion_callback = (
            bot._process_symbol_candle_completion
        )

        # Process each time step
        # self.logger.debug("Process each time step...")
        BT_finished = False
        while not BT_finished:       
            all_symbols_finished = True

            for symbol in self.symbols:
                if not self.data_manager.has_more_data(symbol):
                    continue
                all_symbols_finished = False

                completed_candle = self.data_manager.process_next_tick(symbol)
                if bot.warmup_not_ready:   # the warm-up did not make the strategy ready (TradingBot): stop
                    raise AssertionError(bot.warmup_not_ready)

                if not self.data_manager.advance(symbol):
                    continue

            if all_symbols_finished:
                BT_finished = True

        # E-012: the replay loop feeds the last fetched row but leaves its
        # candle open (has_more_data goes False before that row ever closes).
        # Flush each symbol's final still-open candle through the normal
        # completion path so every fetched bar is processed, same as any
        # other bar. Backtest-only -- flush_final_candle raises in live mode.
        for symbol in self.symbols:
            self.data_manager.flush_final_candle(symbol)
        if bot.warmup_not_ready:
            raise AssertionError(bot.warmup_not_ready)

        return self._end_of_backtest(bot)

    def _end_of_backtest(self, bot):

        self.logger.info("")
        self.logger.info("="*70)
        self.logger.info("🏁 BACKTEST ENDING - Closing all open positions")
        self.logger.info("="*70)
        bot.stop()

        # === REGIME ANALYSIS ===
        self.logger.debug(f"\n{'='*80}")
        self.logger.debug("TRADE REGIME AGREEMENT ANALYSIS")
        self.logger.debug(f"{'='*80}")

        # Extract base price data and resample to the candle interval used during backtest
        price_data = self.extract_historical_price_data()
        if price_data is not None and self.data_manager.interval_seconds > 60:
            freq = f"{self.data_manager.interval_seconds}s"
            price_data['timestamp'] = pd.to_datetime(price_data['timestamp'])
            price_data = (
                price_data.set_index('timestamp')
                .resample(freq, closed='left', label='left')
                .agg({
                    'open':   'first',
                    'high':   'max',
                    'low':    'min',
                    'close':  'last',
                    'volume': 'sum',
                    **{c: 'last' for c in price_data.columns
                       if c not in ('timestamp', 'open', 'high', 'low', 'close', 'volume')}
                })
                .dropna(subset=['close'])
                .reset_index()
            )
            self.logger.debug(f"✓ Price data resampled to {self.data_manager.interval_seconds}s candles: {len(price_data)} bars")

        # === MERGE TICK-BY-TICK STATE INTO PRICE DATA ===
        tracker = getattr(self, 'portfolio_state_tracker', None)
        flat_state_df = None
        if tracker and tracker.states:
            state_df = tracker.get_tracker_full_record()

            state_df['timestamp'] = pd.to_datetime(state_df['timestamp'])
            price_data['timestamp'] = pd.to_datetime(price_data['timestamp'])

            # Rename total_portfolio_value to portfolio_value so the chart recognizes it
            if 'total_portfolio_value' in state_df.columns:
                state_df['portfolio_value'] = state_df['total_portfolio_value']

            # Select columns to merge
            cols_to_merge = ['timestamp']
            if 'forecast' in state_df.columns:
                cols_to_merge.append('forecast')
            else:
                print('forecast not in column')
            if 'portfolio_value' in state_df.columns:
                cols_to_merge.append('portfolio_value')
            else:
                print('portfolio_value not in column')
            if 'regime' in state_df.columns:
                cols_to_merge.append('regime')
            else:
                print('regime not in column')

            # Merge into price_data
            price_data = pd.merge(price_data, state_df[cols_to_merge], on='timestamp', how='left')

            # Rename and forward-fill so every bar has a calculated regime
            if 'regime' in price_data.columns:
                price_data.rename(columns={'regime': 'calc_regime'}, inplace=True)
                price_data['calc_regime'] = price_data['calc_regime'].ffill().fillna('UNKNOWN')

            # Forward-fill portfolio values and default empty forecasts to 0
            if 'portfolio_value' in price_data.columns:
                price_data['portfolio_value'] = price_data['portfolio_value'].ffill()
            if 'forecast' in price_data.columns:
                price_data['forecast'] = price_data['forecast'].fillna(0.0)

            self.logger.debug(f"✓ State merged successfully. Columns available: {price_data.columns.tolist()}")

            # Build the flattened state DataFrame for the run artifact
            flat_state_df = flatten_dict_columns(state_df.copy())
            flat_state_df = flat_state_df.map(lambda x: x.item() if hasattr(x, 'item') else x)
        else:
            self.logger.warning("⚠ Could not find portfolio states! Make sure tracker.record_state() is running.")

        # === BUILD RUN ARTIFACT DIR ===
        _strategies_dir = os.path.dirname(os.path.abspath(__file__))
        _project_dir = os.path.dirname(_strategies_dir)
        _strategy_config = _source_provenance_config(
            self.strategy, os.path.join(_project_dir, 'strategy_config.json')
        )

        # fix/risk-layer, PR-1 (§5b): fold the effective portfolio_controls into the
        # config that drives run identity (dir hash + manifest.config + config_sha256)
        # so a run WITH risk controls is distinguishable from one without -- closing
        # the #54 defect class for this feature. Gate off -> _provenance_config IS
        # _strategy_config, so the hash/manifest are byte-identical to before.
        # Fail-loud collision guard: the strategy config carries no risk_management key
        # today, but a silent {**a, "risk_management": b} would MASK a real difference
        # in run identity if that ever changed -- exactly the defect this fold closes.
        _provenance_config = _strategy_config

        if self.risk_gate is not None:
            if "risk_management" in _provenance_config:
                raise ValueError(
                    "strategy config already carries a risk_management key; provenance "
                    "fold would silently overwrite it -- resolve the collision explicitly"
                )
            _provenance_config = {
                **_provenance_config,
                "risk_management": {"portfolio_controls": self.risk_gate.config},
            }

        # #54: model_funding was the ORIGINAL instance of this defect class. Two runs
        # differing only by this flag shared config_sha256, data_sha256 AND git SHA
        # while returning 41.125% vs 40.334% -- the manifest could not tell them
        # apart, and "comparing runs without config+data hashes" is on the fork's
        # explicit refuse list. Same fold, same fail-loud collision guard as the risk
        # gate above; OFF (the default) leaves _provenance_config as _strategy_config
        # itself, so the hash and manifest stay byte-identical.
        if self.model_funding:
            if "model_funding" in _provenance_config:
                raise ValueError(
                    "strategy config already carries a model_funding key; provenance "
                    "fold would silently overwrite it -- resolve the collision explicitly"
                )
            _provenance_config = {**_provenance_config, "model_funding": True}

        # CUL-250: fold fetch_interval_seconds into run identity ONLY when it
        # actually diverges from interval_seconds -- the default (None ->
        # equal to interval_seconds, DataManager.__init__) leaves
        # _provenance_config untouched, so every existing baseline's hash and
        # manifest stay byte-identical. When a backtest genuinely fetches at a
        # finer resolution than it trades on, that fact becomes part of what
        # makes the run identity distinguishable from one that didn't --same
        # class of defect #54 (model_funding) closed above.
        if (self.data_manager is not None
                and self.data_manager.fetch_interval_seconds != self.data_manager.interval_seconds):
            if "fetch_interval_seconds" in _provenance_config:
                raise ValueError(
                    "strategy config already carries a fetch_interval_seconds key; "
                    "provenance fold would silently overwrite it -- resolve the collision explicitly"
                )
            _provenance_config = {
                **_provenance_config,
                "fetch_interval_seconds": self.data_manager.fetch_interval_seconds,
            }

        # CUL-359: fold the gap rule into run identity when it is on -- a run with
        # gap detection / tiers and one without gave the same hash but different
        # results on gapped data (the #54 defect class). Off (gap_detection False)
        # -> _provenance_config untouched, byte-identical.
        if self.gap_detection:
            if "gap_rule" in _provenance_config:
                raise ValueError(
                    "strategy config already carries a gap_rule key; provenance "
                    "fold would silently overwrite it -- resolve the collision explicitly"
                )
            # the indicator fill (strategy buffer reindex) is a separate switch since
            # 2026-10-01; folded only when on, so fill-off hashes are unchanged
            _fill_on = getattr(getattr(self.strategy, "data_buffer", None),
                               "_ignore_max_bars", None) is not None
            _provenance_config = {
                **_provenance_config,
                "gap_rule": {"gap_detection": True, "gap_policy": self.gap_policy,
                             **({"indicator_fill": True} if _fill_on else {})},
            }

        # E-010 S3 (2026-09-10): fold the effective cost model into run identity
        # -- the CUL-55-class gap this feature itself had left open. Unlike the
        # folds above, this is NOT gated behind an off-by-default flag: a cost
        # model is resolved for every backtest, always, so a caller that passes
        # cost_model_provenance always gets the fold (see core/launcher.py's two
        # BacktestEngine call sites, both of which always pass it). Same
        # fail-loud collision guard as the folds above.
        if self.cost_model_provenance is not None:
            if "cost_model" in _provenance_config:
                raise ValueError(
                    "strategy config already carries a cost_model key; provenance "
                    "fold would silently overwrite it -- resolve the collision explicitly"
                )
            _provenance_config = {
                **_provenance_config,
                "cost_model": self.cost_model_provenance,
            }

        results_root = (
            tracker.output_dir if tracker else os.path.join(_project_dir, "results")
        )
        run_dir = new_run_dir(results_root, _provenance_config,
                              runs_dir=getattr(tracker, "runs_dir", None))
        self._last_run_dir = run_dir
        self.logger.info(f"Run artifact dir: {run_dir}")

        # Write manifest
        raw_price_df = self.extract_historical_price_data()
        # fix/feed-dependency-safety, Step 2: non-None self.drop_feeds (including
        # an explicit []) records the "feeds" provenance block; None (the
        # default) passes feeds=None below, which write_manifest omits entirely --
        # manifest.json is byte-identical to before this parameter existed.
        feeds = None
        if self.drop_feeds is not None:
            aux_feeds = self.data_manager._aux_feeds if self.data_manager is not None else {}
            feeds = {
                "registered": sorted(aux_feeds.keys()),
                "dropped": sorted(self.drop_feeds),
                "required": sorted(self.strategy.required_feeds) if self.strategy is not None else [],
            }
        # 2026-12-18: a feed family registered (the other coins of the run's list): which coin each column k is.
        for family, coins in self.feed_family_coins.items():
            feeds = dict(feeds or {})
            feeds[family] = {str(k): coin for k, coin in coins.items()}
        # 2026-12-18 (D4): the feed data the run read, per registered feed (a family as one): its source and the hash
        # of its values as attached to the run's price rows. No feed registered: no block, the manifest as before.
        aux = getattr(self.data_manager, "_aux_feeds", None) or {}
        enrichment = (getattr(self.data_manager, "_enrichment_data", None) or {}).get(self.symbols[0])
        if aux and enrichment is not None:
            from reporting.run_artifact import feed_data_sha256
            family_of = {c: f for f, cols in self.feed_family_columns.items() for c in cols}
            groups = {}
            for name, feed in aux.items():
                groups.setdefault(family_of.get(name, name), (feed, []))[1].append(name)
            feeds = dict(feeds or {})
            feeds["data"] = {
                key: {"source": feed.fetcher.cache_key(self.symbols[0]) if feed.fetcher is not None else None,
                      "rows_sha256": feed_data_sha256(enrichment, [c for c in cols if c in enrichment.columns])}
                for key, (feed, cols) in groups.items()}
        write_manifest(
            run_dir=run_dir,
            config=_provenance_config,
            data_df=raw_price_df if raw_price_df is not None else pd.DataFrame(
                columns=["timestamp", "open", "high", "low", "close", "volume"]
            ),
            symbols=self.symbols,
            timeframe=f"{self.data_manager.interval_seconds}s",
            git_sha=run_git_sha(),
            lookback=self.strategy.strategy_engine.lookback,
            warmup=self.strategy.strategy_engine._warmup,
            feeds=feeds,
            # 2026-12-17: a run charged the venue's funding names, per coin, the sources of the rates it charged (the
            # funding file's coverage over the run: the venue's own, or a declared stand-in, marked POOR where
            # measured so). Off (the default) or the Binance daily path: None, the manifest unchanged.
            funding_cost=({"sources": {sym: acc.sources for sym, acc in self._funding_accrual.items()}}
                          if getattr(self, "_funding_accrual", None) else None),
        )

        # Write trades JSON
        write_trades_json(run_dir, self.performance_tracker.completed_trades)

        # === EXCEL (always written, unchanged logic) ===
        self.performance_tracker.export_trades_to_excel(str(run_dir / "tradesxl.xlsx"))

        # Calculate metrics (pass price_data only when human_reports requested)
        metrics = self.performance_tracker.get_performance_metrics(
            price_data=price_data if self.human_reports else None
        )
        self.performance_tracker.export_metrics_to_excel(str(run_dir / "tradesxl.xlsx"), metrics)
        self.performance_tracker.log_performance_metrics(metrics)

        # Write metrics JSON
        completed_trades = self.performance_tracker.completed_trades
        core_metrics      = build_core(
            metrics, completed_trades, flat_state_df,
            candle_interval_seconds=self.candle_interval_seconds,
            symbol=self.symbols[0] if self.symbols else None,
        )
        per_regime        = build_per_regime(flat_state_df, completed_trades) if flat_state_df is not None else {}
        forecast_bins     = build_forecast_bins(completed_trades)
        dynamic           = build_dynamic(flat_state_df) if flat_state_df is not None else {}
        regime_validity   = build_regime_validity(flat_state_df) if flat_state_df is not None else {}
        bar_equity_metrics = (
            build_bar_equity(flat_state_df)
            if self.bar_equity and flat_state_df is not None else None
        )
        # fix/risk-layer (§5d): off-by-default risk_controls block, same optional-key
        # idiom as bar_equity. Gate off -> None -> key never inserted, metrics.json
        # byte-identical. Gate on -> effective config echo + count of cap-clamped bars
        # (PR-1); the stateful pair's counts/trips come from the gate itself, which
        # owns the Paris-date derivation (PR-2). A cap-only gate's stateful_summary is
        # empty, so its metrics block stays byte-identical to PR-1.
        risk_controls_metrics = None
        if self.risk_gate is not None:
            n_cap_clamped = 0
            if flat_state_df is not None and "risk_cap_clamped" in flat_state_df.columns:
                n_cap_clamped = int(
                    flat_state_df["risk_cap_clamped"].fillna(False).astype(bool).sum()
                )
            risk_controls_metrics = {
                "portfolio_controls": self.risk_gate.config,
                "n_cap_clamped_bars": n_cap_clamped,
                **self.risk_gate.stateful_summary(),
            }
        # CUL-261 / E-039: off-by-default gap-detection block, same optional-key
        # idiom as bar_equity/risk_controls above. Gate off -> None -> key never
        # inserted, metrics.json byte-identical. Gate on -> always present (even
        # with zero events) so its absence vs. presence is never ambiguous.
        data_quality_metrics = None
        if self.gap_detection:
            data_quality_metrics = {
                "gaps_detected": len(bot.gap_events),
                "events": bot.gap_events,
            }
        # E-039 step 5 follow-up (2026-09-12): surface F5b's own component-error
        # counters (AdvancedStrategy.component_error_count/component_error_samples,
        # 2026-07-04 -- a swallowed exception during a component's update() is
        # counted and sampled at the source, distinct from a component that is
        # merely not ready yet) into metrics.json. These counters have always been
        # computed on every backtest; the only code that ever read them was
        # prescreen_signal.py's own F5c check (removed with the rest of that stage,
        # E-039 step 5 Phase 3) -- nothing on the backtest side surfaced them since.
        # Not a new detector: the engine already distinguishes "never ready" from
        # "component threw" at the source (StrategyOutput.regime in
        # strategy_base.py::generate_signals); this only wires an existing count
        # through to the artifact so it isn't silently discarded again.
        component_errors_metrics = None
        if self.strategy is not None:
            component_errors_metrics = {
                "count":   self.strategy.component_error_count,
                "samples": self.strategy.component_error_samples,
            }
        nan_forecast_metrics = nan_forecast_block(bot)
        write_metrics_json(
            run_dir, core_metrics, per_regime, forecast_bins, dynamic, regime_validity,
            bar_equity=bar_equity_metrics,
            risk_controls=risk_controls_metrics,
            data_quality=data_quality_metrics,
            component_errors=component_errors_metrics,
            nan_forecast=nan_forecast_metrics,
        )

        # Write bars CSV and forecast distribution
        if flat_state_df is not None:
            # the registered feeds' columns at full precision (D3); none registered: the same file as before
            write_bars_csv(run_dir, flat_state_df,
                           full_precision=list(getattr(self.data_manager, "_aux_feeds", {}) or {}))
            write_forecast_distribution(run_dir, flat_state_df)

        # Write tracker CSV into run dir
        if tracker and tracker.states:
            tracker.output_dir = str(run_dir)
            tracker.to_csv()

        # === HUMAN REPORTS (optional) ===
        if self.human_reports:
            from performance.forecast_analyzer import ForecastAnalyzer
            ForecastAnalyzer(output_path=str(run_dir / "forecast_analysis.xlsx")).analyze(
                self.performance_tracker.completed_trades
            )

        # === INTEGRITY CHECK ===
        orders_placed = self.execution_handler.executed_orders_counter
        trades_recorded = self.performance_tracker.execution_counter
        if orders_placed != trades_recorded:
            self.logger.error(
                f"INTEGRITY VIOLATION: executed_orders={orders_placed} != record_trade_calls={trades_recorded}"
            )
        zero_qty = [t for t in self.performance_tracker.completed_trades if abs(t.matched_quantity) < 1e-9]
        if zero_qty:
            self.logger.error(
                f"INTEGRITY VIOLATION: {len(zero_qty)} CompletedTrade(s) with matched_quantity≈0"
            )
        if orders_placed == trades_recorded and not zero_qty:
            self.logger.debug(
                f"✓ INTEGRITY OK: executed_orders={orders_placed}, record_trade_calls={trades_recorded}, zero_qty_trades=0"
            )

        self.logger.debug("="*70)
        self.logger.debug("✓ Backtest completed!")
        self.logger.debug("="*70)
        self.logger.debug("")

        return metrics

    def extract_historical_price_data(self) -> Optional[pd.DataFrame]:
        """Return a copy of the raw (base-resolution) price DataFrame."""
        if not self.historical_data or not self.symbols:
            return None
        symbol = self.symbols[0]
        df = self.historical_data.get(symbol)
        if df is None or not isinstance(df, pd.DataFrame) or df.empty:
            return None
        price_data = df.copy()
        price_data["timestamp"] = pd.to_datetime(price_data["timestamp"])
        return price_data

