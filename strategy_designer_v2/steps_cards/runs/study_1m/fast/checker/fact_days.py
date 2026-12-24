"""B11 of the facts register, rebuilt: the daily strategies, the plain trend taken out, chose days as well in 2025-26 as before (claimed 0.90 +- 0.34 bps of the account a day; 0.96 in 2018-21).
  CACHE=DIR VENV_PYTHON fact_days.py    -> fact_days.json      (from 2022 the positions are the checker's own, rebuild_traded.py; to 2021 the study's fast/bot_positions file, copied to CACHE)
E = the strategies' net side each day (sum held / coins, % of the account). M = the average coin's day (Kraken's daily closes). TIMING = mean of (E - its mean) x M. E is written as a sum of ten plain things of the average coin,
ranked and fitted on 2018-21; the rest = E less that sum. Errors from weeks.
Asked before the result: is the rest above 0 in 2025-26 with the ten made otherwise (raw values; fit on the days before each year only; more things: 20) ; is it luck (the rest slid in time 2,000 times); is it a few days; without
the mean known afterwards; and is what is left the bet the strategies were chosen for. HOLDS if 2025-26 stays above 0 by 2 errors in all the ways; more weakly if in some.
Why this can't leak: the ten are known the midnight before; the fit is on years before; the strategies themselves were chosen on all these years, which no test here removes."""
import json, sys, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
from my_judge import COINS, DATA
import rebuild_traded as T
P, _, _, Wt = pd.read_pickle(T.CACHE / "keep.pkl"); D = {}
for c in COINS: d = pd.read_csv(DATA / f"kraken_{c}USD_1d.csv", usecols=["timestamp", "close"]); s = pd.Series(d.close.to_numpy(), pd.to_datetime(d.timestamp.str[:10])); D[c] = s[~s.index.duplicated()][90:][:"2026-08-31"]
D = pd.DataFrame(D).asfreq("D"); m = D.pct_change(fill_method=None); M = m.mean(axis=1); l = np.log1p(M).cumsum(); ab = m.abs(); mv = lambda k: l - l.shift(k)
K = {**{f"m{k}": mv(k) for k in (1, 3, 7, 30, 90)}, "high": l - l.rolling(30, min_periods=25).max(), "up": (D > D.shift(30)).where(D.shift(30).notna()).mean(axis=1), "ag": (ab.mean(axis=1).rolling(3).mean() / ab.mean(axis=1).rolling(30, min_periods=20).mean()), "sw": ab.mean(axis=1).rolling(10).mean() / ab.mean(axis=1).rolling(90, min_periods=70).mean(), "alike": (M ** 2).rolling(5).mean() / (m ** 2).mean(axis=1).rolling(5).mean()}
more = {**{f"m{k}": mv(k) for k in (2, 5, 14, 60, 180)}, "low": l - l.rolling(30, min_periods=25).min(), "high90": l - l.rolling(90, min_periods=80).max(), "ma20": l - l.rolling(20).mean(), "btc7": np.log(D.BTC / D.BTC.shift(7)), "btc30": np.log(D.BTC / D.BTC.shift(30))}
own = []
for k, w in Wt.items():
    a, z = pd.Timestamp(T.W[k]["test"]["start"]), pd.Timestamp(T.W[k]["test"]["end"])
    for h, v in w.items(): q = P[h]; dd = q.index.get_level_values(0); q = q[(dd >= a) & (dd <= z)]; own.append(pd.DataFrame({"day": q.index.get_level_values(0), "coin": q.index.get_level_values(1), "bar": T.ROWS[h]["bar"], "held": q.prev_pos.to_numpy() * v}))
