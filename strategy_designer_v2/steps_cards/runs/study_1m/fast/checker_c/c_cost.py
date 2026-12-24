"""Candidate 2: what the coins really cost in those hours, coin by coin.   c_cost.py fetch | run
WRITTEN BEFORE THE RESULT. Lists: 50 most traded, ranks 51-100, 25 most traded at the time, our 20. In at the open of the first minute after the signal, out 60 minutes later.
COST OF A SIDE = 5 bps of fee + half the coin's spread + the push of our own order.
- spread, one figure a coin and kind of pair, from the minutes 2 hours before to 2 hours after all its signals: the larger of Roll's (neighbouring one-minute moves that undo each other),
  Abdi and Ranaldo's (a minute's close beside the middle of its range and of the next one's) and one price step;
- push: the swing of the 15 minutes after the signal x root(order / USD traded in them), an order of 500, 2,000, 5,000 USD; at most 5 % a side.
- a coin priced by its BTC pair pays a second leg: 5 bps + 1 bp.
Beside: the same, never under the 9.5 bps the bot pays. Not a variant: nothing is chosen. The spread uses minutes after the signal: it measures a cost, it decides no bet."""
import sys
from c_twins2 import *
from c_twins import judge as J
F1 = D + "btc1m/"
def month1(a):
    p, m = a; f = f"{F1}{p}-{m}.npy"
    if not os.path.exists(f):
        try: z = zipfile.ZipFile(io.BytesIO(get(f"https://data.binance.vision/data/spot/monthly/klines/{p}BTC/1m/{p}BTC-1m-{m}.zip")))
        except Exception as e: return a, repr(e)
        x = pd.read_csv(z.open(z.namelist()[0]), header=None, usecols=[0, 1, 2, 3, 4, 7]).to_numpy(float); np.save(f + ".t.npy", x); os.rename(f + ".t.npy", f)
    return a, None
def lists(): return {"50 most traded": cases(), "ranks 51 to 100": cases(top=(50, 100)), "25 most traded at the time": cases(top=(0, 25)), "our 20": cases(pool=P25)}
if sys.argv[1] == "fetch":
    os.makedirs(F1, exist_ok=True); LS = lists(); pd.to_pickle(LS, D + "lists.pkl"); X = pd.concat(LS.values()); X = X[X.kind == 2]; need = set()
    for h, j in zip(X.h, X.j):
        for d in (-3, 3): need.add((NAMES[j], str(pd.Timestamp((A + (h + 1 + d) * 60) * 60, unit="s"))[:7]))
    need = sorted(n for n in need if n[1] <= "2021-12"); print(len(need), "months", flush=True)
    with ThreadPoolExecutor(24) as ex: r = list(ex.map(month1, need))
    print("missing:", [q for q in r if q[1]][:9])
