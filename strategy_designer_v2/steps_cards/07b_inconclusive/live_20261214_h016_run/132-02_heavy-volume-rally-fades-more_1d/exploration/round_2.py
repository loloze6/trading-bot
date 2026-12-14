def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    H = [1, 2, 3, 5, 7, 10]
    drift, usual = {}, {}
    rows = []
    for coin, ws in bars.items():
        for h in H:
            rs = []
            for w, b in ws.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
            usual[(coin, h)] = np.std(rs, ddof=1) if len(rs) > 1 else np.nan
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"]; v = b["volume"]; f = b["forecast"].fillna(0)
            vr = v / v.shift(1).rolling(20).mean()
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            clv = (c - b["low"]) / rng
            for i in range(len(b)):
                if f.iloc[i] >= 0:
                    continue
                prev = f.iloc[i - 1] if i > 0 else 0
                d = {"coin": coin, "win": w, "pos": i, "fc": f.iloc[i],
                     "new": prev >= 0 or f.iloc[i] <= prev - 2,
                     "vr": vr.iloc[i], "clv": clv.iloc[i],
                     "ts": str(b["timestamp"].iloc[i])[:10]}
                for h in H:
                    if i + h < len(b):
                        tot = -(c.iloc[i + h] / c.iloc[i] - 1)
                        d[f"unu{h}"] = tot + drift[(coin, h)]
                        d[f"tot{h}"] = tot
                    else:
                        d[f"unu{h}"] = np.nan; d[f"tot{h}"] = np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    out = {"n_short_bars": len(df), "n_new_signals": int(df["new"].sum())}
    def summ(s, h):
        s = s.dropna(subset=[f"unu{h}"]).copy()
        s["cell"] = s["pos"] // h
        s = s.groupby(["coin", "win", "cell"]).first().reset_index()
        g = s.groupby("ts")[f"unu{h}"].sum()
        t = g.mean() / (g.std(ddof=1) / np.sqrt(len(g))) if len(g) > 2 else np.nan
        return pd.Series({"n": len(s), "days": len(g), "mean_unusual": s[f"unu{h}"].mean(),
                          "t_day": t, "mean_total": s[f"tot{h}"].mean(),
                          "hit": (s[f"unu{h}"] > 0).mean()})
    tab = []
    for k, s in {"all_short_bars": df, "new_signals": df[df["new"]]}.items():
        for h in H:
            r = summ(s, h); r["set"] = k; r["h"] = h; tab.append(r)
    out["record_cases_by_h"] = pd.DataFrame(tab)
    nd = df[df["new"]].dropna(subset=["unu3"]).copy()
    nd["vhalf"] = np.where(nd["vr"] > nd["vr"].median(), "heavy", "light")
    nd["chalf"] = np.where(nd["clv"] > nd["clv"].median(), "close_high", "close_low")
    out["new_by_volume_half"] = nd.groupby("vhalf")[["unu1", "unu3", "unu5", "vr"]].agg(["count", "mean"]) if len(nd) else "none"
    out["new_by_closeloc_half"] = nd.groupby("chalf")[["unu1", "unu3", "unu5", "clv"]].mean() if len(nd) else "none"
    out["new_by_coin"] = nd.groupby("coin")[["unu1", "unu3"]].agg(["count", "mean"])
    out["new_by_window_sign_h3"] = pd.Series({"windows": nd["win"].nunique(),
        "win_pos": int((nd.groupby("win")["unu3"].mean() > 0).sum())})
    return out
