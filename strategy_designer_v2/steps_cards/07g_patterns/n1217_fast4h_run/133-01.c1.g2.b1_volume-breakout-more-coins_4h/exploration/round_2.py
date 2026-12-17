def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        grids = []
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            h, l, c, v = b["high"], b["low"], b["close"], b["volume"]
            ph = h.shift(1).rolling(6).max()
            pl = l.shift(1).rolling(6).min()
            r1 = np.log(c / c.shift(1))
            sd = r1.shift(1).rolling(30).std()
            vr = v / v.shift(1).rolling(30).mean()
            ts = pd.to_datetime(b["timestamp"])
            df = pd.DataFrame({
                "coin": coin, "win": int(str(w)[1:]), "ts": ts,
                "fwd": c.shift(-3) / c - 1,
                "up_z": (np.log(c / ph)) / sd, "dn_z": (np.log(pl / c)) / sd,
                "bar_z": r1 / sd, "vr": vr,
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
            })
            grids.append(df.iloc[::3])
        g = pd.concat(grids)
        g["exc"] = g["fwd"] - g["fwd"].mean()
        rows.append(g)
    A = pd.concat(rows).dropna(subset=["exc", "up_z", "dn_z", "vr", "bar_z"])
    A["day"] = A["ts"].dt.floor("D")
    A["half"] = np.where(A["win"] <= 12, "w1-12", "w13-18")

    def stat(d, sign=1):
        x = d["exc"] * sign
        n = len(x)
        if n < 30:
            return pd.Series({"n": n, "mean%": np.nan, "t": np.nan, "days": np.nan})
        m = x.mean()
        dev = (x - m).groupby(d["day"]).sum()
        se = np.sqrt((dev ** 2).sum()) / n
        return pd.Series({"n": n, "mean%": 100 * m, "t": m / se, "days": dev.size})

    out = {}
    up = A[A.up_z > 0].copy(); dn = A[A.dn_z > 0].copy()
    up["vq"] = pd.qcut(up.vr, 2, labels=["vlo", "vhi"]); up["pq"] = pd.qcut(up.up_z, 2, labels=["plo", "phi"])
    dn["vq"] = pd.qcut(dn.vr, 2, labels=["vlo", "vhi"]); dn["pq"] = pd.qcut(dn.dn_z, 2, labels=["plo", "phi"])
    out["up_long_vol_x_depth"] = pd.DataFrame({k: stat(d) for k, d in up.groupby(["vq", "pq"], observed=True)}).T.round(3)
    out["dn_short_vol_x_depth"] = pd.DataFrame({k: stat(d, -1) for k, d in dn.groupby(["vq", "pq"], observed=True)}).T.round(3)
    up["pq4"] = pd.qcut(up.up_z, 4, labels=False); dn["pq4"] = pd.qcut(dn.dn_z, 4, labels=False)
    out["up_long_depth_by_half"] = pd.DataFrame({k: stat(d) for k, d in up.groupby(["half", "pq4"])}).T.round(3)
    out["dn_short_depth_by_half"] = pd.DataFrame({k: stat(d, -1) for k, d in dn.groupby(["half", "pq4"])}).T.round(3)
    out["corr_depth_vol"] = pd.Series({"up": up[["up_z", "vr"]].corr().iloc[0, 1], "dn": dn[["dn_z", "vr"]].corr().iloc[0, 1]})
    # signed bar size continuation, both sides
    A["bq"] = pd.qcut(A.bar_z, 10, labels=False)
    out["bar_z_decile(long)"] = pd.DataFrame({k: stat(d) for k, d in A.groupby("bq")}).T.round(3)
    # deep breakdown by agitation
    out["dn_short_deep_by_agit"] = pd.DataFrame({k: stat(d, -1) for k, d in dn[dn.pq4 == 3].groupby("agit")}).T.round(3)
    out["up_long_deep_by_agit"] = pd.DataFrame({k: stat(d) for k, d in up[up.pq4 == 3].groupby("agit")}).T.round(3)
    return out
