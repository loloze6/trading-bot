"""READ AFTER who.py's 28 cells (2026-12-24, 12:25 Paris): how solid is its one new cell (perpetual dollars traded in the first 12 hours, and the return of the next 12), and is the step at the 13th hour many moments or a few?
  STUDY_CACHE=DIR VENV_PYTHON falls/wait/who_after.py      -> who_after.json. No new cell: the same one by third, by year, beside the first half's return, on spot dollars, and without the largest moments.
Why this can't leak: the dollars are those of hours 1 to 12, the return that of hours 13 to 24."""
import json, warnings
import numpy as np, pandas as pd, wait, who
warnings.filterwarnings("ignore")
M = wait.moments(); t = (M["T"].astype("datetime64[s]").astype("int64") // 3600).to_numpy(); y = M["T"].dt.year.to_numpy(); P, base = who.panel(); A = who.around(P, base, t); r = A[:, 0]; f, s = r[:, 1:13].sum(1), r[:, 13:25].sum(1); V = np.nanmean(A[:, 3:5, 1:13], 2); at = np.nanmean(A[:, 3:5, :1], 2); out = {}
e = lambda x: [None if v is None else v for v in wait.err(x)]; L = lambda a, b: [round(float(v), 2) for v in who.link(a, b)]
def rest(a, b):
    ok = np.isfinite(a) & np.isfinite(b); x, z = (pd.Series(np.where(ok, v, np.nan)).rank().to_numpy() for v in (a, b)); k = np.polyfit(z[ok], x[ok], 1); return x - np.polyval(k, z)
for era, z in (("2022-26", y >= 2022), ("2018-21", y < 2022)):
    o = {}; p = V[z, 1]; have = np.isfinite(p)
    for n, x in (("perpetual", V[z, 1]), ("spot", V[z, 0]), ("spot, only moments with a perpetual", np.where(have, V[z, 0], np.nan))):
        q = pd.qcut(x, 3, labels=False); o[n + " dollars: next 12 h by third, few to many"] = [e(s[z][q == k]) for k in range(3)]; o[n + ": link"] = L(x, s[z]); o[n + ": link, the first half's return taken out"] = L(rest(x, f[z]), rest(s[z], f[z])); o[n + ": link, the dollars already seen at T taken out"] = L(rest(x, at[z, 0 if "spot" in n else 1]), s[z])
    o["perpetual: link by year"] = {str(Y): L(V[y == Y, 1], s[y == Y]) for Y in np.unique(y[z])}
    c = r[z][:, 13]; o["13th hour"] = e(c); o["13th hour, middle moment"] = round(1e4 * float(np.nanmedian(c)), 1); o["13th hour, without its 3 largest"] = e(np.sort(c[np.isfinite(c)])[:-3]); o["13th hour, the 3 largest"] = {str(M["T"][z].iloc[i]): round(1e4 * float(c[i])) for i in np.argsort(-np.nan_to_num(c))[:3]}
    o["hours 13-24"], o["hours 13-24, middle moment"], o["without its 5 largest"], o["without its 5 lowest and 5 largest"] = e(s[z]), round(1e4 * float(np.nanmedian(s[z]))), e(np.sort(s[z])[:-5]), e(np.sort(s[z])[5:-5]); o["up, of 100"] = round(100 * float((s[z] > 0).mean())); o["hours 1-12: middle moment, up of 100"] = [round(1e4 * float(np.nanmedian(f[z]))), round(100 * float((f[z] > 0).mean()))]
    k = p >= np.nanmedian(p); w = lambda m: e(f[z][m] + s[z][m]); o["whole 24 h, many and few perpetual dollars"] = [w(k), w(~k & have)]
    d = A[z, 5, 24] - A[z, 5, 12]; o["open contracts in hours 13-24, link with the return of the same hours"] = L(d, s[z]); out[era] = o
(wait.HERE / "who_after.json").write_text(json.dumps(out, indent=1) + "\n"); [print("##", a, *[f"\n  {k}: {v}" for k, v in o.items()]) for a, o in out.items()]
