import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            ac = r.rolling(61, min_periods=61).apply(lambda x: np.corrcoef(x[:-1], x[1:])[0,1], raw=True)
            n = len(b)
            for h in (1, 2, 3, 5, 10):
                fwd = c.shift(-h) / c - 1
                for i in range(0, n, h):
                    if pd.isna(r.iloc[i]) or pd.isna(fwd.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, w=w, h=h, day=i, r=r.iloc[i], fwd=fwd.iloc[i],
                                     ac=ac.iloc[i], trend=b["regime_trend"].iloc[i],
                                     agit=b["regime_agitation"].iloc[i],
                                     yr=pd.Timestamp(b["timestamp"].iloc[i]).year))
    df = pd.DataFrame(rows)
    # drift per coin per h
    df["drift"] = df.groupby(["coin", "h"])["fwd"].transform("mean")
    df["cont"] = np.sign(df["r"]) * (df["fwd"] - df["drift"])  # continuation excess
    out = {}
    def summ(g):
        x = g["cont"]
        return pd.Series(dict(n=len(x), mean_bps=x.mean()*1e4,
                              t=x.mean()/(x.std()/np.sqrt(len(x))) if len(x) > 2 else np.nan))
    out["continuation_by_h_all"] = df.groupby("h").apply(summ)
    d = df.dropna(subset=["ac"]).copy()
    d["acsign"] = np.where(d["ac"] > 0, "ac+", "ac-")
    out["cont_by_h_acsign"] = d.groupby(["h", "acsign"]).apply(summ)
    d1 = d[d.h == 1].copy()
    d1["acq"] = pd.qcut(d1["ac"], 5, labels=False)
    out["h1_by_ac_quintile"] = d1.groupby("acq").apply(summ)
    d1["side"] = np.where(d1["r"] > 0, "after_up", "after_down")
    out["h1_acsign_side"] = d1.groupby(["acsign", "side"]).apply(summ)
    d1["rq"] = d1.groupby("coin")["r"].transform(lambda s: pd.qcut(s.abs(), 3, labels=False, duplicates="drop"))
    out["h1_acsign_absmove_tercile"] = d1.groupby(["acsign", "rq"]).apply(summ)
    out["h1_acsign_trend"] = d1.groupby(["acsign", "trend"]).apply(summ)
    out["h1_acsign_agit"] = d1.groupby(["acsign", "agit"]).apply(summ)
    out["h1_by_coin"] = d1.groupby(["coin", "acsign"]).apply(summ)
    out["h1_by_year"] = d1.groupby(["yr"]).apply(summ)
    # graded regression: cont on ac*|r|z
    d1["x"] = d1["ac"]
    sl = stats.linregress(d1["x"], d1["cont"])
    out["h1_reg_cont_on_ac"] = pd.Series(dict(slope=sl.slope, t=sl.slope/sl.stderr, n=len(d1)))
    # ac persistence: ac now vs ac 60 bars later? not available in short windows; use 20
    return out
