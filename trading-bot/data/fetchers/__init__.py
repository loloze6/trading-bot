"""
data.fetchers
=============
All data fetchers.  Import from here for convenience.

Price data (OHLCV):
    from data.fetchers import CcxtFetcher
    from data.fetchers import CcxtFetcher as HistoricalDataFetcher  # backward compat

Auxiliary / enrichment feeds:
    from data.fetchers import FearGreedFetcher
    from data.fetchers import FundingRateFetcher
    from data.fetchers import OtherCoinsFetcher  # the other coins of the run's list, raw (data/other_coins.py)
    from data.fetchers import TakerVolumeFetcher # buying against selling volume, Binance spot, daily
    from data.fetchers import KrakenFuturesAnalyticsFetcher  # the venue perpetual's flow, liquidations, open interest
    from data.fetchers import MacroFetcher       # the S&P 500 and the VIX (FRED), market-wide, daily
    from data.fetchers import TradeCountFetcher  # the trades counted in each bar of the run (the price file's count)

Base class (for writing new fetchers):
    from data.fetchers import BaseFetcher
"""

from data.fetchers.base_fetcher        import BaseFetcher
from data.fetchers.ccxt_fetcher        import CcxtFetcher, HistoricalDataFetcher
from data.fetchers.fear_greed_fetcher  import FearGreedFetcher
from data.fetchers.funding_rate_fetcher import FundingRateFetcher
from data.fetchers.other_coins_fetcher import OtherCoinsFetcher
from data.fetchers.taker_volume_fetcher import TakerVolumeFetcher
from data.fetchers.kraken_futures_analytics_fetcher import KrakenFuturesAnalyticsFetcher
from data.fetchers.macro_fetcher import MacroFetcher
from data.fetchers.dvol_fetcher import DvolFetcher
from data.fetchers.trade_count_fetcher import TradeCountFetcher
from data.fetchers.whale_footprint_fetcher import (
    ReservedDataError,
    WhaleFootprintFetcher,
)

__all__ = [
    "BaseFetcher",
    "CcxtFetcher",
    "HistoricalDataFetcher",   # backward-compatibility alias
    "FearGreedFetcher",
    "FundingRateFetcher",
    "OtherCoinsFetcher",
    "TakerVolumeFetcher",
    "KrakenFuturesAnalyticsFetcher",
    "MacroFetcher",
    "DvolFetcher",
    "TradeCountFetcher",
    "WhaleFootprintFetcher",
    "ReservedDataError",
]
