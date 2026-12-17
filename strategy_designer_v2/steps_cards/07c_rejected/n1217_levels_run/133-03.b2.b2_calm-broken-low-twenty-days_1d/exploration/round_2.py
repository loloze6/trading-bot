import numpy as np, pandas as pd

H = [5, 10, 20]

def _drift(data):
    d = {}
    for coin, wins in data["bars"].items():
        for h in H:
            r = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    r.append(c[i + h] / c[i] - 1)
            d[(coin, h)] = (np.mean(r), np.std(r, ddof=1), np.median(r))
    return d

def _summ(g):
    d = g.groupby("day")["ex"].sum()
    nd = len(d); m = g["ex"].mean()
    se = d.std(ddof=1) / np.sqrt(nd) * nd / len(g) if nd > 1 else np.nan
    return pd.Series(dict(cases=len(g), days=nd, mean_ex_long=m, t=m / se if se else np.nan,
                          mean_total=g["ret"].mean(), median_total=g["ret"].median(),
                          share_up=(g["ret"] > 0).mean()))

def explore(data):
    dr = _drift(data)
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; n = len(c)
            ts = pd.to_datetime(b["timestamp"])
            raw = b.get("debug_info.components.broken_low.last_history_value")
            sit = (raw.notna() & (raw > 0)).values if raw is not None else np.zeros(n, bool)
            calm = (b["regime_agitation"] == "calm").values
            f = b["forecast"].fillna(0).values
            # step-5 style signal: short forecast magnitude rising >= 2 from its low since last bet
            sig = np.zeros(n, bool); lo = 0.0
            for i in range(n):
                mag = max(-f[i], 0.0)
                if mag - lo >= 2:
                    sig[i] = True; lo = mag
                else:
                    lo = min(lo, mag)
            for h in H:
                m, s, md = dr[(coin, h)]
                for start in range(0, n, h):
                    for kind, mask in [("calm_all", calm), ("calm_no_situation", calm & ~sit),
                                       ("situation_first", sit), ("step5_signal", sig)]:
                        idx = [i for i in range(start, min(start + h, n)) if mask[i]]
                        if kind == "calm_all" or kind == "calm_no_situation":
                            idx = [start] if mask[start] else []
                        if not idx: continue
                        i = idx[0]
                        if i + h >= n: continue
                        ret = c[i + h] / c[i] - 1
                        rows.append(dict(kind=kind, h=h, coin=coin, window=w, ret=ret,
                                         ex=ret - m, ex_med=ret - md, trend=b["regime_trend"].iloc[i],
                                         year=ts.iloc[i].year, day=ts.iloc[i].normalize()))
    df = pd.DataFrame(rows)
    out = {}
    out["by_kind_h"] = df.groupby(["kind", "h"]).apply(_summ)
    d20 = df[(df.h == 20)]
    out["h20_calm_all_by_trend"] = d20[d20.kind == "calm_all"].groupby("trend").apply(_summ)
    out["h20_calm_all_by_year"] = d20[d20.kind == "calm_all"].groupby("year").apply(_summ)
    s = d20[d20.kind == "situation_first"]
    out["h20_situation_ex_median_drift"] = f"mean ret-median_drift {s.ex_med.mean():.4f}, n {len(s)}"
    out["h20_step5_by_year"] = d20[d20.kind == "step5_signal"].groupby("year").apply(_summ)
    # book's trades
    tr = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            if len(t): tr.append(t.assign(coin=coin))
    if tr:
        T = pd.concat(tr)
        T["days"] = T["duration_minutes"] / 1440
        out["trades"] = T.groupby("side").agg(n=("coin", "size"), mean_pl=("profit_loss_percent", "mean"),
                                              median_pl=("profit_loss_percent", "median"),
                                              mean_net=("net_profit_loss_percent", "mean"),
                                              mean_days=("days", "mean"))
    return out