if sys.argv[1] == "run":
    LS = pd.read_pickle(D + "lists.pkl"); X = pd.concat(LS.values()).drop_duplicates(["h", "j"]).reset_index(drop=True); z = np.load(D + "BTCUSDT.npz"); bt, bo, bc = z["t"], z["o"], z["c"]; R = {}; W = {}; K = {}; TK = {}
    for (j, kd), g in X.groupby(["j", "kind"]):
        n = NAMES[j]
        if kd == 1: z = np.load(D + n + "USDT.npz"); t, o, h, l, c, v = (z[k] for k in "tohlcv"); tick = np.nanmedian(z["tick"][-200000:] / c[-200000:]); usd = lambda i: 1.
        else:
            fs = sorted(glob.glob(f"{F1}{n}-2*.npy")); 
            if not fs: continue
            a = np.concatenate([np.load(f) for f in fs]); a = a[np.argsort(a[:, 0])]; t = (a[:, 0] // 60000).astype(int); o, h, l, c, v = a[:, 1:].T; v = v * bc[np.searchsorted(bt, t).clip(max=len(bt) - 1)]
        roll, ar, tk = [], [], []
        for i, hh, sd in zip(g.index, g.h, g.side):
            at = A + (hh + 1) * 60; s, e = np.searchsorted(t, [at - 120, at + 120]); q = v[s:e] > 0; C, Hh, Ll = (np.log(x[s:e][q]) for x in (c, h, l))
            if len(C) > 20:
                r = np.diff(C); r = r - r.mean(); roll.append(r[1:] * r[:-1]); eta = (Hh + Ll) / 2; ar.append((C[:-1] - eta[:-1]) * (C[:-1] - eta[1:])); 
                x = np.unique(np.round(np.r_[o[s:e], c[s:e]] * 1e8)); tk.append(np.min(np.diff(x)) / 1e8 / c[s] if len(x) > 1 else np.nan)
            s, e, m = np.searchsorted(t, [at, at + 60, at + 15])
            if s >= len(t) or e >= len(t) or t[s] - at > 30 or t[e] - at > 90: continue
            f = lambda k: o[k] * (bo[min(np.searchsorted(bt, t[k]), len(bt) - 1)] if kd == 2 else 1.)
            b = np.log(np.r_[o[s], c[s:m]]) if m > s else np.zeros(1); sw = max((np.diff(b) ** 2).sum() ** .5, 1e-4) if len(b) > 1 else .01; R[i] = (sd * (f(e) / f(s) - 1), sw, max(v[s:m].sum(), 1.))
        if roll: K[j, kd] = max(2 * max(0, -np.median([a.mean() for a in roll])) ** .5, 2 * max(0, np.median([a.mean() for a in ar])) ** .5, np.nanmedian(tk)); TK[j, kd] = np.nanmedian(tk); W[j, kd] = max(2 * max(0, -np.concatenate(roll).mean()) ** .5, 2 * max(0, np.concatenate(ar).mean()) ** .5, np.nanmedian(tk))
    X = X.join(pd.DataFrame(R, index=["gross", "sw", "v15"]).T); X["spread"] = [W.get(k, np.nan) for k in zip(X.j, X.kind)]; print("bets with no minutes found:", int(X.gross.isna().sum()), "of", len(X)); X["kind_spread"] = [K.get(k, np.nan) for k in zip(X.j, X.kind)]; X["step"] = [TK.get(k, np.nan) for k in zip(X.j, X.kind)]; X = X.dropna()
    leg = np.where(X.kind == 2, 6e-4, 0.)
    for Q in (500, 2000, 5000): X[f"c{Q}"] = 5e-4 + X.spread / 2 + np.minimum(X.sw * np.sqrt(Q / X.v15), .05) + leg
    p = lambda q, m: np.minimum(m * X.sw * np.sqrt(q / X.v15), .05)   # ADDED after the first reading (BNB's 20 bps: a few violent hours): kinder readings, to give a range
    for q in (500, 2000, 5000): X[f"k{q}"] = 5e-4 + X.kind_spread / 2 + p(q, .5) + leg
    X["nopush"] = 5e-4 + X.kind_spread / 2 + leg; X["least"] = 5e-4 + X.step / 2 + leg
    X.to_pickle(D + "cost.pkl"); days = pd.date_range("2017-12-01", "2021-12-31")
    def ln(tag, x, cost):
        net = x.gross - 2 * cost; d = pd.to_datetime((A + (x.h + 1) * 60) * 60, unit="s").dt.normalize(); y = net.groupby(d.to_numpy()).sum().reindex(days, fill_value=0.); say(tag, y, net.to_numpy(), x)
    for n, L in LS.items():
        x = L.merge(X.drop(columns=["side", "z", "kind", "ours"]), on=["h", "j"]); print(f"\n== {n}: {len(x)} bets, spread median {1e4*x.spread.median():.1f} mean {1e4*x.spread.mean():.1f} bps; a side with 500 / 2,000 / 5,000 USD: median", " / ".join(f"{1e4*x[f'c{q}'].median():.0f}" for q in (500, 2000, 5000)), "mean", " / ".join(f"{1e4*x[f'c{q}'].mean():.0f}" for q in (500, 2000, 5000)), "| USD in 15 min, lowest tenth", f"{x.v15.quantile(.1):,.0f}")
        ln("before costs", x, 0.); ln("9.5 for all", x, 9.5e-4)
        for q in (500, 2000, 5000): ln(f"own cost, {q} USD", x, x[f"c{q}"]); 
        for q in (500, 2000, 5000): ln(f"kind: usual hour's spread, half push, {q}", x, x[f"k{q}"])
        ln("kind, no push at all", x, x.nopush); ln("one price step, no push: the least", x, x.least); u = x.kind == 1; ln("  USDT pairs, kind, 2000", x[u], x.k2000[u]); print(f"   kind side, 500 / 2,000 / 5,000: median", " / ".join(f"{1e4*x[f'k{q}'].median():.0f}" for q in (500, 2000, 5000)), "mean", " / ".join(f"{1e4*x[f'k{q}'].mean():.0f}" for q in (500, 2000, 5000)))
        ln("own cost, 2000, never under 9.5", x, np.maximum(x.c2000, 9.5e-4)); ln("  USDT pairs, own cost, 2000", x[x.kind == 1], x.c2000[x.kind == 1]); ln("  USDT pairs, never under 9.5", x[x.kind == 1], np.maximum(x.c2000, 9.5e-4)[x.kind == 1])
        if (x.kind == 2).any(): ln("  BTC pairs, own cost, 2000", x[x.kind == 2], x.c2000[x.kind == 2])
        x["net"] = x.gross - 2 * x.c2000; x["coin"] = [NAMES[j] for j in x.j]; g = x.groupby(["coin", "kind"]).agg(bets=("net", "size"), spread=("spread", "first"), spread_kind=("kind_spread", "first"), side=("c2000", "median"), side_kind=("k2000", "median"), gross=("gross", "mean"), net=("net", "mean"), total=("net", "sum")); g["net_kind"] = x.assign(q=x.gross - 2 * x.k2000).groupby(["coin", "kind"]).q.mean(); g[["spread", "spread_kind", "side", "side_kind", "net_kind", "gross", "net", "total"]] *= 1e4; g.round(1).sort_values("bets", ascending=False).to_csv(f"tables/cost_{n.replace(' ', '_')}.csv"); print(f"   coins that earn after their own cost: {(g.total > 0).sum()} of {len(g)}")
        x["cheap"] = pd.cut(1e4 * x.c2000, [0, 7, 10, 15, 25, 1e4]); print(x.groupby("cheap", observed=True).agg(bets=("net", "size"), before=("gross", lambda s: round(1e4 * s.mean(), 1)), after=("net", lambda s: round(1e4 * s.mean(), 1))).T.to_string())
