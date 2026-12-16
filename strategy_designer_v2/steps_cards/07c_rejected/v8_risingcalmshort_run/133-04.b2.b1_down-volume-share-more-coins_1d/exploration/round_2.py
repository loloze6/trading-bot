def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, df in wins.items():
            df = df.reset_index(drop=True).copy()
            c = df["close"]; v = df["volume"]
            down = (c.diff() < 0).astype(float)
            df["share"] = (v*down).rolling(10).sum() / v.rolling(10).sum()
            df["share20"] = (v*down).rolling(20).sum() / v.rolling(20).sum()
            df["dshare"] = df["share"] - df["share"].shift(10)
            df["ret10"] = c / c.shift(10) - 1
            df["rc"] = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm")
            df["coin"] = coin; df["pos"] = np.arange(len(df))
            df["day"] = pd.to_datetime(df["timestamp"]).dt.floor("D")
            for h in (5, 10, 20):
                df[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(df[["coin","pos","day","share","share20","dshare","ret10","rc","f5","f10","f20"]])
    A = pd.concat(rows, ignore_index=True)
    out = {}
    def grid(h):
        g = A[(A["pos"] % h == 0) & A[f"f{h}"].notna()].copy()
        d = g.groupby("coin")[f"f{h}"].mean()
        g["ex"] = g[f"f{h}"] - g["coin"].map(d)
        g["tot"] = g[f"f{h}"]
        return g
    res = []
    for h in (5, 10, 20):
        g = grid(h)
        for cond_name, cond in (("rc all", g["rc"]), ("rc ret10>0", g["rc"] & (g["ret10"] > 0))):
            s = g[cond & g["share"].notna()].copy()
            for var in ("share", "share20", "dshare"):
                ss = s[s[var].notna()].copy()
                if len(ss) < 10: continue
                rho = stats.spearmanr(ss[var], ss["ex"])[0]
                ss["hi"] = ss[var] > ss[var].median()
                hi = ss[ss["hi"]]; lo = ss[~ss["hi"]]
                res.append({"h": h, "set": cond_name, "var": var, "n": len(ss), "rho": rho,
                            "ex_hi%": 100*hi["ex"].mean(), "ex_lo%": 100*lo["ex"].mean(),
                            "tot_hi%": 100*hi["tot"].mean(), "tot_lo%": 100*lo["tot"].mean(),
                            "share_hi_up_tot": (hi["tot"] > 0).mean(),
                            "t_hi_minus_lo": stats.ttest_ind(hi["ex"], lo["ex"], equal_var=False).statistic})
    out["share vs forward move"] = pd.DataFrame(res)
    # offset grids at h10 for robustness: all 10 offsets pooled per offset
    off = []
    for o in range(10):
        g = A[((A["pos"] - o) % 10 == 0) & A["f10"].notna() & A["rc"] & A["share"].notna()].copy()
        d = A[(A["pos"] % 10 == 0) & A["f10"].notna()].groupby("coin")["f10"].mean()
        g["ex"] = g["f10"] - g["coin"].map(d)
        off.append({"offset": o, "n": len(g), "rho": stats.spearmanr(g["share"], g["ex"])[0],
                    "tot_top_tercile%": 100*g[g["share"] > g["share"].quantile(2/3)]["f10"].mean()})
    out["h10 rc grid offsets"] = pd.DataFrame(off)
    g = grid(10)
    s = g[g["rc"] & g["share"].notna()]
    out["h10 rc by coin rho"] = s.groupby("coin").apply(lambda x: pd.Series({"n": len(x), "rho": stats.spearmanr(x["share"], x["ex"])[0] if len(x) > 4 else np.nan}))
    return out
