def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float).values
            n = len(c)
            if n < 60: continue
            s = pd.Series(np.diff(np.log(c), prepend=np.nan))
            lc = pd.Series(np.log(c))
            d = {"coin": coin, "w": w, "wi": int(w[1:]), "day": b["timestamp"].astype(str).str[:10],
                 "pos": np.arange(n), "trend": b["regime_trend"].astype(str).values,
                 "agit": b["regime_agitation"].astype(str).values}
            for L in (7, 14, 21, 28):
                d[f"er{L}"] = (lc.diff(L) / s.abs().rolling(L).sum()).values
                d[f"r{L}"] = (np.exp(lc.diff(L)) - 1).values
            vol60 = s.rolling(60, min_periods=20).std()
            d["z1"] = (s / vol60).values
            for H in (3, 7, 14):
                f = np.full(n, np.nan); f[:n-H] = c[H:]/c[:n-H]-1; d[f"f{H}"] = f
            rows.append(pd.DataFrame(d))
    D = pd.concat(rows, ignore_index=True)
    def ct(df, col):
        df = df[df[col].notna()]
        if len(df) < 5: return (len(df), np.nan, np.nan)
        dev = df[col] - df[col].mean()
        sums = dev.groupby(df.day).sum(); G = len(sums)
        se = np.sqrt((sums**2).sum()*G/(G-1))/len(df)
        return (len(df), round(df[col].mean()*100, 3), round(df[col].mean()/se, 2))
    res = {}
    out = []
    for L in (7, 14, 21, 28):
        for H in (7, 14):
            G = D[(D.pos % H == 0) & D[f"f{H}"].notna() & D[f"er{L}"].notna()].copy()
            G["mu"] = G.groupby("coin")[f"f{H}"].transform("mean"); G["ex"] = G[f"f{H}"] - G.mu
            G["sx"] = np.sign(G[f"er{L}"]) * G.ex  # signed excess in drift direction
            q = G[f"er{L}"].rank(pct=True)
            hi = G[q > 0.8].ex; lo = G[q <= 0.2].ex
            wt = stats.ttest_ind(hi, lo, equal_var=False).statistic
            rho = stats.spearmanr(G[f"er{L}"], G.ex).correlation
            # graded: er-weighted ex
            G["wex"] = G[f"er{L}"] * G.ex / G[f"er{L}"].abs().mean()
            n, m, t = ct(G, "wex")
            a = ct(G[G.wi <= 9], "wex"); b2 = ct(G[G.wi > 9], "wex")
            # smooth vs jumpy at same size: within |r| tercile, high |er| minus low |er|, signed
            G["ar"] = G[f"r{L}"].abs(); G["aer"] = G[f"er{L}"].abs()
            G["rt"] = pd.qcut(G.ar.rank(method="first"), 3, labels=False)
            diffs = []
            for k, s in G.groupby("rt"):
                med = s.aer.median()
                diffs.append(s[s.aer > med].sx.mean() - s[s.aer <= med].sx.mean())
            sm = G.groupby("rt").apply(lambda s: s[s.aer > s.aer.median()].sx)
            jm = G.groupby("rt").apply(lambda s: s[s.aer <= s.aer.median()].sx)
            tsj = stats.ttest_ind(np.concatenate([x.values for _, x in G.groupby("rt").apply(lambda s: s[s.aer > s.aer.median()].sx).groupby(level=0)]),
                                  np.concatenate([x.values for _, x in G.groupby("rt").apply(lambda s: s[s.aer <= s.aer.median()].sx).groupby(level=0)]), equal_var=False).statistic
            out.append({"L": L, "H": H, "n": n, "wex%": m, "t": t, "t w1-9": a[2], "t w10-18": b2[2],
                        "hi-lo%": round((hi.mean()-lo.mean())*100, 2), "welch t": round(wt, 2), "rho": round(rho, 3),
                        "smooth-jumpy signed%": round(np.mean(diffs)*100, 2), "t sj": round(tsj, 2)})
    res["efficiency graded continuation"] = pd.DataFrame(out)
    # choppy big down day rebound, graded by z1, 3-day horizon grid 3
    G3 = D[(D.pos % 3 == 0) & D.f3.notna() & D.z1.notna()].copy()
    G3["mu"] = G3.groupby("coin").f3.transform("mean"); G3["ex"] = G3.f3 - G3.mu
    out = []
    for tr in ("rising", "falling", "choppy"):
        s = G3[G3.trend == tr]
        dn = s[s.z1 < 0]
        rho = stats.spearmanr(-dn.z1, dn.ex).correlation
        n, m, t = ct(dn[dn.z1 < -1], "ex")
        a = ct(dn[(dn.z1 < -1) & (dn.wi <= 9)], "ex"); b2 = ct(dn[(dn.z1 < -1) & (dn.wi > 9)], "ex")
        out.append({"trend": tr, "n z<-1": n, "ex3%": m, "t": t, "t w1-9": a[2], "t w10-18": b2[2], "rho down-size vs ex": round(rho, 3)})
    res["down day -> ex3 by trend"] = pd.DataFrame(out)
    return res
