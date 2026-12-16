def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    res = {}
    for H in (3, 5, 10):
        rows = []
        for coin, wins in bars.items():
            allr = []
            crow = []
            for w, b in wins.items():
                b = b.reset_index(drop=True)
                c = b["close"].values; n = len(b); vol = pd.Series(b["volume"].values)
                for i in range(0, n - H, H):
                    allr.append(c[i+H]/c[i]-1)
                dc = np.r_[np.nan, np.diff(c)]
                up = dc > 0; dn = dc < 0
                upv = vol.where(up).rolling(20, min_periods=1).mean()
                dnv = vol.where(dn).rolling(20, min_periods=1).mean()
                lean = np.log(upv/dnv).values
                upc = pd.Series(up.astype(float)).rolling(20).sum().values
                for i in range(0, n - H, H):
                    if i < 20: continue
                    if not (b["regime_trend"].iat[i] == "rising" and b["regime_agitation"].iat[i] == "calm"): continue
                    crow.append({"coin": coin, "fc": b["forecast"].iat[i], "lean": lean[i],
                                 "r20": c[i]/c[i-20]-1, "upc": upc[i], "f": c[i+H]/c[i]-1})
            m = np.mean(allr)
            for r in crow:
                r["x"] = r["f"] - m
            rows += crow
        d = pd.DataFrame(rows).replace([np.inf, -np.inf], np.nan).dropna()
        for xv in ("fc", "lean"):
            X = np.column_stack([np.ones(len(d)), d[xv], d["r20"], d["upc"]])
            y = d["x"].values
            beta, *_ = np.linalg.lstsq(X, y, rcond=None)
            resid = y - X @ beta
            s2 = resid @ resid / (len(y) - X.shape[1])
            se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
            res[(H, xv)] = {"slope_x": beta[1], "t_x": beta[1]/se[1], "t_r20": beta[2]/se[2], "t_upc": beta[3]/se[3], "n": len(d)}
        out[f"corr H{H}"] = d[["fc", "lean", "r20", "upc"]].corr().round(2) if H == 3 else None
    out = {k: v for k, v in out.items() if v is not None}
    out["controlled regressions"] = pd.DataFrame(res).T.round(3)
    return out
