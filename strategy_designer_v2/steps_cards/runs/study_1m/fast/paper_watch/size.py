"""For PAPER_WATCH.md: how many events, and until when, before each line says something; and the three numbers to freeze.   VENV_PYTHON paper_watch/size.py -> paper_watch/size.json
Written 2026-12-24. Nothing after 2026-08-31 is read; no new fact is looked for: the events are the ones already on file (falls/moments*.csv, falls/wait/stay_moments.csv, crowd_long/attack.py's vote, calm/tables/frozen_*.json).
NEEDED = (2.48 x spread of an event / size)^2: one side, 5 in 100, right 8 times in 10 (calm/frozen_vote.md's rule). At the size seen since 2022, and at HALF of it. A gap between two groups: both spreads and the share of each. DATE = from 2027-01-01 at the pace of 2022-26.
STOP: at a quarter and a half of the events needed at the size seen, stop if the mean is under 0: how often a line true at half its size would be stopped by mistake, how often a line worth nothing would be stopped (one time in 2, by construction, at one look).
WARM UP without the unread days: A23's sign needs a limit (highest fifth of the 12 months before the month) and 30 days of prices. TRIED: the limit fixed each 1 September for the 12 months after, as a run started now would have to do with 2026-08-31's: moments and gain 2022-26 beside the moving limit's.
Why this can't leak: sizes only; limits and middles end at 2026-08-31."""
import json, sys; from math import erf
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; FAST = HERE.parent; sys.path[:0] = [str(FAST / "falls"), str(FAST)]; import moments as M
O = {}; Z = 2.48; YRS = 56 / 12; phi = lambda x: .5 * (1 + erf(x / 2 ** .5)); date = lambda n, pace: str((pd.Timestamp("2027-01-01") + pd.Timedelta(days=min(365.25 * n / pace, 60000))).date())[:7]
def one(name, v, pace=None):
    v = np.asarray(v, float); v = v[np.isfinite(v)]; m, s = v.mean(), v.std(ddof=1); pace = pace or len(v) / YRS; n = lambda k: (Z * s / (m * k)) ** 2; O[name] = {"events seen": len(v), "a year": round(pace, 1), "size, bps an event": round(m), "spread": round(s), "error": round(s / len(v) ** .5)} | {f"needed, {w}": [int(np.ceil(n(k))), date(n(k), pace)] for w, k in (("size seen", 1), ("half", .5))} | {"after 1 year: error": round(s / pace ** .5), "after 3 years: error": round(s / (3 * pace) ** .5), "stopped by mistake if true at half (look at a quarter, a half of the events)": [round(100 * phi(-.5 * m * (n(1) * q) ** .5 / s)) for q in (.25, .5)]}
def gap(name, a, b, pace):
    a, b = (np.asarray(x, float)[np.isfinite(x)] for x in (a, b)); d = a.mean() - b.mean(); p = len(a) / (len(a) + len(b)); V = a.var(ddof=1) / p + b.var(ddof=1) / (1 - p); n = lambda k: Z ** 2 * V / (d * k) ** 2; O[name] = {"events seen": [len(a), len(b)], "a year": round(pace, 1), "size, bps": [round(a.mean()), round(b.mean()), round(d)], "spreads": [round(a.std(ddof=1)), round(b.std(ddof=1))], "error": round((V / (len(a) + len(b))) ** .5)} | {f"needed, {w}": [int(np.ceil(n(k))), date(n(k), pace)] for w, k in (("size seen", 1), ("half", .5))} | {"after 3 years: error": round((V / (3 * pace)) ** .5)}
