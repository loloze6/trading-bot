"""Does agitation split the OTHER scales as it splits the day's fall (B26)? Written before its figures (2026-12-24). Observation to 2026-08-31.   VENV_PYTHON -W ignore falls/scales/shaken.py -> tables/shaken.json
8 cells, no more: falls over 2, 4, 6, 12 hours, shared by over 2 in 3 of the coins, or by 1 in 3 to 2 in 3 (scales.py's events, coins of the time); bought an hour later, HELD 24 HOURS, before cost; one vote an event.
AGITATION, `calm`'s definition: at the event's hour, the coins' average of (24 hours of |hourly moves| over their 30 days). MORE agitated = above the middle one of all EARLIER events of the same cell (20 needed): known then.
MAIN READING, moments nobody has read: events more than 48 hours from every line of falls/moments.csv (both its lists). Beside it, all events. 2018-21 and 2022-26 apart.
IT HOLDS AT A SCALE if more less less agitated is above 0 in both periods, and 2 errors over all years, on the main reading. IT IS A FACT ABOUT FALLS if at least 4 of the 8 hold. LUCK: the hour's agitation is read at another time (all
cells together, 500 shifts of 30 days or more, going round): how many cells hold. The cells share moments: 8 readings are not 8 proofs.
EXPECTED: the right sign in most cells for the falls of 12 hours, nothing at 2 hours; 1 or 2 hold; it stays a fact about the day's fall."""
import json
import numpy as np, pandas as pd, scales as z
from scales import T, FAST, world, share, events, pair, se
F, M, P, need = world("25"); ix = M.index; n = len(P); a = F.pct_change(fill_method=None).abs(); ag = (a.rolling(24, min_periods=20).mean() / a.rolling(720, min_periods=600).mean()).where(M).mean(axis=1).to_numpy(); nxt = np.r_[P[25:] / P[1:n - 24] - 1, np.full(25, np.nan)]; L0 = np.sort(pd.to_datetime(pd.read_csv(FAST / "falls/moments.csv")["known at"]).to_numpy().astype("datetime64[h]").astype(int)); hr = (ix + pd.Timedelta("1h")).to_numpy().astype("datetime64[h]").astype(int); j = np.searchsorted(L0, hr); far = np.minimum(np.abs(hr - L0[np.clip(j - 1, 0, len(L0) - 1)]), np.abs(hr - L0[np.clip(j, 0, len(L0) - 1)])) > 48; E = {}
for L in (2, 4, 6, 12):
    sh = share(F, M, L, need)
    for lab, lo, hi in (("over 2/3", 2 / 3, 9), ("1/3 to 2/3", 1 / 3, 2 / 3)): k = events(sh, lo, hi, max(6, 2 * L), 25); E[f"{L} h, {lab}"] = k[(ix[k] >= "2018-01-01") & np.isfinite(nxt[k])]
def read(k, x, new):
    q = pd.Series(x[k]); hi = q > q.expanding(20).median().shift(1); ok = (q.expanding(20).median().shift(1).notna() & q.notna()).to_numpy() & (far[k] | (not new)); hi = hi.to_numpy(); v = nxt[k]; y = ix[k].year; o = {}
    for e, w in (("2018-21", y <= 2021), ("2022-26", y >= 2022), ("all", y > 0)): A, B = v[ok & hi & w], v[ok & ~hi & w]; o[e] = (A, B, A.mean() - B.mean() if len(A) > 4 and len(B) > 4 else np.nan, (se(A) ** 2 + se(B) ** 2) ** .5 if len(A) > 4 and len(B) > 4 else np.nan)
    return o
holds = lambda o: bool(o["2018-21"][2] > 0 and o["2022-26"][2] > 0 and o["all"][2] >= 2 * o["all"][3]); R = {}
for c, k in E.items():
    for new, lab in ((True, "moments nobody has read"), (False, "all")): o = read(k, ag, new); R[f"{c} | {lab}"] = {e: {"more": pair(A), "less": pair(B), "gap, error": [round(1e4 * g), round(1e4 * s)] if np.isfinite(g) else None} for e, (A, B, g, s) in o.items()} | {"HOLDS": holds(o)}
g = np.random.default_rng(0); hit = [sum(holds(read(k, np.roll(ag, int(g.integers(720, n - 720))), True)) for k in E.values()) for _ in range(500)]; R["cells that hold, main reading: really; agitation read at another time: average, 95 of 100 at most"] = [sum(R[f"{c} | moments nobody has read"]["HOLDS"] for c in E), round(float(np.mean(hit)), 2), float(np.quantile(hit, .95))]
(T / "shaken.json").write_text(json.dumps(R, indent=1) + "\n"); [print(k, json.dumps(v)) for k, v in R.items()]
