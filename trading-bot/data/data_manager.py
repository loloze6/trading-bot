"""
data_manager.py
===============
Unified data manager for live trading and backtesting, with support for
auxiliary data feeds (funding rates, fear & greed, on-chain metrics, etc.)
that are automatically merged into the candle DataFrame as extra columns.

Architecture overview
─────────────────────
                        ┌─────────────────────────┐
                        │       DataManager        │
                        │  mode = 'live'|'backtest'│
                        └────────────┬────────────┘
                                     │ owns
                          ┌──────────▼──────────┐
                          │    CandleBuilder     │  ← single aggregation engine
                          │  (price ticks only)  │
                          └──────────┬──────────┘
                                     │ on candle close
                          ┌──────────▼──────────┐
                          │  _enrich_and_notify  │  ← merges aux feeds + fires callback
                          └──────────┬──────────┘
                                     │
                          ┌──────────▼──────────┐
                          │   strategy callback   │  ← receives enriched DataFrame
                          └─────────────────────┘

Auxiliary feeds (registered via register_feed())
─────────────────────────────────────────────────
Each feed is a BaseFetcher subclass.  At candle close DataManager looks up
the latest value from each registered feed for that candle's timestamp and
appends it as an extra column to the history DataFrame before the strategy
callback is fired.

In backtest mode the feeds are pre-loaded and pre-merged into the historical
DataFrame using merge_asof (forward-fill on the feed's timestamps) so that
the strategy never sees a future value.  In live mode each feed is polled
on a separate background thread and the latest cached value is used.
"""

import pandas as pd
import logging
from typing import Callable, Dict, List, Optional
import datetime
import math
import os
import numpy as np
import time

from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path

# Fetchers are imported here so callers only need to import data_manager
from data.fetchers.ccxt_fetcher import CcxtFetcher as HistoricalDataFetcher
from data.fetchers.base_fetcher import BaseFetcher
from data.coverage import DataNotFetched
from data import price_series

logger = logging.getLogger("trading_bot")

#: `trading-bot/config/campaign_data_policy.yaml:holdout_range`. Read, never
#: assumed — the seal moves with the policy, per the rule
#: `tests/test_no_sealed_date_literals.py` states and follows.
_POLICY_PATH = (Path(__file__).resolve().parents[2]
                / "trading-bot" / "config" / "campaign_data_policy.yaml")


_HOLDOUT_READ: dict = {}   # _holdout_bounds' last parse: (path, mtime, size) -> its two bounds


def _holdout_bounds() -> tuple:
    """(first sealed instant, first instant AFTER the seal), from the policy.

    BOTH ends, not just the start. holdout_range is a closed window
    ["2026-01-01", "2026-06-30"] and the policy itself declares data usable
    again afterwards (`era_2026_h2_forward_recorded`, from 2026-07-26). A guard
    keyed on the start alone would refuse every future candle forever, which
    is not a seal but an expiry date on the whole bot.

    The upper end is INCLUSIVE in the policy (the same reading
    `tests/test_no_sealed_date_literals.py` documents), so the returned bound is
    the start of the following day and the comparison against it is strict.

    Deny by default on any failure to read: a reader that cannot locate the seal
    cannot prove it is not serving sealed candles. The yaml import is inside the
    try on purpose — an ImportError is just as much a failure to locate the seal
    as a missing file, and outside it would bypass this refusal.
    """
    try:
        import yaml  # local: this module is imported in contexts without yaml
        # Parsed again only when the policy file changed (its path, modification time and size; 2026-12-17: a run
        # reading the market's 25 coins parsed it about 50 times, 0.07 s each). A file that cannot be read still raises.
        st = os.stat(_POLICY_PATH)
        key = (str(_POLICY_PATH), st.st_mtime_ns, st.st_size)
        if key not in _HOLDOUT_READ:
            with open(_POLICY_PATH, encoding="utf-8") as fh:
                lo, hi = yaml.safe_load(fh)["holdout_range"][:2]
            _HOLDOUT_READ.clear()
            _HOLDOUT_READ[key] = (pd.Timestamp(lo), pd.Timestamp(hi).normalize() + datetime.timedelta(days=1))
        return _HOLDOUT_READ[key]
    except Exception as exc:                                  # noqa: BLE001
        raise SealedDataError(
            f"Cannot read holdout_range from {_POLICY_PATH}: {exc}. Refusing to "
            f"return market data — a read that cannot locate the seal cannot "
            f"prove it is not serving sealed candles."
        ) from exc


class SealedDataError(RuntimeError):
    """Requested data reaches into the sealed holdout range."""


def _assert_no_sealed_rows(df: "pd.DataFrame", symbol: str) -> None:
    """Refuse a frame carrying rows at or past the seal.

    Refuses rather than silently dropping them: quietly returning a shorter
    series than was asked for would hand the caller a backtest over a different
    window than it believes it ran, which is the flattering-and-invisible
    failure this project's rules single out. If a run legitimately needs the
    holdout, that is a deliberate, single-use act — pass allow_sealed=True at
    the call site so it appears in the diff.
    """
    if df is None or df.empty or "timestamp" not in df.columns:
        return
    lo, hi = _holdout_bounds()
    sealed = df[(df["timestamp"] >= lo) & (df["timestamp"] < hi)]
    if not sealed.empty:
        raise SealedDataError(
            f"{symbol}: requested window returned {len(sealed)} row(s) INSIDE the "
            f"holdout seal [{lo:%Y-%m-%d}, {hi - datetime.timedelta(days=1):%Y-%m-%d}] — "
            f"first {sealed['timestamp'].min()}, last {sealed['timestamp'].max()}. "
            f"The committed caches still contain sealed rows; reading them spends a "
            f"single-use, terminal holdout. Bound the request outside the sealed "
            f"window, or pass allow_sealed=True if this genuinely is the holdout "
            f"evaluation."
        )


def _naive_bound(value, which: str, symbol: str):
    """A tz-naive pd.Timestamp for a date-like `value`, or None if it is absent.

    Deny by default (CUL-203 red-team F1): a bound that is PRESENT but not an
    unambiguous date RAISES SealedDataError rather than being silently skipped —
    the fail-open where a tz-aware / epoch-int / exotic `end` slipped past the
    window check and returned sealed rows. Outcomes:
      * None  -> None (a genuinely absent bound; the content backstop covers it).
      * str / datetime / date / Timestamp / datetime64 -> parsed; a tz-aware value
        is normalised to UTC-naive (the policy's convention); NaT / unparseable
        RAISES.
      * anything else (int, float, bool, list, object, ...) -> RAISES. An int is
        an AMBIGUOUS epoch — pandas reads it as NANOSECONDS, i.e. a 1970 date that
        silently passes the seal — so refuse it; the caller must pass a real date.
    """
    if value is None:
        return None
    if not isinstance(value, (str, datetime.datetime, datetime.date, pd.Timestamp, np.datetime64)):
        raise SealedDataError(
            f"{symbol}: {which} bound {value!r} is a {type(value).__name__}, not a date — "
            f"refusing to guess whether it reaches the sealed holdout. Pass a naive date "
            f"string or Timestamp (an epoch int is ambiguous; convert it first)."
        )
    try:
        ts = pd.Timestamp(value)
    except (ValueError, TypeError) as exc:
        raise SealedDataError(
            f"{symbol}: {which} bound {value!r} is not a parseable date — refusing to "
            f"prove it lies outside the sealed holdout."
        ) from exc
    if ts is pd.NaT:
        raise SealedDataError(
            f"{symbol}: {which} bound {value!r} parsed to NaT — refusing to prove it lies "
            f"outside the sealed holdout."
        )
    if ts.tz is not None:
        ts = ts.tz_convert("UTC").tz_localize(None)
    return ts


def _assert_request_window_unsealed(start_date, end_date, symbol: str) -> None:
    """Refuse a request whose window OVERLAPS the sealed holdout, before any fetch.

    The companion `_assert_no_sealed_rows` inspects the rows a fetch RETURNS; it
    cannot fire when a cache has a gap exactly inside the holdout, because then a
    request reaching into the seal comes back with no sealed rows and the caller
    is handed a silently-short series it believes covers the window. This guard
    refuses on the requested RANGE instead of on content, so a sealed-intent
    request is stopped before a single candle (or aux feed) is read — the
    range-check the .gitignore seal-exclusion comment flags as still open.

    Keyed on BOTH ends of `_holdout_bounds()`, not the start alone: the seal is a
    closed window whose data is usable again afterwards, so a post-seal window
    must pass. The requested [start, end] overlaps the sealed [lo, hi) exactly
    when `start < hi and end >= lo`.

    Deny by default on the bounds (`_naive_bound`): a bound that is present but
    not an unambiguous naive date RAISES — never a silent return, which was the
    fail-open on tz-aware / epoch / exotic `end` (CUL-203 red-team F1). tz-aware
    is normalised to UTC-naive so it compares correctly. Only a genuinely absent
    (None) bound is permissive, and the content backstop covers that. A failure
    to LOCATE the seal also denies by default — it raises out of
    `_holdout_bounds()` and must propagate.
    """
    start = _naive_bound(start_date, "start", symbol)
    end = _naive_bound(end_date, "end", symbol)
    if start is None or end is None:
        return
    lo, hi = _holdout_bounds()
    if start < hi and end >= lo:
        raise SealedDataError(
            f"{symbol}: requested window [{start:%Y-%m-%d}..{end:%Y-%m-%d}] overlaps the "
            f"holdout seal [{lo:%Y-%m-%d}, {hi - datetime.timedelta(days=1):%Y-%m-%d}] — "
            f"refused before fetch. The requested range reaches into a single-use, "
            f"terminal holdout. Bound the request outside the sealed window, or pass "
            f"allow_sealed=True if this genuinely is the holdout evaluation."
        )


