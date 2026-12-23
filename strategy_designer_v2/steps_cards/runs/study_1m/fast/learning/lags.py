"""Two oddities to explain before anything is reported (a check; nothing chosen).   VENV_PYTHON lags.py -> tables/lags.json
 1 `unseen` should say the same as the candidate on our coins: are the signals equal, and is what differs only the draw of rows (their order changed)?
 2 the gain after entry is larger in the 2nd hour than in the 1st, then falls at once. Real, or a sign of a fault? Hour by hour after a saying (all hours, not only entries): correlation of the way said with the
   coin's move of the k-th hour after, k = -2 to 8, for the models of 1, 4, 8, 24 hours and the linear one; the same on Kraken's prices; by year; and the plain link between an hour's move and the k-th after,
   which no model touches.
WRITTEN BEFORE: a fault = the profile differs between Binance and Kraken, or a jump at one k that no plain link shows and that is the same size in all models whatever their horizon. k <= 0 is the past: any value."""
import json
import numpy as np, pandas as pd
import signals as S, walk as W, fast
X, b = S.build(fast.COINS); C = b["close"]; use = b["age"] >= 2160; r = np.log(C).diff(); s = b["s"]; Kc = fast.panel("1h")["close"]; rk = np.log(Kc.reindex(C.index)[[c for c in C if c in Kc]].ffill(limit=6)).diff(); out = {}; ks = range(-2, 9)
def link(w, r, k, m=slice(None)): z = r.shift(-k) / s; q = (w * z.clip(-8, 8)).where(use).loc[m]; return round(1e2 * float(q.stack().mean() / (w.where(use & z.notna()).loc[m].stack().std() * z.clip(-8, 8).where(use & w.notna()).loc[m].stack().std())), 2)
for tag in ("trees_4h", "trees_1h", "trees_8h", "trees_24h", "linear_4h"):
    w = pd.read_pickle(S.CACHE / f"said_{tag}_real.pkl")["way"]; out[f"{tag}, link x100 with the k-th hour after, Binance"] = {k: link(w, r, k) for k in ks}
    if tag == "trees_4h": out[f"{tag}, Kraken"] = {k: link(w, rk, k) for k in ks}; out |= {f"{tag}, {y}": {k: link(w, r, k, str(y)) for k in range(1, 7)} for y in (2018, 2019, 2020, 2021)}
z = (r / s).clip(-8, 8); out["plain: an hour's move and the k-th after, x100"] = {k: round(100 * float(z.where(use).stack().corr(z.shift(-k).where(use).stack())), 2) for k in range(1, 9)}; a = z.where(use).mean(axis=1); out["plain, the mean of the coins"] = {k: round(100 * float(a.corr(a.shift(-k))), 2) for k in range(1, 9)}
u = pd.read_pickle(S.CACHE / "time_unseen.pkl")["way"]; o = pd.read_pickle(S.CACHE / "said_trees_4h_real.pkl")["way"]; v = u[list(o)].stack(); y = o.stack().reindex(v.index); out["1: correlation of unseen's sayings with the candidate's, our coins"] = round(float(v.corr(y)), 4); out["1: mean |difference|, spread of the sayings"] = [round(float((v - y).abs().mean()), 4), round(float(y.std()), 4)]
R = json.dumps(out); (W.RES / "lags.json").write_text(json.dumps(out, indent=1) + "\n"); [print(k, x) for k, x in out.items()]
