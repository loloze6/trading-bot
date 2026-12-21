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
            sd = r.rolling(60, min_periods=30).std().shift(1)
            fwd = c.shift(-1) / c - 1
            fc = pd.to_numeric(b["forecast"], errors="coerce")
            for i in range(len(b)):
                if pd.isna(r.iloc[i]) or pd.isna(fwd.iloc[i]):
                    continue
                rows.append(dict(coin=coin, w=w, ts=pd.Timestamp(b["timestamp"].iloc[i]).floor("D"),
                                 r=r.iloc[i], z=r.iloc[i]/sd.iloc[i] if sd.iloc[i] > 0 else np.nan,
                                 fwd=fwd.iloc[i], ac=ac.iloc[i], fc=fc.iloc[i],
                                 trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i]))
    df = pd.DataFrame(rows)
    df["drift"] = df.groupby("coin")["fwd"].transform("mean")
    df["cont"] = np.sign(df["r"]) * (df["fwd"] - df["drift"])
    def summ(g, col="cont"):
        x = g[col].dropna()
        per_day = g.loc[x.index].groupby("ts")[col].sum()
        t = per_day.mean()/(per_day.std()/np.sqrt(len(per_day))) * 1 if len(per_day) > 2 else np.nan
        return pd.Series(dict(n=len(x), days=len(per_day), mean_bps=x.mean()*1e4, t_day=t))
    out = {}
    out["all_bars_by_trend"] = df.groupby("trend").apply(summ)
    out["all_bars_by_trend_agit"] = df.groupby(["trend", "agit"]).apply(summ)
    d = df.dropna(subset=["ac"]).copy()
    d["acsign"] = np.where(d["ac"] > 0, "ac+", "ac-")
    out["acsign_by_trend_agit"] = d.groupby(["acsign", "trend", "agit"]).apply(summ)
    d["acq"] = pd.qcut(d["ac"], 5, labels=False)
    out["acq_by_trend"] = d.groupby(["trend", "acq"]).apply(summ)
    # graded within ac+: cont on ac*|z|
    p = d[(d.ac > 0)].dropna(subset=["z"])
    p = p.assign(x=p["ac"]*p["z"].abs())
    sl = stats.linregress(p["x"], p["cont"])
    out["acpos_reg_cont_on_ac_absz"] = pd.Series(dict(slope=sl.slope, t=sl.slope/sl.stderr, n=len(p)))
    # full-sample (all bars) graded: signed ac*z vs fwd excess
    q = d.dropna(subset=["z"]).copy()
    q["x"] = q["ac"]*q["z"]
    q["ex"] = q["fwd"] - q["drift"]
    sl = stats.linregress(q["x"], q["ex"])
    out["reg_excess_on_ac_times_z"] = pd.Series(dict(slope=sl.slope, t=sl.slope/sl.stderr, n=len(q)))
    # top quintile ac by window
    top = d[d.acq == 4]
    out["top_ac_quintile_by_window"] = top.groupby("w").apply(summ)
    # backtest's own forecast: fade realized by forecast sign
    f = df[df.fc.fillna(0) != 0].copy()
    f["fade_ret"] = np.sign(f["fc"]) * (f["fwd"] - f["drift"])
    out["bt_forecast_fade_by_trend"] = f.groupby("trend").apply(lambda g: summ(g, "fade_ret"))
    out["bt_forecast_fade_by_agit"] = f.groupby("agit").apply(lambda g: summ(g, "fade_ret"))
    f["fq"] = pd.qcut(f["fc"].abs(), 4, labels=False, duplicates="drop")
    out["bt_forecast_fade_by_absfc_quartile"] = f.groupby("fq").apply(lambda g: summ(g, "fade_ret"))
    out["bt_forecast_fade_by_coin"] = f.groupby("coin").apply(lambda g: summ(g, "fade_ret"))
    return out
