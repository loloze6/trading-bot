"""The funding check of portfolio v8 (card: ../01_funding_check.md).

  VENV_PYTHON live_preparation/funding/funding_check.py

Reads v8 (`orchestration/combine/portfolios/v8/portfolio.json`: its books and weights), each book's common record (the
chart file: its position bar by bar) and the funding rates fetched by fetch.py (`data/`). Writes `out/`:
- `coin_days.csv.gz`: each coin-day of v8: its net position, the day's funding rate (summed), its source, the cost;
- `summary.json`: the tables of the card (by year, coin, side; the measures with and without funding).

The definitions (the card, "Definition"):
- a book's position held during a bar is its position at the previous bar's close; its position on a day is the mean
  of the positions it holds during that day's bars (for a daily book: the position set at the previous day's close;
  for an hourly book: the mean of its 24 hours, as Kraken charges funding every hour);
- v8's net position on a coin-day = sum over its books of weight x that position (a book without that coin-day: 0),
  on the coin-days the portfolio has (combine.per_coin: a coin and a day where at least one book has a return);
- the coin-day's funding rate = the sum of the coin's rates settled that day (UTC): Kraken Futures where it has the
  whole day, else Binance, else the stated assumption (the median, that day, of the coins that have a rate; on a day
  where none has one, the median daily rate over every coin-day that has one);
- the cost of a coin-day = net position x the day's rate (a long pays a positive rate, a short receives it); v8's
  daily cost = the mean of its coin-days' costs over the coins of that day, as its daily return is the mean of its
  coin-days' returns (combine.portfolio). v8 after funding = its daily return minus that cost.
Also the variant "position at the day's close" (the position at the day's last bar, held the next day: lib.coin_days)
as a check of the definition, and the variant "a flat 0.01 % per 8 hours where a rate is missing" as a check of the
assumption.
Why this cannot leak: it prices a finished portfolio after the fact with funding read after the fact; no decision of
any strategy reads funding or anything this check writes.
"""
import json, sys
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
STEPS = ROOT / "strategy_designer_v2" / "steps_cards"
sys.path.insert(0, str(STEPS / "orchestration" / "combine" / "helper")); sys.path.insert(0, str(STEPS / "common"))
import combine as cb  # noqa: E402
import update as up  # noqa: E402

VERSION = "v8"
DATA, OUT = HERE / "data", HERE / "out"
FLAT = 0.0001 * 3                                     # 0.01 % per 8 hours, per day: the variant's rate for a gap


def book_positions(r):
    """A book's position per (day, coin), two ways: `held` (the mean over the day's bars of the position held during
    each bar) and `close` (the position at the previous day's last bar). One window per coin-day, the first in the
    record's order, as combine.per_coin keeps it."""
    b = pd.read_csv(up.record_dir(r) / "chart_bars.csv.gz", usecols=["coin", "window", "timestamp", "position"])
    b["position"] = b.position.fillna(0.0)
    b["t"] = pd.to_datetime(b.timestamp, format="ISO8601", utc=True).dt.tz_localize(None)
    b = b.sort_values(["coin", "window", "t"])
    g = b.groupby(["coin", "window"], sort=False)
    b["held"] = g.position.shift(1)                   # the position held during the bar: set at the previous close
    b["day"] = b.t.dt.normalize()
    d = b.groupby(["coin", "window", "day"], as_index=False).agg(held=("held", "mean"), at_close=("position", "last"))
    d["close"] = d.groupby(["coin", "window"]).at_close.shift(1)
    d = d.set_index(["day", "coin"])[["held", "close"]]
    return d[~d.index.duplicated()]


