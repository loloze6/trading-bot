import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    out = {}
    bars = data["bars"]
    rows = []
    gridrows = []
    for coin, wins in bars.items():
        # coin mean daily return and mean h returns over all windows
        allret = []
        for w, b in wins.items():
            c = b["close"].values
            allret.append(pd.Series(c[1:]/c[:-1]-1))
        mean_d = pd.concat(allret).mean()
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            alloc = b["postRebalance_current_allocation"].fillna(0).values
            v = b["postRebalance_total_value"].values
            inreg = ((b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")).values
            # recompute raw up-vol share change
            up = (b["close"].diff()>0).astype(float)
            vol = b["volume"]
            upv = (vol*up)
            s10 = upv.rolling(10).sum()/vol.rolling(10).sum()
            s20 = upv.shift(10).rolling(20).sum()/vol.shift(10).rolling(20).sum()
            raw = (s10-s20).values
            fc = b["forecast"].fillna(0).values
            n = len(b)
            for t in range(n-1):
                rows.append(dict(coin=coin, win=w, inreg=inreg[t], alloc=alloc[t],
                                 cret=c[t+1]/c[t]-1, mean_d=mean_d,
                                 bret=v[t+1]/v[t]-1 if v[t]>0 else np.nan,
                                 fc=fc[t], raw=raw[t]))
            for h in [1,3,5,10,20]:
                for t in range(0, n-h, h):
                    gridrows.append(dict(coin=coin, win=w, h=h, inreg=inreg[t], fc=fc[t], raw=raw[t],
                                         ts=b["timestamp"].iloc[t], r=c[t+h]/c[t]-1))
    d = pd.DataFrame(rows)
    g = pd.DataFrame(gridrows)
    # coin mean h return
    mh = g.groupby(["coin","h"])["r"].mean().rename("mh")
    g = g.join(mh, on=["coin","h"]); g["ex"] = g["r"]-g["mh"]
    dr = d[d.inreg]
    out["book in regime by coin"] = dr.groupby("coin").agg(days=("bret","size"), book_mean_bps=("bret", lambda x: x.mean()*1e4),
        hold_mean_bps=("cret", lambda x: x.mean()*1e4), share_pos=("alloc", lambda x:(x>0).mean()),
        mean_alloc=("alloc","mean"), sum_book=("bret","sum"))
    dr = dr.assign(mkt=dr.alloc*dr.mean_d, timing=dr.alloc*(dr.cret-dr.mean_d))
    out["book components bps (coin-days in regime)"] = pd.Series({
        "book": dr.bret.mean()*1e4, "pos x ret": (dr.alloc*dr.cret).mean()*1e4,
        "market rise": dr.mkt.mean()*1e4, "timing": dr.timing.mean()*1e4,
        "hold": dr.cret.mean()*1e4, "t_timing": stats.ttest_1samp(dr.timing,0).statistic})
    out["book by window"] = dr.groupby("win").agg(days=("bret","size"), sum_book=("bret","sum"), sum_hold=("cret","sum"))
    # in regime: returns when in position vs out
    dr2 = dr.assign(inpos=dr.alloc>0)
    out["next-day coin ret by in/out pos"] = dr2.groupby("inpos")["cret"].agg(["size","mean","std"])
    # grid by horizon: fc>0 vs fc==0, and raw buckets
    gr = g[g.inreg].copy()
    res=[]
    for h, x in gr.groupby("h"):
        a = x[x.fc>0].ex; b_ = x[x.fc<=0].ex
        res.append(dict(h=h, n_on=len(a), ex_on=a.mean(), n_off=len(b_), ex_off=b_.mean(),
                        t_diff=stats.ttest_ind(a,b_,equal_var=False).statistic,
                        rho_raw=stats.spearmanr(x.raw, x.ex, nan_policy="omit").correlation,
                        rho_fc=stats.spearmanr(x.fc, x.ex).correlation))
    out["grid in regime by horizon"] = pd.DataFrame(res)
    x5 = gr[gr.h==5].dropna(subset=["raw"]).copy()
    x5["q"] = pd.qcut(x5.raw, 5, labels=False)
    out["h5 raw quintile excess"] = x5.groupby("q")["ex"].agg(["size","mean","std"])
    x5b = gr[(gr.h==5)&(gr.fc>0)].copy()
    x5b["q"] = pd.qcut(x5b.fc, 4, labels=False, duplicates="drop")
    out["h5 forecast>0 quartile excess"] = x5b.groupby("q")["ex"].agg(["size","mean"])
    out["h5 in regime excess by coin on/off"] = gr[gr.h==5].groupby(["coin", gr[gr.h==5].fc>0])["ex"].agg(["size","mean"])
    # out of regime, all
    out["h5 all regimes: raw spearman"] = stats.spearmanr(g[g.h==5].raw, g[g.h==5].ex, nan_policy="omit").correlation
    return out
