"""Dig 22 `own_part`: lists, signals and targets by the rules of RUN.md ("Written before any figure").   VENV_PYTHON -W ignore own_part/build.py lists | check | rows   -> /root/own/lists.csv, rows.pkl (outside git)
Why this can't leak: every signal, the list, b and s at day d use days to d; targets start at d's close. test.py cuts the data and finds the same rows."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
H = Path(__file__).resolve().parent; F = H.parent; sys.path[:0] = [str(F / "later"), str(F.parent)]
O = Path("/root/own"); L0 = Path("/root/later"); END = pd.Timestamp("2026-08-31"); NEVER = {"ICP", "CVX", "QNT", "MANA"}; HS = (1, 5, 10); SWITCH = pd.Timestamp("2020-09-01")
def base(p): return p.removesuffix("USDT").removeprefix("1000000").removeprefix("1000")
def names():
    import re, cross_section_wide as cw; t = (F / "failed_rise/look.py").read_text(); no = set(re.search(r'NOT = set\("""(.*?)"""', t, re.S)[1].split()) | set(json.loads((F / "checker/not_coins.json").read_text())) | cw.OUT | {"PAXG", "XAUT", "USDC", "BUSD", "TUSD", "FDUSD"}
    return lambda p: base(p) not in no | NEVER and base(p.replace("OLDUSDT", "USDT")) not in no | NEVER and cw.ok(p)
def load():
    import exchanges as EX; ok = names(); D = {}
    for k in ("spot", "perp"): x = EX.read(k, L0); D[k] = {n: v[[c for c in v if ok(c)]] for n, v in x.items()}
    D["funding"] = EX.read("funding", L0); D["premium"] = pd.read_pickle(O / "premium.pkl") if (O / "premium.pkl").exists() else pd.DataFrame(); D["supply"] = json.loads((L0 / "supply.json").read_text()) if (L0 / "supply.json").exists() else {}
    D["hour"] = pd.read_pickle(O / "hour.pkl") if (O / "hour.pkl").exists() else pd.DataFrame()
    D["held"] = {f.stem: pd.read_pickle(f) for f in (O / "held").glob("*.pkl")} if (O / "held").exists() else {}
    for p, d in EX.RENAMED["perp"].items():      # a name given to another coin: positions and premium cut on the same day
        for t in (D["held"],):
            if p in t: v = t[p]; t[p[:-4] + "OLDUSDT"], t[p] = v[v.index < d], v[v.index >= d]
        if p in D["hour"]: v = D["hour"][p]; D["hour"][p[:-4] + "OLDUSDT"], D["hour"][p] = v.where(v.index < d), v.where(v.index >= d)
        if p in D["premium"]: v = D["premium"][p]; D["premium"][p[:-4] + "OLDUSDT"], D["premium"][p] = v.where(v.index < d), v.where(v.index >= d)
    return D
def lists(D, n=100):
    out = []
    for kind, a, z in (("spot", "2018-01-01", "2020-08-01"), ("perp", "2020-09-01", "2026-08-01")):
        v = D[kind]["value"]; first = v.apply(pd.Series.first_valid_index)
        for m in pd.date_range(a, z, freq="MS"):
            y = m - pd.Timedelta("1D")
            if y not in v.index: continue
            s = v.loc[m - pd.Timedelta("90D"):y].sum(); s = s[(first[s.index] <= m - pd.Timedelta("90D")).fillna(False).to_numpy() & (v.loc[y].reindex(s.index) > 0).to_numpy()].sort_values(ascending=False)[:n]; out += [(m, kind, c, i, x / 90e6) for i, (c, x) in enumerate(s.items(), 1)]
    return pd.DataFrame(out, columns=["month", "kind", "pair", "place", "millions"])
SPOT_OF = {"LUNAUSDT": "LUNAOLDUSDT", "LUNA2USDT": "LUNAUSDT", "LITOLDUSDT": "LITUSDT", "LITUSDT": None, "PUMPOLDUSDT": None}
def twin(D, p, say=None):
    """the same coin's spot pair, or None: prices must agree within 5 % on common days"""
    q = SPOT_OF.get(p, base(p) + "USDT"); S = D["spot"]["close"]
    if q is None or q not in S: return None
    a = D["perp"]["close"][p]; k = 1e6 if p.startswith("1000000") else 1e3 if p.startswith("1000") and base(p) != p[:-4] else 1.; x = (a / (k * S[q])).dropna()
    if len(x) < 5 or abs(x.median() - 1) > .05:
        if say is not None: say.append((p, q, len(x), float(x.median()) if len(x) else None))
        return None
    return q
