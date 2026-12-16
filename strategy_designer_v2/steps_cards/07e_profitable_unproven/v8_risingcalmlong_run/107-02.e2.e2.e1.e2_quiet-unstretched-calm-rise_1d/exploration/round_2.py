import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    out = {}
    B = data["bars"]
    res = []
    per_coin = []
    for h in [10, 20]:
        for off in [0, h // 2]:
            cs = []
            for c in B:
                allr = []
                for w, b in B[c].items():
                    cl = b["close"].values
                    idx = np.arange(0, len(cl) - h, h)
                    allr += list(cl[idx + h] / cl[idx] - 1)
                mu = np.mean(allr) if allr else np.nan
                for w, b in B[c].items():
                    b = b.reset_index(drop=True)
                    cl = pd.Series(b["close"].values)
                    r1 = cl.pct_change()
                    vol20 = r1.rolling(20).std()
                    volratio = b["debug_info.components.calm.last_history_value"]
                    smallr = b["debug_info.components.small_rise.last_history_value"]
                    calm_pp = b["debug_info.components.calm.post_pipeline_value"]
                    sr_pp = b["debug_info.components.small_rise.post_pipeline_value"]
                    up20 = (r1 > 0).rolling(20).mean()
                    ret20 = cl / cl.shift(20) - 1
                    reg = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).values
                    for i in range(off, len(cl) - h, h):
                        if reg[i]:
                            cs.append((c, cl[i+h]/cl[i]-1-mu, vol20[i], volratio.iloc[i], smallr.iloc[i],
                                       calm_pp.iloc[i], sr_pp.iloc[i], up20[i], ret20[i],
                                       b["postRebalance_current_allocation"].iloc[i]))
            X = pd.DataFrame(cs, columns=["coin","ex","vol20","volratio","smallr","calm_pp","sr_pp","up20","ret20","pos"])
            line = {"h": h, "off": off, "n": len(X)}
            for v in ["vol20","volratio","smallr","calm_pp","sr_pp","up20","pos"]:
                Y = X[[v, "ex"]].dropna()
                if len(Y) > 5 and Y[v].std() > 0:
                    s = stats.linregress(Y[v], Y.ex)
                    line["t_" + v] = s.slope / s.stderr
            Y = X[["volratio","ex"]].dropna()
            q = pd.qcut(Y.volratio, 3, labels=False, duplicates="drop")
            for k in range(3):
                line[f"ex_volratio_t{k}%"] = Y.ex[q == k].mean()*100
            res.append(line)
            if h == 20 and off == 0:
                g = []
                for c, Z in X.groupby("coin"):
                    Z = Z[["volratio","ex"]].dropna()
                    if len(Z) > 4:
                        s = stats.linregress(Z.volratio, Z.ex)
                        g.append({"coin": c, "n": len(Z), "t_volratio": s.slope/s.stderr, "mean_ex%": Z.ex.mean()*100})
                per_coin = pd.DataFrame(g)
    out["scan"] = pd.DataFrame(res).round(3)
    out["per coin h20 volratio"] = per_coin.round(3) if len(per_coin) else "none"
    # daily: book gain vs position size and vol ratio (in regime)
    rows = []
    for c in B:
        for w, b in B[c].items():
            b = b.reset_index(drop=True)
            nxt = b["close"].shift(-1)/b["close"]-1
            reg = (b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")
            rows.append(pd.DataFrame({"reg":reg,"pos":b["postRebalance_current_allocation"],"cr":nxt,
                         "vr":b["debug_info.components.calm.last_history_value"]}).iloc[:-1])
    D = pd.concat(rows); D = D[D.reg].dropna()
    D["gain"] = D.pos*D.cr
    D["vrq"] = pd.qcut(D.vr, 3, labels=["quiet","mid","loud"])
    out["daily by vol ratio tercile"] = D.groupby("vrq").agg(n=("cr","size"), coin_bps=("cr", lambda x: x.mean()*1e4),
        pos=("pos","mean"), gain_bps=("gain", lambda x: x.mean()*1e4)).round(2)
    return out
