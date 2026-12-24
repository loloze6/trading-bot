"""Candidate 1: the hour starts elsewhere (the decision 15, 30, 45 minutes later than the full hour), the fill asked further, and the 20 bps side of c_doubts."""
from c_limits import *
import sys
P = [c + "USDT" for c in FIRST]; G = load(P)
def go(tag, G, fees=(MAKER, TAKER), **a): T = trades(P, G, **a); y, net, w = daily(T, G, P, fees=fees); print(f"{tag:26s}", line(y, net, T), flush=True)
def shift(g, m): x = {k: (v[m:] if k != "t0" else v + m) for k, v in g.items() if k != "u"}; x["u"] = usual(x); return x
if sys.argv[1] == "phase":
    for m in (15, 30, 45):
        S = {p: shift(G[p], m) for p in P}
        for n, st in (("a tick", 0.), ("20 bps", .002)): go(f"{m} min past, {n}", S, strict=st)
if sys.argv[1] == "deep":
    for st in (.003, .005, .01): go(f"{1e4*st:.0f} bps beyond, both ways", G, strict=st)
    for n, st in (("a tick", 0.), ("20 bps", .002)):
        go(f"waits 30 min, {n}", G, strict=st, wait=30)
