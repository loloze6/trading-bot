"""Stage (a)'s checks (record: runs/NIGHT_20261218_DATA_MECHANISM_RUN.md; card: common/extra_series.md): each claim of
the review card tested on the real local files, through the engine's own registration and join.

  VENV_PYTHON -I strategy_designer_v2/steps_cards/runs/night_20261218/data_mechanism/mechanism_checks.py

`view()` does what BacktestEngine.load_data and the replay do for one coin and one bar: the price file read by
DataManager.fetch_historical_data, each feed built by its FEED_REGISTRY factory, read from its file only
(`remote` False, as the engine sets it), registered with its four declarations (window, agg, fill, delay), the
pre-merge, then the candles replayed one by one; at each candle's close it keeps the last row of
DataManager.get_data_history (what a strategy's components receive). Each check compares that view with the file's own
rows. Writes mechanism_checks.json beside this file.

Why this cannot leak: it reads stored files and runs no strategy; no decision reads its output.
"""
import json
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[4]
BOT = REPO / "trading-bot"
sys.path.insert(0, str(BOT))
LOCAL = BOT / "local_data"

from data.data_manager import DataManager, AuxFeedCausalityError  # noqa: E402
from data.coverage import DataNotFetched  # noqa: E402
from data.feed_registry import (BAR, FEED_AGG, FEED_DELAY_SECONDS, FEED_FILL, FEED_REGISTRY,  # noqa: E402
                                FEED_WINDOW_SECONDS)

import logging  # noqa: E402
logging.disable(logging.WARNING)


def view(symbol, bar_s, feeds, start, end, fetch_s=None):
    """The row a strategy receives at each bar's close: {bar start: {column: value}}."""
    dm = DataManager([symbol], interval_seconds=bar_s, mode="backtest", fetch_interval_seconds=fetch_s)
    price = dm.fetch_historical_data(symbol, start, end, exchange="kraken")
    for name in feeds:
        on_bar = FEED_WINDOW_SECONDS[name] == BAR
        opt = {"bar_seconds": bar_s} if on_bar else {}
        f = FEED_REGISTRY[name]([symbol], start, end, data_dir=str(LOCAL), exchange="kraken", **opt)
        if getattr(f, "outside_source", False):
            f.remote, f.localStorage = False, True
        dm.register_feed(name=name, fetcher=f, window_seconds=bar_s if on_bar else FEED_WINDOW_SECONDS[name],
                         agg=FEED_AGG[name], fill=FEED_FILL[name], delay_seconds=FEED_DELAY_SECONDS[name],
                         required=True)
    dm.historical_data = {symbol: price}
    seen = {}

    def cb(sym, candle):
        row = dm.get_data_history(sym, 1).iloc[-1]
        seen[pd.Timestamp(row["timestamp"])] = {k: (None if pd.isna(row[k]) else float(row[k]))
                                                for k in row.index if k != "timestamp"}
    dm._strategy_callback = cb
    dm.initialize()
    while dm.has_more_data(symbol):
        dm.process_next_tick(symbol)
        dm._cursor[symbol] += 1
    dm.flush_final_candle(symbol)
    return seen


def funding_file(symbol):
    df = pd.read_csv(LOCAL / f"krakenfutures_{symbol}_funding_1h.csv", parse_dates=["timestamp"])
    return df.dropna(subset=["funding_rate"]).sort_values("timestamp").reset_index(drop=True)


