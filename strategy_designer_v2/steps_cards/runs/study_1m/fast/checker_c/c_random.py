"""My simulator on entries that know nothing: a purchase at a random minute, same distance to the target, same costs. It must lose about the cost."""
from c_limits import *
P = [c + "USDT" for c in FIRST]; G = load(P); rng = np.random.default_rng(3)
for st in (0., .002):
    r = []
    for p in P:
        g = G[p]; hc, s = g["u"]; n = len(g["c"])
        for i in rng.choice(np.nonzero(s > 0)[0][:-6], 3000):
            e = (i + 1) * 60 + rng.integers(0, 60); E = g["o"][e]; T = E * (1 + .5 * 4 * s[i]); end = (i + 5) * 60; h = g["h"][e + 1:end]; tk = g["tick"][e]
            j = np.nonzero(h >= (T * (1 + st) if st else T + tk))[0]; hit = len(j) > 0; X = T if hit else g["o"][end]; r.append((X / E - 1 - MAKER - (MAKER if hit else TAKER), g["o"][end] / E - 1, hit))
    r = np.array(r); print(f"strict {st}: net {1e4*r[:,0].mean():.1f} bps, error {1e4*r[:,0].std()/len(r)**.5:.1f}; the coins' own move over the same time {1e4*r[:,1].mean():.1f}; target hit {r[:,2].mean():.2f}; {len(r)} entries")
