import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    out = {}
    rows = []
    cases = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            vol20 = r1.rolling(20).std()
            z = r1 / vol20
            inreg = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "calm")
            alloc = b["postRebalance_current_allocation"].astype(float).fillna(0)
            val = b["postRebalance_total_value"].astype(float)
            bret = val.pct_change().shift(-1)  # return from close t to t+1 of position set at t
            # use book value: total_portfolio_value next / postRebalance value now
            tv = b["total_portfolio_value"].astype(float)
            bret = tv.shift(-1) / val - 1
            cret = c.shift(-1) / c - 1
            wn = int(w[1:])
            for i in range(len(b) - 1):
                if inreg.iloc[i]:
                    rows.append((wn, i, coin, bret.iloc[i], cret.iloc[i], alloc.iloc[i]))
            # signal-like cases: lagged fall <=-2 and 3-bar return <0, in regime, grid 10 per window
            fz = z.shift(2)
            ret3 = c / c.shift(3) - 1
            slide = (c / c.shift(2) - 1) / vol20.shift(2)
            r10p = c / c.shift(10) - 1
            r20p = c / c.shift(20) - 1
            fwd = c.shift(-10) / c - 1
            for i in range(0, len(b), 10):
                # take first qualifying bar in cell
                for j in range(i, min(i + 10, len(b))):
                    if inreg.iloc[j] and fz.iloc[j] <= -2 and ret3.iloc[j] < 0 and not np.isnan(fwd.iloc[j]):
                        cases.append(dict(coin=coin, w=wn, fz=fz.iloc[j], slide=slide.iloc[j], r10p=r10p.iloc[j],
                                          r20p=r20p.iloc[j], vol=vol20.iloc[j], fwd=fwd.iloc[j], ret3=ret3.iloc[j],
                                          dow=b["timestamp"].iloc[j]))
                        break
    d = pd.DataFrame(rows, columns=["w", "i", "coin", "bret", "cret", "alloc"]).dropna(subset=["bret"])
    day = d.groupby(["w", "i"]).agg(bret=("bret", "mean"), cret=("cret", "mean"), held=("alloc", lambda x: (x != 0).mean()), n=("coin", "count")).reset_index()
    day = day.sort_values(["w", "i"]).reset_index(drop=True)
    eq = (1 + day["bret"]).cumprod()
    dd = eq / eq.cummax() - 1
    day["dd"] = dd
    out["book days, mean, sd, n"] = pd.Series({"mean": day.bret.mean(), "sd": day.bret.std(), "n": len(day), "maxdd": dd.min()})
    # drawdown episodes
    peak = eq.cummax()
    ep = (dd < 0).astype(int)
    grp = (ep.diff() != 0).cumsum()
    epi = day.assign(g=grp, dd=dd)[dd < 0].groupby("g").agg(depth=("dd", "min"), days=("dd", "size"), wfirst=("w", "first"), wlast=("w", "last"),
                                                              cret_sum=("cret", "sum"), held=("held", "mean"))
    out["deepest falls"] = epi.sort_values("depth").head(8)
    out["book by window"] = day.groupby("w").agg(sum_bret=("bret", "sum"), sum_cret=("cret", "sum"), days=("bret", "size"), held=("held", "mean"))
    # book per coin
    out["book by coin"] = d.groupby("coin").agg(sum_bret=("bret", "sum"), held=("alloc", lambda x: (x != 0).mean()), days=("bret", "size"))
    cs = pd.DataFrame(cases)
    # normal drift per coin: mean non-overlapping 10-bar return, all windows
    drift = {}
    for coin, wins in data["bars"].items():
        v = []
        for w, b in wins.items():
            c = b["close"].astype(float).values
            for k in range(0, len(c) - 10, 10):
                v.append(c[k + 10] / c[k] - 1)
        drift[coin] = np.mean(v)
    cs["unus"] = -(cs["fwd"] - cs["coin"].map(drift))
    out["cases n, mean unusual, t"] = pd.Series({"n": len(cs), "mean": cs.unus.mean(), "t": stats.ttest_1samp(cs.unus, 0).statistic})
    for col in ["fz", "slide", "r10p", "r20p", "vol"]:
        q = pd.qcut(cs[col], 3, labels=["low", "mid", "high"], duplicates="drop")
        out["unusual by tercile of " + col] = cs.groupby(q).agg(n=("unus", "size"), mean=("unus", "mean"), sd=("unus", "std"), minv=("unus", "min"))
    out["unusual by window"] = cs.groupby("w").agg(n=("unus", "size"), mean=("unus", "mean"))
    # trades
    tr = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            t = t.copy(); t["coin"] = coin; t["w"] = int(w[1:]); tr.append(t)
    T = pd.concat(tr)
    out["trades summary"] = T.groupby("w").agg(n=("net_profit_loss_percent", "size"), mean=("net_profit_loss_percent", "mean"), worst=("net_profit_loss_percent", "min"), dur_days=("duration_minutes", lambda x: x.mean() / 1440))
    out["trade distribution"] = T["net_profit_loss_percent"].describe()
    return out
