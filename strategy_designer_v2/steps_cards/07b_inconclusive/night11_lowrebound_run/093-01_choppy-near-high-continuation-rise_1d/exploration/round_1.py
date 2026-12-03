import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        # drift per horizon
        for h in [1, 3, 5, 10, 20]:
            pass
        allw = []
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values
            n = len(df)
            col = "debug_info.components.dist_high.last_history_value"
            act = df[col].notna().values if col in df else np.zeros(n, bool)
            raw = 100*(df["close"]/df["close"].rolling(30, min_periods=30).max()-1)
            r1 = df["close"].pct_change()
            vol30 = r1.rolling(30).std()
            volpct = vol30.rolling(365, min_periods=60).apply(lambda x: (x <= x[-1]).mean(), raw=True)
            for h in [1, 3, 5, 10, 20]:
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, i=i, ts=df["timestamp"].iloc[i],
                                     ret=c[i+h]/c[i]-1, act=act[i], fc=df["forecast"].iloc[i],
                                     dist=raw.iloc[i], agit=volpct.iloc[i] > 0.5 if pd.notna(volpct.iloc[i]) else np.nan,
                                     year=pd.Timestamp(df["timestamp"].iloc[i]).year))
    R = pd.DataFrame(rows)
    R["drift"] = R.groupby(["coin", "h"])["ret"].transform("mean")
    R["ex"] = R["ret"] - R["drift"]
    A = R[R.act].copy()
    A["day"] = pd.to_datetime(A["ts"]).dt.floor("D")

    def slope_t(d):
        d = d.dropna(subset=["fc", "ex"])
        if len(d) < 20: return pd.Series(dict(n=len(d), slope=np.nan, t=np.nan))
        x = d["fc"] - d["fc"].mean(); y = d["ex"]
        b = (x*y).sum()/(x*x).sum()
        e = y - y.mean() - b*x
        s = (x*e).groupby(d["day"]).sum()
        se = np.sqrt((s**2).sum())/(x*x).sum()
        return pd.Series(dict(n=len(d), slope=b, t=b/se))

    out = {}
    out["by_horizon"] = A.groupby("h").apply(slope_t)
    A5 = A[A.h == 5].copy()
    A5["side"] = np.where(A5.fc > 0, "long", "short")
    A5["signed_ex"] = np.sign(A5.fc)*A5.ex
    out["by_side_h5"] = A5.groupby("side").agg(n=("ex", "size"), mean_ex=("ex", "mean"), mean_ret=("ret", "mean"),
        t_ex=("ex", lambda x: x.mean()/(x.std()/np.sqrt(len(x)))))
    A5["fq"] = pd.qcut(A5.fc, 5, labels=False, duplicates="drop")
    out["by_fc_quintile_h5"] = A5.groupby("fq").agg(n=("ex", "size"), fc=("fc", "mean"), dist=("dist", "mean"),
        mean_ex=("ex", "mean"), t=("ex", lambda x: x.mean()/(x.std()/np.sqrt(len(x)))))
    A5["dq"] = pd.qcut(A5.dist, 5, labels=False, duplicates="drop")
    out["by_rawdist_quintile_h5"] = A5.groupby("dq").agg(n=("ex", "size"), dist=("dist", "mean"),
        mean_ex=("ex", "mean"), t=("ex", lambda x: x.mean()/(x.std()/np.sqrt(len(x)))))
    out["by_coin_h5"] = A5.groupby("coin").apply(slope_t)
    out["by_year_h5"] = A5.groupby("year").apply(slope_t)
    out["by_agit_h5"] = A5.groupby("agit").apply(slope_t)
    # raw distance slope
    A5b = A5.copy(); A5b["fc"] = A5b["dist"]
    out["rawdist_slope_h5"] = slope_t(A5b)
    for h in [10, 20]:
        Ah = A[A.h == h].copy(); Ah["fc"] = Ah["dist"]
        out[f"rawdist_slope_h{h}"] = slope_t(Ah)
    return out
