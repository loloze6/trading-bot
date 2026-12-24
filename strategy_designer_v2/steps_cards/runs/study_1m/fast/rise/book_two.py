"""Asked by the study session for dig `book` (2026-12-24): `depth` saw "more buyers' money near the price comes before a fall" (A2, 24 hours, -0.089 and -0.077), observe.py's `book` does not (-0.03, -0.05). WHICH DETAIL MAKES IT? AN OBSERVATION.   VENV_PYTHON rise/book_two.py prices | read -> rise/book_two.json, rise/book_two.md
Written before anything here was computed. Same archive, same rule of the hour (rows of (H - 61 min, H - 1 min], 30 at least), same 25 coins: the two differ in what comes after.
| Detail | observe.py (mine) | depth/measure.py, market view (theirs) |
| 1 the habit | (I - 30-day mean) / 30-day spread of I, within 3 | (I - 30-day mean) / 30-day spread of that difference, within 3 |
| 2 scale in time | rank of the coins' average among its last 180 days | the average itself |
| 3 the last moves | left in | the market's last 1, 4, 24, 120 hours taken out by one regression over the two years (it sees them whole: a measure, not a signal one can have live) |
| 4 what follows | average coin's move over the market's usual swing, within 4 | each coin's log move over ITS usual swing, then averaged, no limit |
| 5 prices | Binance spot, close at H | Binance futures, from H + 1 minute |
| 6 the error | slides inside each year | blocks of 2 days or 2 x h drawn again |
READ: link on 2023-24 together and each year, at 4, 24, 120 hours: mine; mine with ONE detail made theirs; theirs; theirs with ONE detail made mine. Same hours for all (those where both exist). Both errors beside each.
A PAST-ONLY version of detail 3 too (the regression learned on the 365 days before, renewed each month): what one could have live.
THEN theirs, mine and the past-only one on 2025 and 2026 to August, never read with this definition: do they hold in the hard years?
prices = Binance futures' 1-hour candles 2022-11 to 2026-08 (open at H); the minute's delay is not remade (guess: nothing at 24 hours).
GUESS: detail 3 makes most of the difference (the buyers' money comes after falls, which hides part of the link), detail 2 the rest; in 2025-26 theirs falls inside its error.
Why this can't leak: as in both scripts; the full regression does see its years whole, and is marked so."""
import json, sys, io, zipfile
from concurrent.futures import ThreadPoolExecutor
import numpy as np, pandas as pd
import observe as O, fetch as F
sys.path.insert(0, str(O.HERE.parent / "depth")); K = F.D / "futures_1h.pkl"; END = pd.Timestamp("2026-08-31 23:00"); HZ = (4, 24, 120)
def month(a):
    c, m = a; b = F.get(f"{F.A}monthly/klines/{F.sym(c)}/1h/{F.sym(c)}-1h-{m}.zip")
    if b is None: return None
    z = zipfile.ZipFile(io.BytesIO(b)); x = pd.read_csv(io.BytesIO(z.read(z.namelist()[0])), header=None, usecols=[0, 1], low_memory=False); x = x.apply(pd.to_numeric, errors="coerce").dropna(); return c, pd.Series(x[1].to_numpy(), pd.to_datetime(x[0], unit="ms"))
def prices():
    jobs = [(c, m) for c in F.COINS for m in pd.period_range("2022-11", "2026-08", freq="M")]
    with ThreadPoolExecutor(24) as ex: got = [g for g in ex.map(month, jobs) if g]
    o = pd.DataFrame({c: pd.concat([s for k, s in got if k == c]).groupby(level=0).last() for c in F.COINS})[:END]; o.to_pickle(K); print(o.shape, o.index[0], o.index[-1], len(jobs) - len(got), "months without a file")
def build():
    import measure as m
    P = pd.read_pickle(K); ix = pd.date_range("2022-11-01", END, freq="h"); P = P.reindex(ix); C = pd.read_pickle(F.D / "spot.pkl").reindex(pd.date_range("2022-07-01", END, freq="h")).ffill(limit=3); B = {c: pd.read_pickle(F.D / f"book_{c}.pkl") for c in F.COINS}; I = pd.DataFrame({c: ((b.buy_side - b.sell_side) / (b.buy_side + b.sell_side)).where(b.n >= 30) for c, b in B.items()}).reindex(ix)
    d = I - I.rolling(720, min_periods=360).mean(); z = {"mine": (d / I.rolling(720, min_periods=360).std().replace(0, np.nan)).clip(-3, 3), "theirs": (d / d.rolling(720, min_periods=360).std()).clip(-3, 3)}
    def last(p): v = m.swing(p); return [O.avg(l) for l in m.lasts(p, v)]
    def follow(p, how, h):
        if how == "theirs": return O.avg(m.ahead(p, m.swing(p), h)).reindex(ix)
        a = O.avg(p.pct_change(fill_method=None)); return (O.avg(p.shift(-h) / p - 1) / (a.rolling(720, min_periods=360).std() * h ** .5)).clip(-4, 4).reindex(ix)
    return m, ix, z, {"mine": C, "theirs": P}, last, follow
