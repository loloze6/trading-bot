import numpy as np, pandas as pd

def tday(d, col):
    d = d.dropna(subset=[col])
    n = len(d)
    if n == 0:
        return dict(n=0, days=0, mean=np.nan, t=np.nan)
    m = d[col].mean()
    dev = (d[col] - m).groupby(d["day"]).sum()
    se = np.sqrt((dev ** 2).sum()) / n
    return dict(n=n, days=int(d["day"].nunique()), mean=m, t=(m / se if se > 0 and n > 2 else np.nan))

def grp(df, key, col):
    rows = {}
    for k, d in df.groupby(key, observed=True):
        rows[str(k)] = tday(d, col)
    return pd.DataFrame(rows).T

def explore(data):
    bars = data["bars"]
    H = [3, 5, 10, 20]
    drift = {}
    for c, ws in bars.items():
        for h in H:
            rs = []
            for w, b in ws.items():
                cl = b["close"].values
                idx = np.arange(0, len(cl) - h, h)
                rs += list(cl[idx + h] / cl[idx] - 1)
            drift[(c, h)] = np.mean(rs) if rs else np.nan
    cases, events = [], []
    for c, ws in bars.items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            cl = b["close"].values; n = len(cl); f = b["forecast"].values
            for cell in range(0, n, 10):
                sel = [i for i in range(cell, min(cell + 10, n)) if f[i] <= -2 and i + 10 < n]
                if sel:
                    i = sel[0]
                    cases.append(dict(coin=c, win=w, day=str(b["timestamp"].iloc[i])[:10], fc=-f[i],
                                      ex=-((cl[i + 10] / cl[i] - 1) - drift[(c, 10)]),
                                      trend=b["regime_trend"].iloc[i]))
            r = pd.Series(cl).pct_change(); sd = r.rolling(20).std()
            for t in range(22, n):
                if b["regime_agitation"].iloc[t] != "calm": continue
                zf = r.iloc[t - 2] / sd.iloc[t - 2]
                if not (zf <= -2): continue
                z = (cl[t] / cl[t - 2] - 1) / sd.iloc[t]
                row = dict(coin=c, win=w, day=str(b["timestamp"].iloc[t])[:10], z=z, zf=zf,
                           trend=b["regime_trend"].iloc[t])
                for h in H:
                    row[f"ex{h}"] = -((cl[t + h] / cl[t] - 1) - drift[(c, h)]) if t + h < n else np.nan
                events.append(row)
    C = pd.DataFrame(cases); E = pd.DataFrame(events)
    out = {}
    out["cases all"] = pd.Series(tday(C, "ex"))
    out["cases by coin"] = grp(C, "coin", "ex")
    out["cases by window"] = grp(C, "win", "ex")
    out["cases by trend"] = grp(C, "trend", "ex")
    C["fcq"] = pd.qcut(C["fc"].rank(method="first"), 3, labels=["small", "mid", "large"])
    out["cases by forecast tercile"] = grp(C, "fcq", "ex")
    E["zb"] = pd.cut(E["z"], [-99, -1.5, -0.5, 0, 0.5, 1.5, 99])
    tabs = []
    for h in H:
        g = grp(E, "zb", f"ex{h}")[["n", "mean", "t"]]
        g.columns = [f"n{h}", f"m{h}", f"t{h}"]
        tabs.append(g)
    out["events (calm, sharp fall at t-2) by 2-day z bucket"] = pd.concat(tabs, axis=1)
    out["slides z<0 by horizon"] = pd.DataFrame({h: tday(E[E.z < 0], f"ex{h}") for h in H})
    out["rebounds z>=0 by horizon"] = pd.DataFrame({h: tday(E[E.z >= 0], f"ex{h}") for h in H})
    out["all events by horizon"] = pd.DataFrame({h: tday(E, f"ex{h}") for h in H})
    out["slides by trend h10"] = grp(E[E.z < 0], "trend", "ex10")
    out["all events by trend h10"] = grp(E, "trend", "ex10")
    E["zfq"] = pd.qcut(E["zf"].rank(method="first"), 3, labels=["deepest", "mid", "mildest"])
    out["all events by fall-size tercile h10"] = grp(E, "zfq", "ex10")
    out["corr z vs ex10 slides"] = float(E[E.z < 0][["z", "ex10"]].corr().iloc[0, 1])
    out["corr z vs ex10 all"] = float(E[["z", "ex10"]].corr().iloc[0, 1])
    out["corr fc vs ex cases"] = float(C[["fc", "ex"]].corr().iloc[0, 1])
    return out
