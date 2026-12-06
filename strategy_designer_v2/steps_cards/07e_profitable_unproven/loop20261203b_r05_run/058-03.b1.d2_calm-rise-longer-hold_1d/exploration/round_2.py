def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    allmean = {}
    for c, ws in data["bars"].items():
        r = [b["close"].values[1:]/b["close"].values[:-1]-1 for b in ws.values()]
        allmean[c] = np.nanmean(np.concatenate(r))
    rows = []
    for c, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            cl = b["close"].values
            sma = pd.Series(cl).rolling(20).mean().values
            ts = pd.to_datetime(b["timestamp"])
            df = pd.DataFrame({"coin": c, "win": w, "year": ts.dt.year.values, "dkey": ts.dt.strftime("%j%Y").values,
                "inreg": ((b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")).values,
                "fc": b["forecast"].values, "raw": cl/sma-1, "pos": np.arange(len(b))})
            # 10-day past return
            p10 = np.full(len(b), np.nan); p10[10:] = cl[10:]/cl[:-10]-1
            df["p10"] = p10
            for h in [5,10,15]:
                f = np.full(len(b), np.nan); f[:-h] = cl[h:]/cl[:-h]-1
                df[f"ex{h}"] = f - allmean[c]*h
            rows.append(df)
    d = pd.concat(rows)
    def clt(g, x, y):
        g = g[[x, y, "dkey"]].dropna()
        if len(g) < 10: return np.nan, len(g)
        X = g[x].values - g[x].mean(); e = g[y].values - g[y].mean() - X*(X@(g[y].values-g[y].mean()))/(X@X)
        b = (X@(g[y].values-g[y].mean()))/(X@X)
        s = pd.Series(X*e).groupby(g["dkey"].values).sum().values
        G = len(s); se = np.sqrt((s@s)*G/(G-1))/(X@X)
        return b/se, len(g)
    res = {}
    for h in [5,10,15]:
        g = d[(d.pos % h == 0) & d.inreg & d[f"ex{h}"].notna()]
        for x in ["fc", "raw", "p10"]:
            t, n = clt(g, x, f"ex{h}")
            res[f"h{h}_{x}"] = {"t": t, "n": n}
        gp = g[g.raw > 0]
        t, n = clt(gp, "raw", f"ex{h}"); res[f"h{h}_raw_above"] = {"t": t, "n": n}
        gn = g[g.year != 2020]
        t, n = clt(gn, "raw", f"ex{h}"); res[f"h{h}_raw_no2020"] = {"t": t, "n": n}
        gb = g[g.coin != "BTCUSD"]
        t, n = clt(gb, "raw", f"ex{h}"); res[f"h{h}_raw_noBTC"] = {"t": t, "n": n}
    out["clustered_t"] = pd.DataFrame(res).T
    # raw distance quintiles in regime, h=10 grid
    g = d[(d.pos % 10 == 0) & d.inreg & d.ex10.notna()].copy()
    g["q"] = pd.qcut(g.raw, 4, labels=False)
    out["raw_quartiles_h10"] = g.groupby("q").agg(n=("ex10","size"), raw_mean=("raw","mean"),
        ex10_pct=("ex10", lambda x: x.mean()*100))
    g5 = d[(d.pos % 5 == 0) & d.inreg & d.ex5.notna()].copy()
    g5["q"] = pd.qcut(g5.raw, 4, labels=False)
    out["raw_quartiles_h5"] = g5.groupby("q").agg(n=("ex5","size"), raw_mean=("raw","mean"),
        ex5_pct=("ex5", lambda x: x.mean()*100))
    # by coin slope sign h10
    cc = {}
    for c in g.coin.unique():
        gc = g[g.coin == c]
        cc[c] = {"n": len(gc), "corr": np.corrcoef(gc.raw, gc.ex10)[0,1] if len(gc) > 5 else np.nan}
    out["by_coin_corr_h10"] = pd.DataFrame(cc).T
    yy = {}
    for y in g.year.unique():
        gy = g[g.year == y]
        yy[y] = {"n": len(gy), "corr": np.corrcoef(gy.raw, gy.ex10)[0,1] if len(gy) > 5 else np.nan}
    out["by_year_corr_h10"] = pd.DataFrame(yy).T
    return out