own = pd.concat(own).groupby(["day", "coin", "bar"]).held.sum().reset_index(); old = pd.read_csv(T.CACHE / "bot_positions_to_2021.csv.gz", parse_dates=["day"])[["day", "coin", "bar", "held"]]; X = pd.concat([old, own]); n = X.groupby("day").coin.nunique()
th = pd.read_csv(T.CACHE / "bot_positions_from_2022.csv.gz", parse_dates=["day"]); same = th.assign(coin=th.coin.str.replace("USD", "")).groupby(["day", "bar"]).held.sum() - own.groupby(["day", "bar"]).held.sum(); PE = {"2018-21": ("2018-09-01", "2021-12-31"), "2022-24": ("2022", "2024"), "2025-26": ("2025", "2026"), **{str(y): (str(y), str(y)) for y in range(2022, 2027)}}
def ways(E, Kd, rank=True, roll=False):
    k = pd.DataFrame(Kd).astype(float).shift(1); j = k.join(E.rename("E"), how="left")["2018-09":"2026-08"]; j["E"] = j.E.fillna(0); j = j.dropna(); q = j.drop(columns="E"); f = pd.Series(np.nan, j.index)
    for y in (sorted(set(j.index.year)) if roll else [2018]):
        tr = np.asarray(j.index < (f"{max(y, 2022)}-01-01")); te = np.asarray(j.index.year == y) if roll else np.ones(len(j), bool)
        if roll and y < 2022: te = np.asarray(j.index.year == y)
        g = q.apply(lambda c: np.searchsorted(np.sort(c[tr].to_numpy()), c.to_numpy()) / tr.sum() - .5) if rank else (q - q[tr].mean()) / q[tr].std(); Z = np.c_[np.ones(len(g)), g]; B = np.linalg.lstsq(Z[tr], j.E.to_numpy()[tr], rcond=None)[0]; f[te] = (Z @ B)[te]
    return j.E, f, j.E - f
def tim(e, p, x=None, centre=True): a, z = PE[p]; e = e[a:z]; r = (M if x is None else x).reindex(e.index).fillna(0); v = 100 * (e - (e.mean() if centre else 0)) * r; w = v.groupby(e.index.to_period("W")).agg(["sum", "size"]); u = v.mean(); return u, float(((w["sum"] - u * w["size"]) ** 2).sum() ** .5 / len(v)), v
if __name__ == "__main__":
    out = {"my positions against the study's, largest gap of a day's sum": float(same.abs().max())}; show = lambda e: {p: f"{tim(e, p)[0]:.2f} +- {tim(e, p)[1]:.2f}" for p in PE}; S = {b: 100 * X[X.bar == b].groupby("day").held.sum().reindex(n.index).fillna(0) / n for b in ("1d", "4h", "1h")}
    E, f, r = ways(S["1d"], K); out["daily: all"], out["daily: the ten"], out["daily: THE REST"] = show(E), show(f), show(r); out["hourly: the rest"] = show(ways(S["1h"], K)[2]); alt = {"raw values, not ranks": ways(S["1d"], K, rank=False)[2], "fitted on all the days before each year": ways(S["1d"], K, roll=True)[2], "twenty things": ways(S["1d"], K | more)[2]}
    for k, e in alt.items(): out[f"daily, the rest, {k}"] = show(e)
    out["daily, the rest, no mean taken out"] = {p: f"{tim(r, p, None, False)[0]:.2f} +- {tim(r, p, None, False)[1]:.2f}" for p in PE}; rng = np.random.default_rng(2)
    for p in ("2018-21", "2022-24", "2025-26"):
        a, z = PE[p]; e = (r[a:z] - r[a:z].mean()).to_numpy(); x = M.reindex(r[a:z].index).fillna(0).to_numpy(); s0 = float(e @ x); sl = [float(np.roll(e, int(rng.integers(20, len(e) - 20))) @ x) for _ in range(2000)]; v = tim(r, p)[2].sort_values(); out[f"{p}: slides in time as good, of 100; without the best 5, 10 days; best AND worst 10; middle day"] = [round(100 * float(np.mean(np.array(sl) >= s0)), 1), *[round(float(v[:-k].sum() / len(v)), 2) for k in (5, 10)], round(float(v[10:-10].sum() / len(v)), 2), round(float(v.median()), 2)]
    hs = {}; q = X[X.bar == "1d"]
    for side, z in (("longs", q[q.held > 0]), ("shorts", q[q.held < 0])): e = (100 * z.groupby("day").held.sum().reindex(n.index).fillna(0) / n); hs[side] = show(ways(e, K)[2])
    out["the rest by side"] = hs; w = (100 * r["2025":"2026"]).std(); out["swing of the rest, % of the account: by period"] = {p: round(float(r[a:z].std()), 2) for p, (a, z) in PE.items()}; print(json.dumps(out, indent=1)); T.Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=1) + "\n")
