def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.copy()
            b["ts"] = pd.to_datetime(b["timestamp"], utc=True)
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(b)
            r4 = pd.Series(c).pct_change(4)
            scale = r4.abs().rolling(720, min_periods=200).mean()
            fwd = pd.Series(c).shift(-24) / pd.Series(c) - 1
            r24p = pd.Series(c).pct_change(24)
            r72p = pd.Series(c).pct_change(72)
            hr = b["ts"].dt.hour  # bar start; close at hour+1
            closeh = (hr + 1) % 24
            m = (closeh == 3)
            for i in np.where(m)[0]:
                if i + 24 >= n or np.isnan(scale.iloc[i]) or np.isnan(r4.iloc[i]):
                    continue
                rows.append(dict(coin=coin, w=w, day=b["ts"].iloc[i].floor("D"),
                                 year=b["ts"].iloc[i].year,
                                 trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i],
                                 z=r4.iloc[i] / scale.iloc[i], fwd=fwd.iloc[i],
                                 prev20=(r24p.iloc[i - 4] if i >= 28 else np.nan),
                                 r72=r72p.iloc[i] if i >= 72 else np.nan,
                                 pos=b["postRebalance_current_allocation"].iloc[i]))
    d = pd.DataFrame(rows)
    # drift per coin over all windows (24-bar grid approx with these daily cases)
    drift = d.groupby("coin")["fwd"].transform("mean")
    d["ex"] = d["fwd"] - drift
    d["sg"] = -np.sign(d["z"]) * d["fwd"]
    d["sgx"] = -np.sign(d["z"]) * d["ex"]
    d["az"] = d["z"].abs()
    out = {}
    def summ(g):
        dd = g.groupby("day")["sg"].sum()
        t = g["sg"].mean() / (dd.std(ddof=1) * np.sqrt(len(dd)) / len(g)) if len(dd) > 2 else np.nan
        return pd.Series(dict(n=len(g), days=len(dd), total=g["sg"].mean(), unusual=g["sgx"].mean(), t=t))
    ch = d[d.trend == "choppy"].copy()
    ch["azq"] = pd.qcut(ch["az"], 5, labels=False)
    out["choppy by |z| quintile"] = ch.groupby("azq").apply(summ)
    out["choppy |z| quintile edges"] = ch.groupby("azq")["az"].agg(["min", "max"])
    ch["side"] = np.where(ch["z"] < 0, "long_after_fall", "short_after_rise")
    out["choppy by side"] = ch.groupby("side").apply(summ)
    out["choppy top2 quintiles by side"] = ch[ch.azq >= 3].groupby("side").apply(summ)
    out["choppy by agitation"] = ch.groupby("agit").apply(summ)
    out["choppy top2q by agitation"] = ch[ch.azq >= 3].groupby("agit").apply(summ)
    out["choppy by year"] = ch.groupby("year").apply(summ)
    out["all trends by trend"] = d.groupby("trend").apply(summ)
    d["azq"] = pd.qcut(d["az"], 5, labels=False)
    out["all trends top2q by trend"] = d[d.azq >= 3].groupby("trend").apply(summ)
    # book turnover
    tc = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            ch_ = (b["postRebalance_current_allocation"] - b["previous_allocation"]).abs()
            hr = (pd.to_datetime(b["timestamp"], utc=True).dt.hour + 1) % 24
            tc.append(pd.DataFrame({"chg": ch_, "h": hr, "act": b["postRebalance_current_allocation"].abs() > 0}))
    tc = pd.concat(tc)
    out["turnover by close hour (sum abs alloc change)"] = tc.groupby("h")["chg"].sum().round(2)
    out["mean |position| while active"] = float(tc.loc[tc.act, "chg"].count())
    tr = pd.concat([t for wins in data["trades"].values() for t in wins.values()])
    out["trades: n, mean dur h, mean pnl%, mean net%"] = pd.Series(dict(
        n=len(tr), dur=tr["duration_minutes"].mean() / 60,
        pnl=tr["profit_loss_percent"].mean(), net=tr["net_profit_loss_percent"].mean()))
    return out