# ===========================================================================
# Core data structures  (unchanged)
# ===========================================================================

@dataclass
class Candle:
    """
    One completed OHLCV bar.

    start_time is always aligned to an interval boundary thanks to
    CandleBuilder._align().  tick_count records how many raw ticks contributed
    (useful for diagnosing sparse backtest data).
    """
    symbol: str
    open: float
    high: float
    low: float
    close: float
    volume: float
    start_time: datetime.datetime
    end_time: datetime.datetime
    tick_count: int = 0


# ===========================================================================
# AuxFeedConfig
#
# Lightweight descriptor stored by DataManager for each registered auxiliary
# feed.  It carries:
#   fetcher         — the BaseFetcher subclass instance that knows how to
#                     retrieve and cache this feed's data
#   column          — the column name that will appear in the enriched
#                     DataFrame (e.g. 'fear_greed', 'funding_rate')
#   window_seconds  — the causality declaration (see AuxFeedCausalityError
#                     below): how far past its own `timestamp` row this feed's
#                     value aggregates. 0 for an instantaneous observation
#                     (funding rate, fear & greed — published AT `timestamp`,
#                     using no data after it); the bar width for a feed that
#                     aggregates a forward window ending at `timestamp +
#                     window_seconds` (e.g. the whale-footprint features,
#                     window_seconds == their own bar_seconds). REQUIRED, no
#                     default — deny by default: a feed that does not declare
#                     its window is a TypeError at registration, not a merge
#                     that trusts it implicitly.
#   agg             — how to reduce multiple readings within one candle window:
#                       'last'  → most recent value (default, good for rates/indices)
#                       'mean'  → average (good for noisy signals)
#                       'sum'   → sum (good for counts/volumes)
#   live_value      — the latest value in live mode; nothing sets it yet
#                     (aux feeds are not supported live yet).
# ===========================================================================

@dataclass
class AuxFeedConfig:
    """Descriptor for one registered auxiliary data feed."""
    fetcher:        BaseFetcher
    column:         str
    window_seconds: float
    agg:            str = "last"          # 'last' | 'mean' | 'sum' | 'accrue' (accrue_on_grid)
    fill:           str = "none"          # 'none' | 'carry_forward' (CUL-355)
    delay_seconds:  float = 0.0           # publication delay (CUL-356)
    live_value:     Optional[float] = None  # live: not set yet (no live aux feeds)
    required:       bool = False          # see AuxFeedRequiredError


def accrue_on_grid(feed_data: pd.DataFrame, name: str, unit_seconds: float, bar_seconds: int) -> pd.DataFrame:
    """A feed of rates that ACCRUE (the funding rate) on the bar grid: the bar [T, T + bar) gets the sum of the rates
    in force during it, each weighted by the share of its own period it held there (2026-12-17, the data map; the
    funding run found a daily bar carrying only the day's last hourly rate).

    A row's rate is per `unit_seconds` (the feed fetcher's interval: one hour on Kraken Futures). **How long a row is
    in force** (2026-12-18, the review of extra series, defects D2 and D5, common/extra_series.md): from its stamp for
    its source's own period, until the next row if that comes earlier. The source's period is read from the rows
    themselves: the spacing that brought the row (its stamp minus the previous row's), i.e.
    the source's cadence at that time (Kraken's own rows 1 hour, the declared Binance stand-in's 8 hours, or 4 where a
    contract settled every 4 hours); the file's first row, with none before it, the spacing to the second (one unit when
    it is alone). Before 2026-12-18 a row was in force until the next row, whatever the wait, and the
    last row for one unit: the value of a bar at a file's edge depended on whether the next row existed yet (D5), and
    a missing hour took the previous rate.
    So an hourly bar gets its own hour's rate (one row, weight 1), a daily bar the day's 24 rates summed (the day's
    funding), a stand-in's 8-hour rows count 8 hours each. **A bucket with no rate in force is empty** (NaN): a missing
    hour of Kraken's file, and every bucket after the last row's period (one NaN row after it, so that the as-of join
    of later bars finds it: never the last bar's sum carried, D2). One row per bucket from the first to the one after
    the last in force, stamped at the bucket's start, on the epoch grid.

    WHY THIS CAN'T LEAK: a rate is published at its stamp; a row's span is read from its own stamp and the previous
    row's (both known at the row's stamp) and is cut at the next row's stamp; the bar [T, T + bar) sums only rates in
    force before its close (a row stamped at the close itself starts the next bar); the causality guard then attaches
    the bucket stamped T to the bar closing at T + bar."""
    import numpy as np
    x = feed_data[["timestamp", name]].dropna(subset=[name]).sort_values("timestamp")
    if x.empty:
        return pd.DataFrame({"timestamp": pd.Series(dtype="datetime64[ns]"), name: pd.Series(dtype=float)})
    s = pd.to_datetime(x["timestamp"]).astype("int64").to_numpy()
    rates = x[name].astype(float).to_numpy()
    unit = int(round(unit_seconds * 1e9))
    bar = int(bar_seconds) * 10**9
    gaps = np.diff(s)
    own = np.r_[gaps[:1] if len(gaps) else [unit], gaps]   # each row's source period: the spacing that brought it
    e = np.minimum(np.r_[s[1:], np.iinfo(np.int64).max], s + own)   # in force for it, until the next row if earlier
    b0, b1 = s // bar, (e - 1) // bar                       # the first and last bucket each row touches
    n = (b1 - b0 + 1).astype(np.int64)
    idx = np.repeat(np.arange(len(s)), n)
    bucket = np.repeat(b0, n) + (np.arange(int(n.sum())) - np.repeat(np.cumsum(n) - n, n))
    lo = np.maximum(s[idx], bucket * bar)
    hi = np.minimum(e[idx], (bucket + 1) * bar)
    amount = rates[idx] * ((hi - lo) / unit)
    out = pd.Series(amount).groupby(bucket).sum()
    grid = np.arange(int(b0[0]), int(b1.max()) + 2)       # every bucket to the one after the last in force: empty ones NaN
    out = out.reindex(grid)
    return pd.DataFrame({"timestamp": pd.to_datetime(grid * bar), name: out.to_numpy()})


class AuxFeedCausalityError(RuntimeError):
    """
    Raised at the aux-feed merge boundary when a feed's own declared
    aggregation window would extend past the bar it is about to be attached
    to — i.e. the value would encode information the strategy could not yet
    have at that bar's delivery time.

    WHY THIS EXISTS
    ----------------
    `test_aux_feed_causality_canary.py` (dispatch W8) proved empirically that
    the merge/execution path applies NO independent defense against a
    mistimed feed: a feature equal to a bar's literal NEXT return, attached at
    that bar via the same `merge_asof(direction='backward')` every real feed
    uses, produced a ~15x return with nothing anywhere raising. Causality
    rested entirely on each fetcher individually respecting its own window
    boundary — true today for the whale fetcher, but nothing in shared code
    would have caught a future fetcher that got this wrong.

    This is that defense, added at the one shared choke point every feed
    passes through (`DataManager._premerge_aux_feeds`). It is deny-by-default
    (`AuxFeedConfig.window_seconds` has no default — see above) and it TRUSTS
    the declared window rather than inspecting how the value was actually
    computed: it catches a feed that is honest about needing future data
    relative to the bar it is being merged onto (an off-by-one in window
    arithmetic, or a feed built for a coarser bar grid than the one it is
    attached to), not a feed that lies about its own window. See
    `data/ADDING_A_FEED.md` for the declaration this exception enforces.
    """


class AuxFeedVenueError(RuntimeError):
    """
    Raised at `_premerge_aux_feeds`'s no-data branch when a NON-binance-venue
    feed comes back empty (fix/exchange-plumbing-campaign-aux, Ticket 12).

    Binance's degradation contract is unchanged and pre-existing: an empty
    feed there still warns and fills the column with NaN
    (data_manager.py:677-678's documented behavior). That silent-NaN path is
    exactly wrong for any other venue -- a kraken run whose funding feed is
    empty because no kraken funding cache exists yet must not look
    indistinguishable from a kraken run whose funding really is flat, so it
    is refused here instead.

    Scope (read the mechanism, not just the name): this fires only when the
    feed's OWN fetcher declares a non-binance `exchange_id`. A fetcher with no
    `exchange_id` attribute at all (e.g. FearGreedFetcher -- a single global
    index, venue-independent by construction) is exempt by design and keeps
    the binance warn+NaN path regardless of which venue the backtest itself
    is running. Only a feed that HAS adopted `exchange_id` gets this
    protection -- see feed_registry.py's registry comment for what that means
    for a future feed.
    """


class AuxFeedRequiredError(RuntimeError):
    """Raised at `_premerge_aux_feeds`'s no-data branch when a feed registered
    with `required=True` comes back empty -- venue-agnostic, unlike AuxFeedVenueError."""


