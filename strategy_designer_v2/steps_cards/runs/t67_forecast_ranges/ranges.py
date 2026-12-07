"""T67, observation 2: forecast range analysis at three granularities (strategy, coin, portfolio).

  VENV_PYTHON ranges.py        writes ranges.json here

The forecast range of a bar is the effective forecast of the position held over it, |e| = 10 x |position| / the
volatility factor (bars.py): the forecast the position corresponds to. It equals the recorded forecast wherever the
strategy speaks; it keeps the bet's forecast when the holding rule holds a bet after the forecast fell (the recorded
forecast is then 0). Ranges, by strength (both sides together): 0-5, 5-10, 10-15, 15 and over (the analyzer's edges).

Per range: bars held, their share; the return per unit of position, per day held (bps; the position is already
volatility-scaled, so this is a return per unit of risk); the hit rate (share of held bars with a gain); the share of
the result (sum of returns); the share of the risk (sum of returns x the whole's returns / sum of the whole's squared
returns: each range's part of the variance). Costs are in (the record's returns are net).

Granularities:
- strategy: each book on its 25 coins (v8's 15 books; the paying books of loop20261203b and loop20261206);
- coin: v8's books on one coin, at their weights;
- portfolio: v8, coin by coin the books added up at their weights; ranges of the coin's combined position as a share of
  its normal position (the coin's mean absolute combined position on its active days): under 1/3, 1/3-2/3, 2/3-1,
  1-1.5, 1.5 and over; the portfolio's day = the mean of its coins (orchestration/combine, rule 6).
Stability: the same measure by calendar year, and split in two halves of the years (2016-2020, 2021-2026): for each
granularity, the correlation between halves of the cells' return per unit, and the share of cells keeping their sign.
Why this cannot leak: an analysis after the fact on finished records; nothing here feeds a step.
"""
import json, sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bars as B  # noqa: E402

EDGES = [0, 5, 10, 15, np.inf]
LABELS = ["0-5", "5-10", "10-15", "15+"]
SHARE_EDGES = [0, 1 / 3, 2 / 3, 1, 1.5, np.inf]
SHARE_LABELS = ["<1/3", "1/3-2/3", "2/3-1", "1-1.5", "1.5+"]
BAR_DAYS = {"1d": 1.0, "4h": 1 / 6, "1h": 1 / 24}
HALF = 2021          # first half: years before it; second: from it
RECENT_RUNS = ("loop20261203b", "loop20261206")


def held_bars(key):
    b = B.with_previous(B.book_bars(key))
    h = b[b.pos0.abs() > 1e-9].copy()
    h["strength"] = h.e0.abs().fillna(h.f0.abs())
    h["range"] = pd.cut(h.strength, EDGES, labels=LABELS, right=False)
    h["unit"] = h.pos0.abs() * BAR_DAYS[B.register()[key]["bar"]]      # position x days held
    return h


def table(h, ret="ret", unit="unit", group="range", labels=LABELS, whole=None):
    """Per range: bars, share, bps per unit per day, hit rate, result share, risk share."""
    whole = h if whole is None else whole
    tot = whole[ret].sum(); tot2 = (whole[ret] ** 2).sum()
    out = {}
    for lab in labels:
        x = h[h[group] == lab]
        if not len(x):
            continue
        out[lab] = {"bars": int(len(x)), "share_of_bars": round(len(x) / len(h), 3),
                    "mean_strength": round(float(x.strength.mean()), 2) if "strength" in x else None,
                    "bps_per_unit_day": round(float(x[ret].sum() / x[unit].sum() * 1e4), 2),
                    "hit_rate": round(float((x[ret] > 0).mean()), 3),
                    "result_share": round(float(x[ret].sum() / tot), 3) if tot else None,
                    "risk_share": round(float((x[ret] ** 2).sum() / tot2), 3)}
    return out


def by_year(h, ret="ret", unit="unit", group="range", labels=LABELS):
    g = h.groupby(["year", group], observed=True)
    s = (g[ret].sum() / g[unit].sum() * 1e4).unstack(group)
    return {int(y): {lab: (round(float(v), 1) if v == v else None) for lab, v in row.items()} for y, row in s.iterrows()}


