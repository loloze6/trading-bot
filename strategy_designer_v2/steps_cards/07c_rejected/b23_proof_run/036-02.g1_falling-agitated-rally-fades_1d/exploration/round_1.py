def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    bars = data["bars"]
    rows = []
    drift = {}
    for coin, ws in bars.items():
        for w, df in ws.items():
            df = df.reset_index(drop=True).copy()
            c = df["close"].astype(float); h = df["high"].astype(float); l = df["low"].astype(float)
            rr = ((h - l) / c).rolling(30, min_periods=30).mean()
            s = (c / c.shift(1) - 1) / rr
            reg = df["regime"].astype(str)
            n = len(df)
            for H in [1, 3, 5, 7, 10]:
                fwd = c.shift(-H) / c - 1
                for i in range(0, n - H, H):
                    drift.setdefault((coin, H), []).append(fwd.iloc[i])
                for start in range(0, n, H):
                    cell = range(start, min(start + H, n))
                    for side, cond in [("up", lambda x: x >= 1), ("down", lambda x: x <= -1)]:
                        for i in cell:
                            if pd.notna(s.iloc[i]) and cond(s.iloc[i]) and pd.notna(fwd.iloc[i]):
                                rows.append(dict(coin=coin, w=w, H=H, side=side, s=s.iloc[i],
                                                 fa=reg.iloc[i] != "chop", reg=reg.iloc[i],
                                                 fwd=fwd.iloc[i], ts=df["timestamp"].iloc[i],
                                                 year=pd.Timestamp(df["timestamp"].iloc[i]).year))
                                break
    d = pd.DataFrame(rows)
    dr = {k: np.nanmean(v) for k, v in drift.items()}
    d["ex"] = d["fwd"] - [dr[(a, b)] for a, b in zip(d.coin, d.H)]
    d["day"] = pd.to_datetime(d["ts"]).dt.floor("D")
    def summ(g):
        dd = g.groupby("day")["ex"].sum()
        m = g["ex"].mean(); n = len(dd)
        se = dd.std(ddof=1) * np.sqrt(n) / len(g) if n > 1 else np.nan
        return pd.Series(dict(n=len(g), days=n, mean_ex=m, t=m / se if se else np.nan, mean_s=g["s"].mean()))
    out = {}
    out["regime_counts"] = bars and pd.concat([df["regime"] for ws in bars.values() for df in ws.values()]).value_counts()
    out["by_H_side_fa"] = d.groupby(["H", "side", "fa"]).apply(summ)
    u = d[(d.side == "up")].copy()
    u["sbin"] = pd.cut(u["s"], [1, 1.5, 2, 3, 100])
    out["up_H3_H5_by_sbin_fa"] = u[u.H.isin([3, 5])].groupby(["H", "fa", "sbin"]).apply(summ)
    out["up_H5_by_coin"] = u[u.H == 5].groupby(["coin", "fa"]).apply(summ)
    out["up_H5_by_year_all"] = u[u.H == 5].groupby("year").apply(summ)
    return out
