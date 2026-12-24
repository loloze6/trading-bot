"""Twins: the ONE reading of 2022-01-01 to 2026-08-31 of the candidate (opening.py, h), and its proof on 2021.   VENV_PYTHON -W ignore twins/final.py prove | read "WHO SAID YES, WHEN"
`read` runs once, only after the checker's answer and the study session's yes (BRIEFS.md rules 5, 16). NOT RUN. Written 2026-12-24, before any price after 2021 was asked for.
THE RULE: opening.py h, not one number changed: 50 most traded coins, price step 5 bps or less, 24-hour gap to its 5 twins of 3 usual gaps, against it, 60 minutes, coin alone.
TWO PARTS, BOTH MUST HOLD (the study session, 2026-12-24): after 9.5 bps a side and funding, Sharpe 0.5 or more, and above 0 when 15 minutes late.
 (a) h on Binance spot, 2022-01-01 to 2026-08-31.
 (b) the same decisions (made on Binance), only for coins whose perpetual was open on Kraken Futures at that moment, earned on Kraken's MARK price, 2022-03-22 to 2026-08-31.
     Open = the coin has a mark candle at the decision, and the moment is between the contract's first and last candle with a trade in it. Kraken's price service still names contracts closed since
     (516 with a mark price, 287 with trades, 195 listed today), so dead contracts are in. A coin under another name on Kraken is lost, and counted. The mark must be within 5 % of Binance's
     price at the decision (another coin of the same name otherwise): the bets left out for it are counted. Under 100 bets: said to be too few to judge.
     A contract that closes during a bet: out at its last mark.
SHOWN BESIDE, deciding nothing: k (the bot's 25, Binance); 15, 20, 30 bps and each class's own cost (costs.py); years; (b) on last trades; longs and shorts; without the 5 best coins and the 10 best days;
 how much of h the bets of (b) are; the distance to 2 % a day.
EXPECTED: (a) holds, Sharpe 1 to 2; (b) 15 to 40 bets in 100 of h's, larger coins, where to 2021 the bet earned nothing sure (costs.py): Sharpe about 0.5, as likely to fail as to hold.
Why this can't leak: lists, twins, steps from before each month; the decision at the hour's close; the gain from the next 15-minute bar; no day after 2026-08-31 is asked for.
PROOF (`prove`, 2021 only): the same code on prices that start in 2020-08 must give, day by day, the series of opening.py; part (b) with Binance's prices as a stand-in for the mark must give part (a);
 with half of the coins opening on 2021-04-01, exactly their bets from that day; and a mark one bar off must be caught by the clock check."""
import json, os, subprocess, sys, time
from pathlib import Path
MODE = sys.argv[1] if __name__ == "__main__" else "prove"; HERE_ = Path(__file__).resolve().parent; HOME = Path(os.environ.get("TWINS_CACHE", "/root/twins_cache")); D = HOME.parent / f"twins_{MODE}"; FULL = HOME; os.environ["TWINS_CACHE"] = str(D); D.mkdir(exist_ok=True)
if MODE == "read": os.environ |= {"TWINS_FIRST": "2021-08", "TWINS_LAST": "2026-08"}
os.environ.setdefault("STUDY_CACHE", str(D))
from opening import *
A, Z = ("2021-01-01", "2021-12-31") if MODE == "prove" else ("2022-01-01", "2026-08-31"); KRAKEN0 = "2021-01-01" if MODE == "prove" else "2022-03-22"; B25 = {"BTC": "XBT"}; OWN = [12.2, 10.3, 7.8, 7.1]; CL = [0, 5e6, 2e7, 1e8, 1e13]
def ask(kind, c, a, b):
    u = f"https://futures.kraken.com/api/charts/v1/{kind}/PF_{B25.get(c, c)}USD/15m?from={a}&to={b}"
    for k in range(7):
        try: return json.loads(get(u))["candles"]
        except Exception as e: err = e; time.sleep(2 ** k)
    raise RuntimeError(f"{kind} {c} {a}: {err}")
