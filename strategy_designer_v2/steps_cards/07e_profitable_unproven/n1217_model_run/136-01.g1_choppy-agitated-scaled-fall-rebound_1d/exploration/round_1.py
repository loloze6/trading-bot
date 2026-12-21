def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    allmean = {}
    for coin, ws in bars.items():
        rr = []
        for w, b in ws.items():
            c = b["close"].values
            r = pd.Series(c).pct_change().shift(-1).values
            rr.append(r[~np.isnan(r)])
            for i in range(len(b)):
                f = {}
                for h in (1, 2, 3, 5):
                    f[h] = c[i+h]/c[i]-1 if i+h < len(b) else np.nan
                rng = b["high"].iat[i]-b["low"].iat[i]
                rows.append(dict(coin=coin, w=w, i=i, year=pd.Timestamp(b["timestamp"].iat[i]).year,
                    tr=b["regime_trend"].iat[i], ag=b["regime_agitation"].iat[i],
                    fc=b["forecast"].iat[i], pos=b["postRebalance_current_allocation"].iat[i],
                    dret=(c[i]/c[i-1]-1) if i > 0 else np.nan,
                    clv=((c[i]-b["low"].iat[i])/rng) if rng > 0 else np.nan,
                    r1=f[1], r2=f[2], r3=f[3], r5=f[5],
                    bv=(b["postRebalance_total_value"].iat[i+1]/b["postRebalance_total_value"].iat[i]-1) if i+1 < len(b) else np.nan))
        allmean[coin] = np.concatenate(rr).mean()
    d = pd.DataFrame(rows)
    d["mu"] = d["coin"].map(allmean)
    d["gain"] = d["pos"]*d["r1"]
    d["mkt"] = d["pos"]*d["mu"]
    reg = d[(d.tr == "choppy") & (d.ag == "agitated")].dropna(subset=["r1"])
    out = {}
    # book on regime days: daily mean over coins
    day_book = reg.groupby(["w", "i", "coin"])  # placeholder
    out["per coin"] = reg.groupby("coin").agg(days=("gain", "size"), inpos=("pos", lambda x: (x > 0).mean()),
        gain_sum=("gain", "sum"), mkt_sum=("mkt", "sum"), bv_sum=("bv", "sum"), coin_r1=("r1", "mean"))
    out["per window"] = reg.groupby("w").agg(days=("gain", "size"), gain_sum=("gain", "sum"),
        bv_sum=("bv", "sum"), coin_r1=("r1", "mean"))
    out["per year"] = reg.groupby("year").agg(days=("gain", "size"), gain_sum=("gain", "sum"),
        mkt_sum=("mkt", "sum"), coin_r1=("r1", "mean"))
    out["total gain / market part / bv"] = pd.Series({"gain": reg.gain.sum(), "mkt": reg.mkt.sum(), "bv": reg.bv.sum(),
        "mean pos": reg.pos.mean(), "regime coin r1 mean": reg.r1.mean(), "all-window mu mean": reg.mu.mean()})
    # gain concentration: top days
    g = reg.gain.sort_values(ascending=False)
    out["top 10/20 gain-days share"] = pd.Series({"top10": g.head(10).sum()/g.sum(), "top20": g.head(20).sum()/g.sum(), "n_pos": (g != 0).sum()})
    # by previous-day return bucket (all regime days), forward returns minus drift, on 2-day grid for t
    reg = reg.copy()
    reg["sc"] = pd.cut(reg["dret"], [-1, -0.08, -0.04, -0.02, 0, 0.02, 0.04, 0.08, 10])
    for h in (1, 2, 3, 5):
        reg[f"x{h}"] = reg[f"r{h}"] - ((1+reg["mu"])**h-1)
    out["by day return bucket, excess fwd"] = reg.groupby("sc", observed=True)[["x1", "x2", "x3", "x5"]].mean().assign(n=reg.groupby("sc", observed=True).size())
    out["by forecast>0 vs 0, excess fwd"] = reg.groupby(reg.fc > 0)[["x1", "x2", "x3", "x5"]].mean().assign(n=reg.groupby(reg.fc > 0).size())
    # grid t for 2-day on up vs down days
    gr = reg[reg.i % 2 == 0].dropna(subset=["x2"])
    res = {}
    for name, sub in [("down", gr[gr.dret < 0]), ("up", gr[gr.dret > 0]), ("all", gr)]:
        res[name] = [sub.x2.mean(), stats.ttest_1samp(sub.x2, 0).statistic, len(sub)]
    out["2d grid excess: down/up/all (mean,t,n)"] = pd.DataFrame(res, index=["mean", "t", "n"])
    gr5 = reg[reg.i % 5 == 0].dropna(subset=["x5"])
    res = {}
    for name, sub in [("down", gr5[gr5.dret < 0]), ("up", gr5[gr5.dret > 0]), ("all", gr5)]:
        res[name] = [sub.x5.mean(), stats.ttest_1samp(sub.x5, 0).statistic, len(sub)]
    out["5d grid excess (mean,t,n)"] = pd.DataFrame(res, index=["mean", "t", "n"])
    # clv on down days
    dn = reg[reg.dret < 0]
    out["down days by close location tercile, excess fwd"] = dn.groupby(pd.cut(dn.clv, [-0.01, 1/3, 2/3, 1.01]), observed=True)[["x1", "x2", "x3"]].mean().assign(n=dn.groupby(pd.cut(dn.clv, [-0.01, 1/3, 2/3, 1.01]), observed=True).size())
    # other regimes: down-day 2d excess, for comparison
    d2 = d.dropna(subset=["r2"]).copy()
    d2["x2"] = d2.r2 - ((1+d2.mu)**2-1)
    d2 = d2[(d2.i % 2 == 0)]
    out["other regimes: 2d excess after down days"] = d2[d2.dret < 0].groupby(["tr", "ag"])["x2"].agg(["mean", "size"])
    return out
