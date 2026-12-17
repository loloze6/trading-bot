def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(b)
            r1 = pd.Series(c).pct_change().values
            rk = b["coin_rank"].values
            rkchg = pd.Series(rk).diff().values
            vol20 = pd.Series(r1).rolling(20).std().values
            for h in (1, 3, 5):
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, wn=int(w[1:]), h=h, day=str(b["timestamp"].iloc[i])[:10],
                                     fwd=c[i+h]/c[i]-1, r1=r1[i], r1z=r1[i]/vol20[i] if vol20[i] > 0 else np.nan,
                                     rk=rk[i], rkchg=rkchg[i],
                                     reg=str(b["regime_trend"].iloc[i]) + "_" + str(b["regime_agitation"].iloc[i]),
                                     tr=str(b["regime_trend"].iloc[i]), ag=str(b["regime_agitation"].iloc[i])))
    df = pd.DataFrame(rows)
    out = {}
    def tday(x):
        s = x.groupby("day")["ex"].sum()
        return s.mean() / s.std() * np.sqrt(len(s)) if len(s) > 2 else np.nan
    def grp(d, key):
        g = d.groupby(key)
        res = g["ex"].agg(["mean", "count"])
        res["t_day"] = g.apply(tday)
        res["ndays"] = g["day"].nunique()
        return res
    for h in (1, 3, 5):
        d = df[df.h == h].copy()
        d["ex"] = d["fwd"] - d.groupby("coin")["fwd"].transform("mean")
        d["half"] = np.where(d["wn"] <= 13, "early", "late")
        d["rkcq"] = pd.qcut(d["rkchg"], 10, labels=False, duplicates="drop")
        out[f"h{h} rank change decile"] = grp(d, "rkcq")
        d["r1zq"] = pd.qcut(d["r1z"], 10, labels=False, duplicates="drop")
        out[f"h{h} vol-scaled 1d return decile"] = grp(d, "r1zq")
        if h == 3:
            bot = d[d["rkcq"] == 0]
            out["h3 rank drop bottom decile by half"] = grp(bot, "half")
            out["h3 rank drop bottom decile by trend"] = grp(bot, "tr")
            out["h3 rank drop bottom decile by agitation"] = grp(bot, "ag")
            out["h3 rank drop bottom decile by coin"] = grp(bot, "coin")
            low = d[d["r1zq"] == 0]
            out["h3 big 1d fall decile by trend"] = grp(low, "tr")
            out["h3 big 1d fall decile by half"] = grp(low, "half")
        if h == 1:
            low = d[d["r1zq"] == 0]
            out["h1 big 1d fall decile by regime"] = grp(low, "reg")
            out["h1 big 1d fall decile by half"] = grp(low, "half")
    # book: daily returns around biggest gains/losses
    dd = []
    for coin, ws in data["days"].items():
        for w, x in ws.items():
            x = x.copy(); x["coin"] = coin; dd.append(x)
    dd = pd.concat(dd)
    out["book daily return describe"] = dd["book_return"].describe()
    q = dd["book_return"].quantile([0.01, 0.99])
    out["coin_return on book's worst 1% days"] = dd[dd["book_return"] <= q.iloc[0]]["coin_return"].describe()
    out["coin_return on book's best 1% days"] = dd[dd["book_return"] >= q.iloc[1]]["coin_return"].describe()
    return out
