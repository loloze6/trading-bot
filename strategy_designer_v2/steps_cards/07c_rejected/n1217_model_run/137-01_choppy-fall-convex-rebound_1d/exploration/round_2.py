def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        allr = [pd.Series(b["close"].astype(float).values).pct_change().dropna().values for b in wins.values()]
        mu = np.concatenate(allr).mean()
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd = r.rolling(20, min_periods=15).std().shift(1)
            z = r / sd
            fwd = c.shift(-1) / c - 1 - mu
            for i in range(len(b)):
                if np.isnan(z.iloc[i]) or np.isnan(fwd.iloc[i]):
                    continue
                rows.append(dict(coin=coin, win=w, day=str(pd.Timestamp(b["timestamp"].iloc[i]).date()),
                                 year=pd.Timestamp(b["timestamp"].iloc[i]).year,
                                 z=z.iloc[i], ex=fwd.iloc[i], tot=fwd.iloc[i] + mu,
                                 trend=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i]))
    d = pd.DataFrame(rows)
    def clus(g, xcols):
        X = np.column_stack([np.ones(len(g))] + [g[c].values for c in xcols]); y = g["ex"].values
        XtX = np.linalg.inv(X.T @ X); beta = XtX @ X.T @ y; e = y - X @ beta
        meat = np.zeros((X.shape[1], X.shape[1]))
        for _, idx in pd.Series(range(len(g)), index=g["day"].values).groupby(level=0):
            s = (X[idx.values] * e[idx.values][:, None]).sum(0); meat += np.outer(s, s)
        V = XtX @ meat @ XtX
        return beta, beta / np.sqrt(np.diag(V))
    out = {}
    d["x"] = -d["z"]; d["x2"] = d["x"] ** 2
    res = {}
    for name, g in [("choppy_down", d[(d.trend == "choppy") & (d.z < 0)]),
                    ("choppy_down_no_x>3", d[(d.trend == "choppy") & (d.z < 0) & (d.z > -3)]),
                    ("choppy_up", d[(d.trend == "choppy") & (d.z > 0)]),
                    ("choppy_all", d[d.trend == "choppy"]),
                    ("choppy_agit_all", d[(d.trend == "choppy") & (d.ag == "agitated")]),
                    ("choppy_calm_all", d[(d.trend == "choppy") & (d.ag == "calm")]),
                    ("choppy_agit_down", d[(d.trend == "choppy") & (d.ag == "agitated") & (d.z < 0)]),
                    ("rising_all", d[d.trend == "rising"]),
                    ("falling_all", d[d.trend == "falling"])]:
        b1, t1 = clus(g, ["x"])
        b2, t2 = clus(g, ["x", "x2"])
        res[name] = {"n": len(g), "days": g["day"].nunique(), "lin_slope%": 100*b1[1], "lin_t_clus": t1[1],
                     "quad_x%": 100*b2[1], "quad_x_t": t2[1], "quad_x2%": 100*b2[2], "quad_x2_t": t2[2]}
    out["clustered_regressions_h1"] = pd.DataFrame(res).T
    ch = d[d.trend == "choppy"]
    def per(g):
        b, t = clus(g, ["x"]) if len(g) > 30 else (np.array([np.nan]*2), np.array([np.nan]*2))
        return pd.Series({"n": len(g), "lin_slope%": 100*b[1], "t": t[1]})
    out["choppy_all_slope_by_coin"] = ch.groupby("coin").apply(per)
    out["choppy_all_slope_by_year"] = ch.groupby("year").apply(per)
    # down days in choppy: total move by bin
    ch2 = ch.copy(); ch2["bin"] = pd.cut(ch2["z"], [-np.inf, -2, -1, 0, 1, 2, np.inf])
    out["choppy_bins_total_and_excess"] = ch2.groupby("bin").agg(n=("ex", "size"), ex_pct=("ex", lambda s: 100*s.mean()),
                                                                  tot_pct=("tot", lambda s: 100*s.mean()),
                                                                  up_share=("tot", lambda s: (s > 0).mean()))
    return out
