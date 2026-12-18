def explore(data):
    import numpy as np, pandas as pd
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; r1 = c.pct_change(); sd20 = r1.rolling(20).std()
            z = r1/sd20
            nxt = c.shift(-1)/c-1
            f5 = c.shift(-5)/c-1
            rows.append(pd.DataFrame({"coin":coin,"w":w,"wn":int(w[1:]),"pos":np.arange(len(b)),
                "z":z,"nxt":nxt,"f5":f5,"al":b["postRebalance_current_allocation"],
                "tr":b["regime_trend"],"ag":b["regime_agitation"],
                "r20":c/c.shift(20)-1,"pv":b["postRebalance_total_value"]}))
    A = pd.concat(rows, ignore_index=True)
    A["g"] = A["al"]*A["nxt"]
    # book drawdown episodes: daily book on calendar
    bk = A.dropna(subset=["g"]).groupby(["wn","pos"]).agg(g=("g","mean"),cr=("nxt","mean"),
        al=("al","mean"),agit=("ag",lambda x:(x=="agitated").mean()),
        fall=("tr",lambda x:(x=="falling").mean()),r20=("r20","mean")).reset_index()
    # approx (pos aligned within window, coins differ in start but ok for rough)
    bk = bk.sort_values(["wn","pos"])
    v = (1+bk["g"]).cumprod(); dd = v/v.cummax()-1
    bk["dd"] = dd.values
    bk["indd"] = bk["dd"] < -0.15
    out["in_vs_out_deep_dd"] = bk.groupby("indd").agg(n=("g","size"),g_bps=("g",lambda x:x.mean()*1e4),
        coin_bps=("cr",lambda x:x.mean()*1e4),al=("al","mean"),agit=("agit","mean"),fall=("fall","mean"),r20=("r20","mean"))
    # simulated variants of daily gain: position held 5 days after signal days, grid-based
    G = A[A["pos"]%5==0].dropna(subset=["z","f5"]).copy()
    G["drift"] = G.groupby("coin")["f5"].transform("mean"); G["ex"] = G["f5"]-G["drift"]
    G["half"] = np.where(G["wn"]<=9,"w1-9","w10-18")
    def summ(g):
        return pd.Series({"n":len(g),"f5%":g["f5"].mean()*100,"ex%":g["ex"].mean()*100,
            "t":g["ex"].mean()/(g["ex"].std()/np.sqrt(len(g))),"f5_p10%":g["f5"].quantile(0.1)*100})
    G["zbin"] = pd.cut(G["z"],[-99,-1.5,-0.5,0.5,1.5,99])
    out["by_signed_z"] = G.groupby("zbin").apply(summ)
    out["signed_z_by_agit"] = G.groupby(["ag","zbin"]).apply(summ)
    out["signed_z_by_half"] = G.groupby(["half","zbin"]).apply(summ)
    # graded corr of z with f5 among up days in agitated vs all
    up = G[G["z"]>0]
    out["corr_up_all"] = float(up[["z","ex"]].corr().iloc[0,1])
    out["corr_up_agit"] = float(up[up.ag=="agitated"][["z","ex"]].corr().iloc[0,1])
    out["corr_down_all"] = float(G[G.z<0][["z","ex"]].corr().iloc[0,1])
    # condition alone: agitated without big up vs with
    G["bigup"] = G["z"]>1.5
    out["agit_x_bigup"] = G.groupby(["ag","bigup"]).apply(summ)
    return out
