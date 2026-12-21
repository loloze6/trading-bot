def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            oc = [k for k in b.columns if k.startswith("other_close_")]
            O = b[oc].astype(float)
            o3 = O / O.shift(3) - 1
            up = (o3 > 0).sum(axis=1); n = o3.notna().sum(axis=1)
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "year": pd.to_datetime(b["timestamp"]).dt.year,
                "r3": c / c.shift(3) - 1,
                "share_up": up / n.replace(0, np.nan), "nother": n,
                "mkt3": o3.mean(axis=1),
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "fc": b["forecast"].astype(float),
            })
            for h in [3, 5, 10]:
                df[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    for h in [3, 5, 10]:
        g = d[d.pos % h == 0]
        drift = g.groupby("coin")[f"f{h}"].mean()
        d[f"u{h}"] = d[f"f{h}"] - d.coin.map(drift)
    def tst(s, h):
        s = s[s.pos % h == 0].dropna(subset=[f"u{h}"])
        if len(s) < 8: return [len(s), np.nan, np.nan]
        m = s[f"u{h}"].mean()
        dev = (s[f"u{h}"] - m).groupby(s.day).sum()
        se = np.sqrt((dev ** 2).sum()) / len(s)
        return [len(s), round(m * 100, 3), round(m / se, 2) if se > 0 else np.nan]
    out = {}
    ch = d[(d.trend == "choppy") & (d.r3 > 0)]
    ch = ch.assign(sb=pd.cut(ch.share_up, [0.5, 0.65, 0.8, 0.95, 1.0]))
    res = []
    for sb, s in ch.groupby("sb", observed=True):
        for h in [3, 5, 10]:
            res.append([str(sb), h] + tst(s, h))
    out["choppy own-up, share_up bins (long dir unusual %)"] = pd.DataFrame(res, columns=["share", "h", "n", "mean%", "t"])
    br = ch[ch.share_up > 0.8]
    res = []
    for k, s in br.groupby("agit"):
        for h in [3, 5]: res.append(["agit", k, h] + tst(s, h))
    for k, s in br.groupby("year"):
        res.append(["year", k, 5] + tst(s, 5))
    for k, s in br.groupby("coin"):
        res.append(["coin", k, 5] + tst(s, 5))
    out["choppy own-up share>.8 splits"] = pd.DataFrame(res, columns=["by", "k", "h", "n", "mean%", "t"])
    # the strategy's forecast on those bars
    a = ch.copy()
    a["fcq"] = np.where(a.fc <= -2, "fc<=-2", np.where(a.fc < 0, "fc in (-2,0)", "fc 0"))
    res = []
    for (sb, fq), s in a.groupby(["sb", "fcq"], observed=True):
        res.append([str(sb), fq] + tst(s, 5))
    out["share bin x forecast state, h5"] = pd.DataFrame(res, columns=["share", "fc", "n", "mean%", "t"])
    # graded: own 3d rise size within broad
    br2 = br.assign(rq=pd.qcut(br.r3, 3, labels=["small", "mid", "big"]))
    res = []
    for k, s in br2.groupby("rq", observed=True):
        for h in [3, 5]: res.append([k, h] + tst(s, h))
    out["share>.8: by own 3d rise tercile"] = pd.DataFrame(res, columns=["r3", "h", "n", "mean%", "t"])
    # mirror: broad falls (share_up<.2, own down) in choppy
    bf = d[(d.trend == "choppy") & (d.r3 < 0) & (d.share_up < 0.2)]
    res = []
    for h in [3, 5, 10]: res.append([h] + tst(bf, h))
    out["choppy broad fall own down"] = pd.DataFrame(res, columns=["h", "n", "mean%", "t"])
    out["share of choppy own-up bars with share>.8 and fc<=-2"] = float(((br.fc <= -2).mean()))
    return out