K, A = pd.read_csv(FAST / "falls/moments.csv", parse_dates=["known at"]), pd.read_csv(FAST / "falls/moments_after.csv", parse_dates=["known at"]); d = K[K.list == "design"].merge(A, on=["list", "known at"]).sort_values("known at"); COST = 23; d["net"] = 100 * d["after 24 h %"] - COST; d["cut"] = d.agitation.shift(1).expanding(8).median(); d["more"] = d.agitation >= d.cut; r = d[d["known at"] >= "2022"]
one("A23 shared fall, net of 23 bps", r.net); one("B26 the shaken half alone, net", r.net[r.more]); gap("B26 shaken less quiet", r.net[r.more], r.net[~r.more], len(r) / YRS)
s = pd.read_csv(FAST / "falls/wait/stay_moments.csv", header=[0, 1], index_col=0); s.index = pd.to_datetime(s.index, errors="coerce"); s = s[s.index.notna()].apply(pd.to_numeric, errors="coerce")
for g in ("TIME", "FIVE"):
    x = s[g]; V = x.V.dropna(); cut = V.expanding().median().shift(1); cut[V.expanding().count().shift(1) < 10] = np.nan; h = 1e4 * (x.a25 - x.a12).reindex(V.index) if x.a25.abs().max() < 5 else (x.a25 - x.a12).reindex(V.index); q = (V.index >= "2022") & cut.notna(); gap(f"B25 many dollars less few, hours 13-25, {g}", h[q & (V >= cut)], h[q & (V < cut)], q.sum() / YRS); O[f"B25 middle of all moments to 2026-08-31, {g}"] = round(float(V.median()), 4)
sys.path.insert(0, str(FAST / "crowd_long"))
import importlib; [sys.modules.pop(m, None) for m in ("fetch", "moments")]; AT = importlib.import_module("attack"); v = AT.vote(AT.s0, full=True)[0]; one("A36 week-end, net a bet", 2 * v.to_numpy(), 52)
fb, fv = (json.loads((FAST / f"calm/tables/frozen_{k}.json").read_text()) for k in ("bitcoin", "vote")); O["A21 bitcoin leads (its own file)"] = fb; O["frozen vote (its own file)"] = fv["years needed for a true Sharpe of"] | {"half of the 1.15 seen: years": round((Z / .575) ** 2, 1)}
# numbers to freeze, and the fixed limit
P = M.prices(); X, hot, alive = M.state(P); z = X["2025-09-01":"2026-08-31"].iloc[::6].to_numpy().ravel(); O["to freeze"] = {"agitation limit from 2026-08-31": round(float(np.quantile(z[~np.isnan(z)], .8)), 4), "B26 cut: middle of the 195 moments": round(float(d.agitation.median()), 4), "coins": list(P.columns)}
def run(lim):
    ho = X.gt(lim, axis=0); d24 = P / P.shift(24) - 1; al = P.notna() & X.notna(); sh = (ho & (d24 < 0)).sum(axis=1) / al.sum(axis=1); k = []
    for u in sh.index[((sh > .67) & (sh.index >= "2022")).to_numpy()]:
        if not k or u - k[-1] > pd.Timedelta("72h"): k.append(u)
    f = 1e4 * (P.shift(-25) / P.shift(-1) - 1).mean(axis=1).reindex(k).dropna() - COST; return [len(f), round(float(f.mean())), round(float(f.std() / len(f) ** .5)), {str(y): [int((f.index.year == y).sum()), round(float(f[f.index.year == y].mean()))] for y in range(2022, 2027)}]
mov = pd.Series(np.nan, X.index); fix = mov.copy()
for m in pd.period_range("2022-01", "2026-08", freq="M"):
    for t, a in ((mov, m.start_time), (fix, pd.Timestamp(f"{m.year if m.month >= 9 else m.year - 1}-09-01"))): w = X[a - pd.DateOffset(years=1):a - pd.Timedelta("1h")].iloc[::6].to_numpy().ravel(); t[m.start_time:m.end_time] = np.quantile(w[~np.isnan(w)], .8)
O["A23, net bps: moments, mean, error, by year"] = {"limit moving each month": run(mov), "limit fixed each 1 September": run(fix)}
(HERE / "size.json").write_text(json.dumps(O, indent=1, default=float) + "\n"); print(json.dumps(O, indent=0, default=float))
