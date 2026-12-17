"""Iteration 2: do a coin's slow characteristics, measured before a date, predict what v8 earns on it after?

At each choice date d0 (every window start from 2018-01-01, the 4-month windows of research_2016.json; and every
1 January), for each pool coin with at least 365 days of daily bars and of record before d0:
  follow   correlation of the coin's daily return with the market's (the mean of the readable coins' returns), 365 days
  beta     the slope of the same
  idio     the share of its variance not explained by the market, 1 - follow^2
  vol      the yearly volatility of its daily return, 365 days
  volume   log of the median daily traded value, 365 days (CFX, AXS: Binance volume, not comparable: left out of it)
  age      days since its first traded day
  autocorr the first-order autocorrelation of its daily return, 365 days (do its moves continue?)
  costS    the cost in Sharpe units: the record's yearly turnover x the coin's measured cost / the volatility of
           the coin's combined return, 365 days (topic 69's term, measured on v8's own record)
  past     v8's Sharpe after costs on the coin, all days before d0 (iteration 1's score)
The outcome: what the portfolio earns on the coin in the period after d0 (to the next date): the coin's net return at
its coin factor (measured before d0), its mean per day; read as a rank among the coins of that date.
Per date: the rank correlation (Spearman, the "information coefficient") of each characteristic with the outcome; then
its mean over the dates, its t over the dates (Fama-MacBeth), and the share of dates where it has the sign of the mean.
Given separately for the dates before 2022 and from 2022 (the judge part).

Coins read: the pool (19 tested non-final coins, 9 replay coins) for the cross-section; the market = the mean of the
30 readable coins' daily returns (the pool, ZEC, XMR). Years: daily bars 2015 on; records 2016-01 to 2026-08.
Why this cannot leak: every characteristic uses daily bars and record days strictly before d0 (rolling windows end at
d0's previous close); the measured cost is today's order book (a stable criterion, topic 69: a mild look-ahead the same
for every coin, said in the record); the outcome is on the days from d0 on.
"""
import json
import numpy as np
import pandas as pd
from scipy.stats import spearmanr
import cslib as lib

DATA = lib.HERE.parents[4] / "trading-bot/local_data"
BINANCE_VOLUME = {"CFX", "AXS"}
TRAIT_NAMES = ["follow", "beta", "idio", "vol", "volume", "age", "autocorr", "costS", "past", "rel365", "rel180", "rel90"]


def bars(c):
    d = pd.read_csv(DATA / f"kraken_{c}USD_1d.csv", usecols=["timestamp", "close", "quote_asset_volume"])
    d["day"] = pd.to_datetime(d.timestamp, format="ISO8601", utc=True).dt.tz_localize(None).dt.normalize()
    return d.drop_duplicates("day").set_index("day").sort_index()


T = lib.load()
N, G, A, TURN = T["net"], T["gross"], T["active"], T["turn"]
readable = lib.POOL + lib.DATA_ONLY
B = {c: bars(c) for c in readable}
R = pd.DataFrame({c: b.close.pct_change() for c, b in B.items()}).asfreq("D")
R = R.where(R.abs() < 2)                                              # a broken print is not a move
V = pd.DataFrame({c: b.quote_asset_volume for c, b in B.items()}).asfreq("D")
M = R.mean(axis=1)
first = {c: b.index[b.quote_asset_volume.fillna(0) > 0].min() for c, b in B.items()}


