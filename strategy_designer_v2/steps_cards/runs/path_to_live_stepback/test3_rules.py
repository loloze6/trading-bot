"""Step back on common/path_to_live.md, test 3: how often each possible rule is wrong. Two daily series as traded live (v8, v27); drawn again in
blocks of 20 days with the gap removed (equal versions) or kept. Reads two pickles (runs/v8_against_v27/compare.py's `live` columns). Args: V8.pkl V27.pkl"""
import sys
import numpy as np, pandas as pd
a, b = (pd.read_pickle(f) for f in sys.argv[1:3]); D = pd.concat([a.rename("a"), b.rename("b")], axis=1).dropna()
win = ((D.index.year - 2016) * 3 + (D.index.month - 1) // 4).to_numpy(); late = D.index >= "2022"
L = np.log1p(D.to_numpy()); rng = np.random.default_rng(7)


def rules(x, w, l):
    g = x[:, 1] - x[:, 0]; e = lambda m: g[m].mean() / (g[m].std() / m.sum() ** .5)
    ww = np.bincount(w, g)[np.unique(w)]; share = (ww > 0).mean(); al = np.ones(len(g), bool)
    both = g.mean() > 0 and g[l].mean() > 0
    return {"now: higher, all years and from 2022": both, "and wins 60 % of the windows": both and share >= .6,
            "and the gap at least 1 error": both and e(al) >= 1, "and the gap at least 1.65 errors": both and e(al) >= 1.65,
            "from 2022 at least 1 error, all years higher": both and e(l) >= 1}


print("observed", rules(L, win, late)); g = L[:, 1] - L[:, 0]; w = np.bincount(win, g)[np.unique(win)]
print("windows won", int((w > 0).sum()), "of", len(w), "| gap in errors: all %.2f, from 2022 %.2f" % tuple(g[m].mean() / (g[m].std() / m.sum() ** .5) for m in (np.ones(len(g), bool), late)))
yr = pd.Series(g, D.index).groupby(D.index.year).sum(); print("gap by year (log points)", (100 * yr).round(0).to_dict())
B, n = 20, len(L)
for lab, k in (("equal versions", 0.), ("half the gap true", .5), ("the gap true", 1.)):
    x0 = L.copy(); hit = {}
    for m in (late, ~late):                      # the gap taken out of each part, so that equal means equal in both
        x0[m, 1] -= (1 - k) * g[m].mean()
    idx_e, idx_l = np.where(~late)[0], np.where(late)[0]
    for _ in range(1500):
        s = np.concatenate([np.concatenate([np.arange(i, i + B) for i in rng.integers(p[0], p[-1] - B, len(p) // B + 1)])[:len(p)] for p in (idx_e, idx_l)])
        for r, v in rules(x0[s], win, late).items(): hit[r] = hit.get(r, 0) + v
    print(lab, {r: f"{v / 15:.0f} %" for r, v in hit.items()})