def kraken(coins):
    """15-minute closes and volumes, mark and last trade, of every coin of the lists Kraken has a name for."""
    f = D / "kraken.pkl"
    if f.exists(): return pd.read_pickle(f)
    names = {k: {x.upper()[3:-3] for x in json.loads(get(f"https://futures.kraken.com/api/charts/v1/{k}")) if x.upper().startswith("PF_") and x.upper().endswith("USD")} for k in ("mark", "trade")}; have = [c for c in coins if B25.get(c, c) in names["mark"] & names["trade"]]; t0, t1 = int(pd.Timestamp(KRAKEN0).timestamp()), int(pd.Timestamp(Z + " 23:59:59").timestamp()); step = 1500 * 900
    def one(x):
        c, k = x; r = [q for a in range(t0, t1, step) for q in ask(k, c, a, min(a + step - 1, t1))]
        if not r: return None
        s = pd.DataFrame(r)[["time", "close", "volume"]].astype(float); s.index = pd.to_datetime(s.time, unit="ms"); s = s[~s.index.duplicated()].sort_index(); assert s.index[-1] <= pd.Timestamp(Z + " 23:59"); return s
    J = [(c, k) for c in have for k in ("mark", "trade")]
    with ThreadPoolExecutor(6) as ex: got = dict(zip(J, ex.map(one, J)))
    out = {"mark": {c: got[c, "mark"].close for c in have if got[c, "mark"] is not None}, "trade": {c: got[c, "trade"].close for c in have if got[c, "trade"] is not None}, "volume": {c: got[c, "trade"].volume for c in have if got[c, "trade"] is not None}, "no name on Kraken": sorted(set(coins) - set(have))}; pd.to_pickle(out, f); return out
def frame(C, Q, cols, a, z): return pd.DataFrame({c: Q[c.split("_")[0]].where((Q.index >= C[c].first_valid_index()) & (Q.index <= C[c].last_valid_index() + pd.Timedelta("45min"))) for c in cols})[a:z].astype("float64")
def ledger(p, X, k=None):
    """Year by year (memory), one day of lead: per-bet daily gain before costs, dollars traded, funding; at once and 15 minutes late. k: class of each coin and bar, for its own cost."""
    out = []; coin = []
    for y in range(int(A[:4]), int(Z[:4]) + 1):
        a = pd.Timestamp(f"{y}-01-01"); s, e = a - pd.Timedelta("1D"), pd.Timestamp(f"{y}-12-31 23:59"); q = p[s:e]; q = q.loc[:, (q != 0).any()]
        if not q.shape[1]: continue
        x = X[list(q)][s:e]; r = {}
        for late in (0, 1):
            h, _, g, _, f, t, _ = fast.run(q, {"close": x, "bar": "15min", "from": None}, late); day = lambda z: z[a:e].sum(axis=1).resample("D").sum(); n = (np.sign(h) != np.sign(h).shift()) & (h != 0); r |= {f"g{late}": day(g), f"t{late}": day(t), f"f{late}": day(f), f"n{late}": day(n * 1.), f"L{late}": day((g - f - t * fast.COST).where(h.shift(0) > 0, 0) + 0), f"own{late}": day(t * np.choose(k.reindex(index=t.index, columns=t.columns).fillna(0).astype(int).to_numpy(), OWN) * 1e-4) if k is not None else day(t * fast.COST)}
            if not late: coin.append((g - f - t * fast.COST)[a:e].sum())
        out.append(pd.DataFrame(r))
    return pd.concat(out)[A:Z], pd.concat(coin, axis=1).sum(axis=1).sort_values(ascending=False)
def say(name, L, coin, a=A):
    L = L.reindex(pd.date_range(a, Z)).fillna(0); net = lambda late, c: L[f"g{late}"] - L[f"f{late}"] - (L[f"t{late}"] * c * 1e-4 if c else L[f"own{late}"]); T = lambda d: round(float(d.mean() / d.std() * len(d) ** .5), 2) if d.std() > 0 else None; n = max(L.n0.sum(), 1); d, l = net(0, 9.5), net(1, 9.5)
    o = {"name": name, "from": a, "bets": int(n), "sharpe": fast.sh(d), "t": T(d), "15 min late": [fast.sh(l), T(l)], "a bet after costs, bps, at once and late": [round(1e4 * d.sum() / n, 1), round(1e4 * l.sum() / n, 1)], "HOLDS (0.5 and late above 0)": bool((fast.sh(d) or 0) >= .5 and (fast.sh(l) or 0) > 0), "by year": {int(y): [fast.sh(v), int(L.n0[v.index].sum())] for y, v in d.groupby(d.index.year)}, "at other costs, sharpe at once and late": {str(c or "own"): [fast.sh(net(0, c)), fast.sh(net(1, c))] for c in (15, 20, 30, None)}, "part won by longs": round(float(L.L0.sum() / d.sum()), 2) if d.sum() else None, "best coins": list(coin.index[:5]), "without its 5 best coins, bps a bet": round(1e4 * float(d.sum() - coin[:5].sum()) / n, 1), "without its 10 best days, sharpe": fast.sh(d.drop(d.nlargest(10).index)), "distance to 2 % a day": fast.distance(d)}
    print(json.dumps(o), flush=True); return o
