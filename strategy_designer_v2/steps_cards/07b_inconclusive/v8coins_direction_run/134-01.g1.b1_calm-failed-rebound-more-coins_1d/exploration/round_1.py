import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    H = [5, 10, 20]
    # normal drift per coin per horizon
    drift = {}
    for c, ws in bars.items():
        for h in H:
            rs = []
            for w, b in ws.items():
                cl = b["close"].values
                idx = np.arange(0, len(cl) - h, h)
                rs += list(cl[idx + h] / cl[idx] - 1)
            drift[(c, h)] = np.mean(rs) if rs else np.nan
    # cases as the verdict (forecast<=-2, first per 10-grid cell)
    cases = []
    events = []
    for c, ws in bars.items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            cl = b["close"].values
            n = len(cl)
            f = b["forecast"].values
            for cell in range(0, n, 10):
                sel = [i for i in range(cell, min(cell + 10, n)) if f[i] <= -2 and i + 10 < n]
                if sel:
                    i = sel[0]
                    ex = -((cl[i + 10] / cl[i] - 1) - drift[(c, 10)])
                    cases.append(dict(coin=c, win=w, day=str(b["timestamp"].iloc[i])[:10], fc=-f[i], ex=ex,
                                      trend=b["regime_trend"].iloc[i],
                                      year=pd.Timestamp(b["timestamp"].iloc[i]).year))
            # events from prices: sharp fall at t-2, calm at t
            r = pd.Series(cl).pct_change()
            sd = r.rolling(20).std()
            for t in range(22, n):
                if b["regime_agitation"].iloc[t] != "calm":
                    continue
                if r.iloc[t - 2] / sd.iloc[t - 2] > -2:
                    continue
                z = (cl[t] / cl[t - 2] - 1) / sd.iloc[t]
                row = dict(coin=c, win=w, day=str(b["timestamp"].iloc[t])[:10], z=z,
                           trend=b["regime_trend"].iloc[t])
                for h in H:
                    row[f"ex{h}"] = -((cl[t + h] / cl[t] - 1) - drift[(c, h)]) if t + h < n else np.nan
                events.append(row)
    C = pd.DataFrame(cases); E = pd.DataFrame(events)

    def tday(df, col, w=None):
        d = df.dropna(subset=[col])
        if len(d) < 3: return pd.Series(dict(n=len(d), mean=d[col].mean() if len(d) else np.nan, t=np.nan))
        g = d.groupby("day")[col].sum()  # per-day summed
        m = d[col].mean()
        dev = (d[col] - m).groupby(d["day"]).sum()
        se = np.sqrt((dev ** 2).sum()) / len(d)
        return pd.Series(dict(n=len(d), days=d["day"].nunique(), mean=m, t=m / se if se > 0 else np.nan))

    out = {}
    out["cases by coin"] = C.groupby("coin").apply(lambda d: tday(d, "ex"))
    out["cases by window"] = C.groupby("win").apply(lambda d: tday(d, "ex"))
    out["cases by trend"] = C.groupby("trend").apply(lambda d: tday(d, "ex"))
    C["fcq"] = pd.qcut(C["fc"], 3, labels=["small", "mid", "large"], duplicates="drop")
    out["cases by forecast tercile"] = C.groupby("fcq").apply(lambda d: tday(d, "ex"))
    out["cases all"] = tday(C, "ex")
    E["zb"] = pd.cut(E["z"], [-99, -1.5, -0.5, 0, 0.5, 1.5, 99])
    tab = {}
    for h in H:
        tab[f"h{h}"] = E.groupby("zb").apply(lambda d: tday(d, f"ex{h}"))["mean"]
        tab[f"t{h}"] = E.groupby("zb").apply(lambda d: tday(d, f"ex{h}"))["t"]
    tab["n"] = E.groupby("zb").size()
    out["events by 2-day z bucket (calm, sharp fall)"] = pd.DataFrame(tab)
    out["slide events by horizon"] = pd.DataFrame({h: tday(E[E.z < 0], f"ex{h}") for h in H})
    out["slide events by trend, h10"] = E[E.z < 0].groupby("trend").apply(lambda d: tday(d, "ex10"))
    out["corr z vs ex10 (slides)"] = float(E[E.z < 0][["z", "ex10"]].corr().iloc[0, 1])
    out["corr z vs ex10 (all)"] = float(E[["z", "ex10"]].corr().iloc[0, 1])
    return out