def check_faster_than_bar(out):
    """Funding (hourly rows, Kraken's own from 2025-12-10) on 1h, 4h (built from 1h rows) and 1d bars: each bar's value
    against the file's rows stamped inside the bar, summed (agg 'accrue')."""
    sym, start, end = "BTCUSD", "2026-01-01", "2026-06-30"
    f = funding_file(sym)
    f = f[(f.timestamp >= start) & (f.timestamp < "2026-07-01")]
    res = {}
    for label, bar_s, fetch_s in [("1h", 3600, None), ("4h_from_1h", 14400, 3600), ("1d", 86400, None)]:
        t0 = time.time()
        v = view(sym, bar_s, ["funding_rate"], start, end, fetch_s)
        secs = time.time() - t0
        expect = f.set_index("timestamp")["funding_rate"].resample(f"{bar_s}s", origin="epoch").sum()
        n = same = 0
        worst = 0.0
        for t, row in v.items():
            if t not in expect.index or row.get("funding_rate") is None:
                continue
            n += 1
            d = abs(row["funding_rate"] - expect[t])
            worst = max(worst, d)
            same += d < 1e-15
        hours_per_bar = f.set_index("timestamp")["funding_rate"].resample(f"{bar_s}s", origin="epoch").count()
        res[label] = {"bars": len(v), "bars_compared": n, "equal_to_sum_of_rows_inside": same, "max_abs_diff": worst,
                      "rows_per_bar_median": float(hours_per_bar.median()), "seconds": round(secs, 1)}
    out["faster_than_bar_funding"] = res


def check_slower_than_bar(out):
    """Daily series on hourly bars. (1) A per-day count (window one day: the perpetual's volumes) -> refused by the
    causality guard. (2) A daily level (window 0: the S&P 500, stamped when published) -> which hourly bar first reads
    each new value, against its stamp."""
    sym = "BTCUSD"
    res = {}
    try:
        view(sym, 3600, ["perp_buy_volume"], "2024-01-01", "2024-01-31")
        res["perp_buy_volume_on_1h"] = "attached (not expected)"
    except AuxFeedCausalityError as e:
        res["perp_buy_volume_on_1h"] = "refused: " + str(e)[:160]
    v = view(sym, 3600, ["sp500"], "2024-01-01", "2024-03-31")
    sp = pd.read_csv(LOCAL / "fred_SP500_1d.csv", parse_dates=["timestamp"]).sort_values("timestamp")
    sp = sp[(sp.timestamp >= "2024-01-01") & (sp.timestamp <= "2024-03-31")]
    first_bar_reading = {}
    prev = None
    for t in sorted(v):
        x = v[t].get("sp500")
        if x is not None and x != prev:
            first_bar_reading[x] = t
        prev = x
    lags = []
    for _, r in sp.iterrows():
        t = first_bar_reading.get(float(r["sp500"]))
        if t is not None:
            lags.append((t + pd.Timedelta(hours=1) - r["timestamp"]).total_seconds() / 3600)   # read at the bar's close
    res["sp500_on_1h"] = {"values": len(sp), "matched": len(lags),
                          "hours_from_stamp_to_first_decision_min": min(lags), "max": max(lags),
                          "stamp_hour_utc": sorted(set(int(h) for h in sp.timestamp.dt.hour))}
    out["slower_than_bar"] = res


def check_irregular(out):
    """The S&P 500 (US trading days only) on daily bars: weekends and holidays carry the last close (fill
    'carry_forward'); each value first read by the bar of the day it is stamped (23:00 of the next trading day)."""
    v = view("BTCUSD", 86400, ["sp500"], "2024-01-01", "2024-12-31")
    sp = pd.read_csv(LOCAL / "fred_SP500_1d.csv", parse_dates=["timestamp"]).sort_values("timestamp")
    s = sp.set_index("timestamp")["sp500"]
    n = ok = carried = 0
    for t, row in v.items():
        known = s[s.index < t + pd.Timedelta(days=1)]       # stamped before the bar's close
        if known.empty or row.get("sp500") is None:
            continue
        n += 1
        ok += abs(known.iloc[-1] - row["sp500"]) < 1e-9
        carried += known.index[-1] < t                      # no new value inside this bar: an older one carried
    out["irregular_sp500_1d"] = {"bars": n, "equal_to_last_stamped_before_close": ok,
                                 "bars_carrying_an_older_value": carried}