def halves(h, ret, unit, keys):
    a = h[h.year < HALF].groupby(keys, observed=True); b = h[h.year >= HALF].groupby(keys, observed=True)
    return (a[ret].sum() / a[unit].sum() * 1e4), (b[ret].sum() / b[unit].sum() * 1e4), a.size(), b.size()


def consistency(a, b, na, nb, min_bars=30):
    j = pd.concat([a.rename("a"), b.rename("b"), na.rename("na"), nb.rename("nb")], axis=1).dropna()
    j = j[(j.na >= min_bars) & (j.nb >= min_bars)]
    # the cell's own part: its value less the range's mean over the cells (the pattern every cell shares)
    rng = j.index.get_level_values(-1)
    ra = j.a - j.a.groupby(rng, observed=True).transform("mean"); rb = j.b - j.b.groupby(rng, observed=True).transform("mean")
    return {"cells": int(len(j)), "correlation_between_halves": round(float(j.a.corr(j.b)), 3) if len(j) > 2 else None,
            "same_sign_share": round(float((np.sign(j.a) == np.sign(j.b)).mean()), 3) if len(j) else None,
            "own_part_correlation_between_halves": round(float(ra.corr(rb)), 3) if len(j) > 2 else None,
            "own_shape_correlation_between_halves": round(float(shape(ra).corr(shape(rb))), 3) if len(j) > 2 else None}


def shape(x):
    """The cell's own part less its unit's mean (the strategy's or the coin's level over its ranges): what is left is
    the unit's own shape across the ranges."""
    return x - x.groupby(level=0).transform("mean")


def trades_view(key):
    """The analyzer's view: each trade of chart_trades binned by the recorded forecast at its entry bar (the analyzer's
    eight signed bins), its count, hit rate and mean net return (realized_return, percent)."""
    row = B.register()[key]
    t = pd.read_csv(B.record(row) / "chart_trades.csv.gz")
    b = B.book_bars(key)[["coin", "ts", "f"]]
    t["ts"] = pd.to_datetime(t.entry_time, format="ISO8601", utc=True).dt.tz_localize(None)
    t = t.merge(b, on=["coin", "ts"], how="left")
    bins = [-np.inf, -15, -10, -5, 0, 5, 10, 15, np.inf]
    labs = ["<-15", "-15..-10", "-10..-5", "-5..0", "0..5", "5..10", "10..15", ">15"]
    t["bin"] = pd.cut(t.f, bins, labels=labs)
    out = {"trades": int(len(t)), "matched_forecast": int(t.f.notna().sum())}
    for lab in labs:
        x = t[t.bin == lab]
        if len(x):
            out[lab] = {"trades": int(len(x)), "hit_rate": round(float((x.realized_return > 0).mean()), 3),
                        "mean_net_return_pct": round(float(x.realized_return.mean()), 3)}
    return out


def strategy_level(keys):
    res, cells = {}, []
    for k in keys:
        h = held_bars(k)
        res[k] = {"bar": B.register()[k]["bar"], "held_bars": int(len(h)),
                  "recorded_forecast_0_while_held": round(float((h.f0.abs() < 0.01).mean()), 3),
                  "ranges": table(h), "by_year": by_year(h), "trades_view": trades_view(k)}
        h["book"] = k
        cells.append(h[["book", "range", "year", "ret", "unit", "strength"]])
    c = pd.concat(cells)
    a, b, na, nb = halves(c, "ret", "unit", ["book", "range"])
    return res, consistency(a, b, na, nb), c


def coin_level(weights):
    parts = []
    for k, w in weights.items():
        h = held_bars(k)
        parts.append(h.assign(wret=h.ret * w, wunit=h.unit * w)[["coin", "range", "year", "wret", "wunit", "strength"]])
    c = pd.concat(parts)
    res = {coin: table(x, "wret", "wunit") for coin, x in c.groupby("coin")}
    a, b, na, nb = halves(c, "wret", "wunit", ["coin", "range"])
    pooled = table(c, "wret", "wunit")
    return res, consistency(a, b, na, nb), pooled, by_year(c, "wret", "wunit")


