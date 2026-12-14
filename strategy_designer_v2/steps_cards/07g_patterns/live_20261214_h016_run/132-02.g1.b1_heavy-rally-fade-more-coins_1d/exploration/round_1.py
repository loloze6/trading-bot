def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b))})
            df["ts"] = pd.to_datetime(b["timestamp"])
            df["day"] = df["ts"].dt.floor("D")
            df["r1"] = r
            sd = r.rolling(20).std()
            df["z"] = r / sd.shift(1)
            v = b["volume"].astype(float)
            df["vr"] = v / v.shift(1).rolling(20).mean()
            rng = (b["high"] - b["low"]).astype(float)
            df["cl"] = ((c - b["low"]) / rng.replace(0, np.nan))
            df["z5"] = (c / c.shift(5) - 1) / (sd.shift(1) * np.sqrt(5))
            df["rngz"] = (rng / c) / (r.abs().rolling(20).mean().shift(1))
            for h in (1, 2, 3, 5):
                df[f"f{h}"] = c.shift(-h) / c - 1
            df["ca"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            df["alloc"] = b["postRebalance_current_allocation"].astype(float)
            df["wd"] = df["ts"].dt.weekday
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    # coin drift per horizon on grid
    drift = {}
    for h in (1, 2, 3, 5):
        g = d[d["pos"] % h == 0]
        drift[h] = g.groupby("coin")[f"f{h}"].mean()
    def meas(mask, h):
        x = d[mask & d[f"f{h}"].notna()].copy()
        if len(x) == 0:
            return [0, 0, np.nan, np.nan]
        x["cell"] = x["pos"] // h
        x = x.drop_duplicates(["coin", "win", "cell"])
        x["ex"] = -(x[f"f{h}"] - x["coin"].map(drift[h]))
        s = x.groupby("day")["ex"].sum()
        nd = len(s)
        m = x["ex"].mean()
        se = s.std(ddof=1) * np.sqrt(nd) / len(x) if nd > 1 else np.nan
        return [len(x), nd, m, m / se if se else np.nan]
    ca = d["ca"]
    out = {}
    out["ca_coin_days"] = d[ca].groupby("coin").size()
    # z buckets
    bins = [-99, -2, -1, 0, 1, 2, 99]
    zb = pd.cut(d["z"], bins)
    res = []
    for lab in zb.cat.categories:
        for h in (1, 3, 5):
            n, nd, m, t = meas(ca & (zb == lab), h)
            res.append([str(lab), h, n, nd, m, t])
    out["ca_zbucket_shortex"] = pd.DataFrame(res, columns=["z", "h", "n", "days", "mean", "t"])
    # rally z>=2 by vr terciles
    res = []
    rally = ca & (d["z"] >= 2)
    q = d.loc[rally, "vr"].quantile([1/3, 2/3]).values
    for nm, mk in [("lo", d["vr"] < q[0]), ("mid", (d["vr"] >= q[0]) & (d["vr"] < q[1])), ("hi", d["vr"] >= q[1])]:
        for h in (1, 2, 3, 5):
            res.append([nm, h] + meas(rally & mk, h))
    out["rally_vr_tercile"] = pd.DataFrame(res, columns=["vr", "h", "n", "days", "mean", "t"])
    # up days z>=1 by close location
    res = []
    up = ca & (d["z"] >= 1)
    for nm, mk in [("cl<0.5", d["cl"] < 0.5), ("cl0.5-0.8", (d["cl"] >= 0.5) & (d["cl"] < 0.8)), ("cl>=0.8", d["cl"] >= 0.8)]:
        for h in (1, 3, 5):
            res.append([nm, h] + meas(up & mk, h))
    out["up_by_closeloc"] = pd.DataFrame(res, columns=["cl", "h", "n", "days", "mean", "t"])
    # 5-day stretch
    res = []
    zb5 = pd.cut(d["z5"], [-99, -1.5, -0.5, 0.5, 1.5, 99])
    for lab in zb5.cat.categories:
        for h in (1, 3, 5):
            res.append([str(lab), h] + meas(ca & (zb5 == lab), h))
    out["ca_z5_shortex"] = pd.DataFrame(res, columns=["z5", "h", "n", "days", "mean", "t"])
    # all CA days, volume ratio quintile, any day
    res = []
    vq = pd.qcut(d.loc[ca, "vr"], 4, labels=False)
    for k in range(4):
        idx = vq[vq == k].index
        mk = d.index.isin(idx)
        for h in (1, 3):
            res.append([k, h] + meas(pd.Series(mk, index=d.index), h))
    out["ca_vr_quartile"] = pd.DataFrame(res, columns=["vrq", "h", "n", "days", "mean", "t"])
    # range width up days
    res = []
    for nm, mk in [("wide", d["rngz"] >= 2), ("normal", d["rngz"] < 2)]:
        for h in (1, 3):
            res.append([nm, h] + meas(ca & (d["r1"] > 0) & mk, h))
    out["ca_up_by_rangewidth"] = pd.DataFrame(res, columns=["rng", "h", "n", "days", "mean", "t"])
    # weekday
    res = []
    for k in range(7):
        res.append([k] + meas(ca & (d["wd"] == k), 1))
    out["ca_weekday_shortex"] = pd.DataFrame(res, columns=["wd", "n", "days", "mean", "t"])
    out["all_ca"] = pd.Series(meas(ca, 1), index=["n", "days", "mean", "t"])
    return out
