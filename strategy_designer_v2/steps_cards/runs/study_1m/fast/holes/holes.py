"""The two holes and the months. Rules in RUN.md, written before.   VENV_PYTHON holes/holes.py fetch | choose | read
fetch: Coin Metrics' free API, two series, 16 named coins, to 2026-08-31 -> /root/holes/chain.csv. choose: years to 2021 only -> tables/choose.json (the side). read: ONCE, 2022 to 2026-08-31 -> tables/read.json, daily.csv.gz"""
import sys, json, os, time, urllib.request, urllib.parse; from pathlib import Path; import numpy as np, pandas as pd
H = Path(__file__).resolve().parent; T = H / "tables"; O = Path("/root/holes"); O.mkdir(exist_ok=True); sys.path.insert(0, str(H.parents[1])); os.environ.setdefault("STUDY_CACHE", "/root/study_cache")
COINS = "btc ltc xrp doge eth bch ada trx algo dot crv aave ldo xlm link uni".split(); BAD = {"ICP", "CVX", "QNT", "MANA"}; assert not BAD & {c.upper() for c in COINS}; END = pd.Timestamp("2026-08-31")
def fetch():
    R = []
    for m, cs in (("AdrActCnt", COINS), ("CapMVRVCur", [c for c in COINS if c != "trx"])):
        for c in cs:
            u = "https://community-api.coinmetrics.io/v4/timeseries/asset-metrics?" + urllib.parse.urlencode({"assets": c, "metrics": m, "frequency": "1d", "start_time": "2017-01-01", "end_time": "2026-08-31", "page_size": 10000})
            j = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client"}), timeout=60).read()); assert "next_page_url" not in j; R += [(c.upper(), m, d["time"][:10], float(d[m])) for d in j["data"] if d.get(m) is not None]; time.sleep(.7)
    d = pd.DataFrame(R, columns=["coin", "metric", "day", "value"]); assert d.day.max() <= "2026-08-31"; d.to_csv(O / "chain.csv", index=False); print(d.groupby(["metric", "coin"]).day.agg(["min", "max", "size"]).to_string())
def prices():
    import cross_section_wide as wide
    d = pd.read_pickle(Path(os.environ["STUDY_CACHE"]) / "binance_daily.pkl"); d = d[(d.day <= END) & d.pair.map({p: wide.ok(p) and p[:-4] not in BAD for p in d.pair.unique()})].drop_duplicates(["day", "pair"]); C, V = (d.pivot(index="day", columns="pair", values=x).asfreq("D") for x in ("close", "value")); C.columns = V.columns = [c[:-4] for c in C]; return C, V
def signs(C, V):
    d = pd.read_csv(O / "chain.csv", parse_dates=["day"]); A, M = (d[d.metric == m].pivot(index="day", columns="coin", values="value").asfreq("D").reindex(C.index) for m in ("AdrActCnt", "CapMVRVCur")); r = lambda n: A.rolling(n, min_periods=int(n * .9)).mean()
    a = np.log(r(30) / r(90).shift(30)).shift(2); b = np.log(M.where(M > 0)).ffill(limit=3).shift(2); have = lambda x: x.where(C.reindex(columns=x.columns).notna())
    old = C.notna().cumsum() >= 395; top = V.rolling(30, min_periods=25).mean().where(old & C.notna()).rank(axis=1, ascending=False) <= 25; F = C.ffill(limit=3); c = np.log(F.shift(30) / F.shift(365)).where(top)
    return {"a: use of the chain": (have(a), "W"), "b: price against holders' cost": (have(b), "W"), "c: twelve months less one": (c, "M")}
def cost():
    B = pd.read_csv("/root/lasting/spread/by_coin.csv", index_col=0)[[str(y) for y in range(2022, 2027)]].map(lambda v: float(str(v).split(" ")[0]) / 1e4 if str(v) != "nan" else np.nan); B.columns = range(2022, 2027); return B, B.max()
def book(s, how, C, late=0):
    """high sign bought: gross, traded, cost, the list's average coin, per day"""
    s = s.shift(late); R = C.pct_change(fill_method=None).reindex(columns=s.columns).fillna(0); days = C.index; on = days[days.weekday == 6] if how == "W" else days[(days + pd.Timedelta("1D")).day == 1]; n = 4 if how == "W" else 3; W = []
    for t in on:
        x = s.loc[t].dropna(); w = pd.Series(0., s.columns)
        if len(x) >= 8: r = x.rank() - (len(x) + 1) / 2; w[x.index] = r / r.abs().sum()
        W.append(w)
    W = pd.DataFrame(W, index=on); P = sum(W.shift(i) for i in range(n)) / n; P = P.reindex(days).ffill().fillna(0) * C.reindex(columns=s.columns).notna()     # held from the close t: earns from t+1; a coin gone earns and holds nothing
    g = (P.shift(1) * R).sum(axis=1); drift = (P.shift(1).fillna(0) * (1 + R)); tr = (P - drift.where(P.index.to_series().isin(on), P).fillna(0)).abs()     # traded at the renewals only; between them the position is let run in the count of trades, constant in the gain
    B, mx = cost(); y = pd.Series(days.year, days).clip(2022, 2026); L = pd.DataFrame({c: [B.at[c, q] if c in B.index and B.at[c, q] == B.at[c, q] else mx[q] for q in y] for c in s.columns}, index=days); k = (tr * L).sum(axis=1); has = s.notna().reindex(columns=s.columns); mk = R.where(has.shift(1, fill_value=False)).mean(axis=1).fillna(0); live = P.shift(1).abs().sum(axis=1) > 0
    return pd.DataFrame({"gross": g, "traded": tr.sum(axis=1), "cost": k, "market": mk, "coins": has.sum(axis=1), "held": P.shift(1).abs().sum(axis=1)})[live]
