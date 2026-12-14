import numpy as np
import pandas as pd
from scipy import stats

def explore(data):
    H = [1, 2, 3, 5, 10]
    rows = []
    drift = {}
    usual = {}
    # coin drift / usual move per horizon over non-overlapping grids
    for coin, wins in data["bars"].items():
        for h in H:
            vals = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                vals.extend(list(c[idx + h] / c[idx] - 1))
            drift[(coin, h)] = np.mean(vals) if vals else np.nan
            usual[(coin, h)] = np.std(vals, ddof=1) if len(vals) > 1 else np.nan
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r1 = c.pct_change()
            sd = r1.rolling(20).std()
            z = r1 / sd
            vr = b["volume"] / b["volume"].rolling(20).mean()
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            cl = (b["close"] - b["low"]) / rng
            ret20 = c / c.shift(20) - 1
            reg = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            for i in range(len(b)):
                if not reg.iloc[i] or not (z.iloc[i] >= 2):
                    continue
                d = dict(coin=coin, win=w, i=i, z=z.iloc[i], vr=vr.iloc[i], cl=cl.iloc[i],
                         ret20=ret20.iloc[i], year=pd.Timestamp(b["timestamp"].iloc[i]).year,
                         day=pd.Timestamp(b["timestamp"].iloc[i]).normalize(),
                         held=b["postRebalance_current_allocation"].iloc[i])
                for h in H:
                    if i + h < len(b):
                        tot = c.iloc[i + h] / c.iloc[i] - 1
                        d[f"ex{h}"] = -(tot - drift[(coin, h)])
                        d[f"tot{h}"] = -tot
                        d[f"st{h}"] = d[f"ex{h}"] / usual[(coin, h)]
                rows.append(d)
    df = pd.DataFrame(rows)
    out = {}
    out["n cases, days"] = f"{len(df)} cases, {df['day'].nunique()} days"
    def summ(g, h=5):
        x = g[f"ex{h}"].dropna()
        if len(x) < 2:
            return pd.Series({"n": len(x), "mean": x.mean() if len(x) else np.nan, "t": np.nan, "hit": np.nan})
        return pd.Series({"n": len(x), "mean": x.mean(), "t": x.mean() / (x.std(ddof=1) / np.sqrt(len(x))),
                          "hit": (x > 0).mean()})
    hz = []
    for h in H:
        x = df[f"ex{h}"].dropna(); s = df[f"st{h}"].dropna()
        hz.append(dict(h=h, n=len(x), mean_ex=x.mean(), t=x.mean() / (x.std(ddof=1) / np.sqrt(len(x))),
                       median=x.median(), hit=(x > 0).mean(), strength=s.mean(), mean_tot=df[f"tot{h}"].mean()))
    out["by horizon (short-signed excess)"] = pd.DataFrame(hz)
    out["by coin h5"] = df.groupby("coin").apply(summ)
    out["by year h5"] = df.groupby("year").apply(summ)
    df["vr_t"] = pd.qcut(df["vr"], 3, labels=["light", "mid", "heavy"])
    df["z_t"] = pd.qcut(df["z"], 3, labels=["z_low", "z_mid", "z_high"])
    df["cl_t"] = pd.qcut(df["cl"], 3, labels=["cl_low", "cl_mid", "cl_high"])
    df["r20_t"] = pd.qcut(df["ret20"], 3, labels=["r20_low", "r20_mid", "r20_high"])
    for col in ["vr_t", "z_t", "cl_t", "r20_t"]:
        tab = {}
        for h in [1, 3, 5, 10]:
            tab[f"h{h}"] = df.groupby(col)[f"ex{h}"].mean()
        tab["n"] = df.groupby(col)["ex5"].count()
        tab["t5"] = df.groupby(col).apply(lambda g: summ(g)["t"])
        out[f"by {col}"] = pd.DataFrame(tab)
    out["spearman vr vs ex5"] = str(stats.spearmanr(df["vr"], df["ex5"], nan_policy="omit"))
    out["spearman z vs ex5"] = str(stats.spearmanr(df["z"], df["ex5"], nan_policy="omit"))
    out["spearman z*vr vs ex5"] = str(stats.spearmanr(df["z"] * df["vr"], df["ex5"], nan_policy="omit"))
    out["spearman cl vs ex5"] = str(stats.spearmanr(df["cl"], df["ex5"], nan_policy="omit"))
    out["spearman ret20 vs ex5"] = str(stats.spearmanr(df["ret20"], df["ex5"], nan_policy="omit"))
    out["share of cases with a position"] = float((df["held"] < 0).mean())
    out["ex5 quantiles"] = df["ex5"].quantile([0.05, 0.25, 0.5, 0.75, 0.95])
    return out
