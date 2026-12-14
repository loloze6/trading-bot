import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].astype(float).values
            r1 = np.full(len(c), np.nan); r1[:-1] = c[1:]/c[:-1]-1
            allr.append(r1)
        mu = np.nanmean(np.concatenate(allr)) if allr else 0
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values; h = b["high"].astype(float).values; l = b["low"].astype(float).values
            n = len(c)
            r1 = np.full(n, np.nan); r1[:-1] = c[1:]/c[:-1]-1
            r2 = np.full(n, np.nan); r2[:-2] = c[2:]/c[:-2]-1
            r3 = np.full(n, np.nan); r3[:-3] = c[3:]/c[:-3]-1
            rng = h-l
            loc = np.where(rng>0, 2*(c-l)/rng-1, np.nan)
            chg = np.full(n, np.nan); chg[1:] = c[1:]/c[:-1]-1
            df = pd.DataFrame({"coin":coin,"win":w,"year":pd.to_datetime(b["timestamp"]).dt.year,
                               "loc":loc,"r1":r1-mu,"r2":r2-2*mu,"r3":r3-3*mu,"chg":chg,
                               "rngpct":rng/c,"fc":b["forecast"].astype(float),
                               "day":pd.to_datetime(b["timestamp"]).dt.floor("D"),
                               "reg":(b["regime_trend"]=="choppy")&(b["regime_agitation"]=="agitated"),
                               "pos2":(np.arange(n)%2==0),"pos3":(np.arange(n)%3==0)})
            rows.append(df)
    d = pd.concat(rows)
    rg = d[d.reg & d.loc.notna()].copy()
    out = {}
    rg["q"] = pd.qcut(rg["loc"], 5, labels=False)
    def agg(g, col="r1"):
        x = g[col].dropna()
        return pd.Series({"n":len(x),"mean%":x.mean()*100,"t":x.mean()/(x.std()/np.sqrt(len(x))) if len(x)>2 else np.nan})
    out["regime loc quintile next1"] = rg.groupby("q").apply(agg)
    out["regime loc quintile next2 nonovl"] = rg[rg.pos2].groupby("q").apply(lambda g: agg(g,"r2"))
    out["regime loc quintile next3 nonovl"] = rg[rg.pos3].groupby("q").apply(lambda g: agg(g,"r3"))
    rg["upper"] = rg["loc"]>0
    out["by coin x upper (short side = upper; short gain = -mean)"] = rg.groupby(["coin","upper"]).apply(agg)
    out["by year x upper"] = rg.groupby(["year","upper"]).apply(agg)
    # upper half: graded slope of -r1 on loc
    u = rg[rg.upper & rg.r1.notna()]
    s = stats.linregress(u["loc"], u["r1"])
    out["upper half slope r1 on loc"] = f"slope {s.slope:.5f} t {s.slope/s.stderr:.2f} n {len(u)}"
    lo = rg[(~rg.upper) & rg.r1.notna()]
    s2 = stats.linregress(lo["loc"], lo["r1"])
    out["lower half slope r1 on loc"] = f"slope {s2.slope:.5f} t {s2.slope/s2.stderr:.2f} n {len(lo)}"
    # day's change: high close on up day vs down day
    rg["upday"] = rg["chg"]>0
    out["upper x upday"] = rg[rg.upper].groupby("upday").apply(agg)
    rg["wide"] = rg.groupby("coin")["rngpct"].transform(lambda x: x>x.median())
    out["upper x wide range"] = rg[rg.upper].groupby("wide").apply(agg)
    # all regimes: upper quintile by regime
    d["regname"] = "other"
    out["all bars top quintile loc by agitation-trend"] = d[d["loc"]>0.6].assign(
        rt=lambda x: x["coin"].map(lambda _: "")).groupby(d.loc[d["loc"]>0.6].index.map(lambda _: 0)).apply(agg) if False else "skip"
    return out
