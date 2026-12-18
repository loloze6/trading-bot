def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            oc = [c for c in b.columns if c.startswith("other_close_")]
            lc = np.log(b["close"].astype(float))
            lo = np.log(b[oc].astype(float))
            n = len(b)
            gap = (lc - lc.shift(7)) - (lo - lo.shift(7)).mean(axis=1)
            z = (gap - gap.rolling(60, min_periods=20).mean()) / gap.rolling(60, min_periods=20).std()
            vol = (lc.diff().rolling(60, min_periods=20).std() * np.sqrt(7))
            fwd = (lc.shift(-7) - lc) - (lo.shift(-7) - lo).mean(axis=1)
            for p in range(0, n, 7):
                if p + 7 >= n: break
                if pd.isna(gap.iloc[p]) or pd.isna(fwd.iloc[p]): continue
                rows.append(dict(coin=coin, w=w, gap=gap.iloc[p], z=z.iloc[p], gv=gap.iloc[p] / vol.iloc[p] if vol.iloc[p] > 0 else np.nan,
                                 fc=b["forecast"].iloc[p], fwd=fwd.iloc[p],
                                 tr=b["regime_trend"].iloc[p], ag=b["regime_agitation"].iloc[p],
                                 day=str(b["timestamp"].iloc[p])[:10]))
    d = pd.DataFrame(rows)
    def summ(x, col):
        x = x.dropna(subset=[col])
        x = x.assign(v=x[col] * x["fwd"])
        dd = x.groupby("day")["v"].sum()
        t = dd.mean() / (dd.std(ddof=1) / np.sqrt(len(dd))) if len(dd) > 2 else np.nan
        return pd.Series(dict(n=len(x), days=len(dd), mean=x["v"].mean(), t_days=t))
    d["negz"] = -d["z"]; d["neggap"] = -d["gap"]; d["neggv"] = -d["gv"]
    out = {}
    ch = d[d.tr == "choppy"]
    out["choppy: weightings"] = pd.DataFrame({c: summ(ch, c) for c in ["fc", "negz", "neggap", "neggv"]}).T
    out["choppy by agitation, -z weighted"] = ch.groupby("ag").apply(lambda x: summ(x, "negz"))
    out["choppy by agitation, -gap/vol weighted"] = ch.groupby("ag").apply(lambda x: summ(x, "neggv"))
    out["all trends by agitation, -gap/vol"] = d[d.tr != "unknown"].groupby(["tr", "ag"]).apply(lambda x: summ(x, "neggv"))
    ch2 = ch.dropna(subset=["gv"]).copy()
    ch2["q"] = pd.qcut(ch2.gv.abs(), 4, labels=["q1", "q2", "q3", "q4"])
    ch2["fade"] = -np.sign(ch2.gap) * ch2.fwd
    out["choppy by |gap/vol| quartile"] = ch2.groupby("q").apply(lambda x: pd.Series(dict(n=len(x), mean_fade=x.fade.mean(), mean_abs_gv=x.gv.abs().mean())))
    out["choppy by window half"] = ch.assign(h=np.where(ch.w.str[1:].astype(int) <= 12, "w1-w12", "w13-w18")).groupby("h").apply(lambda x: summ(x, "neggap"))
    return out
