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
            b["vol20"] = b["r1"].rolling(20).std()
            b["vol5"] = b["r1"].rolling(5).std()
            b["volratio"] = b["vol5"]/b["vol20"]
            b["r5z"] = (c/c.shift(5)-1)/(b["vol20"]*np.sqrt(5))
            b["r10z"] = (c/c.shift(10)-1)/(b["vol20"]*np.sqrt(10))
            b["ddhigh"] = c/hh - 1
            b["rngw"] = (hh-ll)/c/(b["vol20"]*np.sqrt(20))
            b["fwd5"] = c.shift(-5)/c-1
            b["cc"] = (b["regime_trend"]=="choppy")&(b["regime_agitation"]=="calm")
            b["coin"] = coin; b["win"] = w; b["i"] = np.arange(len(b))
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["alloc"] = b["postRebalance_current_allocation"]
            rows.append(b)
    A = pd.concat(rows, ignore_index=True)
    out = {}
    cands = ["pos","r5z","r10z","volratio","ddhigh","rngw"]
    res = []
    for off in range(5):
        G = A[((A["i"]-off) % 5 == 0) & A["fwd5"].notna()].copy()
        drift = G.groupby("coin")["fwd5"].mean(); usual = G.groupby("coin")["fwd5"].std()
        G["z"] = (G["fwd5"]-G["coin"].map(drift))/G["coin"].map(usual)
        C = G[G["cc"]]
        for v in cands:
            d = C.dropna(subset=[v])
            x = (d[v]-d[v].mean())/d[v].std()
            sl = stats.linregress(x, d["z"])
            res.append(dict(off=off, var=v, n=len(d), slope=sl.slope, t=sl.slope/sl.stderr,
                            mean_z=d["z"].mean(), t_mean=d["z"].mean()/(d["z"].std()/np.sqrt(len(d)))))
    R = pd.DataFrame(res)
    out["slope_by_offset"] = R.pivot(index="var", columns="off", values="t")
    out["slope_mean"] = R.groupby("var")[["slope","t"]].mean()
    out["regime_mean_z_by_offset"] = R[R["var"]=="pos"].set_index("off")[["n","mean_z","t_mean"]]
    # per-window sign of slope (all offsets pooled, overlapping, informative)
    C = A[A["cc"] & A["fwd5"].notna()].copy()
    dr = A[A["fwd5"].notna()].groupby("coin")["fwd5"].mean()
    C["ex"] = C["fwd5"]-C["coin"].map(dr)
    pw = []
    for (cn, w), d in C.groupby(["coin","win"]):
        if len(d) < 15: continue
        row = dict(coin=cn, win=w, n=len(d), mean_ex=d["ex"].mean())
        for v in ["pos","r5z","volratio"]:
            dd = d.dropna(subset=[v])
            row["rho_"+v] = stats.spearmanr(dd[v], dd["ex"]).correlation if len(dd)>10 else np.nan
        pw.append(row)
    out["per_coin_window_overlap"] = pd.DataFrame(pw).set_index(["coin","win"]).round(3)
    # book: cc days, largest gains/losses and preceding state
    D = A[A["cc"]].copy()
    D["bret"] = D["postRebalance_total_value"].pct_change()
    D["pos_prev"] = D["pos"].shift(1); D["alloc_prev"] = D["alloc"].shift(1); D["vr_prev"]=D["volratio"].shift(1)
    D = D[D["alloc_prev"].fillna(0)!=0].dropna(subset=["bret"])
    D["q"] = pd.qcut(D["bret"], 10, labels=False, duplicates="drop")
    out["book_deciles"] = D.groupby("q").agg(n=("bret","count"), bret=("bret","mean"), r1=("r1","mean"),
                                             pos_prev=("pos_prev","mean"), alloc=("alloc_prev","mean"), vr=("vr_prev","mean"))
    return out