def traits_at(d0):
    d0 = pd.Timestamp(d0)
    lo = pd.Timestamp(d0) - pd.Timedelta(days=365)
    r, m, v = R[(R.index >= lo) & (R.index < d0)], M[(M.index >= lo) & (M.index < d0)], V[(V.index >= lo) & (V.index < d0)]
    out = {}
    for c in lib.POOL:
        x = r[c].dropna()
        past = N[c][N.index < d0].dropna()
        if len(x) < 300 or len(past) < 365:
            continue
        mm = m.reindex(x.index)
        f = x.corr(mm)
        g = G[c][(G.index >= lo) & (G.index < d0)].dropna()
        t = TURN[c][(TURN.index >= lo) & (TURN.index < d0)].dropna()
        out[c] = {"follow": f, "beta": x.cov(mm) / mm.var(), "idio": 1 - f * f, "vol": x.std() * np.sqrt(365),
                  "volume": np.nan if c in BINANCE_VOLUME else np.log(v[c].dropna().median()),
                  "age": (d0 - first[c]).days, "autocorr": x.autocorr(1),
                  "costS": (t.mean() * 365 * T["cost1"][c]) / (g.std() * np.sqrt(365)) if len(g) > 100 else np.nan,
                  "past": past.mean() / past.std() * np.sqrt(365),
                  # added in iteration 8: the coin's drift against the market (log return less the market's)
                  "rel365": np.log1p(x).sum() - np.log1p(mm).sum(),
                  "rel180": np.log1p(x[x.index >= d0 - pd.Timedelta(days=180)]).sum() - np.log1p(mm[mm.index >= d0 - pd.Timedelta(days=180)]).sum(),
                  "rel90": np.log1p(x[x.index >= d0 - pd.Timedelta(days=90)]).sum() - np.log1p(mm[mm.index >= d0 - pd.Timedelta(days=90)]).sum()}
    return pd.DataFrame(out).T


def outcome(d0, d1, coins):
    cf = lib.coin_factors(G, A, d0)
    x = N[(N.index >= d0) & (N.index < d1)][coins]
    return (x * pd.Series(cf)[coins]).mean()


def study(dates):
    rows, panel = [], []
    for d0, d1 in zip(dates[:-1], dates[1:]):
        tr = traits_at(d0)
        if len(tr) < 6:
            continue
        y = outcome(d0, d1, list(tr.index))
        tr["outcome"] = y
        tr["date"] = d0
        panel.append(tr)
        row = {"date": d0.date(), "coins": len(tr)}
        for k in TRAIT_NAMES:
            z = tr[[k, "outcome"]].dropna()
            row[k] = spearmanr(z[k], z.outcome)[0] if len(z) >= 6 else np.nan
        rows.append(row)
    return pd.DataFrame(rows), pd.concat(panel)


def summary(ic):
    out = {}
    for k in TRAIT_NAMES:
        s = ic[k].dropna()
        out[k] = {"mean_ic": round(s.mean(), 3), "t": round(s.mean() / s.std() * np.sqrt(len(s)), 2) if len(s) > 2 else np.nan,
                  "same_sign": round(float((np.sign(s) == np.sign(s.mean())).mean()), 2), "dates": len(s)}
    return out


def main():
    wins = [pd.Timestamp(w["test"]["start"]) for w in json.loads(
        (lib.HERE.parents[2] / "04_backtest/windows/research_2016.json").read_text())] + [pd.Timestamp("2026-09-01")]
    wins = [d for d in wins if d >= pd.Timestamp("2018-01-01")]
    years = [pd.Timestamp(f"{y}-01-01") for y in range(2018, 2027)] + [pd.Timestamp("2026-09-01")]
    res = {}
    for name, dates in (("windows", wins), ("years", years)):
        ic, panel = study(dates)
        res[name] = {"before 2022": summary(ic[pd.to_datetime(ic.date) < "2022-01-01"]),
                     "from 2022": summary(ic[pd.to_datetime(ic.date) >= "2022-01-01"]),
                     "all": summary(ic), "per_date": ic.round(3).astype(str).to_dict(orient="records")}
        panel.to_csv(lib.HERE / f"iter2_panel_{name}.csv", float_format="%.5g")
        # how the traits relate to each other (pooled ranks, from 2022)
        p = panel[panel.date >= "2022-01-01"]
        res[name]["trait_rank_corr_from_2022"] = p.drop(columns=["date"]).rank().corr(method="pearson").round(2).to_dict()
    (lib.HERE / "iter2_traits.json").write_text(json.dumps(res, indent=1, default=str))
    for name in res:
        print("==", name)
        print(pd.DataFrame({k: {kk: v["mean_ic"] for kk, v in res[name][k].items()} for k in ("before 2022", "from 2022", "all")}).to_string())
        print(pd.DataFrame({k: {kk: v["t"] for kk, v in res[name][k].items()} for k in ("before 2022", "from 2022", "all")}).to_string())
    print(pd.DataFrame(res["windows"]["trait_rank_corr_from_2022"]).to_string())


if __name__ == "__main__":
    main()
