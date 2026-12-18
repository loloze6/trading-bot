def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            oc = [k for k in b.columns if k.startswith("other_close_")]
            O = b[oc].astype(float)
            lc = np.log(c)
            lo = np.log(O)
            n = len(b)
            for L in (3, 7, 30):
                cr = lc - lc.shift(L)
                orr = (lo - lo.shift(L)).mean(axis=1, skipna=True)
                b[f"gap{L}"] = cr - orr
                b[f"mkt{L}"] = orr
            b["r1"] = lc.diff()
            b["vol30"] = b["r1"].rolling(30).std()
            b["fwd7"] = c.shift(-7) / c - 1
            b["mfwd7"] = (O.shift(-7) / O - 1).mean(axis=1, skipna=True)
            b["fwd3"] = c.shift(-3) / c - 1
            b["fwd1"] = c.shift(-1) / c - 1
            b["fc"] = b["forecast"].astype(float)
            b["alloc"] = b["postRebalance_current_allocation"].astype(float)
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["coin"] = coin; b["win"] = w
            b["pos"] = np.arange(n)
            b["reg"] = b["regime_trend"].astype(str) + " " + b["regime_agitation"].astype(str)
            rows.append(b[["coin","win","pos","timestamp","gap3","gap7","gap30","mkt7","mkt30","r1","vol30","fwd7","mfwd7","fwd3","fwd1","fc","alloc","wd","reg","regime_trend"]])
    D = pd.concat(rows, ignore_index=True)
    D["day"] = pd.to_datetime(D["timestamp"]).dt.floor("D")
    cm = D[D.pos % 7 == 0].groupby("coin")["fwd7"].mean()
    D["ex7"] = D["fwd7"] - D["coin"].map(cm)
    D["rel7"] = D["fwd7"] - D["mfwd7"]
    G = D[(D.pos % 7 == 0)].dropna(subset=["fwd7","gap30","gap7"]).copy()
    out = {}
    def dayt(s, days):
        g = pd.DataFrame({"v": s.values - s.mean(), "d": days.values}).groupby("d")["v"].sum()
        se = np.sqrt((g**2).sum()) / len(s)
        return s.mean() / se if se > 0 else np.nan
    def tab(key, q=5):
        G2 = G.dropna(subset=[key]).copy()
        G2["q"] = pd.qcut(G2[key], q, labels=False, duplicates="drop")
        r = G2.groupby("q").apply(lambda x: pd.Series({"n": len(x), "gapmean": x[key].mean(),
             "ex7": x["ex7"].mean(), "t_ex7": dayt(x["ex7"], x["day"]),
             "rel7": x["rel7"].mean(), "t_rel7": dayt(x["rel7"], x["day"])}))
        return r.round(4)
    out["by gap30 quintile"] = tab("gap30")
    out["by gap7 quintile"] = tab("gap7")
    out["by gap3 quintile"] = tab("gap3")
    # gap30 scaled by vol
    G["gap30z"] = G["gap30"] / (G["vol30"] * np.sqrt(30))
    out["by gap30/vol quintile"] = tab("gap30z")
    # regime x gap30 sign: correlation of gap30 with rel7 / ex7
    def corrtab(key):
        res = []
        for rg, x in G.dropna(subset=[key]).groupby("reg"):
            if len(x) < 40: continue
            r1, p1 = stats.spearmanr(x[key], x["ex7"]); r2, p2 = stats.spearmanr(x[key], x["rel7"])
            res.append({"reg": rg, "n": len(x), "rho_ex7": r1, "p_ex7": p1, "rho_rel7": r2, "p_rel7": p2})
        return pd.DataFrame(res).round(4)
    out["gap30 rank corr by regime"] = corrtab("gap30")
    out["gap7 rank corr by regime"] = corrtab("gap7")
    # market's own 30d move -> coin next 7d
    out["by mkt30 quintile"] = tab("mkt30")
    out["by mkt7 quintile"] = tab("mkt7")
    # vol level
    out["by vol30 quintile"] = tab("vol30")
    # weekday on daily returns (all bars)
    A = D.dropna(subset=["fwd1"])
    out["weekday next-day return"] = A.groupby("wd")["fwd1"].agg(["count","mean"]).assign(t=A.groupby("wd")["fwd1"].apply(lambda s: s.mean()/(s.std()/np.sqrt(len(s))))).round(5)
    # book: days by regime and by position
    Ds = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"] = coin; d["win"] = w; Ds.append(d)
    DD = pd.concat(Ds, ignore_index=True)
    out["book return by window"] = DD.groupby("win").agg(book=("book_return","mean"), coin=("coin_return","mean"), n=("book_return","count")).round(5)
    return out