def portfolio_level(weights):
    R, P = {}, {}
    for k, w in weights.items():
        b = B.book_bars(k).sort_values(["coin", "window", "ts"])
        last = b.groupby(["coin", "window", "day"], as_index=False).last()      # the day's last bar (combine)
        # the day's return: compound of the day's bars (equal to the value's change from the previous day's close)
        d = (b.assign(g=1 + b.ret).groupby(["coin", "window", "day"]).g.prod() - 1).rename("dret")
        d = d.reset_index().drop_duplicates(["coin", "day"]).set_index(["day", "coin"]).dret
        p = last.drop_duplicates(["coin", "day"]).set_index(["day", "coin"]).pos
        p = p.groupby(level="coin").shift(1)                                    # held at the previous close
        R[k], P[k] = d * w, p * w
    R = pd.DataFrame(R); P = pd.DataFrame(P).reindex(R.index).fillna(0)
    r = R.sum(axis=1, min_count=1); a = P.sum(axis=1)
    df = pd.DataFrame({"r": r, "a": a.abs()}).dropna()
    df = df[df.a > 1e-9]
    coin = df.index.get_level_values("coin"); day = df.index.get_level_values("day")
    df["share"] = df.a / df.groupby(level="coin").a.transform("mean")
    df["range"] = pd.cut(df.share, SHARE_EDGES, labels=SHARE_LABELS, right=False)
    n = R.sum(axis=1, min_count=1).dropna().groupby(level="day").size()        # coins with a return that day
    df["contrib"] = df.r / n.reindex(day).to_numpy()
    port = R.sum(axis=1, min_count=1).dropna().groupby(level="day").mean()
    df["port"] = port.reindex(day).to_numpy()
    df["year"] = day.year
    out = {}
    for lab in SHARE_LABELS:
        x = df[df.range == lab]
        out[lab] = {"coin_days": int(len(x)), "share_of_coin_days": round(len(x) / len(df), 3),
                    "bps_per_unit_day": round(float(x.r.sum() / x.a.sum() * 1e4), 2),
                    "hit_rate": round(float((x.r > 0).mean()), 3),
                    "result_share": round(float(x.contrib.sum() / port.sum()), 3),
                    "risk_share": round(float((x.contrib * x.port).sum() / (port ** 2).sum()), 3)}
    yr = by_year(df.assign(unit=df.a), "r", "unit", "range", SHARE_LABELS)
    a1, b1, na, nb = halves(df.assign(unit=df.a), "r", "unit", ["range"])
    return out, yr, {"first_half": {k: round(float(v), 1) for k, v in a1.items()},
                     "second_half": {k: round(float(v), 1) for k, v in b1.items()}}


def main():
    v8 = B.books("v8")
    recent = [k for k, r in B.register().items() if r["run"].startswith(RECENT_RUNS) and r["kind"] == "paying"]
    out = {"purpose": "topic 67: forecast range analysis", "ranges": LABELS, "half_split_year": HALF}
    s8, c8, cells8 = strategy_level(list(v8))
    out["v8_strategies"] = s8; out["v8_strategy_consistency"] = c8
    out["v8_strategies_pooled"] = table(cells8)
    sr, cr, cellsr = strategy_level(recent)
    out["recent_strategies"] = sr; out["recent_strategy_consistency"] = cr
    out["recent_strategies_pooled"] = table(cellsr)
    out["v8_coins"], out["v8_coin_consistency"], out["v8_coins_pooled"], out["v8_coins_pooled_by_year"] = coin_level(v8)
    out["v8_portfolio"], out["v8_portfolio_by_year"], out["v8_portfolio_halves"] = portfolio_level(v8)
    (HERE / "ranges.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps({k: out[k] for k in ("v8_strategy_consistency", "recent_strategy_consistency", "v8_coin_consistency",
                                           "v8_strategies_pooled", "recent_strategies_pooled", "v8_coins_pooled",
                                           "v8_portfolio", "v8_portfolio_halves")}, indent=1))


if __name__ == "__main__":
    main()