def panel(D, kind, L, say=None):
    """day x coin tables of one era: close (older days carried back), dollars, buyers, trades, high, own spot dollars, born"""
    T = D[kind]; cols = sorted(L[L.kind == kind].pair.unique()); ix = pd.date_range(min(D["spot"]["close"].index[0], T["close"].index[0]), max(T["close"].index[-1], D["spot"]["close"].index[-1])); g = lambda n, t=T: t[n].reindex(index=ix, columns=cols).astype("float64")
    X = {n: g(n) for n in ("close", "high", "value", "buy", "trades")}; X["real"] = X["close"].copy(); X["place"] = T["value"].reindex(ix).astype("float64").where(lambda v: v > 0).rolling(30, min_periods=21).mean().rank(axis=1, pct=True).reindex(columns=cols);      # among ALL pairs that trade that day, not those that will be in a list one day
    X["spotv"] = pd.DataFrame(np.nan, ix, cols); born = X["close"].apply(pd.Series.first_valid_index)
    if kind == "perp":
        S = D["spot"]
        for p in cols:
            q = twin(D, p, say)
            if q is None: continue
            s = S["close"][q].reindex(ix); X["spotv"][p] = S["value"][q].reindex(ix); f = born[p]; b = s.first_valid_index()
            if b is not None and b < f and pd.notna(s.get(f)): X["close"].loc[ix < f, p] = s[ix < f] * (X["close"].at[f, p] / s[f]); born[p] = b
    X["born"] = born; m = pd.DataFrame(0, ix, cols, dtype="int16")
    for mo, g_ in L[L.kind == kind].groupby("month"): m.loc[mo:mo + pd.offsets.MonthEnd(0), g_.pair] = 1
    X["in"] = (m == 1) & X["real"].notna(); return X
def share(X, before=None):
    """daily moves, common move, share b known at each close, daily own part (with the b of the evening before), usual own swing"""
    r = X["close"].pct_change(fill_method=None); c = r.where(X["in"]).mean(axis=1); c = c if before is None else c.where(X["in"].any(axis=1), before.reindex(c.index)); b_ = r.mul(0.).add(c, axis=0); a = r.where(b_.notna()); b_ = b_.where(a.notna()); ro = lambda x: x.rolling(120, min_periods=60).mean(); cov = ro(a * b_) - ro(a) * ro(b_); var = ro(b_ ** 2) - ro(b_) ** 2; b = 2 / 3 * cov / var + 1 / 3; own = r - b.shift(1).mul(c, axis=0); s = own.rolling(90, min_periods=45).std(); return r, c, b, own, s
