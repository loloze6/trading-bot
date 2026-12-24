"""One hour late, every way it can be read (the words do not say what happens to an order already above the market when it arrives)."""
from c_limits import *
P = [c + "USDT" for c in FIRST]; G = load(P)
for name, st in (("a tick", 0.), ("20 bps", .002)):
    T = trades(P, G, strict=st, late=1); y, net, w = daily(T, G, P); print(name, "1 at the order's price  ", line(y, net, T))
    now = np.array([G[p]["o"][int((i + 2) * 60)] for p, i in zip(T.pair, T.i)]); under = now <= T.E.to_numpy()
    print(f"   already under at arrival: {under.mean():.2f} of the lots; their mean {1e4*net[under].mean():.0f} bps, the others {1e4*net[~under].mean():.0f}")
    A = T[~under]; y, net, w = daily(A, G, P); print(name, "2 those are not sent     ", line(y, net, A))
    B = T.copy(); arr = [G[p]["t0"] + int((i + 2) * 60) for p, i in zip(T.pair, T.i)]
    B.loc[under, "E"] = now[under]; B.loc[under, "te"] = np.array(arr)[under]; y, net, w = daily(B, G, P)
    F = np.where(under, TAKER - MAKER, 0); y2, net2, w2 = daily(B.assign(X=B.X - F * B.E), G, P); print(name, "3 those buy at the market", line(y2, net2, B))
