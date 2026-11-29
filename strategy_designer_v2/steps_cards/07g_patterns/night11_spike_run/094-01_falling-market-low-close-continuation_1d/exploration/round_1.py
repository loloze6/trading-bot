import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    H = 3
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; hi = b["high"].values; lo = b["low"].values; op = b["open"].values
            n = len(b)
            if n < 10: continue
            rng = hi - lo
            loc = np.where(rng > 0, (hi - c) / np.where(rng > 0, rng, 1), np.nan)  # 1 = close at low
            ret1 = np.r_[np.nan, c[1:] / c[:-1] - 1]
            ret5 = pd.Series(c).pct_change(5).values
            ret20 = pd.Series(c).pct_change(20).values
            vol20 = pd.Series(ret1).rolling(20).std().values
            fwd = np.full(n, np.nan)
            fwd[:n - H] = c[H:] / c[:n - H] - 1
            fwd1 = np.full(n, np.nan); fwd1[:n-1] = c[1:]/c[:-1]-1
            reg = b["regime"].astype(str).values
            ts = pd.to_datetime(b["timestamp"])
            for i in range(0, n, H):
                rows.append(dict(coin=coin, w=w, i=i, day=ts.iloc[i].normalize(), wd=ts.iloc[i].dayofweek,
                                 year=ts.iloc[i].year,
                                 loc=loc[i], ret1=ret1[i], ret5=ret5[i], ret20=ret20[i], z1=ret1[i]/vol20[i] if vol20[i]>0 else np.nan,
                                 vol20=vol20[i], fwd=fwd[i], fwd1=fwd1[i], falling=(reg[i] != "chop"), reg=reg[i],
                                 alloc=b["postRebalance_current_allocation"].iloc[i]))
    df = pd.DataFrame(rows).dropna(subset=["fwd"])
    drift = df.groupby("coin")["fwd"].mean()
    df["ufwd"] = df["fwd"] - df["coin"].map(drift)
    sd = df.groupby("coin")["fwd"].std()
    df["str"] = df["ufwd"] / df["coin"].map(sd)

    def summ(g):
        d = g.groupby("day")["ufwd"].sum()
        t = d.mean() / (d.std(ddof=1) / np.sqrt(len(d))) if len(d) > 2 else np.nan
        return pd.Series(dict(n=len(g), days=len(d), mean_u=g["ufwd"].mean(), strength=g["str"].mean(), t=t, raw=g["fwd"].mean()))

    out = {}
    out["regime_counts"] = df["reg"].value_counts()
    F = df[df.falling]; NF = df[~df.falling]
    out["all_by_falling"] = df.groupby("falling").apply(summ)
    for nm, sub in [("falling", F), ("notfalling", NF)]:
        s = sub.dropna(subset=["loc", "ret1"]).copy()
        s["dir"] = np.where(s.ret1 < 0, "down", "up")
        s["locq"] = pd.cut(s["loc"], [-0.01, 0.25, 0.5, 0.75, 1.01], labels=["hi_close", "q2", "q3", "low_close"])
        out[nm + "_dir_loc"] = s.groupby(["dir", "locq"]).apply(summ)
        s["zq"] = pd.qcut(s["z1"], 5, labels=False, duplicates="drop")
        out[nm + "_z1_quint"] = s.groupby("zq").apply(summ)
        s["r5q"] = pd.qcut(s["ret5"], 5, labels=False, duplicates="drop")
        out[nm + "_ret5_quint"] = s.groupby("r5q").apply(summ)
        s["r20q"] = pd.qcut(s["ret20"], 5, labels=False, duplicates="drop")
        out[nm + "_ret20_quint"] = s.groupby("r20q").apply(summ)
        s["vq"] = s.groupby("coin")["vol20"].transform(lambda x: pd.qcut(x, 3, labels=False, duplicates="drop"))
        out[nm + "_vol_terc"] = s.groupby("vq").apply(summ)
    out["falling_weekday"] = F.groupby("wd").apply(summ)
    out["falling_year"] = F.groupby("year").apply(summ)
    return out