def daily_rates(src, coins):
    """{coin: daily summed rate} from one source; a day counts only when its settlements are complete."""
    out = {}
    for c in coins:
        f = DATA / src / f"{c.replace('USD', '')}.csv.gz"
        if not f.exists():
            continue
        x = pd.read_csv(f)
        x["t"] = pd.to_datetime(x.time_utc, utc=True).dt.tz_localize(None)
        x["day"] = x.t.dt.normalize()
        need = (lambda g: len(g) >= 24) if src == "kraken" else (lambda g: g.interval_hours.iloc[0] * len(g) >= 24)
        days = x.groupby("day")
        full = days.filter(need).groupby("day").rate.sum()
        out[c] = full
    return out


def rates_for(index):
    """The funding rate and its source on each coin-day of `index` (day, coin)."""
    coins = sorted(set(index.get_level_values("coin")))
    kr, bn = daily_rates("kraken", coins), daily_rates("binance", coins)
    take = lambda d: pd.concat(d, names=["coin", "day"]).swaplevel().reindex(index) if d else pd.Series(np.nan, index)
    k, b = take(kr), take(bn)
    rate = k.combine_first(b)
    src = pd.Series(np.where(k.notna(), "kraken", np.where(b.notna(), "binance", "assumed")), index=index)
    known = rate.dropna()
    day_median = known.groupby(level="day").median()
    overall = float(known.median())
    fill = pd.Series(index.get_level_values("day").map(day_median), index=index).fillna(overall)
    src[(src == "assumed") & index.get_level_values("day").isin(day_median.index)] = "assumed: that day's median"
    src[src == "assumed"] = "assumed: overall median"
    return rate.fillna(fill), rate.fillna(FLAT), src, overall, k, b


def measures(r):
    s = cb.stats(r)
    return {**s, "at_worst_fall_20pct": up.at_fall(r)}


