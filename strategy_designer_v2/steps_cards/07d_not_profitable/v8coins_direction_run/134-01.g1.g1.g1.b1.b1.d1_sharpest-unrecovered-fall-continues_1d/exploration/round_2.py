import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    out = {}
    drift = {}
    for coin, wins in data["bars"].items():
        v = []
        for w, b in wins.items():
            c = b["close"].astype(float).values
            for k in range(0, len(c) - 10, 10):
                v.append(c[k + 10] / c[k] - 1)
        drift[coin] = np.mean(v)
    cases, alone, paths = [], [], []
    feats = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            vol20 = r1.rolling(20).std()
            z = r1 / vol20
            fz = z.shift(2)
            slide = (c / c.shift(2) - 1) / vol20.shift(2)
            ret3 = c / c.shift(3) - 1
            r10p = c / c.shift(10) - 1
            inreg = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "calm")
            fwd = c.shift(-10) / c - 1
            wn = int(w[1:])
            f = pd.DataFrame({"timestamp": pd.to_datetime(b["timestamp"]), "fz": fz, "slide": slide, "r10p": r10p, "vol": vol20})
            f["coin"] = coin; f["w"] = wn
            feats.append(f)
            for i in range(0, len(b), 10):
                got_sig = False; got_alone = False
                for j in range(i, min(i + 10, len(b))):
                    if not inreg.iloc[j] or np.isnan(fwd.iloc[j]):
                        continue
                    sig = fz.iloc[j] <= -2 and ret3.iloc[j] < 0
                    if sig and not got_sig:
                        got_sig = True
                        u = -(fwd.iloc[j] - drift[coin])
                        cases.append(dict(coin=coin, w=wn, fz=fz.iloc[j], slide=slide.iloc[j], unus=u))
                        p = [-(c.iloc[j + k] / c.iloc[j] - 1) for k in range(1, 11)]
                        paths.append(p + [slide.iloc[j]])
                    if (not sig) and fz.iloc[j] > -2 and slide.iloc[j] <= -1 and not got_alone:
                        got_alone = True
                        alone.append(dict(coin=coin, w=wn, slide=slide.iloc[j], unus=-(fwd.iloc[j] - drift[coin])))
    cs = pd.DataFrame(cases); al = pd.DataFrame(alone)
    def summ(x):
        return pd.Series({"n": len(x), "mean": x.mean(), "t": stats.ttest_1samp(x, 0).statistic if len(x) > 2 else np.nan})
    out["signal cases with slide<=-1"] = summ(cs[cs.slide <= -1].unus)
    out["signal cases with slide>-1"] = summ(cs[cs.slide > -1].unus)
    out["slide<=-1 alone, no sharp fall, in regime"] = summ(al.unus)
    out["slide<=-2 alone, no sharp fall"] = summ(al[al.slide <= -2].unus)
    out["slope unus on slide (signal cases)"] = pd.Series(dict(zip(["slope", "t"], [stats.linregress(cs.slide, cs.unus).slope, stats.linregress(cs.slide, cs.unus).slope / stats.linregress(cs.slide, cs.unus).stderr])))
    P = pd.DataFrame(paths)
    P["grp"] = np.where(P[10] <= -1, "deep slip", "shallow slip")
    out["mean short gain by day held, by slip"] = P.groupby("grp")[list(range(10))].mean().T
    out["worst short path day (min) by slip"] = P.groupby("grp")[list(range(10))].min().T
    F = pd.concat(feats)
    tr = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            t = t.copy(); t["coin"] = coin; t["w"] = int(w[1:]); tr.append(t)
    T = pd.concat(tr)
    T["entry_time"] = pd.to_datetime(T["entry_time"])
    T = T.merge(F, left_on=["coin", "w", "entry_time"], right_on=["coin", "w", "timestamp"], how="left")
    T["slipgrp"] = np.where(T.slide <= -1, "deep slip", np.where(T.slide.isna(), "na", "shallow slip"))
    out["trades by slip at entry"] = T.groupby("slipgrp").agg(n=("net_profit_loss_percent", "size"), mean=("net_profit_loss_percent", "mean"), sum=("net_profit_loss_percent", "sum"), worst=("net_profit_loss_percent", "min"), losers=("net_profit_loss_percent", lambda x: (x < 0).mean()))
    T["r10grp"] = pd.qcut(T.r10p, 3, labels=["fell most", "mid", "fell least"])
    out["trades by prior 10d return"] = T.groupby("r10grp").agg(n=("net_profit_loss_percent", "size"), mean=("net_profit_loss_percent", "mean"), worst=("net_profit_loss_percent", "min"))
    out["worst 8 trades"] = T.sort_values("net_profit_loss_percent").head(8)[["w", "coin", "net_profit_loss_percent", "fz", "slide", "r10p", "vol"]].reset_index(drop=True)
    return out
