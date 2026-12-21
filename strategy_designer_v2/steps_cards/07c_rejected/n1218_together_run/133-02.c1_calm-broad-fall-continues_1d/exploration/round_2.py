def explore(data):
    import numpy as np, pandas as pd
    rows = []
    H = [5, 10]
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            n = len(b)
            r3 = c / c.shift(3) - 1
            oc = [k for k in b.columns if k.startswith("other_close_")]
            O = b[oc].astype(float)
            O3 = O / O.shift(3) - 1
            valid = O3.notna().sum(axis=1)
            share = (O3 < 0).sum(axis=1) / valid.replace(0, np.nan)
            d = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(n), "r3": r3, "share": share,
                              "nvalid": valid, "mkt3": O3.mean(axis=1),
                              "agit": b["regime_agitation"].values, "trend": b["regime_trend"].values,
                              "day": pd.to_datetime(b["timestamp"]).dt.floor("D").values,
                              "year": pd.to_datetime(b["timestamp"]).dt.year.values})
            for h in H:
                d[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    for h in H:
        g = D[D["pos"] % h == 0]
        D[f"u{h}"] = D[f"f{h}"] - D["coin"].map(g.groupby("coin")[f"f{h}"].mean())
    D = D.dropna(subset=["r3", "share"])

    def ct(sub, h):
        s = sub[sub["pos"] % h == 0].dropna(subset=[f"u{h}"])
        if len(s) < 5:
            return {"n": len(s), "days": s["day"].nunique(), "mean%": np.nan, "t_day": np.nan}
        m = s[f"u{h}"].mean()
        dev = (s[f"u{h}"] - m).groupby(s["day"]).sum()
        G = len(dev)
        se = np.sqrt((dev ** 2).sum() * G / max(G - 1, 1)) / len(s)
        return {"n": len(s), "days": G, "mean%": 100 * m, "t_day": m / se}

    out = {}
    calm = D[D["agit"] == "calm"]
    cbf = calm[(calm["r3"] < 0) & (calm["share"] > 0.5)]
    res = []
    for h in H:
        res.append({"grp": "calm broad fall all", "h": h, **ct(cbf, h)})
        for tr in ["falling", "choppy", "rising"]:
            res.append({"grp": f"calm broad fall {tr}", "h": h, **ct(cbf[cbf["trend"] == tr], h)})
        res.append({"grp": "calm broad fall share>=0.9", "h": h, **ct(cbf[cbf["share"] >= 0.9], h)})
        res.append({"grp": "calm broad fall share<0.9", "h": h, **ct(cbf[cbf["share"] < 0.9], h)})
        fl = cbf[cbf["trend"] == "falling"]
        res.append({"grp": "calm falling, share>=0.9", "h": h, **ct(fl[fl["share"] >= 0.9], h)})
        res.append({"grp": "calm falling, share<0.9", "h": h, **ct(fl[fl["share"] < 0.9], h)})
        # mirror: calm broad rise
        cbr = calm[(calm["r3"] > 0) & (calm["share"] < 0.5)]
        res.append({"grp": "calm broad rise all", "h": h, **ct(cbr, h)})
        res.append({"grp": "calm broad rise falling", "h": h, **ct(cbr[cbr["trend"] == "falling"], h)})
        # any coin, calm falling, regardless of broad: baseline
        res.append({"grp": "calm falling, any bar", "h": h, **ct(calm[calm["trend"] == "falling"], h)})
        res.append({"grp": "calm falling, coin r3<0 lone", "h": h,
                    **ct(calm[(calm["trend"] == "falling") & (calm["r3"] < 0) & (calm["share"] <= 0.5)], h)})
    out["clustered t, long-signed unusual"] = pd.DataFrame(res)
    s5 = cbf[cbf["pos"] % 5 == 0]
    out["calm broad fall 5d by window"] = s5.groupby("win")["u5"].agg(["count", "mean"])
    out["calm broad fall 5d by n other coins valid"] = s5.groupby(pd.cut(s5["nvalid"], [0, 3, 6, 11]))["u5"].agg(["count", "mean"])
    # graded by market 3d return size within calm broad fall
    s5 = s5.assign(mq=pd.qcut(s5["mkt3"], 3, labels=False))
    out["calm broad fall 5d by market 3d fall tercile"] = s5.groupby("mq")[["mkt3", "u5"]].mean().assign(n=s5.groupby("mq").size())
    return out
