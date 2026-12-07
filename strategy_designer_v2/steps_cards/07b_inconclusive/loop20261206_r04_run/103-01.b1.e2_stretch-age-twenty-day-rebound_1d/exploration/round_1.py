import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            fa = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).values
            age = np.zeros(len(b)); run = 0
            for i in range(len(b)):
                run = run + 1 if fa[i] else 0
                age[i] = run
            fc = b["forecast"].astype(float).values
            # drawdown from 60-day high inside window (depth proxy)
            hi = pd.Series(c).rolling(60, min_periods=20).max().values
            depth = c / hi - 1
            r20past = pd.Series(c).pct_change(20).values
            for h in (5, 10, 20):
                for i in range(0, len(b) - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, i=i, ts=b["timestamp"].iloc[i],
                                     fa=fa[i], age=age[i], fc=fc[i],
                                     ret=c[i + h] / c[i] - 1, depth=depth[i], past20=r20past[i]))
    df = pd.DataFrame(rows)
    df["year"] = pd.to_datetime(df["ts"]).dt.year
    # drift per coin per horizon over all windows
    df["drift"] = df.groupby(["coin", "h"])["ret"].transform("mean")
    df["ex"] = df["ret"] - df["drift"]
    out = {}
    s = df[df.fa]
    s = s.assign(ageb=pd.cut(s.age, [0, 20, 40, 60, 90, 400]))
    out["by_age_bucket_h"] = s.groupby(["h", "ageb"]).agg(n=("ex", "size"), mean_ex=("ex", "mean"),
                                                         mean_ret=("ret", "mean")).round(4)
    res = []
    for h in (5, 10, 20):
        t = s[s.h == h]
        sl = stats.linregress(t.age, t.ex)
        sd = t.dropna(subset=["depth"])
        sl2 = stats.linregress(sd.depth, sd.ex) if len(sd) > 5 else None
        sp = t.dropna(subset=["past20"])
        sl3 = stats.linregress(sp.past20, sp.ex) if len(sp) > 5 else None
        res.append(dict(h=h, n=len(t), mean_ex=t.ex.mean(),
                        t_mean=t.ex.mean() / (t.ex.std() / np.sqrt(len(t))),
                        age_slope_t=sl.slope / sl.stderr,
                        depth60_slope_t=(sl2.slope / sl2.stderr) if sl2 else np.nan,
                        past20_slope_t=(sl3.slope / sl3.stderr) if sl3 else np.nan))
    out["slopes_by_h"] = pd.DataFrame(res).round(4)
    t = s[s.h == 20]
    out["h20_by_coin"] = t.groupby("coin").agg(n=("ex", "size"), mean_ex=("ex", "mean"),
                                               corr_age=("ex", lambda x: np.corrcoef(t.loc[x.index, "age"], x)[0, 1] if len(x) > 2 else np.nan)).round(4)
    out["h20_by_year"] = t.groupby("year").agg(n=("ex", "size"), mean_ex=("ex", "mean"), mean_age=("age", "mean")).round(4)
    t10 = s[s.h == 10]
    out["h10_by_year"] = t10.groupby("year").agg(n=("ex", "size"), mean_ex=("ex", "mean"), mean_age=("age", "mean")).round(4)
    out["age_dist_h20"] = t.age.describe().round(1)
    # depth buckets at h10
    t10 = t10.dropna(subset=["depth"]).assign(db=lambda x: pd.qcut(x.depth, 4, duplicates="drop"))
    out["h10_by_depth60"] = t10.groupby("db").agg(n=("ex", "size"), mean_ex=("ex", "mean")).round(4)
    return out
