"""Dig 1, `rise`: what does each signal that speaks of all coins at once say of the average coin's next 4, 24 and 120 hours? AN OBSERVATION (BRIEFS.md rule 19): 2022-01-01 to 2026-08-31, each year apart; it proves nothing alone; no rule here.
  VENV_PYTHON rise/observe.py      -> rise/table.json, rise/table.md, /root/cache/rise/signals.pkl
Definitions, written before any signal was put beside a price (2026-12-24). One clock: every hour H; a signal holds what was known at H (fetch.py's delays); what follows runs from H.
AVERAGE COIN: the mean over our 25 coins of close(H + h) / close(H) - 1, Binance spot, coins with both prices.   "usual" = the last 30 days; z = distance to the 30-day mean over the 30-day spread, held within 3; a signal by coin is averaged over the coins (8 at least).
 model      the mean of learning_trees_4h's expected moves (its common bet)
 book       more buyers' money than usual within 1 % of the price (z of the imbalance); from 2023
 us         BTC and ETH dearer on Coinbase than on Kraken and Bitfinex (z of three gaps, 4-hour average, averaged, z again: premium's, two references fewer)
 crowd      share of all accounts long (z)                                       large      the large accounts' long share by size less the crowd's (z of the difference of logs)
 contracts  open contracts, change over 24 h (z)                                 takers     buyers' over sellers' volume, last 24 h (z)
 funding    what longs paid over the last 24 h (z)                               fear       swing the options expect less BTC's own swing of the last 30 days (z)
 fear jump  change of the expected swing over 24 h (z)   [both from local_data/deribit_DVOL_BTC_1d.csv, one close a day, known at the next midnight: Deribit has switched its hourly history off today]                           agitation  average size of the coins' hourly moves, last 24 h over the last 30 days
 move 4, 24, 120, 720    the average coin's last move over its usual             BTC first  BTC's last 24 h less the average coin's
 breadth    share of coins over their 20-day average                             old burst  the average coin's 4-hour move that ended 4 hours ago (scales: a large one is followed after a wait of 4 hours)
 falls      share of coins fallen over 24 h while agitated (their 24-hour move over 1.4 usual ones: size/'s lead, simplified)
PUT ON ONE SCALE: the signal's rank among its own last 180 days (60 needed), -1 lowest to 1 highest: usable live. The first weeks of 2022 are missing for the model.
MEASURES, each year apart and all years: LINK = correlation of that rank with what follows, over its usual swing, held within 4. IN MONEY: what follows when the rank is in its highest and lowest fifth (over 0.6, under -0.6), less the year's average, bps.
ERROR: the signal slid in time inside the year by a random 5 to 95 % of it, 300 times: the spread of those links. "Errors" = link over that spread. SHUFFLED TABLE: the same slides give the number of cells over 2 errors one would see with no link at all; printed beside the number seen.
GUESS BEFORE LOOKING: at 4 hours the model and the last move (coming back); at 24 to 120 hours the crowd (against) and us (with); most cells within error; signs that change from year to year for half of them; 2022 and 2025-26 weaker.
Why this can't leak: ranks, means and spreads look back only; what follows starts at H."""
import json
from pathlib import Path
import numpy as np, pandas as pd
import fetch as F
HERE = Path(__file__).resolve().parent; HZ, YEARS = (4, 24, 120), (2022, 2023, 2024, 2025, 2026); IX = pd.date_range("2021-07-01", "2026-08-31 23:00", freq="h"); M = 720
def z(x, n=M): r = x.rolling(n, min_periods=n // 2); return ((x - r.mean()) / r.std().replace(0, np.nan)).clip(-3, 3)
def avg(x): return x.mean(axis=1).where(x.notna().sum(axis=1) >= 8)
def by(kind, col):
    o = {}
    for c in F.COINS:
        f = F.D / f"{kind}_{c}.pkl"
        if f.exists(): o[c] = pd.read_pickle(f)[col].reindex(IX)
    return pd.DataFrame(o)
def signals():
    C = pd.read_pickle(F.D / "spot.pkl").reindex(IX).ffill(limit=3); r = np.log(C).diff(); a = avg(C.pct_change(fill_method=None)); L = np.log1p(a.fillna(0)).cumsum(); sd = a.rolling(M, min_periods=360).std(); mv = {h: (L - L.shift(h)) / (sd * h ** .5) for h in (4, 24, 120, 720)}; S = {}
    S["model"] = pd.read_pickle(F.D / "model.pkl").reindex(IX).mean(axis=1); b, s, n = (by("book", k) for k in ("buy_side", "sell_side", "n")); S["book"] = avg(z(((b - s) / (b + s)).where(n >= 30)))
    u = pd.read_pickle(F.D / "us.pkl").reindex(IX); g = [z((u["coinbase", p] / u[k, p] - 1).rolling(4, min_periods=2).mean()) for p, k in (("BTC", "kraken"), ("BTC", "bitfinex"), ("ETH", "kraken"))]; S["us"] = z(pd.concat(g, axis=1).mean(axis=1))
    al, to, oi, tk = np.log(by("metrics", "all_n").where(lambda x: x > 0)), np.log(by("metrics", "top_size").where(lambda x: x > 0)), np.log(by("metrics", "oi").where(lambda x: x > 0)), np.log(by("metrics", "taker").where(lambda x: x > 0)); S["crowd"], S["large"] = avg(z(al)), avg(z(to - al)); S["contracts"] = avg(z(oi - oi.shift(24))); S["takers"] = avg(z(tk.rolling(24, min_periods=16).mean()))
    f = pd.read_pickle(F.D / "funding.pkl"); f = f.reindex(IX.union(f.index)).rolling("24h").sum().reindex(IX); S["funding"] = avg(z(f)); d = pd.read_csv(F.HERE_DVOL, usecols=["timestamp", "dvol"], index_col="timestamp", parse_dates=True).dvol[:"2026-08-31"].reindex(IX).ffill(limit=23); own = r["BTC"].rolling(M, min_periods=360).std() * 8760 ** .5 * 100; S["fear"], S["fear jump"] = z(d - own), z(d - d.shift(24))
    S["agitation"] = np.log(avg(r.abs().rolling(24, min_periods=16).mean() / r.abs().rolling(M, min_periods=360).mean())); S |= {f"move {h}": v for h, v in mv.items()}; S["BTC first"] = z(np.log(C["BTC"] / C["BTC"].shift(24)) - (L - L.shift(24))); S["breadth"] = (C > C.rolling(480, min_periods=300).mean()).where(C.notna()).astype(float).mean(axis=1); S["old burst"] = mv[4].shift(4)
    own24 = np.log(C / C.shift(24)) / (r.rolling(M, min_periods=360).std() * 24 ** .5); S["falls"] = avg((own24 < -1.4).astype(float).where(own24.notna())); S = pd.DataFrame(S); return S, C, sd
def follow(C): return {h: avg(C.shift(-h) / C - 1) for h in HZ}
def rank(S): return (2 * S.rolling(4320, min_periods=1440).rank(pct=True) - 1)
def cells(R, Y, sd, rng, n=300):
    out, null = {}, []
    for y in (*YEARS, "all"):
        m = slice("2022", None) if y == "all" else slice(str(y), str(y)); q = R[m]; slides = [float(rng.uniform(.05, .95)) for _ in range(n)]
        for h in HZ:
            raw = Y[h][m]; f = (raw / (sd[m] * h ** .5)).clip(-4, 4).to_numpy()
            for s in R:
                a = q[s].to_numpy(); ok = np.isfinite(a) & np.isfinite(f)
                if ok.sum() < 24 * 90: continue
                A, B = a[ok], f[ok]; A0, B0 = A - A.mean(), B - B.mean(); k = (A0 @ A0 * (B0 @ B0)) ** .5; ln = A0 @ B0 / k; sl = np.array([np.roll(A0, int(u * len(A0))) @ B0 / k for u in slides]); e = sl.std(); v = raw.to_numpy()[ok]; base = v.mean(); hi, lo = A > .6, A < -.6
                out[f"{s}|{h}|{y}"] = {"link": round(float(ln), 3), "errors": round(float(ln / e), 1), "high": round(1e4 * float(v[hi].mean() - base)) if hi.sum() > 48 else None, "low": round(1e4 * float(v[lo].mean() - base)) if lo.sum() > 48 else None, "hours": int(ok.sum())}; null.append((y, sl / e))
    return out, null
if __name__ == "__main__":
    S, C, sd = signals(); R = rank(S)["2022":]; Y = {h: v["2022":] for h, v in follow(C).items()}; sd = sd["2022":]; pd.to_pickle({"signals": S, "rank": R, "follow": Y, "close": C, "usual": sd}, F.D / "signals.pkl"); T, null = cells(R, Y, sd, np.random.default_rng(1)); one = [k for k in T if not k.endswith("all")]; seen = sum(abs(T[k]["errors"]) >= 2 for k in one); N = np.array([(np.abs(x) >= 2) for y, x in null if y != "all"]).sum(0)
    same = {}
    for s in R:
        for h in HZ: g = [T[k]["link"] for y in YEARS if (k := f"{s}|{h}|{y}") in T]; same[f"{s}|{h}"] = f"{max(sum(v > 0 for v in g), sum(v < 0 for v in g))} of {len(g)}"
    o = {"cells looked at (years apart)": len(one), "over 2 errors": seen, "the same with the signals slid: middle, 95 of 100 under": [int(np.median(N)), int(np.quantile(N, .95))], "average coin, % a year": {str(y): round(100 * float(np.expm1(np.log1p(Y[24][str(y)].iloc[::24].fillna(0)).sum())), 0) for y in YEARS}, "years of the same sign": same, "cells": T}; (HERE / "table.json").write_text(json.dumps(o, indent=1) + "\n")
    t = f"Observed, 2022-01 to 2026-08: proves nothing alone. {len(one)} cells looked at, {seen} over 2 errors; with the signals slid in time: {o['the same with the signals slid: middle, 95 of 100 under']}.\nThe average coin, % a year: {o['average coin, % a year']}\n"; c = lambda k: "" if k not in T else f"{T[k]['link']:+.2f} ({T[k]['errors']:+.1f}) {T[k]['low'] if T[k]['low'] is not None else '-'} / {T[k]['high'] if T[k]['high'] is not None else '-'}"
    for h in HZ: t += f"\n**Next {h} hours**: link (errors from 0), then bps after its lowest / highest fifth, less the year's average\n\n| Signal | 2022 | 2023 | 2024 | 2025 | 2026 to Aug | all | same sign |\n|" + "---|" * 8 + "\n" + "\n".join(f"| {s} | " + " | ".join(c(f"{s}|{h}|{y}") for y in (*YEARS, "all")) + f" | {same[f'{s}|{h}']} |" for s in R) + "\n"
    (HERE / "table.md").write_text(t); print(t)
