"""Dig 2, eleventh look: straight.py goes found the next stretch LESS straight after much swing, agitation, trading, or coins moving alike (11 lines pass the mark in both periods, 6 to 7 cells of 114 by luck). Is it true or made by the measure?   VENV_PYTHON calm/straight2.py luck|fifths 2018-21|2022-26
Written before looking.
LUCK: the ratio |net| / sum of |moves| goes up by itself when a stretch holds a few very large hours (then few hours make the sum). A burst after quiet does that. So the same links with the ways of the hours drawn at random, sizes kept (60 draws, one draw an hour for all coins): TRUE only if the seen link is outside 5 to 95 % of luck's, on the same side, in BOTH periods.
FIFTHS: what it means in money: by fifth of each thing known (cut over the period), the next stretch's straightness, its |net move| bps, the sum of its moves bps, and what following the last stretch's way or being long pays, bps. If the next move after swing is less straight but larger in bps, a follower still has more to take there: that would reconcile it with the bot's gain in agitation."""
import sys, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
import straight as Z
from straight import LS, ER, T, save, link, roll, parts, daily, data, known, shuffled
KEEP = ("agitation", "swing 10 / 90 days", "how alike", "dollars traded 5 / 30 days"); e = sys.argv[2]; a, b = ER[e]
def luck():
    F, *_ = known(e); r, _ = data(e); fs = {n: {k: F(n)[0][k] for k in KEEP} for n in LS}; G = {}
    for i in range(-1, 60):
        q = r if i < 0 else shuffled(r); s, m = daily(q); sa, ma = daily(parts(q)["average coin"])
        for n in LS:
            E, Ea = roll(s, m, n)[0], roll(sa, ma, n)[0]
            for k in (*KEEP, "its straightness"):
                x = E if k == "its straightness" else fs[n][k]
                for of, u, y in (("coins", x, E), ("average coin", Ea if k == "its straightness" else x.mean(axis=1).to_frame("avg"), Ea)): G.setdefault((k, of, n), []).append(link(u[a:b], y.shift(-n)[a:b], n)[0])
    R = [{"known": k, "of": of, "days": n, "years": e, "link seen": round(v[0], 3), "luck middle": round(float(np.median(v[1:])), 3), "5 %": round(float(np.quantile(v[1:], .05)), 3), "95 %": round(float(np.quantile(v[1:], .95)), 3), "under luck": v[0] < np.quantile(v[1:], .05), "over luck": v[0] > np.quantile(v[1:], .95)} for (k, of, n), v in G.items()]; save(R, f"straight_luck_{e}")
def fifths():
    F, us, sa, ma, s, m = known(e); R = []
    for n in (5, 20):
        f, E, S, Ea, Sa = F(n)
        for k in KEEP:
            for of, x, E_, S_, M_ in (("coins", f[k], E, S, m.rolling(n).sum()), ("average coin", f[k].mean(axis=1).to_frame("avg"), Ea, Sa, ma.rolling(n).sum())):
                d = {"straight": E_.shift(-n), "|net| bps": 1e4 * S_.shift(-n).abs(), "moved bps": 1e4 * M_.shift(-n), "following bps": 1e4 * np.sign(S_) * S_.shift(-n), "long bps": 1e4 * S_.shift(-n)}; t = pd.concat([x[a:b].stack().rename("x")] + [v[a:b].stack().rename(j) for j, v in d.items()], axis=1).dropna(); q = pd.qcut(t.x.rank(method="first"), 5, labels=False); g = t.groupby(q).mean()
                for j in d: R.append({"years": e, "days": n, "known": k, "of": of, "next": j, **{f"fifth {i + 1}": round(float(g.loc[i, j]), 3 if j == "straight" else 0) for i in range(5)}})
    save(R, f"straight_fifths_{e}")
if __name__ == "__main__": pd.set_option("display.width", 250); globals()[sys.argv[1]]()