def signals(D, X, kind, r, c, b, own, s):
    P, V = X["close"], X["value"].where(X["value"] > 0); ix, cols = P.index, P.columns; M = lambda x, n, k=None: x.rolling(n, min_periods=k or max(1, int(.7 * n))); S = {}; lp = np.log(P)
    for n in (1, 3, 7, 14, 30, 90): S[f"moves: own {n}"] = M(own, n).mean()
    young = lp - lp.bfill().iloc[0].where(lp.notna().any())
    for n in (1, 7, 30, 90, 180, 365): S[f"moves: whole {n}"] = (lp - lp.shift(n)) if n < 180 else (lp - lp.shift(n)).where(lp.shift(n).notna(), young)      # a coin younger than the stretch: since its first day
    btc = lp["BTCUSDT"] if "BTCUSDT" in lp else lp.mean(axis=1) * np.nan; S["moves: less BTC 30"] = (lp - lp.shift(30)).sub(btc - btc.shift(30), axis=0); S["moves: 30 before the last 7"] = lp.shift(7) - lp.shift(37); S["moves: largest rise 30"] = M(r, 30).max()
    for n in (20, 90, 365): S[f"shape: under the high {n}"] = P / M(P, n, 60 if n == 365 else None).max() - 1
    for n in (20, 90): S[f"shape: over the low {n}"] = P / M(P, n).min() - 1
    S["shape: rising days 30"] = M((r > 0).where(r.notna()).astype(float), 30).mean(); S["shape: lean 30"] = M(r, 30).skew(); S["shape: straight 30"] = M(r, 30).sum().abs() / M(r.abs(), 30).sum()
    w = {n: M(r, n).std() for n in (7, 30, 90)}
    for n in w: S[f"swing: whole {n}"] = w[n]
    S["swing: own 30"] = M(own, 30).std(); S["swing: 7 over 90"] = w[7] / w[90]; S["swing: share b"] = b; S["swing: high over close 7"] = M(X["high"] / X["real"], 7).mean()
    S["volume: 30"] = M(V, 30).mean(); S["volume: 1 over 30"] = V / S["volume: 30"]; S["volume: 7 over 90"] = M(V, 7).mean() / M(V, 90).mean(); pl = X["place"]; S["volume: place against 90 days ago"] = pl - pl.shift(90); tk = V / X["trades"].where(X["trades"] > 0); S["volume: dollars a trade over usual"] = tk / M(tk, 90).mean()
    for n in (1, 7, 30): S[f"volume: buyers {n}"] = M(X["buy"], n).sum() / M(V, n).sum()
    S["volume: move a dollar 30"] = M(r.abs() / V, 30).mean()
    if kind == "perp":
        q = lambda n: M(V, n).sum() / (M(V, n).sum() + M(X["spotv"].fillna(0), n).sum()); S["perp: part 30"] = q(30); S["perp: part 30 less 90"] = q(30) - q(90)      # no pair on Binance's spot: all of it is perpetual
    else: S["perp: part 30"] = S["perp: part 30 less 90"] = P * np.nan
    S["size: age"] = pd.DataFrame({p: (ix - X["born"][p]).days if pd.notna(X["born"][p]) else np.nan for p in cols}, ix).where(lambda x: x >= 0)
    sup, mx = pd.DataFrame(np.nan, ix, cols), pd.DataFrame(np.nan, ix, cols); real = X["real"]
    k = pd.Series({p: 1e6 if p.startswith("1000000") else 1e3 if p.startswith("1000") and base(p) != p[:-4] else 1. for p in cols}); by = {}
    for p in cols: by.setdefault(base(p.replace("OLDUSDT", "USDT")), []).append(p)
    pages = sorted(D["supply"]); 
    for d, nx in zip(pages, pages[1:] + [None]):
        t = pd.Timestamp(d); a, z = t + pd.Timedelta("1D"), (pd.Timestamp(nx) if nx else t + pd.Timedelta("45D"))
        if t not in ix: continue
        for x in D["supply"][d]:
            for p in by.get({"LUNA": "LUNA2"}.get(x["symbol"], x["symbol"]) if t >= pd.Timestamp("2022-05-31") else x["symbol"], []):
                v = real.at[t, p] / k[p] if pd.notna(real.at[t, p]) else None
                if v and x["price"] and abs(v / x["price"] - 1) < .2 and x["circulatingSupply"]: sup.loc[a:z, p] = x["circulatingSupply"] / k[p]; mx.loc[a:z, p] = x["circulatingSupply"] / x["maxSupply"] if x.get("maxSupply") else np.nan
    worth = sup * real; S["size: worth"] = worth; S["size: dollars over worth"] = S["volume: 30"] / worth; S["size: coins out, 12 months"] = sup / sup.shift(365) - 1; S["size: share already out"] = mx
    g = lambda t: t.reindex(index=ix, columns=cols).astype("float64") if kind == "perp" and len(t) else P * np.nan
    f = g(D["funding"]); S["funding: 1"] = f; S["funding: 7"] = M(f, 7).mean(); S["funding: 30"] = M(f, 30).mean(); S["funding: 7 less 30"] = S["funding: 7"] - S["funding: 30"]
    e = g(D["premium"]); S["premium: close"] = e; S["premium: 7"] = M(e, 7).mean(); S["premium: 30"] = M(e, 30).mean()
    h = {n: g(pd.DataFrame({p: v[n] for p, v in D["held"].items() if len(v)}) if D["held"] else pd.DataFrame()) for n in ("oi", "oi_usd", "top_size", "all_n", "taker")}; oi = h["oi"].where(h["oi"] > 0)
    S["contracts: over worth"] = h["oi_usd"] / worth; S["contracts: over dollars"] = h["oi_usd"] / S["volume: 30"]; S["contracts: change 1"] = oi / oi.shift(1) - 1; S["contracts: change 7"] = oi / oi.shift(7) - 1
    S["accounts: large"] = h["top_size"]; S["accounts: all"] = h["all_n"]; S["accounts: large, change 7"] = h["top_size"] - h["top_size"].shift(7); S["accounts: buyers over sellers"] = h["taker"]
    assert len(S) == 61, len(S); return S
def stops(X): P = X["real"]; e = P.apply(pd.Series.last_valid_index); return e[(e < P.index[-1]).fillna(False).to_numpy()]
def targets(X, use, b, s, h, late=0, start=None):
    """own part over h days from d's close (late: from d + late, over h days; start: from these prices, had after d's close, to d + h), and the same in usual own swings. From a coin's last day with a trade inside the stretch on, its move and its common part are 0 (it stopped, or paused: which one is not known then)"""
    P = X["real"].ffill(); last = P.index[-1]; A = P.shift(-late) if start is None else start.reindex(index=P.index, columns=P.columns); step = [(P.shift(-late - k) / A - 1) for k in range(h + 1)]; end = P.index + pd.Timedelta(days=h + late) > last
    C = [x.where(X["in"]).mean(axis=1) for x in step]; raw = step[h] - b.mul(C[h], axis=0); n = pd.Series(np.arange(len(P)), P.index); lived = (X["real"].notna().mul(n, axis=0)).where(X["real"].notna()).ffill().shift(-h - late).sub(n + late, axis=0)      # days from the start to the coin's last trade inside the stretch: nothing later is looked at
    for k in range(h): m = (lived <= k) if k == 0 else (lived == k); raw = raw.mask(m, step[k] - b.mul(C[k], axis=0))
    raw = raw.where(use); raw[end] = np.nan; return raw, raw / (s * h ** .5)