def classes(C, V, ls): 
    k = pd.DataFrame(np.nan, pd.date_range(A, Z + " 23:45", freq="15min"), list(C), dtype="float32")
    for T in ls: v = V[(V.index >= T - pd.Timedelta("30D")) & (V.index < T)][ls[T][0]].sum() / 30; k.loc[T:T + pd.offsets.MonthEnd(0) + pd.Timedelta("1D"), ls[T][0]] = (np.digitize(v, CL) - 1).astype("float32")
    return k
def tradable(p, X, K, tol=.05):
    """Part (b): h's positions where Kraken's contract was open at the decision, and the prices they earn on. The decision (first bar of a bet) is what is judged; the bet then runs its hour."""
    M = {}; T = {}; first = {}; said = {"h's bets from " + KRAKEN0: 0, "no contract then": 0, "price more than 5 % away": 0, "kept": 0}; q = p[KRAKEN0:] * 0
    for c in p:
        b = c.split("_")[0]; e = (p[c] != 0) & (p[c].shift(1).fillna(0) != p[c]); e = e & (p.index.minute == 45); e = e[KRAKEN0:]; i = e.index[e]; said["h's bets from " + KRAKEN0] += len(i)
        if b not in K["mark"] or b not in K["trade"]: said["no contract then"] += len(i); continue
        m = K["mark"][b].reindex(X.index); v = K["volume"][b]; v = v[v > 0]; M[c] = m; T[c] = K["trade"][b].reindex(X.index)
        for t in i:
            if not len(v) or not v.index[0] <= t <= v.index[-1] or not np.isfinite(m.get(t, np.nan)): said["no contract then"] += 1; continue
            if abs(m[t] / X[c].ffill()[t] - 1) > tol: said["price more than 5 % away"] += 1; continue
            said["kept"] += 1; w = p.loc[t:t + pd.Timedelta("45min"), c]; w = w[(w == w.iloc[0]).cumprod().astype(bool)]; q.loc[w.index, c] = w
    q = q.loc[:, (q != 0).any()]; return q, pd.DataFrame({c: M[c] for c in q}), pd.DataFrame({c: T[c] for c in q}), said
def clock(q, M, X):
    """Is Kraken's bar the same quarter of an hour as Binance's? The correlation of their moves must be highest at 0 bars of shift."""
    r = lambda s: np.log(s).diff(); c = {s: round(float(np.nanmean([r(M[x]).corr(r(X[x]).shift(s)) for x in list(q)[:40]])), 3) for s in (-1, 0, 1)}; print("clock check, moves of Kraken against Binance shifted by -1, 0, 1 bars:", c); return max(c, key=c.get) == 0
def everything(K=None):
    C, G = setup(); V = data("wide")[1]; Q = pd.read_pickle(D / "quarter.pkl"); R = {}; daily = {}; s = str(pd.Timestamp(A) - pd.Timedelta("2D"))[:10]
    for g in "hk":
        ls = {T: x for T, x in G[g].items() if T >= pd.Timestamp(A) - pd.DateOffset(months=1)}; p = openings(C, ls); X = frame(C, Q, list(p), s, Z); p = p.reindex(X.index).fillna(0); k = classes(C, V, ls); L, coin = ledger(p, X, k); daily[g] = L.g0 - L.f0 - L.t0 * fast.COST; daily[g + " late"] = L.g1 - L.f1 - L.t1 * fast.COST
        R[g] = say({"h": "(a) h, Binance", "k": "beside: k, the bot's 25, Binance"}[g], L, coin); 
        if g == "h": keep = (C, p, X, k)
    C, p, X, k = keep; K = K(X) if callable(K) else kraken(sorted({c.split("_")[0] for c in p})); q, M, T, said = tradable(p, X, K); print(said, "| coins kept", q.shape[1], "| no name on Kraken", len(K.get("no name on Kraken", []))); ok = clock(q, M, X); R["b: count"] = said | {"coins": q.shape[1], "clock right": ok}
    if not ok and MODE == "read": raise SystemExit("Kraken's clock is not Binance's: nothing of (b) is computed; to be understood first")
    for n, P in (("(b) h where Kraken's perpetual was open, MARK price", M), ("beside: (b) on Kraken's last trades", T), ("beside: the bets of (b) on Binance's price", X[list(q)])): L, coin = ledger(q, P, k); R[n] = say(n, L, coin, KRAKEN0); daily[n[:30]] = L.g0 - L.f0 - L.t0 * fast.COST; daily[n[:30] + " late"] = L.g1 - L.f1 - L.t1 * fast.COST
    return R, pd.DataFrame(daily), (p, X)
