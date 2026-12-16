def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values
            n = len(df)
            raw = df.get("debug_info.components.updown_vol.last_history_value")
            r1 = pd.Series(c).pct_change()
            upshare = (r1 > 0).astype(float).rolling(20).mean()
            ret20 = pd.Series(c).pct_change(20)
            for h in (1, 5):
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, win=w, h=h, ret=c[i+h]/c[i]-1,
                                     fc=df["forecast"].iloc[i],
                                     raw=(raw.iloc[i] if raw is not None else np.nan),
                                     up=upshare.iloc[i], r20=ret20.iloc[i],
                                     rc=(df["regime_trend"].iloc[i]=="rising" and df["regime_agitation"].iloc[i]=="calm")))
    s = pd.DataFrame(rows)
    s["ex"] = s["ret"] - s.groupby(["coin","h"])["ret"].transform("mean")
    r = s[s.rc & s.fc.notna()].dropna(subset=["raw","up","r20","ex"])
    out = {}
    def multi(d, cols):
        X = np.column_stack([np.ones(len(d))] + [d[c].values for c in cols])
        y = d["ex"].values
        b, *_ = np.linalg.lstsq(X, y, rcond=None)
        res = y - X @ b
        s2 = res @ res / (len(y) - X.shape[1])
        se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
        return pd.Series({**{f"t_{c}": b[k+1]/se[k+1] for k, c in enumerate(cols)}, "n": len(y)})
    for h in (1, 5):
        d = r[r.h == h]
        out[f"h{h}_raw_alone"] = multi(d, ["raw"])
        out[f"h{h}_raw_plus_r20_up"] = multi(d, ["raw", "r20", "up"])
        out[f"h{h}_corr"] = d[["raw","r20","up","fc"]].corr()
        out[f"h{h}_excl_ETH"] = multi(d[d.coin != "ETHUSD"], ["raw"])
    d1 = r[r.h == 1]
    out["h1_by_coin"] = d1.groupby("coin").apply(lambda g: multi(g, ["raw"]) if len(g) > 20 else pd.Series({"n": len(g)}))
    return out
