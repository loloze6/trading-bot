"""Candidate 2, the doubts: who could be sold short, what trading costs, whether the twins matter, the monthly list, the neighbours. Entry at the open of the next minute where minutes exist (USDT pairs)."""
from c_twins2 import *
from c_twins import minute_prices
import sys
part = sys.argv[1]
f = pd.read_pickle(D + "funding.pkl"); born = {p[:-4]: t for p, t in f.groupby("pair").t.min().items()}; born.update({p[4:-4]: t for p, t in f.groupby("pair").t.min().items() if p.startswith("1000")})
E = pd.read_pickle(D + "E_h.pkl"); perp = np.array([born.get(NAMES[j], 1e18) <= A + (h + 1) * 60 for h, j in zip(E.h, E.j)]); U = (E.kind == 1).to_numpy(); L = (E.side > 0).to_numpy()
if part == "who":
    print("bets on coins with a Binance perpetual then: %.2f; shorts among all bets %.2f, shorts with no perpetual %.2f of the shorts" % (perp.mean(), (~L).mean(), (~perp & ~L).sum() / (~L).sum()))
    show("longs only", E[L]); show("shorts only", E[~L]); show("longs, USDT pairs", E[L & U]); show("shorts, USDT pairs", E[~L & U]); show("perpetual then, both ways", E[perp]); show("perpetual then, longs", E[perp & L]); show("perpetual then, shorts", E[perp & ~L]); show("longs, or shorts with a perpetual", E[(L & U) | perp])
    for g, t in (((0, 50), "h"), ((50, 100), "j")):
        X = cases(top=g); p = np.array([born.get(NAMES[j], 1e18) <= A + (h + 1) * 60 for h, j in zip(X.h, X.j)]); show(f"{t}, perpetual then", X[p])
    y20 = pd.Timestamp("2019-09-01"); 
    show("our 20, list of their own", cases(pool=P25))
if part == "what":
    show("5 coins at random (seed 1)", cases(rng=np.random.default_rng(1))); show("5 coins at random (seed 2)", cases(rng=np.random.default_rng(2))); show("beside the whole list's average", cases(market=True)); show("the coin's own 24 hours", cases(own=True))
    M = cases(market=True); R = cases(own=True); k = lambda X: set(zip(X.h, X.j)); e = k(E); show("USDT pairs, whole list's average", M[M.kind == 1]); show("USDT pairs, the coin's own move", R[R.kind == 1])
    print("   of the twins' bets, share also given the same hour by: the list's average %.2f, own move %.2f" % (len(e & k(M)) / len(e), len(e & k(R)) / len(e)))
    m = np.array([(h, j) in k(M) for h, j in zip(E.h, E.j)]); show("twins' bets the average does NOT give", E[~m]); show("twins' bets the average gives too", E[m])
if part == "near":
    for K in (2., 4.): X = cases(K=K); show(f"{K:.0f} usual gaps", X); show(f"  {K:.0f} usual gaps, USDT pairs", X[X.kind == 1])
    for s in (2e-4, 1e-3): X = cases(step=s); show(f"price step {1e4*s:.0f} bps", X); show("  USDT pairs", X[X.kind == 1])
    X = cases(top=(0, 25)); show("25 most traded", X); show("  25, USDT pairs", X[X.kind == 1])
if part == "cost":
    q = (E.h.to_numpy() + 1) * 4; j = E.j.to_numpy(); hv = HV[E.h, j]; nx = np.array([VV[a:a + 4, b].sum() for a, b in zip(q, j)]); q1 = np.array([VV[min(a, NQ - 1), b] for a, b in zip(q, j)])
    for n, m in (("BTC pairs", ~U), ("USDT pairs", U)): print(f"{n}: USD traded in the signal's hour, median {np.median(hv[m]):,.0f}, lowest tenth {np.quantile(hv[m], .1):,.0f}; in the next 15 min {np.median(q1[m]):,.0f}, lowest tenth {np.quantile(q1[m], .1):,.0f}")
    # Roll's spread from one-minute closes of the 6 hours around (USDT pairs): 2 sqrt(-cov of neighbouring moves); and the entry on true minutes
    X = E[U].reset_index(drop=True); MP = minute_prices([n + "USDT" for n in NAMES], X, [0, 1, 5, 15, 60, 61, 65, 75]); sp = np.full(len(X), np.nan)
    for jj, x in X.groupby("j"):
        z = np.load(D + NAMES[jj] + "USDT.npz"); t, c = z["t"], z["c"]
        for i, h in zip(x.index, x.h): a = A + (h + 1) * 60; s, e = np.searchsorted(t, [a - 60, a + 60]); r = np.diff(np.log(c[s:e])); r = r - r.mean(); sp[i] = 2 * np.sqrt(max(0, -np.mean(r[1:] * r[:-1]))) if len(r) > 60 else np.nan
    print(f"USDT pairs, spread from the bounce, 2 hours around: median {1e4*np.nanmedian(sp):.1f} bps, mean {1e4*np.nanmean(sp):.1f}, highest tenth {1e4*np.nanquantile(sp, .9):.1f}")
    for n, p in (("hour's close", None), ("next minute's open", [0, 4]), ("1 min", [1, 5]), ("5 min", [2, 6]), ("15 min", [3, 7])):
        if p: y, net = judge(X, MP[:, p]); say("USDT pairs, in at " + n, y, net, X)
    s = np.nan_to_num(sp, nan=np.nanmedian(sp)); base = X.side.to_numpy() * (MP[:, 4] / MP[:, 0] - 1)
    from c_twins import judge as J
    y, net = J(None, X, MP[:, [0, 4]], cost=(5e-4 + s / 2)); say("USDT pairs, 5 bps + half that spread a side", y, net, X); y, net = J(None, X, MP[:, [0, 4]], cost=(9.5e-4 + s / 2)); say("USDT pairs, 9.5 bps + half that spread", y, net, X)
    B = E[~U]; show("BTC pairs, two legs (19 bps a side)", B, ()); 
    for h in ("close", "late"): y, net = judge(B, prices(B, h), cost=19e-4); say(f"BTC pairs, two legs, 19 bps a side, {h}", y, net, B)
    for c2 in (19e-4,): y, net = judge(X, MP[:, [0, 4]], cost=c2); say("USDT pairs, double cost, next minute", y, net, X)
    y, net = judge(X, MP[:, [0, 4]]); b = y.copy(); b[b.nlargest(10).index] = 0; print(f"USDT pairs without the 10 best days: t {b.mean()/b.std()*len(b)**.5:.2f}"); g = pd.Series(net).groupby(X.j).sum().sort_values(); keep = ~X.j.isin(g.index[-5:]); y, n2 = judge(X[keep], MP[keep.to_numpy()][:, [0, 4]]); say("USDT pairs without the 5 best coins", y, n2, X[keep]); print("   best coins", [NAMES[k] for k in g.index[-5:]])
    age = np.array([(h - np.argmax(HK[:, j] == 1)) / 24 for h, j in zip(X.h, X.j)])
    for a, b in ((0, 90), (90, 365), (365, 9999)): m = (age >= a) & (age < b); y, n2 = judge(X[m], MP[m][:, [0, 4]]); say(f"USDT pair listed {a} to {b} days before", y, n2, X[m])
