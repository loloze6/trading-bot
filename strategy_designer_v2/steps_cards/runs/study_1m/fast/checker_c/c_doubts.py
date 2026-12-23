"""Candidate 1, each doubt of the request, both readings of a fill. One table; nothing here is a candidate."""
from c_limits import *
P = [c + "USDT" for c in FIRST]; G = load(P); R = {"tick": 0., "20bps": .002}
def go(tag, fees=(MAKER, TAKER), f=None, **a):
    for n, st in R.items():
        T = trades(P, G, strict=st, **a); T = f(T) if f else T; y, net, w = daily(T, G, P, fees=fees); print(f"{tag:34s}{n:6s}", line(y, net, T), flush=True)
print("== neighbours"); go("k 3", k=3); go("k 5", k=5); go("a third back", half=1/3); go("two thirds back", half=2/3); go("3 hours", hold=3); go("5 hours", hold=5)
print("== costs"); go("double cost", fees=(4e-4, 19e-4)); go("exit at target pays 9.5", fees=(TAKER - 7.5e-4, TAKER), f=lambda T: T.assign(X=np.where(T.target == 1, T.X * (1 - 7.5e-4), T.X)))
print("== exits"); go("no target, out at 4 h", half=50)
def low(T):
    X = T.X.to_numpy().copy()
    for j, (p, x, k) in enumerate(zip(T.pair, T.x.astype(int), T.target)):
        if not k: X[j] = min(X[j], G[p]["l"][x])
    return T.assign(X=X)
go("time exits at the minute's LOW", f=low)
def one(T):
    keep = []; busy = {}
    for j, (p, te, tx) in enumerate(zip(T.pair, T.te, T.tx)): keep.append(te > busy.get(p, -1)); busy[p] = max(busy.get(p, -1), tx if keep[-1] else -1)
    return T[np.array(keep)]
print("== several orders on a coin"); go("one lot a coin at a time", f=lambda T: one(T.sort_values("te")))
print("== fills")
go("same minute exits allowed (kinder)", same=True); go("gaps filled at the open (kinder)", gapfill=1)
def nofresh(T):   # not after a hole in the candles: the exchange was down in the 2 hours before the fill or is during the bet
    ok = [np.isfinite(G[p]["h"][max(0, int(e) - 120): int(x) + 1]).all() for p, e, x in zip(T.pair, T.e, T.x)]; return T[np.array(ok)]
go("no missing minute, 2 h before to exit", f=nofresh)
go("only fills 5+ minutes after placing", f=lambda T: T[T.e - (T.i + 1) * 60 >= 5])
for n in R:
    T = pd.read_pickle(D + f"T_{dict(tick='tick').get(n, 'bps20')}.pkl"); y = pd.read_pickle(D + f"y_{dict(tick='tick').get(n, 'bps20')}.pkl"); v = np.array([G[p]["v"][int(e)] for p, e in zip(T.pair, T.e)])
    print(f"== {n}: opened under the order {T.gap.mean():.2f} of fills; target hit {T.target.mean():.2f}, net then {1e4*T.net[T.target==1].mean():.0f} bps, at the time limit {1e4*T.net[T.target==0].mean():.0f}; worst lot {100*T.net.min():.1f} %, worst seen inside {100*T.worst.min():.1f} %; USDT traded in the fill's minute, median {np.median(v):.0f}, lowest tenth {np.quantile(v,.1):.0f}")
    o = y.sort_values(ascending=False); print("   best days:", ", ".join(f"{d.date()} {100*q:.1f}" for d, q in o.head(6).items()), "| worst:", ", ".join(f"{d.date()} {100*q:.1f}" for d, q in o.tail(4).items()))
    for m in (10, 20, 30):
        q = y.copy(); q[o.index[:m]] = 0; r = y.copy(); r[o.index[:m]] = 0; r[o.index[-m:]] = 0; print(f"   without its {m} best days t {tt(q):.2f} Sharpe {sh(q):.2f}; without {m} best and {m} worst t {tt(r):.2f}")
    print("   by coin, sum of gains %:", ", ".join(f"{p[:-4]} {100*x:.1f}" for p, x in (T.net * T.w).groupby(T.pair).sum().sort_values().items()))
    a = min(G[p]["t0"] for p in P); L = END - a; eq = np.zeros(L); lowq = np.zeros(L); used = np.zeros(L); real = np.zeros(L)
    for p, te, tx, E, net, w in zip(T.pair, T.te, T.tx, T.E, T.net, T.w):
        g = G[p]; s = slice(te - a, tx - a); q = slice(te - g["t0"], tx - g["t0"]); eq[s] += w * (g["c"][q] / E - 1); lo = np.where(np.isfinite(g["l"][q]), g["l"][q], g["c"][q]); lowq[s] += w * (lo / E - 1); used[s] += w; real[min(tx - a, L - 1)] += w * net
    c = real.cumsum(); E1 = c + eq; peak = np.maximum.accumulate(np.r_[0, E1[:-1]]); dd = (c + lowq - peak)
    print(f"   money at work: most {100*used.max():.0f} %, mean {100*used.mean():.2f} %; deepest fall minute by minute, every coin at its low: {100*dd.min():.1f} % on {pd.to_datetime((a+dd.argmin())*60,unit='s')}")
    for lev in (1, 2, 3, 4, 5, 8):   # a stop of the whole account at a 20 % fall from its peak, fixed bets, all closed 50 bps under and never restarted
        hit = np.nonzero(dd * lev <= -.2)[0]; print(f"   bets x{lev}: " + (f"stopped {pd.to_datetime((a+hit[0])*60,unit='s')}, account then {100*lev*E1[hit[0]]:.0f} % of gain, {100*lev*E1[-1]:.0f} without the stop" if len(hit) else f"never stopped, gain {100*lev*E1[-1]:.0f} %"))