def check_delay(out):
    """Fear and Greed (delay one day) on daily and hourly bars: which day's value each bar reads."""
    fg = pd.read_csv(LOCAL / "fear_greed_daily.csv", parse_dates=["timestamp"]).set_index("timestamp")["fear_greed"]
    res = {}
    for label, bar_s in [("1d", 86400), ("1h", 3600)]:
        v = view("BTCUSD", bar_s, ["fear_greed"], "2024-01-01", "2024-02-29")
        n = prev_day = 0
        for t, row in v.items():
            if row.get("fear_greed") is None:
                continue
            n += 1
            d = t.normalize() - pd.Timedelta(days=1)
            prev_day += d in fg.index and fg[d] == row["fear_greed"]
        res[label] = {"bars": n, "reads_the_previous_days_value": prev_day}
    out["delay_fear_greed"] = res


def check_missing(out):
    """(1) A per-day count with a hole inside its coverage (fill 'none'): the bar is empty. (2) A window past the file's
    coverage: refused (DataNotFetched). (3) The funding feed (fill 'carry_forward', agg 'accrue') after its file's last
    row, inside the coverage: what the bars carry."""
    res = {}
    # (1) the perpetual's volumes: days without a row inside the coverage, on 41 coins
    holes = {}
    for p in sorted(LOCAL.glob("krakenfutures_*_analytics_1d.csv")):
        df = pd.read_csv(p, parse_dates=["timestamp"])
        days = pd.date_range(df.timestamp.min(), df.timestamp.max(), freq="D")
        miss = len(days) - df.timestamp.nunique()
        if miss:
            holes[p.name] = miss
    res["perp_analytics_files_with_missing_days"] = holes
    # (2) outside coverage
    try:
        view("XMRUSD", 86400, ["taker_buy_volume"], "2024-01-01", "2024-03-31")
        res["taker_XMR_past_coverage"] = "ran (not expected)"
    except DataNotFetched as e:
        res["taker_XMR_past_coverage"] = "refused: " + str(e)[:140]
    # (3) a funding file whose coverage ends after its last row?
    import yaml
    cov = yaml.safe_load((LOCAL / "coverage.yaml").read_text())["files"]
    late = {}
    for p in sorted(LOCAL.glob("krakenfutures_*_funding_1h.csv")):
        df = pd.read_csv(p, usecols=["timestamp"], parse_dates=["timestamp"])
        last_row = df.timestamp.max()
        cov_end = max(pd.Timestamp(e["end"]) for e in cov.get(p.name, [])) if cov.get(p.name) else None
        if cov_end is not None and cov_end - last_row.normalize() > pd.Timedelta(days=1):
            late[p.name] = {"last_row": str(last_row), "coverage_end": str(cov_end.date())}
    res["funding_files_coverage_past_last_row"] = late
    out["missing"] = res


def check_accrue_after_last_row(out):
    """A rate feed (agg 'accrue', fill 'carry_forward') past its last row, on a copy of a real file cut at a day D:
    the bars after D. In-memory only (the stored file is not touched)."""
    from data.data_manager import accrue_on_grid
    f = funding_file("BTCUSD")
    f = f[(f.timestamp >= "2026-03-01") & (f.timestamp < "2026-03-11")]   # 10 days, then nothing
    g = accrue_on_grid(f, "funding_rate", 3600, 86400)
    grid = pd.DataFrame({"timestamp": pd.date_range("2026-03-01", "2026-03-20", freq="D")})
    m = pd.merge_asof(grid, g, on="timestamp", direction="backward")
    m["funding_rate"] = m["funding_rate"].ffill()
    after = m[m.timestamp >= "2026-03-11"]
    out["accrue_after_last_row"] = {
        "last_day_with_rows": "2026-03-10", "its_funding": float(g.iloc[-1]["funding_rate"]),
        "days_after_with_a_value": int(after.funding_rate.notna().sum()),
        "value_they_carry": sorted(set(after.funding_rate.round(12).tolist())),
    }