def out_full(s, X, w): ok = w & s.notna() & X.notna().all(axis=1); b = np.linalg.lstsq(X[ok].to_numpy(), s[ok].to_numpy(), rcond=None)[0]; return s - X @ b
def out_past(s, X):
    o = pd.Series(np.nan, s.index)
    for t in pd.date_range("2023-04-01", END, freq="MS"):
        p = (s.index < t) & (s.index >= t - pd.Timedelta("365D")) & s.notna() & X.notna().all(axis=1)
        if p.sum() < 1440: continue
        b = np.linalg.lstsq(X[p].to_numpy(), s[p].to_numpy(), rcond=None)[0]; i = (s.index >= t) & (s.index < t + pd.offsets.MonthBegin(1)); o[i] = (s - X @ b)[i]
    return o
def read():
    m, ix, z, P, last, follow = build(); Y = ix.year; rng = np.random.default_rng(6); L = {k: pd.concat(last(p), axis=1).reindex(ix) for k, p in P.items()}; own = lambda s: 2 * s.rolling(4320, min_periods=1440).rank(pct=True) - 1; NAMES = ("habit", "scale in time", "the last moves", "what follows", "prices"); w = pd.Series((Y == 2023) | (Y == 2024), ix)
    def make(t):
        """t: for each of the 5 details, 'mine' or 'theirs' (the last moves: 'past' too)"""
        s = O.avg(z[t[0]]); X = L[t[4]]; s = s if t[2] == "mine" else out_past(s, X) if t[2] == "past" else out_full(s, X, w); s = own(s) if t[1] == "mine" else s; return s, {h: follow(P[t[4]], t[3], h) for h in HZ}
    def score(s, f, i, h):
        x = pd.concat([s[i], f[i]], axis=1).dropna(); 
        if len(x) < 2000: return None
        a, b = x.to_numpy().T; r = np.corrcoef(a, b)[0, 1]; e = np.std([np.corrcoef(np.roll(a, j), b)[0, 1] for j in rng.integers(len(a) // 20, len(a) * 19 // 20, 300)]); q = m.link(x.iloc[:, [0]].set_axis(["m"], axis=1), x.iloc[:, [1]].set_axis(["m"], axis=1), h, 200); return [round(float(r), 3), round(float(r / e), 1), q[2]]
    M, T = ["mine"] * 5, ["theirs"] * 5; V = {"mine": M} | {f"mine, but {n} theirs": M[:i] + ["theirs"] + M[i + 1:] for i, n in enumerate(NAMES)} | {"theirs": T} | {f"theirs, but {n} mine": T[:i] + ["mine"] + T[i + 1:] for i, n in enumerate(NAMES)} | {"theirs, the last moves learned on the past": T[:2] + ["past"] + T[3:]}
    A = {n: make(t) for n, t in V.items()}; same = pd.concat([A["mine"][0], A["theirs"][0]], axis=1).notna().all(axis=1); W = {"2023-24": w & same, "2023": (Y == 2023) & same, "2024": (Y == 2024) & same, "2025": (Y == 2025) & same, "2026": (Y == 2026) & same}; out = {n: {str(h): {k: score(s, f[h], i, h) for k, i in W.items()} for h in HZ} for n, (s, f) in A.items()}
    mv = {h: 1e4 * O.avg(P["theirs"].shift(-h) / P["theirs"] - 1) for h in (24,)}; money = {}
    for n in ("mine", "theirs", "theirs, the last moves learned on the past"):
        s = A[n][0]; money[n] = {k: [round(float(mv[24][i & (s >= s[i].quantile(.8))].mean() - mv[24][i].mean())), round(float(mv[24][i & (s <= s[i].quantile(.2))].mean() - mv[24][i].mean()))] for k, i in W.items()}
    follows = {"signal against the market's last 1, 4, 24, 120 hours": [round(float(O.avg(z["theirs"])[W["2023-24"]].corr(L["theirs"].iloc[:, j][W["2023-24"]])), 2) for j in range(4)]}
    (O.HERE / "book_two.json").write_text(json.dumps({"hours": {k: int(i.sum()) for k, i in W.items()}, "links": out, "next 24 h, bps, most and least fifth less the average": money} | follows, indent=1) + "\n"); g = lambda v: f"{v[0]:+.3f} ({v[1]:+.1f}; {v[2]:+.1f})" if v else ""; t = "Observed: proves nothing alone. Link (errors from 0 by slides; by blocks)\n"
    for h in HZ: t += f"\n**Next {h} hours**\n\n| Version | " + " | ".join(W) + " |\n|" + "---|" * 6 + "\n" + "\n".join(f"| {n} | " + " | ".join(g(v[str(h)][k]) for k in W) + " |" for n, v in out.items()) + "\n"
    t += f"\nNext 24 hours, bps less the period's average, after the fifth of hours with the most / the least buyers' money (the fifths are cut on the period itself): {money}\n\n{follows}\n"; (O.HERE / "book_two.md").write_text(t); print(t)
if __name__ == "__main__": {"prices": prices, "read": read}[sys.argv[1]]()
