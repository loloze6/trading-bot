import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            # days since lowest close of past 30 days (0 = today is the low), within window
            dsl = np.full(len(c), np.nan)
            for i in range(len(c)):
                if i >= 29:
                    seg = c.iloc[i-29:i+1].values
                    j = np.where(seg == seg.min())[0][-1]
                    dsl[i] = 29 - j
            raw = b.get("debug_info.components.low_recency.last_history_value")
            ret20 = c / c.shift(20) - 1
            low30 = c.rolling(30).min()
            above_low = c / low30 - 1
            for h in (1, 3, 5, 10):
                fwd = c.shift(-h) / c - 1
                for i in range(0, len(c), h):
                    rows.append(dict(coin=coin, w=w, i=i, h=h, year=pd.Timestamp(b["timestamp"].iloc[i]).year,
                                     fwd=fwd.iloc[i], dsl=dsl[i],
                                     raw=(raw.iloc[i] if raw is not None else np.nan),
                                     reg=(b["regime_trend"].iloc[i] == "falling") and (b["regime_agitation"].iloc[i] == "agitated"),
                                     ret20=ret20.iloc[i], abovelow=above_low.iloc[i]))
    df = pd.DataFrame(rows).dropna(subset=["fwd"])
    # coin mean per horizon (all windows)
    df["drift"] = df.groupby(["coin", "h"])["fwd"].transform("mean")
    df["ex"] = df["fwd"] - df["drift"]
    R = df[df.reg].copy()
    out = {}
    out["n regime by h"] = R.groupby("h").size()
    out["raw vs dsl corr (h5)"] = float(R[R.h == 5][["raw", "dsl"]].corr().iloc[0, 1]) if R[R.h == 5]["raw"].notna().sum() > 5 else "na"
    def bucket(x):
        return pd.cut(x, [-1, 0, 2, 5, 10, 20, 29], labels=["0", "1-2", "3-5", "6-10", "11-20", "21-29"])
    R["b"] = bucket(R["dsl"])
    tab = R.groupby(["h", "b"], observed=True)["ex"].agg(["count", "mean", lambda s: s.mean() / (s.std() / np.sqrt(len(s))) if len(s) > 2 else np.nan])
    tab.columns = ["n", "mean_ex", "t"]
    out["excess by days-since-low bucket and horizon"] = tab
    R5 = R[R.h == 5].dropna(subset=["dsl"]).copy()
    R5["fresh"] = R5["dsl"] <= R5["dsl"].quantile(1 / 3)
    R5["old"] = R5["dsl"] >= R5["dsl"].quantile(2 / 3)
    def ft(g):
        a = g[g.fresh]["ex"]; o = g[g.old]["ex"]
        t = stats.ttest_ind(a, o, equal_var=False).statistic if len(a) > 2 and len(o) > 2 else np.nan
        return pd.Series(dict(n=len(g), nf=len(a), no=len(o), fresh=a.mean(), old=o.mean(), diff=a.mean() - o.mean(), t=t))
    out["fresh-old by coin h5"] = R5.groupby("coin").apply(ft)
    out["fresh-old by year h5"] = R5.groupby("year").apply(ft)
    for h in (1, 3, 10):
        Rh = R[R.h == h].dropna(subset=["dsl"]).copy()
        Rh["fresh"] = Rh["dsl"] <= Rh["dsl"].quantile(1 / 3)
        Rh["old"] = Rh["dsl"] >= Rh["dsl"].quantile(2 / 3)
        out[f"fresh-old h{h}"] = ft(Rh)
    out["fresh-old h5 all"] = ft(R5)
    out["spearman dsl vs ex by h"] = R.dropna(subset=["dsl"]).groupby("h").apply(lambda g: pd.Series(stats.spearmanr(g["dsl"], g["ex"]), index=["rho", "p"]))
    # competing graders at h5
    out["spearman ret20/abovelow vs ex h5"] = pd.Series({
        "ret20": stats.spearmanr(R5["ret20"], R5["ex"], nan_policy="omit")[0],
        "abovelow": stats.spearmanr(R5["abovelow"], R5["ex"], nan_policy="omit")[0],
        "dsl": stats.spearmanr(R5["dsl"], R5["ex"])[0]})
    # fresh third split by depth of 20-day fall
    F = R5[R5.fresh].copy()
    F["deep"] = F["ret20"] <= F["ret20"].median()
    out["fresh third by 20d fall half"] = F.groupby("deep")["ex"].agg(["count", "mean", "std"])
    out["raw total fwd h5 by bucket"] = R5.groupby(bucket(R5["dsl"]), observed=True)["fwd"].agg(["count", "mean"])
    return out
