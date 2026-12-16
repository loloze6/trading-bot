import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    rows = []
    drift = {}
    H = (3, 5, 7, 10)
    for coin, wins in data["bars"].items():
        allr = {h: [] for h in H}
        for w, b in wins.items():
            c = b["close"].values
            for h in H:
                for i in range(0, len(c) - h, h):
                    allr[h].append(c[i + h] / c[i] - 1)
        drift[coin] = {h: np.mean(v) for h, v in allr.items()}
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; v = b["volume"]
            dret = c.pct_change()
            down = (dret < 0).astype(float)
            dvs = (v * down).rolling(10).sum() / v.rolling(10).sum()
            dvs5 = (v * down).rolling(5).sum() / v.rolling(5).sum()
            ret10 = c / c.shift(10) - 1
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            yr = pd.to_datetime(b["timestamp"]).dt.year
            day = pd.to_datetime(b["timestamp"]).dt.floor("D")
            for h in H:
                for i in range(0, len(b) - h, h):
                    if not rc.iloc[i] or not (ret10.iloc[i] > 0) or np.isnan(dvs.iloc[i]):
                        continue
                    r = c.iloc[i + h] / c.iloc[i] - 1
                    rows.append(dict(coin=coin, win=w, year=yr.iloc[i], day=day.iloc[i], h=h,
                                     share=dvs.iloc[i], share5=dvs5.iloc[i],
                                     ex=r - drift[coin][h], tot=r))
    d = pd.DataFrame(rows)
    out = {}
    def st(g, x="share"):
        g = g.dropna(subset=[x, "ex"])
        if len(g) < 8: return pd.Series(dict(n=len(g)))
        s = stats.linregress(g[x], g["ex"])
        top = g[g[x] >= g[x].quantile(2/3)]["ex"]
        bot = g[g[x] <= g[x].quantile(1/3)]["ex"]
        return pd.Series(dict(n=len(g), slope=s.slope, t=s.slope / s.stderr,
                              top_ex=top.mean(), bot_ex=bot.mean(),
                              t_top_minus_bot=stats.ttest_ind(top, bot, equal_var=False).statistic))
    out["by horizon, 10d share"] = d.groupby("h").apply(st)
    out["by horizon, 5d share"] = d.groupby("h").apply(lambda g: st(g, "share5"))
    for h in (7, 10):
        dh = d[d.h == h]
        out[f"h{h} by coin"] = dh.groupby("coin").apply(st).unstack() if False else dh.groupby("coin").apply(lambda g: st(g)).reset_index().pivot_table(index="coin", values=["n","slope","t","top_ex","bot_ex"]) if len(dh) else "none"
        out[f"h{h} by year"] = dh.groupby("year").apply(lambda g: st(g)).reset_index().pivot_table(index="year", values=["n","slope","t","top_ex","bot_ex"])
        out[f"h{h} by window half"] = dh.assign(half=dh["win"].str[1:].astype(int).le(9)).groupby("half").apply(lambda g: st(g)).reset_index().pivot_table(index="half", values=["n","slope","t","top_ex","bot_ex"])
    return out
