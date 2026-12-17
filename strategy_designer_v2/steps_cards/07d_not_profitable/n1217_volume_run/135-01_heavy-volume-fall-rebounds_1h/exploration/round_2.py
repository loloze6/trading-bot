def explore(data):
    import numpy as np, pandas as pd
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r24 = c / c.shift(24) - 1
            usual = r24.abs().rolling(720).mean()
            hv = b["volume"].rolling(24).mean()
            pv = b["volume"].shift(24).rolling(720).mean()
            fz = -r24 / usual
            vr = hv / pv
            cv = c.values
            for H in (24, 48, 96, 144):
                for i in range(0, len(b) - H, H):
                    rows.append(dict(coin=coin, win=w, H=H, ts=b["timestamp"].iloc[i], fwd=cv[i + H] / cv[i] - 1,
                                     fc=b["forecast"].iloc[i], fz=fz.iloc[i], vr=vr.iloc[i],
                                     tr=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i]))
    g = pd.DataFrame(rows)
    g["drift"] = g.groupby(["coin", "H"])["fwd"].transform("mean")
    g["sd"] = g.groupby(["coin", "H"])["fwd"].transform("std")
    g["ab"] = g["fwd"] - g["drift"]
    g["day"] = pd.to_datetime(g["ts"]).dt.floor("D")

    def summ(sub):
        if len(sub) < 5:
            return pd.Series(dict(n=len(sub)))
        d = sub.groupby("day")["ab"].sum(); nd = len(d)
        t = sub["ab"].mean() / (d.std(ddof=1) * np.sqrt(nd) / len(sub)) if nd > 2 else np.nan
        return pd.Series(dict(n=len(sub), days=nd, total=sub["fwd"].mean(), unusual=sub["ab"].mean(),
                              strength=(sub["ab"] / sub["sd"]).mean(), t=t))

    pos = g[g.fc > 0].copy()
    pos["band"] = pd.cut(pos["fc"], [0, 5, 10, 15, 19.99, 20.01], labels=["0-5", "5-10", "10-15", "15-20", "=20"])
    out["by fc band and horizon"] = pos.groupby(["H", "band"]).apply(summ)
    p48 = pos[pos.H == 48].copy()
    p48["fzq"] = pd.qcut(p48["fz"].rank(method="first"), 3, labels=["fz_lo", "fz_mid", "fz_hi"])
    p48["vrq"] = pd.qcut(p48["vr"].rank(method="first"), 3, labels=["vr_lo", "vr_mid", "vr_hi"])
    out["fall size x volume tercile (48h)"] = p48.groupby(["fzq", "vrq"]).apply(summ)
    top = pos[(pos.fc >= 15)]
    out["fc>=15 by horizon x agitation"] = top.groupby(["H", "ag"]).apply(summ)
    z = g[g.fc == 0]
    out["fc==0 by horizon x agitation"] = z.groupby(["H", "ag"]).apply(summ)
    out["fc>=15 by year (96h)"] = top[top.H == 96].groupby(pd.to_datetime(top[top.H == 96].ts).dt.year).apply(summ)
    out["fc>=15 by trend (96h)"] = top[top.H == 96].groupby("tr").apply(summ)
    return out
