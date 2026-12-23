"""Twins: what the candidate's bets would really have cost, to 2021.   TWINS_CACHE=DIR VENV_PYTHON -W ignore twins/costs.py trades | results
Written before the result (2026-12-24). 9.5 bps a side is what the bot pays on its own coins; h (opening.py) trades small ones in a violent hour.
TRADES: 900 of h's bets drawn at random (seed 24), Binance's record of every trade of that coin that day, with the side that was in a hurry (public archive: better than guessing from candles).
- HALF SPREAD: in the 60 minutes of the bet, each time a hurried buyer is followed by a hurried seller, or the reverse, within 5 seconds: (buyer's price - seller's price) / 2. Average of the bet's hour, bps.
  And the same in the first 5 minutes, when we enter.
- REAL ENTRY: the average price paid by those who hurried in OUR direction from 10 to 60 seconds after the hour's close, against that close (the price the test uses). It holds spread and drift.
- SIZE: how much the price moves while 1,000 and 10,000 dollars are taken in our direction from 10 seconds after the close: average price against the first trade's.
COST A SIDE = 5 bps (Kraken Futures' fee) + the half spread. Kraken's own book is thinner than Binance's: what is found here is the LEAST it would have cost.
RESULTS: h, j, m, k at 9.5, 15, 20 and 30 bps a side; h by the coin's traded value over the 30 days before the month (dollars a day: under 5 millions, 5 to 20, 20 to 100, over 100), at those costs and at
each class's own measured cost. No choice is made on it and no class may replace the candidate: 0 variant.
READING: the candidate keeps its bar only if h at its measured cost has t 3.6 and is above 0 when 15 minutes late. If one class alone carries it, it is said.
EXPECTED: half spread 3 to 6 bps for large coins, 10 to 20 for small ones; h's t falls under 5.
Why this can't leak: a measure of past trades; classes from the month before."""
from opening import *

CL = [0, 5e6, 2e7, 1e8, 1e13]; NAMES = ["under 5 M", "5 to 20 M", "20 to 100 M", "over 100 M"]
def classes(C, ls):
    """Month x coin: the class of the 30 days before."""
    V = data("wide")[1]; return {T: {c: int(np.digitize(V[c][(V.index >= T - pd.Timedelta("30D")) & (V.index < T)].sum() / 30, CL) - 1) for c in ls[T][0]} for T in ls}
def bets(C, ls):
    P = openings(C, ls, hold=1); P = P[P.index.minute == 45]; return [(t + pd.Timedelta("15min"), c, w) for (t, c), w in P.stack().items() if w != 0]      # t: the hour's close
def trades(b, q, d):
    z = zipfile.ZipFile(io.BytesIO(get(f"https://data.binance.vision/data/spot/daily/aggTrades/{b}{q}/{b}{q}-aggTrades-{d}.zip"))); x = pd.read_csv(z.open(z.namelist()[0]), header=None, usecols=[1, 2, 5, 6]); x = x[pd.to_numeric(x[5], errors="coerce").notna()]; return x[1].to_numpy(float), x[2].to_numpy(float), x[5].to_numpy(float) / 1000, x[6].astype(str).str.lower().ne("true").to_numpy()      # last: the buyer was in a hurry
def one_bet(x):
    t, c, w, cl, U, btc = x; b = c.split("_")[0]; s = U[b].first_valid_index() if b in U else None; q = "USDT" if s is not None and t - pd.Timedelta("1h") >= s else "BTC"; a = t.timestamp()
    try: L = [trades(b, q, str(d.date())) for d in sorted({(t - pd.Timedelta("1min")).normalize(), t.normalize()})]
    except Exception as e: return {"missing": str(e)[:40], "class": cl}
    p, n, m, buy = (np.concatenate(z) for z in zip(*L)); k = m < a; o = {"class": cl, "coin": c, "t": t, "pair": q}
    if not k.any(): return {"missing": "no trade before", "class": cl}
    last = p[k][-1]; h = (m >= a) & (m < a + 3600); P, N, M, B = p[h], n[h], m[h], buy[h]; o["trades in the hour"] = len(P); usd = 1. if q == "USDT" else btc.asof(t)
    o["dollars in the hour"] = float((P * N).sum() * usd); f = np.nonzero((B[1:] != B[:-1]) & (M[1:] - M[:-1] <= 5))[0]; hs = np.where(B[f], P[f] - P[f + 1], P[f + 1] - P[f]) / 2 / last * 1e4
    if len(hs) >= 5: o["half spread"] = hs.mean()
    e = hs[M[f] < a + 300]
    if len(e) >= 3: o["half spread, first 5 min"] = e.mean()
    i = (B == (w > 0)) & (M >= a + 10); j = i & (M < a + 60)
    if j.any(): o["real entry"] = w * ((P[j] * N[j]).sum() / N[j].sum() / last - 1) * 1e4
    v = np.cumsum((P * N)[i]) * usd
    for S in (1000, 10000):
        if len(v) and v[-1] >= S: r = np.searchsorted(v, S) + 1; o[f"{S} taken"] = w * ((P[i][:r] * N[i][:r]).sum() / N[i][:r].sum() / P[i][0] - 1) * 1e4; o[f"seconds for {S}"] = M[i][r - 1] - a - 10
    return o
