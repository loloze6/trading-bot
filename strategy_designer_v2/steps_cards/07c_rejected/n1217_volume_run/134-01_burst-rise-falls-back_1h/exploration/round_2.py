def explore(data):
    import numpy as np, pandas as pd
    H = [12, 24, 48]
    drift = {}
    rows = []
    for coin, wins in data["bars"].items():
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(list(c[idx + h] / c[idx] - 1))
            drift[(coin, h)] = (np.mean(rs), np.std(rs))
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values.astype(float)
            v = b["volume"].astype(float).values
            o = b["open"].values.astype(float)
            ts = pd.to_datetime(b["timestamp"])
            n = len(c)
            for h in H:
                for i in range(24, n - h, h):
                    vv = v[i-23:i+1]
                    tot = vv.sum()
                    if tot <= 0:
                        continue
                    order = np.argsort(vv)[::-1]
                    top2 = vv[order[:2]].sum() / tot
                    k = order[0]
                    bi = i - 23 + k
                    bret = c[bi] / o[bi] - 1
                    r24 = c[i] / c[i-24] - 1
                    ago = 23 - k
                    # share of the day's move made in the top-2 hours
                    mv2 = sum(np.log(c[i-23+j] / o[i-23+j]) for j in order[:2])
                    frac = mv2 / np.log(c[i] / c[i-24]) if r24 != 0 else np.nan
                    rows.append(dict(coin=coin, h=h, share=top2, r24=r24, bret=bret, ago=ago,
                                     frac=frac, fwd=c[i+h]/c[i]-1, day=ts.iloc[i].floor("D"),
                                     year=ts.iloc[i].year, hour=ts.iloc[i].hour,
                                     ag=b["regime_agitation"].iloc[i], trend=b["regime_trend"].iloc[i]))
    df = pd.DataFrame(rows)
    df["dr"] = [drift[(a, h)][0] for a, h in zip(df.coin, df.h)]
    df["sd"] = [drift[(a, h)][1] for a, h in zip(df.coin, df.h)]
    df["cont"] = np.sign(df.r24) * (df.fwd - df.dr)
    df["dirn"] = np.where(df.r24 > 0, "up", "down")
    df["burst_with"] = np.where(np.sign(df.bret) == np.sign(df.r24), "with", "against")
    df["agoq"] = pd.cut(df.ago, [-1, 2, 8, 23], labels=["0-2h", "3-8h", "9-23h"])
    df["hi"] = df.share >= df.share.quantile(0.75)

    def tcl(g):
        m = g["cont"].mean()
        d = g.groupby("day")["cont"].apply(lambda x: (x - m).sum())
        G = len(d)
        se = np.sqrt((d**2).sum() * G / (G - 1)) / len(g) if G > 1 else np.nan
        return pd.Series(dict(n=len(g), days=G, mean_cont_pct=100*m, t=m/se if se else np.nan))

    out = {}
    for h in [24, 48]:
        d = df[(df.h == h) & df.hi]
        out[f"h{h}_topQshare_dir_x_burstdir"] = d.groupby(["dirn", "burst_with"]).apply(tcl)
        out[f"h{h}_topQshare_dir_x_burstage"] = d.groupby(["dirn", "agoq"]).apply(tcl)
    d = df[df.h == 48]
    d = d[np.isfinite(d.frac)]
    d["fracq"] = pd.qcut(d.frac, 3, labels=["lowfrac", "mid", "highfrac"])
    out["h48_dir_x_frac_of_move_in_top2"] = d.groupby(["dirn", "fracq"]).apply(tcl)
    d2 = df[(df.h == 48)]
    out["h48_topQshare_by_agitation_dir"] = d2[d2.hi].groupby(["ag", "dirn"]).apply(tcl)
    out["h48_topQshare_by_year"] = d2[d2.hi].groupby(["year"]).apply(tcl)
    out["h12_topQshare_dir"] = df[(df.h == 12) & df.hi].groupby("dirn").apply(tcl)
    out["h12_lowQshare_dir"] = df[(df.h == 12) & (df.share <= df.share.quantile(0.25))].groupby("dirn").apply(tcl)
    return out
