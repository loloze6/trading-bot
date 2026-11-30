def explore(data):
    import pandas as pd, numpy as np
    bars = data["bars"]
    rows = []; drift = {}
    for coin, ws in bars.items():
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float); h = df["high"].astype(float); l = df["low"].astype(float)
            rr = ((h - l) / c).rolling(30, min_periods=30).mean()
            fa = (df["regime"].astype(str) != "chop").values
            n = len(df)
            for P in [1, 3, 5]:
                s = (c / c.shift(P) - 1) / (rr * np.sqrt(P))
                for H in [3, 7]:
                    fwd = c.shift(-H) / c - 1
                    if P == 1:
                        for i in range(0, n - H, H):
                            drift.setdefault((coin, H), []).append(fwd.iloc[i])
                    for i in range(0, n - H, H):
                        if pd.notna(s.iloc[i]) and pd.notna(fwd.iloc[i]):
                            rows.append(dict(coin=coin, P=P, H=H, s=s.iloc[i], fa=bool(fa[i]),
                                             fwd=fwd.iloc[i], day=pd.Timestamp(df["timestamp"].iloc[i]).floor("D")))
    d = pd.DataFrame(rows)
    dr = {k: np.nanmean(v) for k, v in drift.items()}
    d["ex"] = d["fwd"] - [dr[(a, b)] for a, b in zip(d.coin, d.H)]
    def summ(g):
        dd = g.groupby("day")["ex"].sum(); nd = len(dd)
        m = g["ex"].mean()
        se = dd.std(ddof=1) * np.sqrt(nd) / len(g) if nd > 1 else np.nan
        return pd.Series(dict(n=len(g), days=nd, mean_ex=m, t=m / se if se else np.nan,
                              corr_s_ex=g["s"].corr(g["ex"]) if len(g) > 3 else np.nan))
    d["sbin"] = pd.cut(d["s"], [-100, -2, -1, 0, 1, 2, 100])
    out = {}
    out["all_by_P_H_sbin"] = d.groupby(["P", "H", "sbin"]).apply(summ)
    out["fa_by_P_H_sign"] = d[d.fa].assign(up=d.s > 0).groupby(["P", "H", "up"]).apply(summ)
    out["up_ge1_by_P_H_fa"] = d[d.s >= 1].groupby(["P", "H", "fa"]).apply(summ)
    return out
