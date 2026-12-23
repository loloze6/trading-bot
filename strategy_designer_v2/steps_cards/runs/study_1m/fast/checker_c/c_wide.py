"""Candidate 1, unchanged, on every pair of Binance spot to 2021, dead ones in (the 4 final coins never fetched).
Sets: the other coins (not the 20); the 25 most traded at the time (ranked each month on the 30 days before it: rule 17); coins whose candles ended before 2022.
An order only where the coin traded 1 million USD a day over the 30 days before, 90 days after its first candle. Equal money over the coins allowed that day.
Why this can't leak: ranks, the 1 million and the usual move use closed days only."""
import sys, glob, os, pickle
from concurrent.futures import ProcessPoolExecutor
from c_limits import *
Q = {"tick": 0., "20bps": .002}; D0 = int(np.datetime64("2017-08-17").astype(int)); ND = END // 1440 - D0
def one(p):
    try: g = grid(p)
    except Exception as e: return p, repr(e)
    g["u"] = usual(g); G = {p: g}; t0 = g["t0"]; n = len(g["c"]); v = np.zeros(ND); d = (t0 + np.arange(n)) // 1440 - D0; np.add.at(v, d, g["v"])
    v30 = pd.Series(v).rolling(30, min_periods=1).sum().shift(1).fillna(0).to_numpy(); born = (t0 + 90 * 1440) // 1440 - D0 + 1; last = (t0 + n) // 1440 - D0
    live = np.zeros(ND, bool); live[max(born, 0): last + 1] = True; out = {}
    for r, st in Q.items():
        for late in (0, 1):
            q = lots(g["o"], g["h"], g["l"], g["c"], g["tick"], *g["u"], 4, .5, 4, 60, st, late, 0, False)
            if not q: continue
            T = pd.DataFrame(q, columns=COL); T["pair"] = p; T["te"] = t0 + T.e.astype(int); T["tx"] = t0 + T.x.astype(int)
            if late:   # already under the order when it arrives: bought at that minute's open, market cost
                arr = ((T.i + 2) * 60).astype(int).to_numpy(); now = g["o"][arr]; un = now <= T.E.to_numpy(); T.loc[un, "E"] = now[un]; T.loc[un, "te"] = t0 + arr[un]; T.loc[un, "X"] -= (TAKER - MAKER) * T.E[un]
            T["day"] = T.te // 1440 - D0; T = T[live[T.day.clip(0, ND - 1)]]
            if not len(T): continue
            F = np.array([funding_paid(*k) for k in zip(T.pair, T.te, T.tx)]); T["net"] = T.X / T.E - 1 - MAKER - np.where(T.target == 1, MAKER, TAKER) - F
            out[r, late] = T[["pair", "te", "tx", "day", "E", "X", "net", "target", "last", "worst"]].assign(mid=[g["c"][(a + 1) * 1440 - 1 - t0] / E - 1 if a < b // 1440 else 0. for a, b, E in zip(T.te // 1440, T.tx, T.E)])
    return p, v30, live, last, out
if __name__ == "__main__":
    if sys.argv[1] == "run":
        fs = [os.path.basename(f)[:-4] for f in sorted(glob.glob(D + "*USDT.npz"))]; fs = [f for f in fs if f not in ("BCHABCUSDT", "ICPUSDT", "CVXUSDT", "QNTUSDT", "MANAUSDT")]
        with ProcessPoolExecutor(4) as ex: R = [r for r in ex.map(one, fs, chunksize=4)]
        print("failed:", [r for r in R if len(r) == 2]); pickle.dump([r for r in R if len(r) > 2], open(D + "wide.pkl", "wb"))
    R = pickle.load(open(D + "wide.pkl", "rb")); names = [r[0] for r in R]; V = np.array([r[1] for r in R]); L = np.array([r[2] for r in R]); last = np.array([r[3] for r in R]); days = pd.to_datetime(D0 + np.arange(ND), unit="D")
    rank = np.zeros_like(L); 
    for m in np.unique(days.to_period("M")):
        i = np.nonzero(days.to_period("M") == m)[0]; w = np.where(L[:, i[0]], V[:, i[0]], -1); o = [j for j in np.argsort(-w)[:25] if w[j] > 0]; rank[np.ix_(o, i)] = True
    F20 = np.array([n[:-4] in FIRST for n in names]); dead = last < ND - 1; rich = V >= 30e6; ok = L & rich
    sets = {"the 20 (as a check)": L & F20[:, None], "others": ok & ~F20[:, None], "25 most traded at the time": rank & L, "  of them, not the 20": rank & L & ~F20[:, None], "ended before 2022": ok & dead[:, None]}
    print(len(names), "pairs;", dead.sum(), "ended before 2022;", int((ok & ~F20[:, None]).any(1).sum()), "others ever allowed")
    for s, M in sets.items():
        N = M.sum(0); a = max(np.argmax(N > 0), 0)
        for r in Q:
            for late in (0, 1):
                y = np.zeros(ND); net = []; cs = 0; ce = 0
                for j, x in enumerate(R):
                    T = x[4].get((r, late)); 
                    if T is None: continue
                    T = T[M[j, T.day]]; 
                    if not len(T): continue
                    d1 = T.day.to_numpy(); d2 = np.minimum((T.tx // 1440 - D0).to_numpy(), ND - 1); w = 1 / 4 / np.maximum(N[d1], 1); two = d2 > d1; np.add.at(y, d1, w * np.where(two, T.mid, T.net)); np.add.at(y, d2[two], (w * (T.net - T.mid))[two]); net += list(T.net); cs += 1; ce += (T.net.sum() > 0)
                y1 = pd.Series(y, days)[a:]; net = np.array(net); b = y1.copy(); b[b.nlargest(10).index] = 0
                print(f"{s:28s}{r:6s} late {late}  t {tt(y1):5.2f} Sharpe {sh(y1):5.2f}  no 10 best days t {tt(b):5.2f}  lots {len(net):5d} right {100*(net>0).mean():.0f} bps {1e4*net.mean():5.0f} worst lot {100*net.min():.0f} %  coins earning {ce}/{cs}  years " + " ".join(f"{sh(y1[str(q)]):.1f}" for q in range(2018, 2022)), flush=True)
