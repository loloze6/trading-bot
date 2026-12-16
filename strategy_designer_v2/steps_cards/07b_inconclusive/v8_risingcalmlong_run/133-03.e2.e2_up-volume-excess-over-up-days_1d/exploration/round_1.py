def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, ws in bars.items():
        # coin mean per horizon over all windows
        allret = {h: [] for h in (3,5,10,20)}
        for w, b in ws.items():
            c = b["close"].values
            for h in allret:
                for i in range(0, len(c)-h, h):
                    allret[h].append(c[i+h]/c[i]-1)
        means = {h: np.mean(v) for h, v in allret.items()}
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            ts = pd.to_datetime(b["timestamp"])
            past10 = pd.Series(c).pct_change(10).values
            for i in range(0, len(b), 10):
                if not (b.loc[i,"regime_trend"]=="rising" and b.loc[i,"regime_agitation"]=="calm"):
                    continue
                f = b.loc[i,"forecast"]
                if pd.isna(f) or f < 0: continue
                r = {"coin": coin, "win": w, "year": ts[i].year, "day": ts[i].normalize(), "f": f,
                     "raw": b.loc[i,"debug_info.components.updown_vol.last_history_value"], "past10": past10[i]}
                for h in (3,5,10,20):
                    if i+h < len(b):
                        r[f"x{h}"] = c[i+h]/c[i]-1-means[h]
                rows.append(r)
    d = pd.DataFrame(rows)
    def slope(df, y, x="f"):
        df = df.dropna(subset=[y, x])
        if len(df) < 10: return pd.Series({"n": len(df)})
        X = np.c_[np.ones(len(df)), df[x].values]; Y = df[y].values
        beta = np.linalg.lstsq(X, Y, rcond=None)[0]
        e = Y - X@beta
        XtXi = np.linalg.inv(X.T@X)
        S = pd.DataFrame(X*e[:,None]).groupby(df["day"].values).sum().values
        G = len(S); V = XtXi@(S.T@S)@XtXi*G/(G-1)
        return pd.Series({"n": len(df), "days": G, "slope": beta[1], "t": beta[1]/np.sqrt(V[1,1]), "mean_y": Y.mean()})
    out = {}
    out["horizons"] = pd.DataFrame({h: slope(d, f"x{h}") for h in (3,5,10,20)}).T
    d["bin"] = pd.cut(d["f"], [-0.01, 0.0, 3, 7, 12, 20.1], labels=["0","0-3","3-7","7-12","12-20"])
    out["bins_x10"] = d.groupby("bin")["x10"].agg(["count","mean","median",lambda s:(s>0).mean()])
    out["by_coin"] = d.groupby("coin").apply(lambda g: slope(g,"x10"))
    out["by_year"] = d.groupby("year").apply(lambda g: slope(g,"x10"))
    out["raw_slope_x10"] = slope(d, "x10", "raw")
    out["pos_only"] = slope(d[d.f>0], "x10")
    # control for past 10-day return
    dd = d.dropna(subset=["x10","past10"])
    out["corr_f_past10"] = float(dd[["f","past10"]].corr().iloc[0,1])
    out["past10_slope"] = slope(dd, "x10", "past10")
    dd = dd.copy(); dd["resid_f"] = dd["f"] - np.polyval(np.polyfit(dd["past10"], dd["f"], 1), dd["past10"])
    out["f_resid_of_past10"] = slope(dd, "x10", "resid_f")
    out["share_zero"] = float((d.f==0).mean())
    return out