def out(z, side):
    g = side * z.gross; b = (g.rolling(365, min_periods=120).cov(z.market) / z.market.rolling(365, min_periods=120).var()).shift(1).fillna(0); return pd.DataFrame({"gross": g, "gross, market out": g - b * z.market, "net": g - z.cost, "net, market out": g - b * z.market - z.cost, "traded": z.traded, "cost": z.cost, "market": z.market})
def line(x):
    x = x.dropna(); m = x.groupby(x.index.to_period("M")); s, c = m.sum(), m.count(); e = float((s - c * x.mean()).pow(2).sum() ** .5 / len(x)); return {"bps a day": round(float(x.mean()) * 1e4, 2), "error": round(e * 1e4, 2), "errors": round(float(x.mean()) / e, 1), "Sharpe": round(float(x.mean() / x.std()) * 365 ** .5, 2)}
def noskill(q, n=10000):
    """checker C's draw: the rest's average to 0, months drawn again, costs and share of the market kept"""
    rg = np.random.default_rng(1); x = q["net, market out"]; e = (x + q.cost); e = e - e.mean(); m = e.groupby(e.index.to_period("M")); s, c = m.sum().to_numpy(), m.count().to_numpy(); i = rg.integers(0, len(s), (n, len(s))); d = s[i].sum(1) / c[i].sum(1) - q.cost.mean(); return {"draws as good, of 100": round(100 * float((d >= x.mean()).mean()), 2), "1 in 120 above, bps": round(float(np.quantile(d, 1 - 1 / 120)) * 1e4, 2)}
def choose():
    C, V = prices(); C, V = C[:"2021-12-31"], V[:"2021-12-31"]; o = {}
    for n, (s, how) in signs(C, V).items():
        z = book(s, how, C); side = 1 if z.gross.mean() > 0 else -1; q = out(z, side); o[n] = {"side": "high bought" if side > 0 else "low bought", "from": str(q.index[0].date()), "coins, middle": int(z.coins.median()), **{k: line(q[k]) for k in ("gross", "gross, market out", "net", "net, market out")}, "by year, net market out, bps a day": {int(y): round(float(v.mean()) * 1e4, 1) for y, v in q["net, market out"].groupby(q.index.year)}, "traded a day, % of the account": round(100 * float(q.traded.mean()), 2), "cost, bps a day": round(1e4 * float(q.cost.mean()), 2)}
    (T / "choose.json").write_text(json.dumps(o, indent=1) + "\n"); print(json.dumps(o, indent=1))
def read():
    assert not (T / "read.json").exists(), "read once"; ch = json.loads((T / "choose.json").read_text()); C, V = prices(); o, D = {}, {}; hard = lambda q: q[q.index.year.isin([2022, 2025, 2026])]
    for n, (s, how) in signs(C, V).items():
        side = 1 if ch[n]["side"] == "high bought" else -1; q = out(book(s, how, C), side)["2022":]; late = out(book(s, how, C, 1), side)["2022":]; h = hard(q); D[n] = q["net, market out"]; ns = noskill(h); a = {"side": ch[n]["side"], "THE HARD YEARS": {"net, market out": line(h["net, market out"]), "chance": ns, "gross, market out": line(h["gross, market out"]), "net, market in": line(h["net"]), "a day late, net market out": line(hard(late)["net, market out"])}, "by year, net market out": {int(y): line(v) for y, v in q["net, market out"].groupby(q.index.year)}, "2022-26, net market out": line(q["net, market out"]), "2022-26, gross market out": line(q["gross, market out"]), "traded a day, % of the account": round(100 * float(q.traded.mean()), 2), "gain before costs a dollar traded, bps": round(1e4 * float(q["gross, market out"].sum() / q.traded.sum()), 1), "cost a dollar traded, bps": round(1e4 * float(q.cost.sum() / q.traded.sum()), 1)}
        m = [ns["draws as good, of 100"] < 100 / 120, a["2022-26, net market out"]["errors"] >= 2, a["THE HARD YEARS"]["a day late, net market out"]["bps a day"] > 0]; a["marks (i) (ii) (iii)"] = [bool(v) for v in m]; a["MET"] = all(m); o[n] = a
    pd.DataFrame(D).to_csv(T / "daily.csv.gz", float_format="%.7g"); (T / "read.json").write_text(json.dumps(o, indent=1) + "\n"); print(json.dumps(o, indent=1))
if __name__ == "__main__": {"fetch": fetch, "choose": choose, "read": read}[sys.argv[1]]()
