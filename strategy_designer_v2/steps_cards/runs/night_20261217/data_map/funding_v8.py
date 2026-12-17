"""Stage C of the data map (record: runs/NIGHT_20261217_DATA_MAP_RUN.md): what the live portfolio (v8 on 24 coins,
trading-bot/portfolios/v8_24coins/portfolio.json) would have paid or received in perpetual funding, year by year.

  VENV_PYTHON -I strategy_designer_v2/steps_cards/runs/night_20261217/data_map/funding_v8.py

The portfolio's days are common/portfolio_book.py's (`Book.daily`, unchanged: the return after measured costs). On each
coin-day the position is the one `Book.daily` sizes (the strategies' positions at the previous close x weight x the
file's multiplier x the unit ratio), and funding = that position x the day's funding (the sum of the day's rates: a
long pays a positive rate, a short receives it). The portfolio's daily funding is the mean over the coins it holds that
day, as its daily return is (combine.py, rule 6).

The day's funding of a coin, in this order:
  1. Kraken Futures (the venue), hourly rates summed over the day: live_preparation/funding/data/kraken (fetched
     2026-12-02, from 2025-11-27);
  2. Binance USD-M (a stand-in), the 8-hour rates summed over the day: live_preparation/funding/data/binance;
  3. assumed: the median, that day, of the coins with a rate (a coin not listed yet, and the five final coins: their
     funding is never read, data_use.md);
  4. assumed: the median daily rate of every coin-day with one (before 2019-09: no perpetual of these coins).
Writes funding_v8.json beside this script.

Why this cannot leak: it prices a finished portfolio with funding read after the fact; no decision reads it.
"""
import json, sys
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[4]
sys.path.insert(0, str(REPO / "strategy_designer_v2/steps_cards/common"))
import portfolio_book as pb  # noqa: E402

FUND = REPO / "live_preparation/funding/data"
FINAL = {"XLM", "SOL", "UNI", "LINK", "SHIB"}


def daily_rates(coins):
    """{coin: Series day -> (rate, source)} for the coins whose funding may be read."""
    out = {}
    for c in coins:
        if c in FINAL:
            continue
        parts = []
        for src in ("kraken", "binance"):
            f = FUND / src / f"{c}.csv.gz"
            if f.exists():
                x = pd.read_csv(f)
                x["day"] = pd.to_datetime(x.time_utc).dt.tz_localize(None).dt.normalize()
                parts.append(x.groupby("day").rate.sum().rename(src))
        out[c] = pd.concat(parts, axis=1) if parts else pd.DataFrame()
    return out


def main():
    b = pb.Book()
    import backtest as bt
    w = pd.Series(b.weights).reindex(b.R.columns).fillna(0.0)
    have = b.R.notna()
    m = b.m[:, None]
    alloc = (b.P * w).where(have, 0.0).mul(b.m, axis=0).sum(axis=1)            # Book.daily's alloc, K = 1
    keep = (have & (w > 0)).any(axis=1)
    _, ratio = bt.units(alloc, b.money, b.unit)
    pos = (alloc * ratio)                                                         # the position that earns the day
    base = b.daily()

    rates = daily_rates(b.coins)
    ix = b.R.index
    day = ix.get_level_values("day")
    coin = np.asarray(b.coin)
    rate = pd.Series(np.nan, index=ix)
    src = pd.Series("", index=ix, dtype=object)
    for c, r in rates.items():
        if r.empty:
            continue
        sel = coin == c
        dd = day[sel]
        for s in ("binance", "kraken"):                                          # kraken last: it wins
            if s in r:
                v = r[s].reindex(dd).to_numpy()
                ok = ~np.isnan(v)
                idx = np.where(sel)[0][ok]
                rate.iloc[idx] = v[ok]
                src.iloc[idx] = s
    med_day = rate.groupby(level="day").median()
    overall = float(rate.median())
    miss = rate.isna()
    fill = med_day.reindex(day[miss.to_numpy()]).to_numpy()
    src[miss & ~np.isnan(pd.Series(med_day.reindex(day).to_numpy(), index=ix))] = "assumed: that day's median"
    rate[miss] = fill
    still = rate.isna()
    rate[still] = overall
    src[still] = "assumed: overall median"

    paid = (pos * rate)[keep]                                                    # a long pays a positive rate
    f_day = paid.groupby(level="day").mean()
    net = base - f_day.reindex(base.index).fillna(0.0)

    def year_rows():
        rows = []
        for y, g in f_day.groupby(f_day.index.year):
            sel = keep & (day.year == y)
            s = src[sel]
            long_ = (pos * rate)[sel & (pos > 0)].groupby(level="day").sum() / keep[day.year == y].groupby(level="day").sum()
            rows.append(dict(year=int(y), days=int(len(g)), return_pts=round(100 * float(base[base.index.year == y].sum()), 2),
                             funding_pts=round(100 * float(g.sum()), 2),
                             of_which_long_pts=round(100 * float(long_.sum()), 2),
                             mean_daily_rate_pct=round(100 * float(rate[sel].mean()), 4),
                             source_shares={k: round(float(v), 3) for k, v in s.value_counts(normalize=True).items()}))
        return rows

    # by strategy (the designer, 2026-12-17: which strategies and years pay most): each strategy's share of the same
    # position (its column of Book.daily's alloc), times the unit ratio and the day's rate, averaged as the portfolio
    rate_np = rate.to_numpy()
    by_strategy = {}
    for col in b.R.columns:
        a = (b.P[col] * w[col]).where(have[col], 0.0) * b.m
        f = ((a * ratio).to_numpy() * rate_np)
        f = pd.Series(f, index=ix)[keep].groupby(level="day").sum() / keep.groupby(level="day").sum().reindex(
            pd.Series(f, index=ix)[keep].groupby(level="day").sum().index)
        yearly = f.groupby(f.index.year).sum()
        by_strategy[pb.short(col)] = {"pts_per_year": round(100 * float(f.sum()) / (len(base) / 365.0), 3),
                                      "worst_year": int(yearly.idxmax()), "worst_year_pts": round(100 * float(yearly.max()), 2),
                                      "net_long_share": round(float((a[keep] > 0).sum() / max(1, (a[keep] != 0).sum())), 3)}
    yrs = len(base) / 365.0
    out = dict(portfolio="trading-bot/portfolios/v8_24coins/portfolio.json", days=len(base),
               period=f"{base.index.min().date()} to {base.index.max().date()}",
               funding_pts_per_year=round(100 * float(f_day.sum()) / yrs, 2),
               mean_abs_position=round(float(pos[keep & (alloc != 0)].abs().mean()), 3),
               without=pb.measures(base), with_funding=pb.measures(net),
               source_shares_of_exposure={k: round(float(v), 3) for k, v in
                                          (pos.abs()[keep].groupby(src[keep]).sum() / pos.abs()[keep].sum()).items()},
               by_year=year_rows(),
               by_strategy=dict(sorted(by_strategy.items(), key=lambda kv: -kv[1]["pts_per_year"])),
               note="final coins (XLM, SOL, UNI, LINK, SHIB): their funding is not read, the day's median of the other coins stands in")
    (HERE / "funding_v8.json").write_text(json.dumps(out, indent=1))
    print(json.dumps({k: v for k, v in out.items() if k != "by_year"}, indent=1))
    for r in out["by_year"]:
        print(r)
    for k, v in out["by_strategy"].items():
        print(k, v)


if __name__ == "__main__":
    main()