def rows(D, L, say=None, book=None):
    """one line a coin and day of its list: 61 ranks, targets (raw own part, scaled, late), b, s, turn"""
    out, before = [], None
    for kind in ("spot", "perp"):
        if not (L.kind == kind).any(): continue
        X = panel(D, kind, L, say); r, c, b, own, s = share(X, before); before = c; use = X["in"] & b.notna() & (s > 0); S = signals(D, X, kind, r, c, b, own, s); m = use.to_numpy(); day, col = np.nonzero(m); d = {"day": P_(X)[day], "pair": np.asarray(X["in"].columns)[col], "b": b.to_numpy()[m], "s": s.to_numpy()[m], "kind": kind}
        for n, v in S.items(): v = v.replace([np.inf, -np.inf], np.nan).where(use); v = v.where(v.notna().sum(axis=1) >= .8 * use.sum(axis=1), np.nan); d[n] = v.rank(axis=1, pct=True).to_numpy("float32")[m]      # a hole must not name a coin
        for h in HS:
            raw, y = targets(X, use, b, s, h); d[f"raw {h}"], d[f"y {h}"] = raw.to_numpy()[m], y.to_numpy()[m]; raw, y = targets(X, use, b, s, h, 1); d[f"late {h}"] = y.to_numpy()[m]; y = targets(X, use, b, s, h, start=D["hour"])[1] if kind == "perp" and len(D.get("hour", [])) else use * np.nan; d[f"hour {h}"] = y.to_numpy("float64")[m]; P = X["real"].ffill(); d[f"common {h}"] = (P.shift(-h) / P - 1).where(X["in"]).mean(axis=1).to_numpy()[day]
        if kind == "perp" and book is not None: book["own"] = own.where(X["real"].notna(), 0.); book["common"] = c; book["stops"] = {p: str(e.date()) for p, e in stops(X).items()}; book["real"] = X["real"]; book["in"] = X["in"]; book["b"] = b
        out.append(pd.DataFrame(d))
    return pd.concat(out, ignore_index=True)
def P_(X): return X["in"].index
def main(what):
    D = load(); L = lists(D)
    if what == "lists": L.to_csv(O / "lists.csv", index=False); print(L.groupby(["kind", L.month.dt.year]).pair.agg(["size", "nunique"]).to_string()); return
    if what == "check":
        C = pd.read_csv(F / "checker/opposites_lists.csv.gz"); C = C[(C.place <= 110)]; m = L[L.kind == "perp"]; gap = []
        for q, g in m.groupby("month"): a = {p.replace("OLDUSDT", "USDT")[:-4] for p in g.pair}; k = C[C.month == str(q.date())]; f = set(k.coin[k.place <= 100]); gap.append((str(q.date()), len(a), len(a - set(k.coin)), len(f - a), sorted(f - a)[:6], sorted(a - set(k.coin))[:6]))
        G = pd.DataFrame(gap, columns=["month", "mine", "mine not in the checker's 110", "checker's 100 not in mine", "which", "which mine"]); print(G.iloc[:, 1:4].describe().round(1).to_string()); print(G[(G.iloc[:, 2] > 2) | (G.iloc[:, 3] > 2)].to_string()); assert not any(base(p) in NEVER for p in L.pair); return
    say, bk = [], {}; T = rows(D, L, say, bk); T.to_pickle(O / "rows.pkl"); pd.to_pickle(bk, O / "book.pkl"); inlist = L[L.kind == "perp"].groupby("pair").month.max(); print("coins that stopped, last day with a trade (in the list within 40 days before):", {p: e for p, e in bk["stops"].items() if inlist[p] >= pd.Timestamp(e) - pd.Timedelta("40D")}); print("rows by quarter", T.groupby([T.kind, T.day.dt.to_period("Q")]).size().to_dict()); print(len(T), "rows; pairs without a spot twin accepted (prices apart or too few days):", say[:40]); f = [c for c in T if ": " in c]; print(T.groupby([T.kind, T.day.dt.year]).agg(rows=("day", "size"), days=("day", "nunique")).to_string()); print((100 * T.groupby(T.day.dt.year)[f].agg(lambda x: x.isna().mean())).round(0).T.to_string())
if __name__ == "__main__": main(sys.argv[1])