def _merge_asof_with_causality_guard(
    bars: pd.DataFrame,
    feed_data: pd.DataFrame,
    name: str,
    window_seconds: float,
    interval_seconds: int,
    feed_label: str,
) -> "pd.DataFrame":
    """
    `merge_asof(direction='backward')` the feed's `name` column onto `bars`
    (which must carry a `timestamp` column of bar START times), then refuse
    (raise `AuxFeedCausalityError`) if any matched row's declared source
    window — `[feed_ts, feed_ts + window_seconds)` — ends strictly after the
    bar's own end (`bar_ts + interval_seconds`). Equality is allowed: a feed
    whose window ends exactly when the bar closes is exactly what a
    correctly-bounded same-grid feed (e.g. whale features) looks like.

    `bars` is returned unmodified plus the new column; row order/index is not
    guaranteed to match the input (matches the pre-existing merge_asof calls
    this replaces).
    """
    src = (
        feed_data[["timestamp", name]]
        .sort_values("timestamp")
        .rename(columns={"timestamp": "__src_ts"})
    )
    merged = pd.merge_asof(
        bars.sort_values("timestamp"),
        src,
        left_on="timestamp",
        right_on="__src_ts",
        direction="backward",
    )
    matched = merged["__src_ts"].notna()
    if matched.any():
        window_end = merged.loc[matched, "__src_ts"] + datetime.timedelta(seconds=window_seconds)
        bar_end = merged.loc[matched, "timestamp"] + datetime.timedelta(seconds=interval_seconds)
        violations = window_end > bar_end
        if violations.any():
            bad = merged.loc[matched].loc[violations].iloc[0]
            raise AuxFeedCausalityError(
                f"aux feed '{feed_label}' column '{name}': declared source window "
                f"[{bad['__src_ts']} .. +{window_seconds}s] ends after bar "
                f"{bad['timestamp']} closes (bar_end="
                f"{bad['timestamp'] + datetime.timedelta(seconds=interval_seconds)}) — "
                f"refusing to attach a value the strategy could not yet have. "
                f"{int(violations.sum())} bar(s) affected."
            )
    return merged.drop(columns="__src_ts")


def _asof_lookup_with_causality_guard(
    bars: pd.DataFrame,
    src_ts: np.ndarray,
    src_values: np.ndarray,
    name: str,
    window_seconds: float,
    interval_seconds: int,
    feed_label: str,
) -> "pd.DataFrame":
    """
    The same join and the same refusal as `_merge_asof_with_causality_guard`, on a feed's rows already sorted by time
    and read once (`src_ts`: datetime64[ns], `src_values`: float64), for the bar-by-bar attach in a backtest
    (_attach_aux_columns; 2026-12-17: the merge re-sorted the whole feed on every bar, 57 % of an hourly backtest with
    two feeds). Each bar gets the value of the last row at or before its start (NaN before the first row); a matched
    row whose declared window ends after the bar's end raises AuxFeedCausalityError. Returns the bars sorted by time,
    on a new index, with the column added last: what merge_asof returns.
    """
    return _asof_lookup_many_with_causality_guard(
        bars, src_ts, [(name, src_values, window_seconds, feed_label)], interval_seconds)


def _asof_lookup_many_with_causality_guard(bars: pd.DataFrame, src_ts: np.ndarray, columns: list,
                                           interval_seconds: int) -> "pd.DataFrame":
    """`_asof_lookup_with_causality_guard` for several columns of feeds read from the same rows (`src_ts`), each
    (name, values, window_seconds, feed_label): the bars' rows are found once, each column's declared window is checked
    in the columns' order (the first one refused raises, as one call per column would), and the columns are added
    last, in that order (2026-12-18: a feed family's columns, e.g. 120 for 24 other coins, were joined one by one).
    Every value and every refusal is the one a call per column gives."""
    out = bars.sort_values("timestamp").reset_index(drop=True)
    bar_ts = out["timestamp"].to_numpy(dtype="datetime64[ns]")
    idx = np.searchsorted(src_ts, bar_ts, side="right") - 1
    matched = idx >= 0
    checked = set()
    block = np.full((len(out), len(columns)), np.nan)
    for j, (name, src_values, window_seconds, feed_label) in enumerate(columns):
        block[matched, j] = src_values[idx[matched]]
        if matched.any() and window_seconds not in checked:
            start = src_ts[idx[matched]]
            window_end = start + np.timedelta64(datetime.timedelta(seconds=window_seconds))
            bar_end = bar_ts[matched] + np.timedelta64(datetime.timedelta(seconds=interval_seconds))
            violations = window_end > bar_end
            if violations.any():
                i = int(np.argmax(violations))
                bad_src, bad_bar = pd.Timestamp(start[i]), pd.Timestamp(bar_ts[matched][i])
                raise AuxFeedCausalityError(
                    f"aux feed '{feed_label}' column '{name}': declared source window "
                    f"[{bad_src} .. +{window_seconds}s] ends after bar "
                    f"{bad_bar} closes (bar_end="
                    f"{bad_bar + datetime.timedelta(seconds=interval_seconds)}) — "
                    f"refusing to attach a value the strategy could not yet have. "
                    f"{int(violations.sum())} bar(s) affected."
                )
            checked.add(window_seconds)
    if len(columns) == 1:
        out[columns[0][0]] = block[:, 0]
        return out
    return pd.concat([out, pd.DataFrame(block, index=out.index, columns=[c[0] for c in columns])], axis=1)


# ===========================================================================
# CandleBuilder  (unchanged from previous version — no awareness of aux feeds)
# ===========================================================================