def main():
    p = json.loads((STEPS / "orchestration" / "combine" / "portfolios" / VERSION / "portfolio.json").read_text())
    rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
    w = {b["key"]: b["weight"] for b in p["books"]}
    coin_ret, _ = cb.per_coin(w, rows, up.COMMON)          # v8's coin-days and returns (rule 6)
    port = coin_ret.groupby(level="day").mean().dropna()
    hold = up.holding(w, rows)
    days = port.index.intersection(hold.index)            # the days update.measure uses
    idx = coin_ret.index
    held = pd.DataFrame(0.0, index=idx, columns=["held", "close"])
    by_book = {}
    for k, wk in w.items():
        bp = book_positions(rows[k]).reindex(idx).fillna(0.0)
        held += wk * bp
        by_book[k] = wk * bp.held
    rate, rate_flat, src, overall, kr, bn = rates_for(idx)
    cd = pd.DataFrame({"net_position": held.held, "net_position_close": held.close, "rate": rate, "source": src,
                       "rate_flat_gaps": rate_flat})
    cd["cost"] = cd.net_position * cd.rate
    cd["cost_close"] = cd.net_position_close * cd.rate
    cd["cost_flat_gaps"] = cd.net_position * cd.rate_flat_gaps
    cd = cd[cd.index.get_level_values("day").isin(days)]
    n = cd.groupby(level="day").size()                    # the coins of each day: the portfolio's mean is over them
    cd["share"] = cd.cost / cd.index.get_level_values("day").map(n).values   # the coin-day's part of v8's daily cost
    daily = {v: cd.groupby(level="day")[c].mean() for v, c in
             (("main", "cost"), ("close", "cost_close"), ("flat_gaps", "cost_flat_gaps"))}
    r0 = port.loc[days]
    years = len(days) / 365
    OUT.mkdir(exist_ok=True)
    cd.reset_index().to_csv(OUT / "coin_days.csv.gz", index=False, float_format="%.6g")

    yr = cd.index.get_level_values("day").year
    net_day = cd.groupby(level="day").net_position.mean()   # v8's net position that day, over its coins
    side = np.sign(cd.net_position)
    days_in_year = pd.Series(days.year).value_counts()
    by_year = []
    for y in sorted(set(days.year)):
        m = days.year == y
        ry, cy = r0[m], daily["main"].reindex(days[m]).fillna(0)
        sel = yr == y
        by_year.append({"year": int(y), "days": int(m.sum()),
                        "v8_return_pts": round(100 * ((1 + ry).prod() - 1), 2),
                        "funding_cost_pts": round(100 * cy.sum(), 3),
                        "of_which_long_pts": round(100 * cd.share[sel & (side > 0)].sum(), 3),
                        "of_which_short_pts": round(100 * cd.share[sel & (side < 0)].sum(), 3),
                        "mean_daily_rate_pct": round(100 * cd.rate[sel].mean(), 4),
                        "source_shares": {s: round(float(v), 3) for s, v in
                                          (cd.source[sel].value_counts(normalize=True)).items()}})
    by_coin = (cd.groupby(level="coin").share.sum() * 100 / years).sort_values()
    exp = cd.net_position.abs()
    src_exposure = (exp.groupby(cd.source).sum() / exp.sum()).round(4).to_dict()
    # the two sources on the days both have (a check of Binance as the stand-in, and of Kraken's units)
    both = pd.DataFrame({"kraken": kr, "binance": bn}).dropna()
    both = both[both.index.get_level_values("day").isin(days)]
    after = {v: r0 - daily[v].reindex(days).fillna(0) for v in daily}
    summary = {
        "version": VERSION, "days": len(days), "years": f"{days.min():%Y-%m-%d} to {days.max():%Y-%m-%d}",
        "coin_days": len(cd),
        "funding_cost_pts_per_year": {v: round(100 * daily[v].reindex(days).fillna(0).sum() / years, 3) for v in daily},
        "funding_cost_pts_whole_period": round(100 * daily["main"].sum(), 2),
        "mean_abs_net_position": round(float(cd.groupby(level="day").net_position.apply(lambda x: x.abs().mean()).mean()), 4),
        "days_net_long_short_flat": {"long": round(float((net_day > 1e-9).mean()), 3),
                                     "short": round(float((net_day < -1e-9).mean()), 3),
                                     "flat": round(float((net_day.abs() <= 1e-9).mean()), 3)},
        "coin_days_long_short_flat": {"long": round(float((side > 0).mean()), 3), "short": round(float((side < 0).mean()), 3),
                                      "flat": round(float((side == 0).mean()), 3)},
        "by_side_pts_per_year": {"net long coin-days": round(100 * cd.share[side > 0].sum() / years, 3),
                                 "net short coin-days": round(100 * cd.share[side < 0].sum() / years, 3)},
        "by_year": by_year,
        "by_coin_pts_per_year": by_coin.round(3).to_dict(),
        "source_share_of_coin_days": cd.source.value_counts(normalize=True).round(4).to_dict(),
        "source_share_of_exposure": src_exposure,
        "assumed_overall_median_daily_rate_pct": round(100 * overall, 4),
        "kraken_vs_binance_on_shared_coin_days": {
            "coin_days": len(both), "kraken_mean_daily_pct": round(100 * both.kraken.mean(), 4),
            "binance_mean_daily_pct": round(100 * both.binance.mean(), 4),
            "correlation": round(float(both.kraken.corr(both.binance)), 3) if len(both) > 2 else None},
        "measures": {"without funding": measures(r0), "with funding": measures(after["main"]),
                     "with funding, position at the day's close": measures(after["close"]),
                     "with funding, flat 0.01 % per 8 h on gaps": measures(after["flat_gaps"])},
        "check_without_funding_equals_measures_json": None,
    }
    m8 = json.loads((STEPS / "orchestration" / "combine" / "portfolios" / VERSION / "measures.json").read_text())
    tv = m8["portfolio_coins"]["this version"]
    summary["check_without_funding_equals_measures_json"] = all(
        summary["measures"]["without funding"][k] == tv[k] for k in ("days", "sharpe", "yearly", "worst_fall"))
    (OUT / "summary.json").write_text(json.dumps(summary, indent=1))
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    sys.path.insert(0, str(STEPS / "common"))
    import pinned
    pinned.ensure()
    main()
