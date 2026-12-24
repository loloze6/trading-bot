"""Direction 29, depth: why would more buyers' money near the price come before a fall? Three guesses that can be false, asked by the study session; written after the 12 rules (none passes) and before this result. A measure, no rule.
  VENV_PYTHON why.py -> why.json
THE GUESS: the crowd that waits. Those who buy a dip leave orders just under the price; those who know or must sell do not wait, they hit these orders. So a pile of buyers near the price is a crowd leaning against a move not finished.
IT SAYS: 1 the link comes from MORE BUYERS' money than usual, not from fewer sellers: in one regression with both sides, the buyers' side weighs more (below 0) than the sellers' side (above 0).
         2 it is stronger AFTER A FALL (market down over the last 24 h: dips are being bought) than after a rise.
         3 it is stronger IN AGITATED hours (swing of the last 5 days over that of 30 above its own middle of the 90 days before) than in calm ones: more people must sell.
Market view, next 24 h; the last moves of 1 h to 28 days and the calm taken out, as attack.py. Errors: blocks of 2 days drawn again, 1,000 times. A guess HOLDS if its difference is 2 errors from 0 on its side and has that side in 2023 and in 2024.
Three guesses: 1 in 40 each by luck. EXPECTED by me: 1 holds; 2 and 3 not decided, half the hours each.
Why this can't leak: as measure.py; 2023 and 2024 only."""
import json, numpy as np, pandas as pd, measure as m
at, after, I = m.load(); vol = m.swing(at); LP = np.log(at); av = lambda x: x.mean(axis=1).where(x.notna().sum(axis=1) >= 8); sc = lambda s: (lambda d: (d / d.rolling(720, min_periods=360).std()).clip(-3, 3))(s - s.rolling(720, min_periods=360).mean()); mt = lambda h: av(LP.sub(LP.shift(h)) / (vol * h ** .5)); calm = LP.diff().rolling(120, min_periods=60).std() / vol; c = pd.concat([mt(h) for h in (1, 4, 24, 120, 336, 672)] + [av(calm)], axis=1).to_numpy(); f = av(m.ahead(after, vol, 24)).to_numpy()
side = {k: av(sc(np.log(pd.DataFrame({x: (lambda b: b["mean"][k].where(b["n"].squeeze() >= 30))(pd.read_pickle(m.D / f"book_{x}.pkl")) for x in m.COINS}).reindex(at.index)))).to_numpy() for k in (-1, 1)}; s = av(sc(I[1])).to_numpy(); day = ((at.index - at.index[0]).days // 2).to_numpy(); yr = at.index.year.to_numpy(); r = np.random.default_rng(7)
past = av(calm).rolling(2160, min_periods=720).median().to_numpy(); down, wild = c[:, 2] < 0, c[:, 6] > past
def fit(X, y): return np.linalg.solve(X.T @ X, X.T @ y)
def test(cols, diff, w=slice(None)):
    X = np.c_[np.ones(len(f)), np.stack(cols, 1), c]; ok = np.isfinite(X).all(1) & np.isfinite(f) & np.isfinite(past); ok = ok & w if not isinstance(w, slice) else ok; X, y, g = X[ok], f[ok], day[ok]; u = np.unique(g); XX = np.stack([X[g == k].T @ X[g == k] for k in u]); XY = np.stack([X[g == k].T @ y[g == k] for k in u]); b = np.linalg.solve(XX.sum(0), XY.sum(0))[1:3]
    B = np.stack([np.linalg.solve(XX[i].sum(0), XY[i].sum(0))[1:3] for i in (r.integers(0, len(u), len(u)) for _ in range(1000))]); return [round(float(v), 3) for v in b], [round(float(v), 3) for v in B.std(0)], round(float(diff(b)), 3), round(float(diff(B.T).std()), 3)
G = {"1 buyers' side, sellers' side (weight), difference -(buyers) - (sellers)": ([side[-1], side[1]], lambda b: -b[0] - b[1]), "2 after a fall, after a rise, difference": ([s * down, s * ~down], lambda b: b[1] - b[0]), "3 agitated, calm, difference": ([s * wild, s * ~wild], lambda b: b[1] - b[0])}; O = {}
for n, (cols, d) in G.items():
    a, y1, y2 = test(cols, d), test(cols, d, yr == 2023), test(cols, d, yr == 2024); O[n] = {"weights": a[0], "errors": a[1], "difference, error": a[2:], "2023": [y1[0], y1[2:]], "2024": [y2[0], y2[2:]], "HOLDS": bool(a[2] > 2 * a[3] and y1[2] > 0 and y2[2] > 0)}; print(n, json.dumps(O[n]))
(m.HERE / "why.json").write_text(json.dumps(O, indent=0) + "\n")