class CandleBuilder:
    """
    Aggregates price ticks into fixed-interval OHLCV candles.

    This class knows nothing about auxiliary feeds — enrichment happens one
    level up in DataManager._enrich_and_notify() after a candle closes.

    Flow diagram
    ────────────
    Backtest: historical DataFrame row ─┐
                                        ├─→ add_row() → _ingest() → Candle (on close) → callback
    Live:     completed fetched candle ─┘   (DataManager.ingest_completed_rows)
    """

    def __init__(
        self,
        interval_seconds: int,
        candle_completion_callback: Callable[[str, "Candle"], None] = None,
    ):
        self.interval_seconds = interval_seconds
        self.current_candles: Dict[str, Candle] = {}
        self.completed_candles: Dict[str, List[Candle]] = defaultdict(list)
        self.candle_completion_callback = candle_completion_callback

    # ------------------------------------------------------------------
    # Public entry points
    # ------------------------------------------------------------------

    def add_row(self, row: pd.Series, symbol: str) -> Optional[Candle]:
        """
        Backtest path: ingest one historical DataFrame row.

        Uses 'close' as the price to avoid look-ahead bias on entries decided
        at bar close.  Converts pd.Timestamp → datetime for timedelta arithmetic.
        """
        return self._ingest(symbol=symbol, **self.row_values(row.__getitem__, lambda k: k in row.index))

    def add_values(self, symbol: str, values: dict) -> Optional[Candle]:
        """Backtest path: ingest one historical row already read by row_values (DataManager reads a window's rows
        once, topic 33)."""
        return self._ingest(symbol=symbol, **values)

    @staticmethod
    def row_values(get, has) -> dict:
        """The values one historical row feeds to _ingest: get(column) reads the row, has(column) says whether the
        row has that column. One conversion for add_row and for DataManager's rows read once per window."""
        timestamp = pd.to_datetime(get("timestamp"))
        if hasattr(timestamp, "to_pydatetime"):
            timestamp = timestamp.to_pydatetime()
        return dict(
            price=float(get("close")),
            volume=float(get("volume") if has("volume") else 0.0),
            timestamp=timestamp,
            open=float(get("open"))  if has("open")  else None,
            high=float(get("high"))  if has("high")  else None,
            low=float(get("low"))    if has("low")   else None,
        )

    def get_candle_history(self, symbol: str, count: int = 1) -> pd.DataFrame:
        """
        Return the last `count` completed candles as a plain (non-indexed)
        DataFrame.  Extra columns added by DataManager enrichment are NOT
        present here — use DataManager.get_data_history() for enriched data.
        """
        candles = self.completed_candles.get(symbol, [])[-count:]
        
        if not candles:
            return pd.DataFrame()
        # topic 33 (2026-11-20; this table, built on every bar, was 14 % of an hourly backtest): the same table from
        # typed arrays when every value is plain (a naive datetime, floats), which is what the list of dicts below
        # gives for them: datetime64[ns] and float64 columns, in this order. Any other value takes the list of dicts.
        if all(type(c.start_time) is datetime.datetime and c.start_time.tzinfo is None
               and all(type(v) is float for v in (c.open, c.high, c.low, c.close, c.volume)) for c in candles):
            return pd.DataFrame({
                "timestamp": np.array([np.datetime64(c.start_time, "ns") for c in candles]),
                "open":      np.array([c.open for c in candles], dtype=np.float64),
                "high":      np.array([c.high for c in candles], dtype=np.float64),
                "low":       np.array([c.low for c in candles], dtype=np.float64),
                "close":     np.array([c.close for c in candles], dtype=np.float64),
                "volume":    np.array([c.volume for c in candles], dtype=np.float64),
            })
        return pd.DataFrame([
            {
                "timestamp": c.start_time,
                "open":      c.open,
                "high":      c.high,
                "low":       c.low,
                "close":     c.close,
                "volume":    c.volume,
            }
            for c in candles
        ])

    def get_current_candle(self, symbol: str) -> Optional[Candle]:
        """Return the still-open candle for a symbol, or None."""
        return self.current_candles.get(symbol)

    def reset(self, symbol: str = None):
        """
        Wipe aggregation state.  Called by DataManager.initialize() before
        each backtest run so that candle history does not bleed between runs.
        """
        if symbol:
            self.current_candles.pop(symbol, None)
            self.completed_candles.pop(symbol, None)
        else:
            self.current_candles.clear()
            self.completed_candles.clear()

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _ingest(
        self,
        symbol: str,
        price: float,
        volume: float,
        timestamp: datetime.datetime,
        open: float = None,
        high: float = None,
        low: float = None,
    ) -> Optional[Candle]:
        """
        Core aggregation logic shared by live and backtest paths.

        1. First tick for a symbol → open a new candle, return None.
        2. Elapsed time >= interval → close candle, fire callback, open next.
        3. Otherwise → update running candle (high/low/close/volume).

        The callback is fired synchronously so the strategy always receives
        a complete, closed bar.
        """
        if symbol not in self.current_candles:
            self.current_candles[symbol] = self._open_candle(symbol, price, volume, timestamp, open, high, low)
            return None

        current = self.current_candles[symbol]

        if (timestamp - current.start_time).total_seconds() >= self.interval_seconds:
            # ── Candle close ──────────────────────────────────────────────
            self.completed_candles[symbol].append(current) #Enrich the local stored candle history with the completed candle before firing the callback, so that the strategy can access it via get_candle_history() in the callback.
            if self.candle_completion_callback:
                try:
                    self.candle_completion_callback(symbol, current)
                except (TypeError, AttributeError, NameError):
                    raise  # structural defect in the callback path — fail loud, don't swallow
                except Exception as e:
                    logger.error(f"Candle callback error for {symbol}: {e}", exc_info=True)

            self.current_candles[symbol] = self._open_candle(symbol, price, volume, timestamp, open, high, low)
            return current
        else:
            # ── Candle update ─────────────────────────────────────────────
            # high/low MUST be forwarded (2026-08-28). They were dropped here
            # while _update_candle declared both parameters, so its
            # `high if high is not None else price` fallback made every row
            # after the first contribute only its CLOSE -- understating an
            # aggregated candle's high and overstating its low. Invisible at
            # one-row-per-candle (that path goes through _open_candle, which
            # always honoured them); it only bit when a candle spans multiple
            # rows, i.e. a derived timeframe such as 4h off a 1h cache.
            self._update_candle(current, price, volume, high, low)
            return None

    def flush_final_candle(self, symbol: str) -> Optional[Candle]:
        """
        Close the still-open final candle at end-of-backtest, mirroring
        _ingest's close sequence exactly (append → callback → pop). Idempotent:
        a second call finds no open candle and declines.

        No-lookahead: by the time this runs the replay loop has already fed
        every row, so the flushed candle exposes only data already seen —
        strictly less than an in-loop close, which opens the next candle on
        a later row.
        """
        current = self.current_candles.get(symbol)
        if current is None:
            logger.warning(f"flush_final_candle: no open candle for {symbol} — declining")
            return None

        self.completed_candles[symbol].append(current)
        if self.candle_completion_callback:
            try:
                self.candle_completion_callback(symbol, current)
            except (TypeError, AttributeError, NameError):
                raise  # structural defect in the callback path — fail loud, don't swallow
            except Exception as e:
                logger.error(f"Candle callback error for {symbol}: {e}", exc_info=True)

        self.current_candles.pop(symbol, None)
        return current

    def _open_candle(self, symbol, price, volume, timestamp, open=None, high=None, low=None) -> Candle:
        """Open a new candle aligned to the interval boundary."""
        aligned = self._align(timestamp)
        return Candle(
            symbol=symbol, 
            open=open  if open  is not None else price,
            high=high  if high  is not None else price,
            low=low    if low   is not None else price,
            close=price,
            volume=volume,
            start_time=aligned,
            end_time=aligned + datetime.timedelta(seconds=self.interval_seconds),
            tick_count=1,
        )

    @staticmethod
    def _update_candle(candle: Candle, price: float, volume: float, high: float = None, low: float = None):
        """Merge a tick into an open candle in-place."""
        candle.high      = max(candle.high, high if high is not None else price)
        candle.low       = min(candle.low,  low  if low  is not None else price)
        candle.close     = price
        candle.volume   += volume
        candle.tick_count += 1

    def _align(self, timestamp: datetime.datetime) -> datetime.datetime:
        """
        Floor timestamp to the nearest interval boundary using Unix epoch
        integer division.

        Example for interval_seconds=300:  09:03:47 → 09:00:00

        All price/candle timestamps in this codebase are naive datetimes
        that represent UTC instants (never local time). Naive
        datetime.timestamp()/datetime.fromtimestamp() silently interpret
        and re-emit through the LOCAL system timezone instead of UTC —
        a no-op for interval_seconds that are an exact multiple of the
        local UTC offset (e.g. 3600s: any whole-hour offset cancels
        through the floor), but WRONG for any interval_seconds that is
        not (e.g. 86400s/1d on a non-UTC machine), silently shifting
        every aligned start_time to a fixed non-zero hour every day.
        Confirmed root cause of run_059's silent all-bars zero forecast
        at 1d: FundingRateMeanReversionComponent's settlement-boundary
        check (hour % 8 == 0) never matched because daily candles landed
        on hour=01 (or 02 under DST), never hour=00. Explicit UTC
        round-trip below removes the local-timezone dependency entirely;
        1h (and any interval_seconds that already cancelled) is
        unaffected -- see tests/test_funding_rate_component.py.
        """
        ts = int(timestamp.replace(tzinfo=datetime.timezone.utc).timestamp())
        aligned_ts = (ts // self.interval_seconds) * self.interval_seconds
        return datetime.datetime.fromtimestamp(
            aligned_ts, tz=datetime.timezone.utc
        ).replace(tzinfo=None)


# ===========================================================================
# DataManager
#
# Unified live + backtest data manager with pluggable auxiliary feed support.
#
# New in this version
# ────────────────────
# register_feed(name, fetcher, window_seconds, agg)
#     Plug in any BaseFetcher subclass.  The feed's data is automatically:
#       • fetched and cached (same storage pipeline as price data)
#       • pre-merged into historical_data before backtest replay starts,
#         through a causality guard that REFUSES (AuxFeedCausalityError) to
#         attach a value whose declared `window_seconds` would end after the
#         bar it is being merged onto — see data/ADDING_A_FEED.md
#       • appended as extra columns to every candle history DataFrame
#         returned to the strategy
#     Registering feeds is optional — if none are registered the behaviour is
#     identical to the previous version.
#
# get_data_history(symbol, count)
#     Now returns an enriched DataFrame: OHLCV columns + one column per
#     registered feed.
#
# _enrich_and_notify(symbol, candle)
#     Called by CandleBuilder's callback.  Builds the enriched history
#     DataFrame and fires the strategy callback.  This is the only new
#     code path in the hot loop.
# ===========================================================================

class DataManager:
    """
    Single data manager for live trading and backtesting.

    Auxiliary feed registration example
    ─────────────────────────────────────
        from data.fetchers import FearGreedFetcher, FundingRateFetcher

        dm = DataManager(['BTCUSDT'], interval_seconds=300, mode='backtest')

        dm.register_feed(
            name           = 'fear_greed',
            fetcher        = FearGreedFetcher('2024-01-01', '2024-12-31', localStorage=True),
            window_seconds = 0,  # published instantaneously — no forward window
            agg            = 'last',
            fill           = 'carry_forward',  # a level: keep the last value (CUL-355)
            delay_seconds  = 86400,  # day D's value visible from D+1 (CUL-356)
        )
        dm.register_feed(
            name           = 'funding_rate',
            fetcher        = FundingRateFetcher('2024-01-01', '2024-12-31',
                                         symbols=['BTCUSDT'], localStorage=True),
            window_seconds = 0,  # published instantaneously — no forward window
            agg            = 'last',
            fill           = 'carry_forward',  # a level: keep the last value (CUL-355)
        )

        # load_data() and initialize() handle pre-merging automatically.
        # The strategy then receives a DataFrame with columns:
        #   timestamp, open, high, low, close, volume, fear_greed, funding_rate

    Live mode
    ─────────
    The live instances (live/instance.py) are fed completed candles and pass them
    to ingest_completed_rows(). A feed whose readings the live run computes (the
    market's columns) is pushed with push_feed_rows() and attached as in the
    backtest; other aux feeds are not supported live yet.
    """

    def __init__(
        self,
        symbols: List[str],
        interval_seconds: int,
        mode: str = "live",
        fetch_interval_seconds: Optional[int] = None,
        candle_completion_callback: Callable[[str, Candle], None] = None,
    ):
        """
        Args:
            symbols:                    Trading pairs, e.g. ['BTCUSDT'].
            interval_seconds:           Candle duration in seconds.
            mode:                       'live' or 'backtest'.
            fetch_interval_seconds:     Backtest and live (CUL-250). OHLCV is
                                        fetched/cached at THIS resolution instead of
                                        interval_seconds, and CandleBuilder aggregates
                                        the finer rows up to interval_seconds during
                                        replay -- e.g. fetch_interval_seconds=3600 with
                                        interval_seconds=14400 backtests a 4h strategy
                                        off an hourly cache. None (default) means fetch
                                        at interval_seconds directly, byte-identical to
                                        every existing caller. Must be <= interval_seconds
                                        and divide it evenly (fails loud otherwise) --
                                        CandleBuilder aggregates by elapsed wall-clock
                                        time against fixed interval boundaries, so a
                                        non-dividing source produces misaligned bars.
            candle_completion_callback: Forwarded to CandleBuilder.  Usually set
                                        after TradingBot construction via:
                                        data_manager.candle_builder.candle_completion_callback = ...
        """
        if mode not in ("live", "backtest"):
            raise ValueError(f"mode must be 'live' or 'backtest', got '{mode}'")

        self.symbols              = symbols
        self.interval_seconds     = interval_seconds
        self.mode                 = mode

        self.fetch_interval_seconds = (
            fetch_interval_seconds if fetch_interval_seconds is not None else interval_seconds
        )
        if self.fetch_interval_seconds > interval_seconds:
            raise ValueError(
                f"fetch_interval_seconds ({self.fetch_interval_seconds}) must be <= "
                f"interval_seconds ({interval_seconds}) -- CandleBuilder only aggregates "
                f"finer rows into coarser candles, never the reverse."
            )
        if interval_seconds % self.fetch_interval_seconds != 0:
            raise ValueError(
                f"interval_seconds ({interval_seconds}) must be evenly divisible by "
                f"fetch_interval_seconds ({self.fetch_interval_seconds}) -- a non-dividing "
                f"source produces candles misaligned to the interval grid."
            )

        # ── Registered auxiliary feeds ─────────────────────────────────────
        # Populated by register_feed().  Keys are the column names that will
        # appear in the enriched candle DataFrame (e.g. 'fear_greed').
        self._aux_feeds: Dict[str, AuxFeedConfig] = {}

        # ── Candle-level enrichment cache ──────────────────────────────────
        # In backtest mode: pre-merged aux columns keyed by symbol.
        #   _enrichment_data[symbol] = DataFrame with columns
        #   [timestamp, col1, col2, …] indexed to the same rows as historical_data.
        # In live mode: managed per-feed via AuxFeedConfig.live_value.
        self._enrichment_data: Dict[str, pd.DataFrame] = {}
        # Each pre-merged feed column's rows, sorted and read once: (key, feed) -> (its frame, times, values)
        self._enrichment_arrays: Dict[str, tuple] = {}

        # ── Shared aggregation engine ──────────────────────────────────────
        # CandleBuilder fires _enrich_and_notify() (not the strategy directly).
        # _enrich_and_notify() then adds aux columns and calls the real callback.
        self.candle_builder = CandleBuilder(
            interval_seconds=interval_seconds,
            candle_completion_callback=self._enrich_and_notify,
        )

        # ── Strategy-level callback ────────────────────────────────────────
        # Set externally after TradingBot is constructed.  This is what the
        # strategy ultimately receives (with an enriched DataFrame available
        # via get_candle_history()).
        self._strategy_callback: Optional[Callable[[str, Candle], None]] = (
            candle_completion_callback
        )

        # ── Live-only state ────────────────────────────────────────────────
        # Start of the last fetched candle fed by ingest_completed_rows (live).
        self._last_fed: Dict[str, pd.Timestamp] = {}
        # A feed's readings pushed by the live run (push_feed_rows): feed name -> [timestamp, name] rows.
        self._live_feed_rows: Dict[str, pd.DataFrame] = {}
        self._aux_feed_scope: Dict[str, Optional[str]] = {}   # a feed's declared scope (register_feed, D1)
        self._live_grids: Dict[str, tuple] = {}   # a pushed feed's rows on the grid, per push (_attach_aux_columns)

        # ── Backtest-only state ────────────────────────────────────────────
        self.historical_data: Dict[str, pd.DataFrame] = {}   # symbol → DataFrame
        self._cursor: Dict[str, int] = {}
        # topic 33: each historical frame's rows, read once (symbol -> (the frame, its rows' values)); see
        # _process_backtest_tick
        self._backtest_rows: Dict[str, tuple] = {}

    # -----------------------------------------------------------------------
    # Feed registration
    # -----------------------------------------------------------------------

    def register_feed(
        self,
        name: str,
        fetcher: BaseFetcher,
        window_seconds: float,
        agg: str = "last",
        required: bool = False,
        fill: str = "none",
        delay_seconds: float = 0.0,
        scope: Optional[str] = None,
    ) -> None:
        """
        Register an auxiliary data feed.

        Args:
            name:           Column name that will appear in the enriched
                            DataFrame, e.g. 'fear_greed', 'funding_rate',
                            'open_interest'.
            fetcher:        Any BaseFetcher subclass instance.  Must be
                            pre-configured with the correct date range and
                            symbols.
            window_seconds: REQUIRED — the causality declaration consumed by
                            the merge guard (see AuxFeedCausalityError).
                            How far past its own `timestamp` row this feed's
                            value aggregates: 0 for an instantaneous
                            observation (funding rate, fear & greed), or the
                            width of a forward window for a feed that
                            aggregates one (e.g. whale-footprint features,
                            window_seconds == their own bar_seconds). No
                            default — deny by default, per
                            data/ADDING_A_FEED.md.
            agg:            Aggregation function to apply when multiple
                            readings fall within one candle window:
                              'last' — most recent value  (default)
                              'mean' — average
                              'sum'  — sum
            required:       If True, an empty/absent cache for this feed at
                            merge time raises AuxFeedRequiredError on every
                            venue, including binance (see
                            _premerge_aux_feeds). Default False preserves
                            prior behavior: binance warns and fills NaN,
                            non-binance raises AuxFeedVenueError.
            fill:           What a bar with NO new reading gets (CUL-355):
                              'none'          -- NaN (default; an event /
                                                 per-bar count feed)
                              'carry_forward' -- the last known value, for
                                                 as long as no new reading
                                                 arrives (a level feed)
            delay_seconds:  Publication delay (CUL-356): a reading stamped T
                            becomes usable only from T + delay_seconds. 0 for
                            a value known at its own timestamp; 86400 for
                            fear & greed (day D's value visible from D+1).
            scope:          Whose rows the feed holds (2026-12-18, D1;
                            data/feed_registry.py FEED_SCOPE): 'per coin' -- a
                            symbol with no rows gets NaN (or the refusal of a
                            required feed), never another symbol's rows;
                            'market-wide' -- one series read whatever the
                            symbol. None (a caller that does not declare it,
                            the tests' direct registrations): as before 2026-12-18.

        Must be called before initialize() (backtest). Live runs do not
        support aux feeds yet (live/portfolio.py refuses a strategy needing one).
        """
        if agg not in ("last", "mean", "sum", "accrue"):
            raise ValueError(f"agg must be 'last', 'mean', 'sum' or 'accrue' — got '{agg}'")
        if fill not in ("none", "carry_forward"):
            raise ValueError(f"fill must be 'none' or 'carry_forward' — got '{fill}'")
        if not isinstance(delay_seconds, (int, float)) or isinstance(delay_seconds, bool) \
                or not math.isfinite(delay_seconds) or delay_seconds < 0:
            raise ValueError(f"delay_seconds must be a finite non-negative number — got {delay_seconds!r}")
        if not isinstance(window_seconds, (int, float)) or isinstance(window_seconds, bool) \
                or window_seconds < 0:
            raise ValueError(
                f"window_seconds must be a non-negative number — got {window_seconds!r}. "
                "This is a required causality declaration, not an optional tuning knob: "
                "see AuxFeedCausalityError / data/ADDING_A_FEED.md."
            )
        if scope not in (None, "per coin", "market-wide"):
            raise ValueError(f"scope must be 'per coin' or 'market-wide' — got {scope!r}")
        self._aux_feeds[name] = AuxFeedConfig(
            fetcher=fetcher, column=name, window_seconds=float(window_seconds), agg=agg,
            required=required, fill=fill, delay_seconds=float(delay_seconds),
        )
        self._aux_feed_scope[name] = scope
        logger.info(
            f"DataManager: registered aux feed '{name}' "
            f"(agg={agg}, fill={fill}, delay_seconds={delay_seconds}, "
            f"window_seconds={window_seconds})"
        )

    # -----------------------------------------------------------------------
    # Enrichment — called at every candle close
    # -----------------------------------------------------------------------

    def _enrich_and_notify(self, symbol: str, candle: Candle) -> None:
        """
        Internal callback wired into CandleBuilder.

        Steps:
        1. Build the base candle history DataFrame from CandleBuilder.
        2. If any aux feeds are registered, join their latest values as extra
           columns (see _attach_aux_columns).
        3. Fire the real strategy callback (_strategy_callback) with the
           enriched DataFrame available via get_data_history().

        This is the only code path that changes in the hot loop compared to the
        previous version.  If no feeds are registered, steps 1→3 degenerate to
        the same behaviour as before.
        """
        if self._strategy_callback:
            try:
                self._strategy_callback(symbol, candle)
            except Exception as e:
                logger.error(f"Strategy callback error for {symbol}: {e}", exc_info=True)

    def _attach_aux_columns(
        self, symbol: str, df: pd.DataFrame
    ) -> pd.DataFrame:
        """
        Merge registered aux feed values into a candle history DataFrame.

        For each registered feed:
          Backtest: use _enrichment_data[symbol] which was pre-merged at
                    initialize() time via merge_asof.  Simply select the rows
                    that overlap with df's timestamp range.
          Live:     use AuxFeedConfig.live_value (the most recently polled value)
                    broadcast as a constant column.

        Returns a new DataFrame with additional columns; the original is not
        mutated.  If a feed has no data for the requested window, the column is
        filled with NaN so the strategy can handle missing data gracefully.
        """
        
        if not self._aux_feeds or df.empty:
            return df

        result = df.copy()
        # Consecutive float feeds read from the same pre-merged rows are joined together (one lookup of the bars'
        # rows, the columns added in the feeds' order: _asof_lookup_many_with_causality_guard); the same values and
        # refusals as one join per feed (2026-12-18, a feed family's many columns).
        batch, batch_key = [], None

        def flush(result):
            if batch:
                result = _asof_lookup_many_with_causality_guard(
                    result, self._enrichment_arrays[batch_key][1], list(batch), self.interval_seconds)
                batch.clear()
            return result

        for name, feed in self._aux_feeds.items():
            if self.mode == "backtest":
                # Pre-merged data is keyed by symbol; may not exist for feeds
                # that are global (e.g. fear_greed uses its own key)
                key = symbol if symbol in self._enrichment_data else name
                enriched = self._enrichment_data.get(key)
                if enriched is None:
                    enriched = pd.DataFrame()
                cached = self._enrichment_arrays.get(key) if not enriched.empty else None
                if not enriched.empty and (cached is None or cached[0] is not enriched):
                    floats = [c for c in enriched.columns if c != "timestamp" and enriched[c].dtype == np.float64]
                    src = enriched[["timestamp", *floats]].sort_values("timestamp")
                    cached = self._enrichment_arrays[key] = (
                        enriched, src["timestamp"].to_numpy(dtype="datetime64[ns]"),
                        {c: src[c].to_numpy(dtype=np.float64) for c in floats})

                if cached is not None and name in cached[2]:   # a float column of the pre-merged rows
                    # Forward-fill: each candle gets the latest known value
                    # at or before its timestamp. `enriched` here is
                    # _enrichment_data, already causality-checked once by
                    # _premerge_aux_feeds; re-checked with the same declared
                    # window for defense-in-depth at this second join. The
                    # feed's rows are sorted and read once per run (the same
                    # join as merge_asof: _asof_lookup_with_causality_guard),
                    # every float column of the rows at once (one sort: the
                    # same order as a sort by timestamp of any one column).
                    if batch_key != key:
                        result = flush(result)
                        batch_key = key
                    batch.append((name, cached[2][name], self._attached_window(feed), name))
                    continue
                result = flush(result)
                if not enriched.empty and name in enriched.columns:
                    # A column that is not float64: merge_asof itself (its dtype rules).
                    result = _merge_asof_with_causality_guard(
                        result, enriched, name, self._attached_window(feed),
                        self.interval_seconds, feed_label=name,
                    )
                else:
                    result[name] = np.nan

            elif name in self._live_feed_rows:
                # Live mode, a feed whose readings the run pushes (push_feed_rows; the run's other coins): the
                # backtest's own transform and causality guard on the rows pushed so far. A bar after the last
                # pushed row of a per-bar feed (fill 'none') gets NaN: never an older bar's value as this bar's.
                # The rows on the grid are computed once per push (2026-12-18: a family's many columns) and joined
                # by the backtest's array lookup (the same join as merge_asof, _asof_lookup_with_causality_guard).
                result = flush(result)
                pushed = self._live_feed_rows[name]
                grid = self._live_grids.get(name)
                if grid is None or grid[0] is not pushed:
                    on_grid, window = self._feed_on_grid(name, feed, pushed)
                    on_grid = on_grid.sort_values("timestamp")
                    grid = self._live_grids[name] = (
                        pushed, on_grid["timestamp"].to_numpy(dtype="datetime64[ns]"),
                        on_grid[name].to_numpy(dtype=np.float64), window, on_grid["timestamp"].max())
                result = _asof_lookup_with_causality_guard(
                    result, grid[1], grid[2], name, grid[3], self.interval_seconds, feed_label=name,
                )
                if feed.fill == "none":
                    result.loc[result["timestamp"] > grid[4], name] = np.nan
            else:
                # Live mode: broadcast the latest polled value
                result[name] = feed.live_value  # None becomes NaN automatically

        return flush(result)

    def get_data_history(self, symbol: str, count: int = 1) -> pd.DataFrame:
        """
        Return the last `count` completed candles enriched with aux feed columns.

        This is the method strategies should call — it returns the full enriched
        DataFrame.  CandleBuilder.get_candle_history() returns OHLCV only and
        should not be called directly by strategies.
        """
        df = self.candle_builder.get_candle_history(symbol, count)
        

        return self._attach_aux_columns(symbol, df)

    # -----------------------------------------------------------------------
    # Backtest aux feed pre-merge
    # -----------------------------------------------------------------------

    def _premerge_aux_feeds(self, symbol: str, df: pd.DataFrame) -> pd.DataFrame:
        """
        Merge all registered aux feeds into a price DataFrame before replay.

        Called by initialize() for each symbol.  Uses pd.merge_asof with
        direction='backward' so each price row gets the most recent aux value
        at or before its timestamp — no look-ahead.

        The merged aux columns are also stored in _enrichment_data[symbol] so
        that _attach_aux_columns() can look them up at candle-close time during
        replay.

        Returns the enriched price DataFrame (aux columns added in-place on a
        copy).
        """
        if not self._aux_feeds:
            return df

        enriched = df.copy().sort_values("timestamp")

        for name, feed in self._aux_feeds.items():
            # Determine which symbol key to use for this feed.
            # Global feeds (e.g. fear_greed) store data under their own name;
            # per-symbol feeds (e.g. funding_rate) store under the trading symbol.
            feed_data = feed.fetcher.get_data(symbol)

            # D1: only a feed not declared per coin falls back to the fetcher's other series (a market-wide one has
            # one series under its own key); a per-coin feed with no rows for this symbol stays empty.
            if feed_data.empty and self._aux_feed_scope.get(name) != "per coin":
                all_data  = feed.fetcher.get_data()
                feed_data = (
                    next(iter(all_data.values()), pd.DataFrame())
                    if isinstance(all_data, dict)
                    else all_data
                )
                # Add these:
                # logger.debug(f"_premerge '{name}': feed_data columns={feed_data.columns.tolist()}")
                # logger.debug(f"_premerge '{name}': feed_data head=\n{feed_data.head(3)}")
                # logger.debug(f"_premerge '{name}': price df timestamp range: {df['timestamp'].min()} → {df['timestamp'].max()}")
                # # After
                # if not feed_data.empty and 'timestamp' in feed_data.columns:
                #     logger.debug(f"_premerge '{name}': feed timestamp range: {feed_data['timestamp'].min()} → {feed_data['timestamp'].max()}")
                # else:
                #     logger.debug(f"_premerge '{name}': feed_data is empty after lookup")
            if feed_data.empty or name not in feed_data.columns:
                exchange_id = getattr(feed.fetcher, "exchange_id", "binance")
                if feed.required:
                    raise AuxFeedRequiredError(
                        f"aux feed '{name}' (symbol={symbol}) is required but has no "
                        f"data on exchange '{exchange_id}' — looked for cache file "
                        f"'{feed.fetcher.cache_key(symbol)}'. Ingest '{name}' data for "
                        f"'{exchange_id}', or remove the component(s) that require it."
                    )
                if exchange_id != "binance":
                    raise AuxFeedVenueError(
                        f"aux feed '{name}' (symbol={symbol}) has no data on "
                        f"exchange '{exchange_id}' — looked for cache file "
                        f"'{feed.fetcher.cache_key(symbol)}'. Either ingest "
                        f"'{name}' data for '{exchange_id}', or drop '{name}' "
                        f"from extra_feeds for this run."
                    )
                logger.warning(
                    f"DataManager: no data for aux feed '{name}' "
                    f"(symbol={symbol}) — column will be all-NaN for every bar"
                )
                enriched[name] = np.nan
                continue

            # Apply the registered aggregation function to handle cases where
            # the aux feed has higher resolution than the price data
            # (e.g. funding rate every 8h, price every 1m)
            #
            # CUL-250 follow-up: this used to be gated on `feed.agg != "last"`,
            # skipping the resample step for every feed actually registered in
            # this codebase (core/backtester.py hardcodes agg='last' for all
            # feeds). That was harmless only because OHLCV was always fetched
            # at candle resolution, so at most one raw reading could ever fall
            # inside a candle's span. Once fetch_interval_seconds (CUL-250)
            # lets OHLCV be fetched finer than the candle, MULTIPLE raw aux
            # readings can land inside one candle's [start, start+interval)
            # span, and the un-resampled merge_asof(backward) against price
            # rows silently anchored to whichever price row happened to be
            # the candle's FIRST (opening) row -- discarding any aux update
            # that arrived between candle-open and candle-close. Resampling
            # unconditionally (agg='last' included) fixes this. CORRECTED
            # (CUL-355): a bucket with zero readings does NOT forward-fill by
            # itself -- the resample turns it into a NaN row, and the
            # causality guard's merge_asof(backward) then picks that NaN row
            # (measured: 78% NaN funding_rate on 1h bars). The feed's `fill`
            # decides it, just below. One reading is a no-op resample (proven
            # byte-identical in test_aux_feed_agg_last_resample.py), and
            # multiple readings correctly collapse to the freshest one via
            # the feed's own registered agg function.
            # CUL-255: origin='epoch' pins bucket boundaries to Unix epoch --
            # the same reference CandleBuilder._align() floors against (epoch
            # integer division), not pandas' default 'start_day' (anchors to
            # midnight of THIS FEED'S OWN first timestamp). The two schemes
            # agree for every interval that evenly divides a day (all
            # standard timeframes: 1m..1d), verified: identical bucket starts
            # regardless of feed start time. They silently diverge for an
            # interval that does NOT divide a day evenly (e.g. 7h): pandas'
            # default would anchor two feeds starting on different calendar
            # days to different phase offsets (23:00 vs 21:00 boundaries,
            # measured), while the price candle grid stays phase-locked to
            # epoch regardless of when its own data starts -- an aux bucket
            # boundary that silently drifts out of phase with the candle
            # boundary it is meant to align to. origin='epoch' removes the
            # dependency on the feed's own start time entirely.
            # CUL-356: a reading stamped T is usable only from T + the feed's
            # publication delay (fear & greed: 1 day, A8.4). Shifted before
            # the buckets are cut, so the bucket, the fill and the causality
            # guard all see the time the value became known.
            feed_data, effective_window_seconds = self._feed_on_grid(name, feed, feed_data)

            enriched = _merge_asof_with_causality_guard(
                enriched, feed_data, name, effective_window_seconds,
                self.interval_seconds, feed_label=name,
            )
            # D7 (2026-12-18, strategy_designer_v2/steps_cards/common/extra_series.md): a per-bar feed (fill 'none')
            # after its last row is empty, never its last row repeated: the live attach's rule, one rule for both.
            if feed.fill == "none" and len(feed_data):
                enriched.loc[enriched["timestamp"] > feed_data["timestamp"].max(), name] = np.nan
            logger.info(
                f"DataManager: pre-merged '{name}' into {symbol} "
                f"({feed_data[name].notna().sum()} non-null values)"
            )

        # Store for _attach_aux_columns() to use during replay
        # Keep only timestamp + aux columns (price columns already in historical_data)
        aux_cols = [name for name in self._aux_feeds]
        self._enrichment_data[symbol] = enriched[["timestamp"] + aux_cols].copy()

        return enriched

    def _feed_on_grid(self, name: str, feed: AuxFeedConfig, feed_data: pd.DataFrame):
        """A feed's readings on the bar grid, as the causality guard then joins them: shifted by the feed's
        publication delay, one row per bar (its agg), filled per its fill; with the window the guard checks. One
        transform for the backtest's pre-merge (_premerge_aux_feeds) and a live run's pushed rows (push_feed_rows).
        Extracted unchanged from _premerge_aux_feeds (2026-12-17, the market layer)."""
        if feed.delay_seconds:
            feed_data = feed_data.assign(
                timestamp=feed_data["timestamp"] + datetime.timedelta(seconds=feed.delay_seconds))
        if feed.agg != "accrue" and feed.window_seconds > self.interval_seconds:
            return self._coarser_on_grid(name, feed, feed_data)
        if feed.agg == "accrue":
            feed_data = accrue_on_grid(feed_data, name, float(getattr(feed.fetcher, "interval_seconds", 3600)),
                                       self.interval_seconds)
        else:
            feed_data = (
                feed_data
                .set_index("timestamp")
                .resample(f"{self.interval_seconds}s", origin="epoch")
                .agg({name: feed.agg})
                .reset_index()
            )
        # CUL-355: an empty bucket is a NaN row after the resample. A
        # level feed ('carry_forward') gets the last known value instead,
        # for as long as no new reading arrives (no age limit, operator
        # 2026-09-30) -- the pre-751d403e behaviour, when merge_asof ran
        # on the raw readings. Rows before the first reading stay NaN
        # (ffill never fills backwards). Causality is unchanged: a filled
        # row keeps its own bucket start, and its value comes from an
        # earlier reading. An event feed ('none') keeps the NaN.
        if feed.fill == "carry_forward":
            feed_data[name] = feed_data[name].ffill()
        # Resampling buckets raw readings into one row per bar-width
        # bucket, so the resampled row's own window is at least the
        # bucket width regardless of what each raw reading declared —
        # a 'sum'/'mean'/'last' over [T, T+interval_seconds) is exactly
        # the forward window whale features already declare on their own
        # grid, so this only ever widens (never narrows) the check.
        effective_window_seconds = max(feed.window_seconds, self.interval_seconds)
        return feed_data, effective_window_seconds

    def _attached_window(self, feed: AuxFeedConfig) -> float:
        """The window the per-bar attach re-checks a pre-merged row with: the feed's declared window, except for a
        series coarser than the bar (D6), whose rows on the grid each hold a value known at their own bar's close."""
        if feed.agg != "accrue" and feed.window_seconds > self.interval_seconds:
            return self.interval_seconds
        return feed.window_seconds

    def _coarser_on_grid(self, name: str, feed: AuxFeedConfig, feed_data: pd.DataFrame):
        """D6 (the operator, 2026-12-20; common/extra_series.md 4b): a series whose row covers a longer period than
        the bar (a day's volume on hourly bars, a week's on daily bars: any period against any shorter bar). Each row
        is published at its stamp + its period (`window_seconds`) + its declared delay (already added by the caller):
        it is read from the first bar that closes at or after that time, as a bar reads its own candle at its close,
        and kept until the next row: at most one period for a count (fill 'none': a period without a row is empty),
        as long as no new row comes for a level (fill 'carry_forward'). A series finer than the bar, or of the bar's
        own period, never comes here (the buckets above, unchanged). The same in backtest and live: both call
        _feed_on_grid.

        Why this can't leak: a row's value covers [stamp, stamp + period) and is known at stamp + period + delay; the
        first bar given it closes at or after that time, never before; the causality guard then checks each row on the
        grid against its own bar (its window is one bar: the row's value is known at that bar's close)."""
        bar_ns = int(self.interval_seconds) * 1_000_000_000
        ts = pd.to_datetime(feed_data["timestamp"])
        tz = ts.dt.tz
        pub = (ts + datetime.timedelta(seconds=feed.window_seconds)).astype("int64").to_numpy()
        start = -(-pub // bar_ns) * bar_ns - bar_ns          # the bar that closes at or after the publication
        start = pd.to_datetime(start, utc=tz is not None)
        if tz is not None:
            start = start.tz_convert(tz)
        on_grid = (
            pd.DataFrame({"timestamp": start, name: feed_data[name].to_numpy()})
            .set_index("timestamp")
            .resample(f"{self.interval_seconds}s", origin="epoch")
            .agg({name: "last"})                               # two rows in one bar: the latest published
        )
        if feed.fill == "carry_forward":
            on_grid[name] = on_grid[name].ffill()
        elif len(on_grid):
            keep = -(-int(feed.window_seconds) // int(self.interval_seconds))   # bars of one period
            grid = pd.date_range(on_grid.index[0], periods=len(on_grid) + keep - 1,
                                 freq=f"{self.interval_seconds}s")
            on_grid = on_grid.reindex(grid)
            on_grid[name] = on_grid[name].ffill(limit=keep - 1)
        on_grid = on_grid.rename_axis("timestamp").reset_index()
        return on_grid, self.interval_seconds

    # -----------------------------------------------------------------------
    # Shared public interface  (unchanged from previous version)
    # -----------------------------------------------------------------------

    def get_final_candle(self, symbol: str) -> Optional[Candle]:
        """Return the still-open candle at end-of-backtest (or current live candle)."""
        return self.candle_builder.get_current_candle(symbol)

    def flush_final_candle(self, symbol: str) -> Optional[Candle]:
        """
        Backtest-only: force-close the final still-open candle through the
        normal completion path so the last fetched bar is processed like any
        other (E-012). RAISES in live mode — a live run must never force-close
        a candle that is still genuinely forming.
        """
        if self.mode == "live":
            raise RuntimeError(
                "flush_final_candle is backtest-only; refusing to flush a "
                "live candle that may still be forming"
            )
        return self.candle_builder.flush_final_candle(symbol)

    def process_next_tick(self, symbol: str) -> Optional[Candle]:
        """
        Backtest: feed the row at the current cursor into CandleBuilder; return
        a completed Candle if the interval closed. Live uses ingest_completed_rows.
        """
        if self.mode == "live":
            raise RuntimeError("process_next_tick is backtest-only; live feeds ingest_completed_rows")
        return self._process_backtest_tick(symbol)

    def has_more_data(self, symbol: str) -> bool:
        """False when backtest data is exhausted; always True in live mode."""
        if self.mode == "live":
            return True
        if symbol not in self.historical_data:
            return False
        return self._cursor.get(symbol, 0) < len(self.historical_data[symbol])

    def advance(self, symbol: str, steps: int = 1) -> bool:
        """
        Move the backtest cursor forward.  No-op in live mode.
        Returns False when the end of historical data is reached.
        """
        if self.mode == "live":
            return True
        if symbol not in self.historical_data:
            logger.warning(f"advance: {symbol} not in historical_data")
            return False
        n = len(self.historical_data[symbol])
        new_idx = self._cursor.get(symbol, 0) + steps
        if new_idx >= n:
            self._cursor[symbol] = min(new_idx, n)
            logger.warning(f"DataManager: cursor reached end for {symbol}")
            return False
        self._cursor[symbol] = new_idx
        # logger.debug(f"DataManager: {symbol} cursor → {self._cursor[symbol]}")
        return True

    # -----------------------------------------------------------------------
    # Backtest-specific setup
    # -----------------------------------------------------------------------

    def initialize(self):
        """
        Prepare for a backtest run.

        1. Resets CandleBuilder state (clears candle history from previous run).
        2. Resets all cursors to 0.
        3. Pre-merges any registered aux feeds into each symbol's historical
           DataFrame so that enrichment during replay is a simple dict lookup.

        Must be called after historical_data has been populated and after all
        feeds have been registered via register_feed().
        """
        self.candle_builder.reset()
        self._enrichment_data.clear()
        self._enrichment_arrays.clear()

        for symbol, df in self.historical_data.items():
            self._cursor[symbol] = 0

            if self._aux_feeds:
                # Pre-merge aux data; the enriched DataFrame replaces the raw one
                # so that _process_backtest_tick feeds pre-enriched rows to CandleBuilder
                # (price columns are what CandleBuilder uses; aux columns ride along
                # and are picked up by _attach_aux_columns at get_candle_history time)
                if df.empty or 'timestamp' not in df.columns:
                    logger.error(f"No valid price data for {symbol} — skipping aux feed merge")
                    continue  # or return, depending on loop structure
                
                self._premerge_aux_feeds(symbol, df) 
                logger.info(
                    f"DataManager: {symbol} initialised with "
                    f"{len(self._aux_feeds)} aux feed(s) — "
                    f"{len(df)} rows"
                )
            else:
                logger.info(f"DataManager: {symbol} initialised ({len(df)} rows)")

    def fetch_historical_data(self, symbol: str, start_date, end_date, exchange: str = "binance",
                              allow_sealed: bool = False) -> pd.DataFrame:
        """
        Fetch raw OHLCV data for one symbol via CcxtFetcher and return it as
        a flat DataFrame.

        Typical call from BacktestEngine.load_data():
            self.historical_data[symbol] = self.data_manager.fetch_historical_data(
                symbol, start_date, end_date
            )
        followed by self.data_manager.initialize().

        `exchange` selects the CCXT exchange id that names the local cache
        file (see CcxtFetcher.cache_key());
        defaults to "binance" so existing call sites are unaffected unless
        they opt in (e.g. exchange="kraken" to reach kraken_XBTUSD_1h etc.).

        A backtest reads the local file only (operator 2026-11-18; data/coverage.py): no exchange call, no write.
        The requested days must be inside the file's coverage, else DataNotFetched propagates ("run the data tool").
        Holes inside the coverage are the exchange's own and are read as they are. (The former `localStorage`
        parameter, which only stopped a gap-fill being written back, is gone with the gap-fill.)

        Returns an empty DataFrame on failure.
        """
        logger.debug(f"Fetching OHLCV for {symbol}  {start_date} → {end_date}  (exchange={exchange})")

        data_folder = os.path.dirname(os.path.abspath(__file__))
        project_folder = os.path.dirname(data_folder)
        data_storage_dir = os.path.join(project_folder, "local_data")

        fetcher = HistoricalDataFetcher(
            start_date, end_date, [symbol],
            candle_interval_seconds=self.fetch_interval_seconds,
            exchange=exchange,
            localStorage=True,   # read the local file; a backtest never writes it (remote is off, below)
            data_dir = price_series.folder(data_storage_dir)   # spot's files, or the joined ones (data/price_series.py)
        )
        # Operator 2026-11-18: a backtest reads the local file only, never the exchange; its days must be inside the
        # file's coverage (data/coverage.py), else DataNotFetched. Fetching is the data tools' job.
        fetcher.remote = False
        try:
            # Range-check seal guard (CUL-203): refuse a request whose window
            # reaches into the holdout BEFORE fetching, complementing the
            # returned-rows guard below. Inside the try on purpose so its
            # SealedDataError rides the same `except SealedDataError: raise`
            # propagation and is never degraded to an empty frame.
            if not allow_sealed:
                _assert_request_window_unsealed(start_date, end_date, symbol)
            data = fetcher.get_data()   # {symbol: DataFrame}
            if symbol in data and not data[symbol].empty:
                is_continuous, gaps = fetcher.validate_data_continuity(symbol)
                logger.debug(f"  Records   : {len(data[symbol])}")
                logger.debug(
                    f"  Date range: {data[symbol]['timestamp'].min()} "
                    f"to {data[symbol]['timestamp'].max()}"
                )
                logger.debug(f"  Continuous: {is_continuous}")
                if not is_continuous:
                    logger.warning(f"  {len(gaps)} gap(s) detected in {symbol} data")

                # Seal guard on the READ path (2026-08-19).
                #
                # The 7 committed Binance caches physically contain sealed 2026
                # rows -- the seal guards added earlier block NEW leaks but never
                # removed the existing ones (BTCUSDT_1h.csv alone carries 4,344
                # rows >= 2026-01-01), and those files are now also on the shared
                # culi.to server. Trimming them is the eventual fix, but it
                # changes their content hash and therefore data_sha256, forcing a
                # rebaseline of the reference run; this guard gets the protection
                # today without that cost.
                #
                # Placed on the RETURNED frame, deliberately, not in
                # BaseFetcher._load_local: that frame feeds _merge_and_store, so
                # clamping there would silently rewrite the caches on the next
                # save -- turning a read guard into an uncontrolled data
                # mutation, which is the separate bug already tracked against
                # this same read path.
                #
                # Expected to be a no-op for every legitimate run: get_data()
                # already bounds by the requested window and every non-holdout
                # window ends <= 2025-12-31, so there is nothing past the seal to
                # drop. It bites only on a request that reaches into the sealed
                # range -- which is exactly the thing to refuse.
                if not allow_sealed:
                    _assert_no_sealed_rows(data[symbol], symbol)
                return data[symbol]
            else:
                logger.warning(f"No OHLCV data available for {symbol}")
                return pd.DataFrame()
        except DataNotFetched:
            # MUST propagate, like the seal guard below: days never fetched are not "no data".
            raise
        except SealedDataError:
            # MUST propagate. The blanket handler below degrades every failure to
            # an empty DataFrame, which would silently defeat the seal guard
            # entirely — the caller would see "no data" and move on, exactly the
            # quiet outcome the guard exists to prevent. Same convention, and the
            # same reason, as base_fetcher._load_local's tz-aware guard.
            raise
        except Exception as e:
            logger.error(f"Error fetching OHLCV for {symbol}: {e}", stack_info=True, exc_info=True)
            return pd.DataFrame()

    # -----------------------------------------------------------------------
    # Live mode
    # -----------------------------------------------------------------------

    def ingest_completed_rows(self, symbol: str, rows: pd.DataFrame) -> int:
        """
        Live: feed completed fetched candles (each fetch_interval_seconds long,
        `timestamp` = candle start, naive UTC) through the backtest's own path,
        CandleBuilder.add_row, in time order. Rows at or before the last one
        already fed are skipped. Returns the number of rows fed.

        A bar closes as soon as its last fetched candle is in (e.g. a daily bar
        once its 23:00 hourly candle is complete), through the same close
        sequence as CandleBuilder's end-of-data flush, instead of waiting for the
        first candle of the next bar: the decision comes one poll after the bar
        ends, not one fetch interval later. When that last candle never comes (no
        trade in that hour), the bar closes the backtest's way, on the next bar's
        first candle.

        Why this can't leak: the caller passes only candles whose whole period
        has passed; a bar is closed only once all of its period has passed.
        """
        if self.mode != "live":
            raise RuntimeError("ingest_completed_rows is live-only")
        fed = 0
        step = datetime.timedelta(seconds=self.fetch_interval_seconds)
        for _, row in rows.sort_values("timestamp").iterrows():
            ts = pd.Timestamp(row["timestamp"])
            last = self._last_fed.get(symbol)
            if last is not None and ts <= last:
                continue
            self.candle_builder.add_row(row, symbol)
            self._last_fed[symbol] = ts
            fed += 1
            current = self.candle_builder.get_current_candle(symbol)
            if current is not None and ts.to_pydatetime() + step >= current.end_time:
                self.candle_builder.flush_final_candle(symbol)
        return fed

    def push_feed_rows(self, name: str, rows: pd.DataFrame) -> int:
        """
        Live: a registered feed's readings, as the live run computes them (the run's other coins, from their completed
        candles: live/portfolio_run.py), columns `timestamp` and `name`. Rows at or before the last
        one pushed are skipped (a reading is pushed once). Returns the number of rows kept. They are attached at each
        bar close by _attach_aux_columns through the backtest's transform and causality guard.

        Why this can't leak: the run pushes a row only once its bar has ended (all the candles it is built from have
        passed); the causality guard refuses a row whose declared window would end after the bar it is attached to.
        """
        if self.mode != "live":
            raise RuntimeError("push_feed_rows is live-only (the backtest pre-merges its feeds)")
        if name not in self._aux_feeds:
            raise KeyError(f"push_feed_rows: feed '{name}' is not registered")
        rows = rows[["timestamp", name]].sort_values("timestamp")
        prev = self._live_feed_rows.get(name)
        if prev is not None and len(prev):
            rows = rows[rows["timestamp"] > prev["timestamp"].iloc[-1]]
            if len(rows):
                self._live_feed_rows[name] = pd.concat([prev, rows], ignore_index=True)
        elif len(rows):
            self._live_feed_rows[name] = rows.reset_index(drop=True)
        return len(rows)

    def _aux_feed_poll_loop(self, name: str, feed: AuxFeedConfig):
        """
        Refresh one aux feed's live_value, once per candle interval, while
        self.running. Kept for live aux feeds (not wired yet: live/portfolio.py
        refuses a strategy needing one); its delay rule is tested in
        tests/test_aux_feed_delay.py.

        Polls once per candle interval (no need to poll faster than the candle
        closes).  On each poll, calls fetcher.get_data() which returns from
        the local cache if the data is still fresh, or re-fetches if needed.
        """
        while self.running:
            try:
                # Refresh feed data (fetcher handles caching internally)
                now = datetime.datetime.utcnow()
                data = feed.fetcher.get_data()

                if isinstance(data, dict):
                    # Global feeds return {key: DataFrame}
                    df = next(iter(data.values()), pd.DataFrame())
                else:
                    df = data

                if not df.empty and feed.column in df.columns:
                    # Forward-fill to now: take the row with the largest
                    # timestamp <= current time minus the feed's publication
                    # delay (CUL-356: the same rule as the backtest merge)
                    df_sorted = df.sort_values("timestamp")
                    known_by = now - datetime.timedelta(seconds=feed.delay_seconds)
                    past = df_sorted[df_sorted["timestamp"] <= pd.Timestamp(known_by)]
                    if not past.empty:
                        feed.live_value = float(past[feed.column].iloc[-1])
                        logger.debug(f"Aux feed '{name}': live_value = {feed.live_value}")

            except Exception as e:
                logger.error(f"Aux feed poll error for '{name}': {e}", exc_info=True)

            time.sleep(self.interval_seconds)   # poll once per candle interval

    def _process_backtest_tick(self, symbol: str) -> Optional[Candle]:
        """Feed the row at the current cursor to CandleBuilder."""
        if symbol not in self.historical_data:
            return None
        df  = self.historical_data[symbol]
        idx = self._cursor.get(symbol, 0)
        if idx >= len(df):
            return None
        # The frame's rows are read once (topic 33, 2026-11-20: reading one row per bar as a pandas Series was 7 % of
        # an hourly backtest), with add_row's own conversion (CandleBuilder.row_values), from the same cells. A frame
        # replaced in historical_data is read again.
        cached = self._backtest_rows.get(symbol)
        if cached is None or cached[0] is not df:
            cols = {c: df[c].tolist() for c in ("timestamp", "open", "high", "low", "close", "volume") if c in df.columns}
            rows = [CandleBuilder.row_values(lambda k, i=i: cols[k][i], cols.__contains__) for i in range(len(df))]
            cached = self._backtest_rows[symbol] = (df, rows)
        return self.candle_builder.add_values(symbol, cached[1][idx])


# ===========================================================================
# Backward-compatibility re-export
# Code that did:  from data.data_manager import HistoricalDataFetcher
# continues to work unchanged.
# ===========================================================================
__all__ = [
    "Candle",
    "CandleBuilder",
    "DataManager",
    "AuxFeedConfig",
    "HistoricalDataFetcher",   # re-exported from ccxt_fetcher
]
