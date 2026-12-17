import numpy as np, pandas as pd
from scipy import stats

H = [3, 5, 10, 20]

def _collect(data):
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        allret = {h: [] for h in H}
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(c)
            for h in H:
                for i in range(0, n - h, h):
                    allret[h].append(c[i + h] / c[i] - 1)
            raw = b.get("debug_info.components.broken_low.last_history_value")
            if raw is None:
                continue
            sit = raw.notna() & (raw > 0)
            # run age: bars since situation began
            age = np.zeros(n, dtype=int)
            run = 0
            for i in range(n):
                run = run + 1 if sit.iloc[i] else 0
                age[i] = run
            ts = pd.to_datetime(b["timestamp"])
            for h in H:
                for start in range(0, n, h):
                    idx = [i for i in range(start, min(start + h, n)) if sit.iloc[i]]
                    if not idx:
                        continue
                    i = idx[0]
                    if i + h >= n:
                        continue
                    rows.append(dict(coin=coin, window=w, h=h, ret=c[i + h] / c[i] - 1,
                                     raw=raw.iloc[i], age=age[i], trend=b["regime_trend"].iloc[i],
                                     year=ts.iloc[i].year, day=ts.iloc[i].normalize()))
        for h in H:
            drift[(coin, h)] = (np.mean(allret[h]) if allret[h] else np.nan,
                                np.std(allret[h], ddof=1) if len(allret[h]) > 1 else np.nan)
    df = pd.DataFrame(rows)
    df["drift"] = [drift[(c, h)][0] for c, h in zip(df.coin, df.h)]
    df["usual"] = [drift[(c, h)][1] for c, h in zip(df.coin, df.h)]
    df["ex_long"] = df["ret"] - df["drift"]
    return df

def _summ(g):
    d = g.groupby("day")["ex_long"].sum()
    nd = len(d)
    m = g["ex_long"].mean()
    se = d.std(ddof=1) / np.sqrt(nd) * nd / len(g) if nd > 1 else np.nan
    return pd.Series(dict(cases=len(g), days=nd, mean_ex_long=m, t=m / se if se else np.nan,
                          mean_total=g["ret"].mean(), strength=(g["ex_long"] / g["usual"]).mean(),
                          share_up=(g["ret"] > 0).mean()))

def explore(data):
    df = _collect(data)
    out = {}
    out["by_horizon"] = df.groupby("h").apply(_summ)
    d20 = df[df.h == 20].copy()
    d10 = df[df.h == 10].copy()
    out["h20_by_trend"] = d20.groupby("trend").apply(_summ)
    out["h10_by_trend"] = d10.groupby("trend").apply(_summ)
    out["h20_by_coin"] = d20.groupby("coin").apply(_summ)
    out["h20_by_year"] = d20.groupby("year").apply(_summ)
    for h, dd in [(20, d20), (5, df[df.h == 5].copy())]:
        dd["rawq"] = pd.qcut(dd["raw"].rank(method="first"), 3, labels=["low", "mid", "high"])
        out[f"h{h}_by_size_tercile"] = dd.groupby("rawq").apply(_summ)
        dd["fresh"] = pd.cut(dd["age"], [0, 1, 5, 20, 10000], labels=["1", "2-5", "6-20", ">20"])
        out[f"h{h}_by_age"] = dd.groupby("fresh").apply(_summ)
        sl = stats.linregress(dd["raw"], dd["ex_long"])
        out[f"h{h}_slope_ex_long_on_raw"] = f"slope {sl.slope:.5f} t {sl.slope/sl.stderr:.2f} n {len(dd)}"
    return out
