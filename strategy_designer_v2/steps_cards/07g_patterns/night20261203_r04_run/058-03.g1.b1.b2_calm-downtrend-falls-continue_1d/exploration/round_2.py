def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [1,3,5,10]
    coin_mean = {}
    for c, ws in bars.items():
        for h in H:
            vals = []
            for w, b in ws.items():
                cl = b["close"].values
                for i in range(0, len(cl)-h, h):
                    vals.append(cl[i+h]/cl[i]-1)
            coin_mean[(c,h)] = np.mean(vals) if vals else np.nan
    rows = []
    for c, ws in bars.items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            cl = b["close"].astype(float); v = b["volume"].astype(float)
            hi = b["high"].astype(float); lo = b["low"].astype(float)
            f = pd.DataFrame(index=b.index)
            f["coin"] = c; f["win"] = w
            f["ts"] = pd.to_datetime(b["timestamp"])
            f["r1"] = cl.pct_change()
            f["r5"] = cl.pct_change(5); f["r20"] = cl.pct_change(20); f["r60"] = cl.pct_change(60)
            f["vr5"] = v.rolling(5).mean()/v.rolling(60).mean()
            f["vr1"] = v/v.rolling(30).mean()
            f["clv"] = (cl-lo)/(hi-lo)
            rng = (hi-lo)/cl
            f["rngr"] = rng/rng.rolling(30).mean()
            f["vol20"] = cl.pct_change().rolling(20).std()
            f["d20hi"] = cl/hi.rolling(20).max()-1
            f["d20lo"] = cl/lo.rolling(20).min()-1
            f["ma50"] = cl/cl.rolling(50).mean()-1
            fc = ((b["regime_trend"]=="falling")&(b["regime_agitation"]=="calm"))
            f["fc"] = fc.values
            grp = (fc!=fc.shift()).cumsum()
            f["age"] = fc.groupby(grp).cumcount().values
            f["wd"] = f["ts"].dt.weekday
            f["alloc"] = b["postRebalance_current_allocation"].astype(float)
            for h in H:
                fw = cl.shift(-h)/cl-1
                f[f"x{h}"] = fw - coin_mean[(c,h)]
                f[f"g{h}"] = (np.arange(len(b)) % h == 0)
            f["day"] = f["ts"].dt.floor("D")
            rows.append(f)
    A = pd.concat(rows, ignore_index=True)
    A = A[A.fc]
    out = {"n_fc_bars": len(A)}

    def clust_t(x, y, day):
        x = np.asarray(x, float); y = np.asarray(y, float)
        xm = x - x.mean()
        b1 = (xm*(y-y.mean())).sum()/(xm**2).sum()
        e = y - y.mean() - b1*xm
        s = pd.Series(xm*e).groupby(np.asarray(day)).sum()
        se = np.sqrt((s**2).sum())/(xm**2).sum()
        return b1/se

    feats = ["r1","r5","r20","r60","vr5","vr1","clv","rngr","vol20","d20hi","d20lo","ma50","age"]
    res = []
    for h in [3,5,10]:
        G = A[A[f"g{h}"]].dropna(subset=[f"x{h}"])
        for ft in feats:
            g = G.dropna(subset=[ft])
            if len(g) < 60: continue
            q = pd.qcut(g[ft].rank(method="first"), 3, labels=False)
            m = g.groupby(q)[f"x{h}"].mean()
            r = g[ft].rank()/len(g)-0.5
            res.append({"h":h,"feat":ft,"n":len(g),"days":g.day.nunique(),
                        "q_low%":m.iloc[0]*100,"q_mid%":m.iloc[1]*100,"q_hi%":m.iloc[2]*100,
                        "rank_t_day":clust_t(r, g[f"x{h}"], g.day)})
    out["feature_terciles"] = pd.DataFrame(res).round(3)
    for h in [3,5]:
        G = A[A[f"g{h}"]].dropna(subset=[f"x{h}","r5","vr5"]).copy()
        G = G[G.r5 < 0]
        G["deep"] = G.r5 < G.r5.median(); G["hv"] = G.vr5 > G.vr5.median()
        t = G.groupby(["deep","hv"])[f"x{h}"].agg(["mean","count","std"])
        t["t"] = t["mean"]/(t["std"]/np.sqrt(t["count"])); t["mean"] *= 100
        out[f"fall_vol_h{h}"] = t.round(3)
    G = A.dropna(subset=["x1"])
    t = G.groupby("wd")["x1"].agg(["mean","count","std"]); t["t"] = t["mean"]/(t["std"]/np.sqrt(t["count"])); t["mean"] *= 100
    out["weekday_x1"] = t.round(3)
    for h in [3,10]:
        G = A[A[f"g{h}"]].dropna(subset=[f"x{h}"])
        out[f"uncond_x{h}"] = f"mean {G[f'x{h}'].mean()*100:.3f}% n {len(G)} days {G.day.nunique()} t {G[f'x{h}'].mean()/G[f'x{h}'].std()*np.sqrt(len(G)):.2f}"
    G = A[A.g3].dropna(subset=["x3"])
    out["by_coin_x3"] = G.groupby("coin")["x3"].agg(["mean","count"]).round(4)
    out["by_win_x3"] = G.groupby("win")["x3"].agg(["mean","count"]).round(4)
    out["by_year_x3"] = G.groupby(G.ts.dt.year)["x3"].agg(["mean","count"]).round(4)
    # book: per window daily book return mean
    d = []
    for c, ws in data["days"].items():
        for w, t in ws.items():
            d.append(pd.DataFrame({"win": w, "br": t["book_return"].values, "cr": t["coin_return"].values}))
    D = pd.concat(d)
    out["book_by_win_bps"] = (D.groupby("win")[["br","cr"]].mean()*1e4).round(2)
    return out
