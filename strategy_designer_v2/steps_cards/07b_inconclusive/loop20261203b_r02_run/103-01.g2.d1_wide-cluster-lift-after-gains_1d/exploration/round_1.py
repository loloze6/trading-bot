import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True).copy()
            rng = (df["high"] - df["low"])
            df["ratio"] = rng.rolling(3).mean() / rng.rolling(20).mean() - 1
            df["ret20"] = df["close"] / df["close"].shift(20) - 1
            df["dayret"] = df["close"] / df["close"].shift(1) - 1
            df["ret3past"] = df["close"] / df["close"].shift(3) - 1
            for h in (1, 3, 5, 10):
                df[f"f{h}"] = df["close"].shift(-h) / df["close"] - 1
            df["pos"] = np.arange(len(df))
            df["coin"] = coin; df["win"] = w
            df["year"] = pd.to_datetime(df["timestamp"]).dt.year
            rows.append(df)
    a = pd.concat(rows, ignore_index=True)
    a["cc"] = (a["regime_trend"] == "choppy") & (a["regime_agitation"] == "calm")
    out = {}
    res = []
    for h in (1, 3, 5, 10):
        g = a[a["pos"] % h == 0].copy()
        drift = g.groupby("coin")[f"f{h}"].mean()
        g["ex"] = g[f"f{h}"] - g["coin"].map(drift)
        for label, m in [("cc_ret20pos", g["cc"] & (g["ret20"] > 0)),
                         ("cc_all", g["cc"]),
                         ("cc_ret20neg", g["cc"] & (g["ret20"] <= 0))]:
            s = g[m].dropna(subset=["ex", "ratio"])
            if len(s) < 10: continue
            lr = stats.linregress(s["ratio"], s["ex"])
            hi = s[s["ratio"] > 0]["ex"]; lo = s[s["ratio"] <= 0]["ex"]
            tt = stats.ttest_ind(hi, lo, equal_var=False)
            res.append(dict(h=h, sample=label, n=len(s), slope_t=lr.slope/lr.stderr,
                            corr=lr.rvalue, mean_ex_wide=hi.mean(), n_wide=len(hi),
                            mean_ex_narrow=lo.mean(), n_narrow=len(lo), t_wide_minus_narrow=tt.statistic))
    out["by_horizon_sample"] = pd.DataFrame(res)

    g = a[a["pos"] % 3 == 0].copy()
    drift = g.groupby("coin")["f3"].mean()
    g["ex"] = g["f3"] - g["coin"].map(drift)
    s = g[g["cc"] & (g["ret20"] > 0)].dropna(subset=["ex", "ratio"]).copy()
    def summ(x):
        if len(x) < 5: return pd.Series(dict(n=len(x)))
        lr = stats.linregress(x["ratio"], x["ex"]) if x["ratio"].nunique() > 1 else None
        return pd.Series(dict(n=len(x), mean_ex=x["ex"].mean(),
                              slope_t=(lr.slope/lr.stderr) if lr else np.nan,
                              mean_ex_wide=x.loc[x["ratio"] > 0, "ex"].mean(),
                              n_wide=(x["ratio"] > 0).sum()))
    out["by_coin"] = s.groupby("coin").apply(summ)
    out["by_year"] = s.groupby("year").apply(summ)
    out["by_window"] = s.groupby("win").apply(summ)
    s["q"] = pd.qcut(s["ratio"], 5, labels=False, duplicates="drop")
    out["by_ratio_quintile"] = s.groupby("q").agg(n=("ex", "size"), ratio=("ratio", "mean"),
                                                  mean_ex=("ex", "mean"), sd=("ex", "std"))
    s["daydir"] = np.where(s["ret3past"] > 0, "past3_up", "past3_down")
    out["wide_by_past3_dir"] = s[s["ratio"] > 0].groupby("daydir")["ex"].agg(["size", "mean", "std"])
    s["r20q"] = pd.qcut(s["ret20"], 3, labels=False)
    out["by_ret20_tercile"] = s.groupby("r20q").apply(summ)
    return out