if __name__ == "__main__":
    C, G = setup(); cls = classes(C, G["h"])
    if sys.argv[1] == "trades":
        B = bets(C, G["h"]); U = pd.read_pickle(CACHE / "hourly_USDT.pkl")["close"]; btc = U["BTC"].ffill(); R = sorted(G["h"]); pick = np.random.default_rng(24).choice(len(B), 900, replace=False)
        X = [(*B[i], cls[max(T for T in R if T < B[i][0])][B[i][1]], U, btc) for i in pick]
        with ThreadPoolExecutor(12) as ex: A = pd.DataFrame(list(ex.map(one_bet, X)))
        A.to_csv(CACHE / "costs_trades.csv", index=False); miss = A.missing.notna().sum() if "missing" in A else 0; A["name"] = A["class"].map(lambda i: NAMES[i]); num = [c for c in A if c not in ("class", "coin", "t", "pair", "missing", "name")]
        o = {"bets of h": len(B), "drawn": len(A), "without trades on file": int(miss), "by class": {}}
        for n, g in list(A.groupby("name")) + [("all", A)]: o["by class"][n] = {"bets drawn": len(g), "against BTC, of 100": round(100 * float((g.pair == "BTC").mean())), **{c: {"average": round(float(g[c].mean()), 1), "middle": round(float(g[c].median()), 1), "1 in 10 over": round(float(g[c].quantile(.9)), 1), "bets": int(g[c].notna().sum())} for c in num}}
        (HERE / "costs_trades.json").write_text(json.dumps(o, indent=1) + "\n"); print({k: v for k, v in o.items() if k != "by class"}); print(pd.DataFrame({n: {c: f"{v['average']} / {v['middle']} / {v['1 in 10 over']} ({v['bets']})" if isinstance(v, dict) else v for c, v in d.items()} for n, d in o["by class"].items()}).to_string())
    if sys.argv[1] == "results":
        Q = pd.read_pickle(CACHE / "quarter.pkl"); own = json.loads((HERE / "costs_trades.json").read_text())["by class"]; own = [5 + own[n]["half spread"]["average"] for n in NAMES]; out = {"own cost a side by class": dict(zip(NAMES, [round(x, 1) for x in own]))}; print(out)
        for g in "hjkm":
            p = openings(C, G[g]); X = pd.DataFrame({c: Q[c.split("_")[0]].where((Q.index >= C[c].first_valid_index()) & (Q.index <= C[c].last_valid_index() + pd.Timedelta("45min"))) for c in p})["2017-12":].astype("float64"); p = p.reindex(X.index).fillna(0); px = fast.panel_from(X, "15min"); K = classes(C, G[g]) if g != "h" else cls; k = pd.DataFrame(-1, X.index, X.columns, dtype="int8")
            for T, T1 in zip(list(K), list(K)[1:] + [X.index[-1] + pd.Timedelta("1h")]):
                for c in K[T]:
                    if c in k: k.loc[T:T1 + pd.Timedelta("75min"), c] = K[T][c]
            r = {}
            for late in (0, 1):
                h, _, gg, _, f, t, _ = fast.run(p, px, late); s = np.sign(h); n = ((s != s.shift()) & (s != 0)); cost = pd.DataFrame(np.choose(k.clip(lower=0).to_numpy(), own), k.index, k.columns) * 1e-4
                for name, m in [("all", None)] + ([(NAMES[i], k == i) for i in range(4)]):
                    y = lambda z: (z if m is None else z.where(m, 0)).sum(axis=1).resample("D").sum()["2018":]
                    a, tt_, ff, own_, cnt = y(gg), y(t), y(f), y(t * cost), float(y(n * 1.).sum())
                    for lab, d in [(f"{q} bps", a - ff - tt_ * q * 1e-4) for q in (9.5, 15, 20, 30)] + [("own cost", a - ff - own_)]: r.setdefault(name, {"bets": int(cnt)}).setdefault(lab, []).append([fast.sh(d), round(float(d.mean() / d.std() * len(d) ** .5), 2) if d.std() else None, round(1e4 * float(d.sum()) / max(cnt, 1), 1)])
            out[g] = r; print(g); print(pd.DataFrame({n: {a: b if a == "bets" else f"t {b[0][1]}, {b[0][2]} bps | late t {b[1][1]}, {b[1][2]}" for a, b in v.items()} for n, v in r.items()}).T.to_string(), flush=True)
        (HERE / "costs.json").write_text(json.dumps(out, indent=1) + "\n")