if __name__ == "__main__" and MODE == "prove":
    for f in ("hourly_USDT", "hourly_BTC"): x = pd.read_pickle(FULL / f"{f}.pkl"); pd.to_pickle({k: v["2020-08-01":] for k, v in x.items()}, D / f"{f}.pkl")
    pd.read_pickle(FULL / "quarter.pkl")["2020-08-01":].to_pickle(D / "quarter.pkl"); 
    def same(X):      # Binance as a stand-in for Kraken, under the coin's plain name, as Kraken files it
        B = {}
        for c in X: n = c.split("_")[0]; B[n] = B[n].combine_first(X[c]) if n in B else X[c]
        return {"mark": {c: v.ffill() for c, v in B.items()}, "trade": {c: v.ffill() for c, v in B.items()}, "volume": {c: v.notna() * 1. for c, v in B.items()}}
    R, d, (p, X) = everything(same); old = pd.read_csv(HERE / "opening_daily.csv.gz", index_col=0, parse_dates=True).loc["2021"]; e = {g: float((d[g] - old[g]).abs().max()) for g in ("h", "h late", "k", "k late")}; print("against opening.py, 2021, largest difference on a day:", e); assert max(e.values()) < 1e-5
    b = [c for c in d if c.startswith("(b)")][0]; Lf, _ = ledger(p, X.ffill()); f = Lf.g0 - Lf.f0 - Lf.t0 * fast.COST; u = float((d[b] - f)["2021-01-02":].abs().max()); w = (d[b] - d["h"])["2021-01-02":].abs(); print("(b) on the stand-in against (a), Binance's outages filled, from 2021-01-02 (one bet of (a) was opened in 2020):", u, "| outages not filled, days apart:", w[w > 1e-9].round(4).rename(lambda t: str(t)[:10]).to_dict(), "(a bet whose way out falls in an outage: (a) waits for a price)"); assert u < 1e-9
    K = same(X); half = sorted(K["mark"])[::2]; K = {k: {c: v.where(v.index >= "2021-04-01").dropna() if c in half else v for c, v in x.items()} for k, x in K.items()}; q, M, T, said = tradable(p, X, K); print("half of the coins open on 2021-04-01:", said); assert (q[[c for c in q if c.split("_")[0] in half]][:"2021-03-31"] == 0).all().all(); z = [c for c in q if c.split("_")[0] in half]; assert (q[z]["2021-04-02":] == p[z]["2021-04-02":]).all().all()
    off = {k: {c: v.shift(1) for c, v in x.items()} for k, x in same(X).items()}; q, M, _, _ = tradable(p, X, off, tol=9); assert not clock(q, M, X); print("a mark one bar off is caught: ok\nPROVEN on 2021")
if __name__ == "__main__" and MODE == "read":
    who = sys.argv[2]; f = HERE.parent / "final_reads/twins_opening.json"; f.parent.mkdir(exist_ok=True); assert not f.exists(), f"already read: {f}"
    subprocess.run([sys.executable, "-W", "ignore", str(HERE / "fetch_hourly.py")], check=True, env=os.environ); fetch(); C, G = setup(); kraken(sorted({c.split("_")[0] for x in G["h"].values() for c in x[0]}))       # prices first: a download that breaks spends nothing
    f.write_text(json.dumps({"name": "twins_opening", "yes": who, "read_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}) + "\n"); R, d, _ = everything(); (HERE / "final.json").write_text(json.dumps(R, indent=1) + "\n"); d.to_csv(HERE / "final_daily.csv.gz", float_format="%.6g")
    a, b = R["h"], R["(b) h where Kraken's perpetual was open, MARK price"]; print("(a)", a["HOLDS (0.5 and late above 0)"], "| (b)", b["HOLDS (0.5 and late above 0)"] if b["bets"] >= 100 else "too few bets to judge")
