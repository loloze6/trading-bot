import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    H = [1, 3, 5, 10]
    rows = []
    drift = {}
    usual = {}
    for coin, ws in bars.items():
        for h in H:
            rs = []
            for w, df in ws.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
            usual[(coin, h)] = np.std(rs, ddof=1) if len(rs) > 1 else np.nan
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            v = df["volume"].astype(float).values
            lo = df["low"].values; c = df["close"].values
            base = pd.Series(v).rolling(20).mean().shift(1).values
            ratio = v / base
            fa = ((df["regime_trend"] == "falling") & (df["regime_agitation"] == "agitated")).values
            n = len(df)
            for t in range(n):
                if not fa[t]:
                    continue
                # most recent climax 1..4 days back
                best = None
                for k in range(1, 5):
                    j = t - k
                    if j < 0: break
                    if np.isfinite(ratio[j]) and ratio[j] >= 2:
                        best = j; break
                if best is None:
                    continue
                j = best
                held = bool(np.all(c[j+1:t+1] >= lo[j]))
                fade = np.log(v[j] / np.mean(v[j+1:t+1]))
                ret_before = c[j] / c[max(0, j-5)] - 1
                climax_ret = c[j] / c[j-1] - 1 if j > 0 else np.nan
                since = c[t] / c[j] - 1
                rec = dict(coin=coin, w=w, t=t, k=t-j, held=held, fade=fade, cratio=ratio[j],
                           ret_before=ret_before, climax_ret=climax_ret, since=since,
                           year=pd.Timestamp(df["timestamp"].iloc[t]).year,
                           fc=df["forecast"].iloc[t])
                for h in H:
                    if t + h < n:
                        rec[f"r{h}"] = c[t+h] / c[t] - 1 - drift[(coin, h)]
                        rec[f"cell{h}"] = t // h
                rows.append(rec)
    D = pd.DataFrame(rows)
    out = {}
    out["n_rows"] = len(D)
    def summ(sub, h):
        s = sub.dropna(subset=[f"r{h}"])
        s = s.drop_duplicates(subset=["coin", "w", f"cell{h}"])
        x = s[f"r{h}"]
        if len(x) < 3: return pd.Series({"n": len(x)})
        return pd.Series({"n": len(x), "mean%": 100*x.mean(), "t": x.mean()/(x.std(ddof=1)/np.sqrt(len(x))), "hit": (x>0).mean()})
    tab = []
    for h in H:
        for name, sub in [("all", D), ("held", D[D.held]), ("broken", D[~D.held])]:
            r = summ(sub, h); r["h"] = h; r["grp"] = name; tab.append(r)
    out["by_h_held"] = pd.DataFrame(tab)
    # fade terciles among held, h5 and h10
    Dh = D[D.held].copy()
    Dh["fq"] = pd.qcut(Dh["fade"], 3, labels=["low", "mid", "high"])
    tab = []
    for h in [3, 5, 10]:
        for q, sub in Dh.groupby("fq", observed=True):
            r = summ(sub, h); r["h"] = h; r["fade"] = q; tab.append(r)
    out["held_fade_terc"] = pd.DataFrame(tab)
    # climax day direction: down climax vs up climax
    tab = []
    for h in [3, 5, 10]:
        for name, sub in [("climax_down", D[D.climax_ret < 0]), ("climax_up", D[D.climax_ret >= 0])]:
            r = summ(sub, h); r["h"] = h; r["grp"] = name; tab.append(r)
    out["climax_dir"] = pd.DataFrame(tab)
    # since-climax return terciles
    D["sq"] = pd.qcut(D["since"], 3, labels=["fell", "mid", "rose"])
    tab = []
    for h in [3, 5, 10]:
        for q, sub in D.groupby("sq", observed=True):
            r = summ(sub, h); r["h"] = h; r["since"] = q; tab.append(r)
    out["since_terc"] = pd.DataFrame(tab)
    tab = []
    for coin, sub in D.groupby("coin"):
        r = summ(sub, 5); r["coin"] = coin; tab.append(r)
    for y, sub in D.groupby("year"):
        r = summ(sub, 5); r["year"] = y; tab.append(r)
    out["by_coin_year_h5"] = pd.DataFrame(tab)
    # baseline: all falling agitated bars, non-overlapping grid
    tab = []
    for h in H:
        rs = []
        for coin, ws in bars.items():
            for w, df in ws.items():
                c = df["close"].values
                fa = ((df["regime_trend"] == "falling") & (df["regime_agitation"] == "agitated")).values
                for i in range(0, len(c) - h, h):
                    if fa[i]: rs.append(c[i+h]/c[i]-1-drift[(coin, h)])
        x = np.array(rs)
        tab.append({"h": h, "n": len(x), "mean%": 100*x.mean(), "t": x.mean()/(x.std(ddof=1)/np.sqrt(len(x)))})
    out["fa_baseline"] = pd.DataFrame(tab)
    return out
