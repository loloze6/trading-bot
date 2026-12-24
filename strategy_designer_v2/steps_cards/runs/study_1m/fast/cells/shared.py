"""Dig 3, second question: every SHARED FALL since 2018, one line each; what came after; and can its end be told from its middle? Written before any figure of this file (2026-12-24). Observation, to 2026-08-31.
  VENV_PYTHON -W ignore cells/shared.py    -> LIST.md, tables/shared.csv, tables/shared.json          (first: cells/fetch.py all)
KNOWN BEFORE (together.py): on our 25 coins, 2022-26, +236 +/- 68 bps in the 24 hours after an hour in which over 2 coins in 3 were in a fall with a large move expected. 2016-21 was not looked at in this form (direction 8 saw,
coin by coin, that falls in agitation come back to 2021; so a return there is expected, its size is not known).
COINS: the 25 most traded at the time on Binance spot (30 days before, listed 90 days, dead ones in; the 4 final coins never). THE MARKET = the average move of these 25, hour by hour.
A COIN IS IN IT if it fell over the last 24 hours and its expected next 4 hours are in the largest fifth of the year before (large_moves.py). SHARE = the coins in it, of the 25. The forecast needs a year: from 2018-09.
A SHARED FALL starts at the first hour whose share is 2 in 3 or more, after 48 hours without one; it ends at its last such hour. ONE VOTE EACH.
SHOWN
 1 the list: date and hour, share, how deep (24 hours, and from the highest of 7 days), how fast (part of the 24-hour fall made in its last 4), bitcoin beside the others, dollars traded against usual, the month before, funding;
   then the market 1, 4, 24, 72, 120 hours after, how much lower it still went in 72 hours, and after how many hours it stood lowest (within 120).
 2 averages by years, beside any hour of the same years; error = deviation / root of the number of falls.
 3 AT WHICH SHARE: the first hour a share of 1 in 3, 1 in 2, 2 in 3, 5 in 6 is reached (each after 48 hours without). HOW LONG AFTER THE START: bought 0, 4, 12, 24, 48 hours after it.
 4 WHAT TELLS THE FALLS THAT GO ON: 12 things known at the start, each cut at its middle value, next 24 and 72 hours, the gap and its error; how many gaps reach 2 errors, and how many do when the outcomes are dealt again
   among the falls (2,000 times). The same sign to 2021 and from 2022 is asked before a thing is named.
 5 FROM ITS MIDDLE: bought at the first hour, 1 to 48 hours after the start, when the market has risen over its last 4 hours (a pause); against buying at the start, both sold at the same hour (72 hours after the start).
EXPECTED: 40 to 70 falls; to 2021 a return of the same size in the middle case and a few very bad ones (March 2020, May 2021); the share says more than the depth; none of the 12 things passes luck; waiting for a pause
costs about what it saves.
Why this can't leak: members, share and the 12 things use closed hours; what follows starts at the hour's close. A PRICE THAT CAN BE HAD (Kraken's mark a minute later) is a step of its own, mark.py, from 2022-03."""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; FAST = HERE.parent; sys.path[:0] = [str(FAST), str(FAST.parent), str(FAST / "scales"), str(FAST / "scales/share")]
import numpy as np, pandas as pd, fast, large_moves as lm
CACHE = Path.home() / "cells_cache"; T = HERE / "tables"; FIRST, LAST = "2018-09-01", "2026-08-31 23:00"; FINAL = {"ICP", "CVX", "QNT", "MANA"}
def prices():
    ours = pd.read_pickle(CACHE / "spot.pkl"); al = pd.read_pickle(CACHE / "all.pkl"); D = Path.home() / "binance_1h_all"; o = {}
    for k in ("close", "value"):
        old = pd.read_pickle(D / f"{k}.pkl").astype(float); mine = ours[k]; x = pd.concat([old[:"2020-12-31 23:00"], al[k]["2021-01-01":LAST].astype(float).drop(columns=[c for c in mine if c in al[k]])]); o[k] = pd.concat([mine.reindex(mine.index.union(x.index)), x.drop(columns=[c for c in mine if c in x])], axis=1).sort_index()[:LAST]
    C, V = o["close"], o["value"]; assert not FINAL & set(C) and C.columns.is_unique
    day = V.resample("D").sum(min_count=1).rolling(30, min_periods=20).mean().shift(1); rk = day.reindex(C.index.normalize()).set_axis(C.index).where((C.notna().cumsum() > 2160) & C.notna()).rank(axis=1, ascending=False); M = rk <= 25; keep = M.columns[M.any()]; return C[keep], V[keep], M[keep]
def starts(share, level, gap=48):
    h = np.flatnonzero((share >= level).to_numpy()); return [i for j, i in enumerate(h) if j == 0 or i - h[j - 1] > gap], h
