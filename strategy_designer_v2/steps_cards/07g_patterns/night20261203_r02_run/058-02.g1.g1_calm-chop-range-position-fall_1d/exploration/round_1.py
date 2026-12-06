import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; h = b["high"]; l = b["low"]
            hh = h.rolling(20, min_periods=20).max(); ll = l.rolling(20, min_periods=20).min()
            b["pos"] = 2*(c-ll)/(hh-ll) - 1
            b["r1"] = c/c.shift(1)-1
            b["r5p"] = c/c.shift(5)-1
            b["r20p"] = c/c.shift(20)-1
            b["vol20"] = b["r1"].rolling(20).std()
            b["vol5"] = b["r1"].rolling(5).std()
            b["volratio"] = b["vol5"]/b["vol20"]
            b["fwd5"] = c.shift(-5)/c-1
            b["fwd1"] = c.shift(-1)/c-1
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["cc"] = (b["regime_trend"]=="choppy")&(b["regime_agitation"]=="calm")
            b["coin"] = coin; b["win"] = w; b["i"] = np.arange(len(b))
            b["grid"] = (b["i"] % 5)==0
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            rows.append(b)
    A = pd.concat(rows, ignore_index=True)
    # drift per coin over all windows, 5-bar grid
    G = A[A["grid"] & A["fwd5"].notna()]
    drift = G.groupby("coin")["fwd5"].mean()
    usual = G.groupby("coin")["fwd5"].std()
    G = G.assign(ex=G["fwd5"]-G["coin"].map(drift), z=(G["fwd5"]-G["coin"].map(drift))/G["coin"].map(usual))
    C = G[G["cc"]].copy()
    out = {}
    out["n_cc_cases_by_coin"] = C.groupby("coin")["ex"].agg(["count","mean"])
    def tab(col, q=5):
        d = C.dropna(subset=[col]).copy()
        d["bin"] = pd.qcut(d[col], q, duplicates="drop", labels=False)
        g = d.groupby("bin").agg(n=("ex","count"), lo=(col,"min"), hi=(col,"max"), mean_ex=("ex","mean"), mean_z=("z","mean"))
        g["t"] = d.groupby("bin")["ex"].apply(lambda s: s.mean()/(s.std()/np.sqrt(len(s))))
        rho = stats.spearmanr(d[col], d["ex"])
        g.loc["spearman"] = [len(d), rho.correlation, rho.pvalue, np.nan, np.nan, np.nan]
        return g
    for col in ["pos","r5p","r20p","vol20","volratio","r1"]:
        out["cc_fwd5ex_by_"+col] = tab(col)
    out["cc_by_weekday"] = C.groupby("wd")["ex"].agg(["count","mean"])
    out["cc_by_window"] = C.groupby("win")["ex"].agg(["count","mean"])
    # whole-sample (all regimes) pos relation, for contrast
    G2 = G.copy(); G2["reg"] = G2["regime_trend"]+"_"+G2["regime_agitation"]
    G2["posbin"] = pd.cut(G2["pos"], [-1.01,-0.5,0,0.5,1.01])
    out["all_regimes_pos"] = G2.groupby(["reg","posbin"])["ex"].agg(["count","mean"])
    # daily-level in cc: 1-day fwd after large 1-day moves
    D = A[A["cc"] & A["fwd1"].notna() & A["r1"].notna()].copy()
    D["z1"] = D["r1"]/D["vol20"]
    D["bin"] = pd.cut(D["z1"], [-99,-2,-1,0,1,2,99])
    out["cc_fwd1_by_z1"] = D.groupby("bin")["fwd1"].agg(["count","mean","std"])
    D["bin5"] = pd.cut(D["r5p"]/D["vol20"]/np.sqrt(5), [-99,-1.5,-0.5,0.5,1.5,99])
    out["cc_fwd5_overlap_by_r5z"] = D.groupby("bin5")["fwd5"].agg(["count","mean"])
    return out