def check_order(out):
    """Which row a bar reads: on 1h bars, the funding row stamped at the bar's start (in force during the bar, published
    at its start); on 1d bars the trade count of that day's own rows (the bar itself, done by its close)."""
    f = funding_file("BTCUSD").set_index("timestamp")["funding_rate"]
    v = view("BTCUSD", 3600, ["funding_rate"], "2026-02-01", "2026-02-07")
    same_start = sum(1 for t, r in v.items() if t in f.index and r["funding_rate"] == f[t])
    nxt = sum(1 for t, r in v.items() if t + pd.Timedelta(hours=1) in f.index and r["funding_rate"] == f[t + pd.Timedelta(hours=1)]
              and f[t + pd.Timedelta(hours=1)] != f.get(t))
    px = pd.read_csv(LOCAL / "kraken_BTCUSD_1d.csv", parse_dates=["timestamp"]).set_index("timestamp")
    v2 = view("BTCUSD", 86400, ["trade_count"], "2024-01-01", "2024-01-31")
    own = sum(1 for t, r in v2.items() if r.get("trade_count") == float(px.loc[t, "number_of_trades"]))
    out["order"] = {"funding_1h_bars": len(v), "reads_row_stamped_at_bar_start": same_start,
                    "reads_row_stamped_at_bar_close": nxt,
                    "trade_count_1d_bars": len(v2), "reads_its_own_days_count": own}


def check_cross_coin(out):
    """DataManager._premerge_aux_feeds, when a feed has no rows for the coin: it takes the first coin's rows of the
    fetcher's get_data() (meant for a market-wide feed). A two-coin DataManager whose fetcher has rows for coin A only."""
    from data.fetchers.base_fetcher import BaseFetcher

    class TwoCoins(BaseFetcher):
        def __init__(self):
            self.data = {"AAAUSD": pd.DataFrame({"timestamp": pd.date_range("2024-01-01", periods=5, freq="D"),
                                                 "x": [1.0, 2.0, 3.0, 4.0, 5.0]}),
                         "BBBUSD": pd.DataFrame(columns=["timestamp", "x"])}
            self.exchange_id = "binance"

        def get_data(self, symbol=None):
            return self.data if symbol is None else self.data.get(symbol, pd.DataFrame())

        def cache_key(self, symbol=None):
            return f"t_{symbol}"

        def _fetch_remote(self, *a):
            return pd.DataFrame()

    dm = DataManager(["AAAUSD", "BBBUSD"], interval_seconds=86400, mode="backtest")
    dm.register_feed("x", TwoCoins(), window_seconds=0, agg="last", fill="carry_forward")
    bars = pd.DataFrame({"timestamp": pd.date_range("2024-01-01", periods=5, freq="D"), "open": 1.0, "high": 1.0,
                         "low": 1.0, "close": 1.0, "volume": 1.0})
    got = dm._premerge_aux_feeds("BBBUSD", bars)["x"].tolist()
    out["cross_coin_fallback"] = {"coin_B_has_rows": 0, "coin_B_bars_get": got,
                                  "defect": bool(pd.notna(got).any())}


def main():
    out = {}
    for fn in (check_faster_than_bar, check_slower_than_bar, check_irregular, check_delay, check_missing,
               check_accrue_after_last_row, check_order, check_cross_coin):
        t0 = time.time()
        try:
            fn(out)
        except Exception as e:   # a failed check is recorded, not hidden
            out[fn.__name__] = f"ERROR {type(e).__name__}: {e}"
        print(fn.__name__, round(time.time() - t0, 1), "s", flush=True)
    (HERE / "mechanism_checks.json").write_text(json.dumps(out, indent=1, default=str))
    print(json.dumps(out, indent=1, default=str))


if __name__ == "__main__":
    main()