def build():
    C, V, M = prices(); F = C.ffill(limit=3); r = F.pct_change(fill_method=None).where(M.shift(1).eq(True)); r = r.clip(-.9, 3); m = r.mean(axis=1).fillna(0); idx = np.exp(np.log1p(m).cumsum()); E = lm.expected({"close": C, "bar": "1h"}, 4).where(M); top = lm.largest(E, .2).eq(True) & M; S = top & (F / F.shift(24) - 1 < 0); share = (S.sum(axis=1) / M.sum(axis=1).replace(0, np.nan)).where(M.sum(axis=1) >= 8); return C, V, M, F, m, idx, share
se = lambda x: float(np.std(x, ddof=1) / len(x) ** .5) if len(x) > 1 else np.nan
pair = lambda x: [round(1e4 * float(np.mean(x))), round(1e4 * se(x)), len(x)] if len(x) > 1 else None
if __name__ == "__main__":
    C, V, M, F, m, idx, share = build(); sh = share[FIRST:LAST]; off = share.index.get_loc(sh.index[0]); P = idx.to_numpy(); n = len(P); aft = lambda i, h: P[min(i + h, n - 1)] / P[i] - 1 if i + h < n else np.nan
    st, hot = starts(sh, 2 / 3); st = [i + off for i in st]; hot = hot + off; btc = F["BTC"].to_numpy(); val = V.where(M).sum(axis=1); usual = val.rolling(720, min_periods=600).mean(); U = fast.cs.funding(pd.date_range(share.index[0].normalize(), share.index[-1].normalize()), ["BTC", "ETH", "LTC", "XRP", "BCH"]).mean(axis=1); sw = m.rolling(720, min_periods=600).std(); L = []
    for k, i in enumerate(st):
        e = max(h for h in hot if h >= i and (k + 1 == len(st) or h < st[k + 1])); w = P[i:i + 121]; low = int(np.argmin(w)); t = share.index[i] + pd.Timedelta("1h"); d24 = P[i] / P[i - 24] - 1; b24 = btc[i] / btc[i - 24] - 1; half = lambda q: int(np.argmax(q[i - 24:i + 1] <= (q[i - 24] + q[i]) / 2))
        L.append({"known at (UTC)": t, "share": share.iloc[i], "hours it lasts": e - i, "24 h %": 100 * d24, "from its 7-day high %": 100 * (P[i] / P[i - 168:i + 1].max() - 1), "in usual moves": d24 / (sw.iloc[i - 24] * 24 ** .5), "part in the last 4 h": (P[i] / P[i - 4] - 1) / d24, "bitcoin less the 25, %": 100 * (b24 - d24), "bitcoin's half before theirs, h": half(P) - half(btc), "dollars against usual": val.iloc[i - 23:i + 1].mean() / usual.iloc[i - 24], "the month before %": 100 * (P[i - 24] / P[i - 744] - 1),
                  "funding a day, bps": 1e4 * U.get(t.normalize() - pd.Timedelta("1D"), np.nan), "hour": t.hour, "weekend": int(t.weekday() >= 5), "days since the last": (i - st[k - 1]) / 24 if k else np.nan, **{f"+{h} h %": 100 * aft(i, h) for h in (1, 4, 24, 72, 120)}, "lower still, 72 h %": 100 * (P[i:i + 73].min() / P[i] - 1), "lowest after, h": low, "i": i})
    L = pd.DataFrame(L); y = L["known at (UTC)"].dt.year; R = {"falls": len(L), "by year": y.value_counts().sort_index().to_dict(), "hours watched": len(sh)}; eras = {"2018-09 to 2021": y <= 2021, "2022 to 2026-08": y >= 2022, "all": y > 0} | {str(k): y == k for k in sorted(set(y))}
    any_ = {h: pd.Series(P).shift(-h) / pd.Series(P) - 1 for h in (4, 24, 72, 120)}; yy = share.index.year; R["after a shared fall: average bps, error, falls | middle fall | up, of 100 | any hour of those years"] = {n_: {f"+{h} h": [*(pair(L.loc[q, f"+{h} h %"].dropna() / 100) or [None] * 3), round(100 * float(L.loc[q, f"+{h} h %"].median())), round(100 * float((L.loc[q, f"+{h} h %"].dropna() > 0).mean())), round(1e4 * float(any_[h][np.isin(yy, y[q].unique()) & (share.index >= FIRST)].mean()))] for h in (4, 24, 72, 120)} for n_, q in eras.items() if q.any()}
    def by(ix, h): x = np.array([aft(i, h) for i in ix if i + h < n]); z = np.array([yy[i] <= 2021 for i in ix if i + h < n]); return {"to 2021": pair(x[z]), "from 2022": pair(x[~z])}
    R["at which share: next 24 h"] = {f"{q:.2f}": by([i + off for i in starts(sh, q)[0]], 24) for q in (1 / 3, 1 / 2, 2 / 3, 5 / 6)}; R["at which share: next 72 h"] = {f"{q:.2f}": by([i + off for i in starts(sh, q)[0]], 72) for q in (1 / 3, 1 / 2, 2 / 3, 5 / 6)}; R["bought how long after the start: next 24 h"] = {w: by([i + w for i in st], 24) for w in (0, 4, 12, 24, 48)}
    X = ["share", "24 h %", "from its 7-day high %", "in usual moves", "part in the last 4 h", "bitcoin less the 25, %", "bitcoin's half before theirs, h", "dollars against usual", "the month before %", "funding a day, bps", "hour", "days since the last"]; G = {}; g = np.random.default_rng(0); hits = 0; null = np.zeros(2000)
    for h in (24, 72):
        o = L[f"+{h} h %"].to_numpy()
        for x in X:
            v = L[x].to_numpy(float); ok = np.isfinite(v) & np.isfinite(o); hi = v > np.median(v[ok]); f = lambda q, o: (lambda a, b: (a.mean() - b.mean(), (a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b)) ** .5))(o[ok & hi & q], o[ok & ~hi & q]) if (ok & hi & q).sum() > 3 and (ok & ~hi & q).sum() > 3 else (np.nan, np.nan); a, e = f(np.ones(len(o), bool), o); old, new = f((y <= 2021).to_numpy(), o)[0], f((y >= 2022).to_numpy(), o)[0]; hits += abs(a) >= 2 * e
            G[f"{x}, +{h} h"] = {"middle value": round(float(np.median(v[ok])), 2), "above less below, bps": round(100 * a), "error": round(100 * e), "to 2021, from 2022": [round(100 * q) if np.isfinite(q) else None for q in (old, new)]}
            O = o[ok]; H = hi[ok]
            for d in range(2000): p = g.permutation(O) if h == 24 or True else O; null[d] += abs(p[H].mean() - p[~H].mean()) >= 2 * (p[H].var(ddof=1) / H.sum() + p[~H].var(ddof=1) / (~H).sum()) ** .5
    R["what tells the falls that go on"] = G; R["gaps at 2 errors, of 24: really; dealt again: average, 95 of 100 at most"] = [int(hits), round(float(null.mean()), 1), float(np.quantile(null, .95))]
    W = []
    for i in st:
        j = next((i + w for w in range(1, 49) if i + w < n and P[i + w] / P[i + w - 4] - 1 > 0), None)
        if j is not None and i + 72 < n: W.append((i, j - i, P[j] / P[i] - 1, P[i + 72] / P[i] - 1, P[i + 72] / P[j] - 1, P[i:i + 73].min() / P[i] - 1, P[j:i + 73].min() / P[j] - 1))
    W = pd.DataFrame(W, columns="i wait price start pause low_start low_pause".split()); old = yy[W.i] <= 2021; R["a pause (up over 4 h) or the start: sold 72 h after the start"] = {n_: {"falls": int(q.sum()), "hours waited, middle": float(W.wait[q].median()), "the price then, against the start, bps": pair(W.price[q])[:2], "bought at the start": pair(W.start[q])[:2], "bought at the pause": pair(W.pause[q])[:2], "worst still to come, average %: start, pause": [round(100 * float(W[c][q].mean()), 1) for c in ("low_start", "low_pause")]} for n_, q in (("to 2021", old), ("from 2022", ~old))}
    L.drop(columns="i").round(3).to_csv(T / "shared.csv", index=False); L.to_pickle(CACHE / "shared.pkl"); (T / "shared.json").write_text(json.dumps(R, indent=1, default=str) + "\n"); c = ["share", "hours it lasts", "24 h %", "from its 7-day high %", "part in the last 4 h", "bitcoin less the 25, %", "dollars against usual", "the month before %", "+4 h %", "+24 h %", "+72 h %", "+120 h %", "lower still, 72 h %", "lowest after, h"]
    Q = ["# Every shared fall, 2018-09 to 2026-08 (`shared.py`)", "", "Over 2 in 3 of the 25 coins most traded at the time fell over 24 hours while a large move was expected. The market = their average. Bold: went on (lower 24 hours later).", "", "| Known at, UTC | " + " | ".join(c) + " |", "|" + "---|" * (len(c) + 1)]
    for _, q in L.iterrows(): t = f"{q['known at (UTC)']:%Y-%m-%d %H:00}"; Q.append(f"| {'**' + t + '**' if q['+24 h %'] < 0 else t} | " + " | ".join(f"{q[k]:.2f}" if k in ("share", "part in the last 4 h") else f"{q[k]:.0f}" if k in ("hours it lasts", "lowest after, h") else f"{q[k]:.1f}" for k in c) + " |")
    (HERE / "LIST.md").write_text("\n".join(Q) + "\n"); print("\n".join(Q)); print(json.dumps(R, indent=0, default=str))
