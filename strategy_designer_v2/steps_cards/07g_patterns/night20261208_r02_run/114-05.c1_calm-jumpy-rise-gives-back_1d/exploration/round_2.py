def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    def tt(x):
        x = pd.Series(x).dropna()
        if len(x) < 5: return pd.Series([len(x), np.nan, np.nan], index=["n", "mean", "t"])
        return pd.Series([len(x), x.mean(), x.mean() / (x.std(ddof=1) / np.sqrt(len(x)))], index=["n", "mean", "t"])
    out = {}
    # grids for several horizons
    for h in [3, 7]:
        rows = []
        for coin, wins in bars.items():
            for w, b in wins.items():
                b = b.reset_index(drop=True)
                c = b["close"].astype(float); r = c.pct_change(); n = len(b)
                vol60 = r.rolling(60).std()
                z1 = r / vol60.shift(1)
                ret5 = c / c.shift(5) - 1
                z5 = ret5 / (vol60.shift(1) * np.sqrt(5))
                rng = (b["high"] - b["low"]) / c
                clpos = (c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan)
                fwd = c.shift(-h) / c - 1
                ts = pd.to_datetime(b["timestamp"])
                for i in range(0, n, h):
                    if i + h >= n: break
                    rows.append(dict(coin=coin, w=w, z1=z1.iloc[i], z5=z5.iloc[i], clpos=clpos.iloc[i],
                                     wd=ts.iloc[i].dayofweek, fwd=fwd.iloc[i],
                                     reg=str(b["regime_trend"].iloc[i]) + " " + str(b["regime_agitation"].iloc[i])))
        d = pd.DataFrame(rows).dropna(subset=["fwd"])
        d["ex"] = d["fwd"] - d.groupby("coin")["fwd"].transform("mean")
        d["ex_s"] = d["ex"]
        # slope of excess on z5 and z1 by regime
        res = []
        for reg, s in list(d.groupby("reg")) + [("all", d)]:
            for var in ["z1", "z5", "clpos"]:
                ss = s.dropna(subset=[var])
                if len(ss) < 40: continue
                sl, ic, rr, p, se = stats.linregress(ss[var], ss["ex"])
                res.append(dict(reg=reg, var=var, n=len(ss), slope=sl, t=sl / se))
        out[f"h{h}: slopes of excess on z1/z5/closepos by regime"] = pd.DataFrame(res).pivot_table(index="reg", columns="var", values="t").round(2)
        if h == 3:
            out["h3: excess by weekday"] = d.groupby("wd")["ex"].apply(tt).unstack().round(4)
            dz = d.dropna(subset=["z5"]).copy()
            dz["q"] = pd.qcut(dz["z5"], 5, labels=False)
            out["h3: excess by z5 quintile"] = dz.groupby("q")["ex"].apply(tt).unstack().round(4)
    # daily: book's gain decomposition and weekday of next-day coin return
    rows = []
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            nxt = c.shift(-1) / c - 1
            pos = b["postRebalance_current_allocation"].astype(float)
            ts = pd.to_datetime(b["timestamp"])
            rows.append(pd.DataFrame(dict(coin=coin, w=w, nxt=nxt, pos=pos, wd=(ts + pd.Timedelta(days=1)).dt.dayofweek,
                                          fc=b["forecast"].astype(float), ag=b["regime_agitation"], tr=b["regime_trend"])))
    D = pd.concat(rows).dropna(subset=["nxt"])
    D["gain"] = D["pos"] * D["nxt"]
    mu = D.groupby("coin")["nxt"].transform("mean")
    D["timing"] = D["pos"] * (D["nxt"] - mu)
    D["drift"] = D["pos"] * mu
    act = D[D["pos"] != 0]
    out["position gain split (bps per coin-day in position)"] = pd.Series(dict(
        n=len(act), gain=act["gain"].mean() * 1e4, drift=act["drift"].mean() * 1e4, timing=act["timing"].mean() * 1e4,
        t_timing=act["timing"].mean() / (act["timing"].std() / np.sqrt(len(act))))).round(3)
    act = act.copy()
    act["fq"] = pd.qcut(act["fc"], 4, labels=False, duplicates="drop")
    out["in position: next-day coin excess by forecast quartile (bps)"] = act.groupby("fq").apply(
        lambda s: pd.Series(dict(n=len(s), fc=s["fc"].mean(), ex_bps=(s["nxt"] - s["nxt"].mean() * 0 - mu.loc[s.index].mean()).mean() * 1e4))).round(2)
    out["in position by trend regime (bps gain)"] = act.groupby("tr")["gain"].apply(lambda s: tt(s * 1e4)).unstack().round(3)
    out["next-day coin return by weekday, all bars (bps)"] = D.groupby("wd")["nxt"].apply(lambda s: tt(s * 1e4)).unstack().round(2)
    return out
