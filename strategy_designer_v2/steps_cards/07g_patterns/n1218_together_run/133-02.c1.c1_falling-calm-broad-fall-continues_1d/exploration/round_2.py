def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            O = pd.concat([pd.to_numeric(b[f"other_close_{k}"], errors="coerce") for k in range(1, 12) if f"other_close_{k}" in b.columns], axis=1)
            r3o = O / O.shift(3) - 1
            valid = r3o.notna().sum(axis=1).replace(0, np.nan)
            down = (r3o < 0).sum(axis=1) / valid
            up = (r3o > 0).sum(axis=1) / valid
            mkt3 = r3o.mean(axis=1)
            own3 = c / c.shift(3) - 1
            vol = c.pct_change().rolling(30, min_periods=15).std()
            ts = pd.to_datetime(b["timestamp"])
            for h in (5, 10):
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, len(b), h)
                rows.append(pd.DataFrame({
                    "coin": coin, "w": w, "h": h, "day": ts.iloc[idx].dt.floor("D").values,
                    "year": ts.iloc[idx].dt.year.values,
                    "fwd": fwd.iloc[idx].values, "own3": own3.iloc[idx].values,
                    "down": down.iloc[idx].values, "up": up.iloc[idx].values,
                    "mkt3": mkt3.iloc[idx].values, "vol": vol.iloc[idx].values,
                    "nval": valid.iloc[idx].values,
                    "trend": b["regime_trend"].iloc[idx].values,
                    "agit": b["regime_agitation"].iloc[idx].values}))
    D = pd.concat(rows).dropna(subset=["fwd", "own3", "down", "vol"])
    D = D.join(D.groupby(["coin", "h"])["fwd"].mean().rename("drift"), on=["coin", "h"])
    D["ab"] = D["fwd"] - D["drift"]
    D["sgn"] = np.sign(D["own3"])
    D["agree"] = np.where(D["sgn"] > 0, D["up"], D["down"])
    D["cont"] = D["ab"] * D["sgn"]
    D["z3"] = D["own3"] / (D["vol"] * np.sqrt(3))
    def ct(g, col="cont"):
        g = g.dropna(subset=[col])
        n = len(g)
        if n < 3:
            return pd.Series({"n": n, "days": g["day"].nunique() if n else 0, "mean%": np.nan, "t_day": np.nan})
        m = g[col].mean()
        dev = (g[col] - m).groupby(g["day"]).sum()
        J = len(dev)
        se = np.sqrt(J / max(J - 1, 1) * (dev ** 2).sum()) / n
        return pd.Series({"n": n, "days": J, "mean%": 100 * m, "t_day": m / se if se > 0 else np.nan})
    out = {}
    for h in (5, 10):
        Dh = D[D["h"] == h].copy()
        Dh["side"] = np.where(Dh["sgn"] > 0, "up", "down")
        Dh["ag5"] = pd.cut(Dh["agree"], [-0.01, 0.2, 0.4, 0.6, 0.8, 1.01], labels=["0-20", "20-40", "40-60", "60-80", "80-100"])
        out[f"h{h} cont by side x agree5 (day t)"] = Dh.groupby(["side", "ag5"]).apply(ct)
        lone = Dh[(Dh["agree"] <= 1/3)]
        out[f"h{h} lone: side x coin"] = lone.groupby(["side", "coin"]).apply(ct)
        out[f"h{h} lone down: by year"] = lone[lone["side"] == "down"].groupby("year").apply(ct)
        out[f"h{h} lone down: by trend"] = lone[lone["side"] == "down"].groupby("trend").apply(ct)
        ld = lone[lone["side"] == "down"].copy()
        if len(ld) > 6:
            ld["zq"] = pd.qcut(-ld["z3"], 2, labels=["small fall", "big fall"])
            out[f"h{h} lone down: by size of own fall"] = ld.groupby("zq").apply(ct)
        # graded: rebound after idiosyncratic fall = own3 - mkt3, all cases where own3<0
        dn = Dh[Dh["own3"] < 0].copy()
        dn["resz"] = (dn["own3"] - dn["mkt3"]) / (dn["vol"] * np.sqrt(3))
        dn["rq"] = pd.qcut(dn["resz"], 4, labels=["q1 most below mkt", "q2", "q3", "q4 above mkt"])
        out[f"h{h} own-fall cases: ab fwd by own-minus-market quartile"] = dn.groupby("rq").apply(lambda g: ct(g, "ab"))
        out[f"h{h} broad down (>=2/3) by trend x agit"] = Dh[(Dh["side"] == "down") & (Dh["agree"] >= 2/3)].groupby(["trend", "agit"]).apply(ct)
    return out
