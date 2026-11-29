import numpy as np
import pandas as pd

def explore(data):
    bars = data["bars"]; days = data["days"]
    out = {}

    # ---------- book decomposition: market rise vs timing ----------
    rows = []
    for c in bars:
        allr = []
        for w, b in bars[c].items():
            r = b["close"].pct_change().values
            allr.append(r[1:])
        mu_bar = np.nanmean(np.concatenate(allr))
        for w, b in bars[c].items():
            b = b.copy()
            ret_next = b["close"].shift(-1) / b["close"] - 1
            a = b["postRebalance_current_allocation"].fillna(0)
            b["gain"] = a * ret_next
            b["mkt"] = a * mu_bar
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["inpos"] = (a.abs() > 1e-9) | (b["previous_allocation"].fillna(0).abs() > 1e-9)
            g = b.groupby("day").agg(gain=("gain", "sum"), mkt=("mkt", "sum"),
                                     inpos=("inpos", "max"), year=("year", "first"),
                                     reg=("regime", lambda s: (s != "chop").mean()))
            g["coin"] = c; g["window"] = w
            rows.append(g.reset_index())
    D = pd.concat(rows)
    out["book_decomp"] = pd.Series({
        "mean_daily_gain_coin_days": D["gain"].mean(),
        "mean_daily_market_part": D["mkt"].mean(),
        "timing_part": D["gain"].mean() - D["mkt"].mean(),
        "share_days_in_pos": D["inpos"].mean(),
        "t_timing": ((D["gain"] - D["mkt"]).mean() / ((D["gain"] - D["mkt"]).std() / np.sqrt(len(D)))),
    })
    out["by_coin"] = D.groupby("coin").agg(sum_gain=("gain", "sum"), sum_mkt=("mkt", "sum"),
                                           days=("gain", "size"), inpos=("inpos", "mean"))
    out["by_year"] = D.groupby("year").agg(sum_gain=("gain", "sum"), sum_mkt=("mkt", "sum"),
                                           inpos=("inpos", "mean"))
    out["by_window"] = D.groupby("window").agg(sum_gain=("gain", "sum"), sum_mkt=("mkt", "sum"))

    # ---------- trades concentration ----------
    T = []
    for c in data["trades"]:
        for w, t in data["trades"][c].items():
            if len(t):
                tt = t.copy(); tt["coin"] = c; T.append(tt)
    T = pd.concat(T)
    p = T["net_profit_loss_percent"].sort_values(ascending=False)
    out["trades"] = pd.Series({"n": len(p), "sum": p.sum(), "top10_sum": p.head(10).sum(),
                               "top5pct_sum": p.head(max(1, len(p)//20)).sum(),
                               "win_rate": (p > 0).mean(), "mean": p.mean(), "median": p.median(),
                               "long_share": (T["side"] == "LONG").mean()})

    # ---------- events: run length, dip depth, horizons ----------
    H = [6, 18, 36, 72]
    ev = []
    base = []
    for c in bars:
        # drift per horizon over all windows, non-overlapping
        drift = {}
        for h in H:
            rr = []
            for w, b in bars[c].items():
                cl = b["close"].values
                idx = np.arange(0, len(cl) - h, h)
                rr.append(cl[idx + h] / cl[idx] - 1)
            drift[h] = np.mean(np.concatenate(rr))
        for w, b in bars[c].items():
            cl = b["close"].values
            n = len(cl)
            r = np.r_[np.nan, cl[1:] / cl[:-1] - 1]
            sd = pd.Series(r).rolling(120).std().values
            # run of up closes before bar
            run = np.zeros(n); upr = np.zeros(n); cnt = 0; st = None
            for i in range(1, n):
                if r[i] > 0:
                    cnt += 1
                else:
                    run[i] = cnt
                    upr[i] = cl[i-1] / cl[i-1-cnt] - 1 if cnt > 0 else 0
                    cnt = 0
            inprof = (b["regime"].values != "chop")
            day = pd.to_datetime(b["timestamp"]).dt.floor("D").values
            for h in H:
                fr = np.full(n, np.nan)
                fr[:n-h] = cl[h:] / cl[:n-h] - 1
                cell = np.arange(n) // h
                df = pd.DataFrame({"run": run, "upr": upr, "dip": -r / sd, "fr": fr - drift[h],
                                   "tot": fr, "usual": np.nan, "inprof": inprof, "cell": cell,
                                   "day": day, "isdown": (r <= 0) & (run >= 2)})
                df["coin"] = c; df["window"] = w; df["h"] = h
                e = df[df["isdown"]].dropna(subset=["fr"]).groupby("cell").head(1)
                ev.append(e)
                g = df.iloc[np.arange(0, n - h, h)].dropna(subset=["fr"])
                base.append(g)
    E = pd.concat(ev); B = pd.concat(base)

    def ct(d):
        s = d.groupby(["day"])["fr"].sum()
        m = d["fr"].mean(); G = len(s)
        se = np.sqrt((s - m * d.groupby("day")["fr"].size()).pow(2).sum() * G / (G - 1)) / len(d)
        return pd.Series({"n": len(d), "days": G, "mean_unusual": m, "t": m / se if se > 0 else np.nan,
                          "mean_total": d["tot"].mean()})

    out["events_by_h_prof"] = E.groupby(["h", "inprof"]).apply(ct)
    out["allbars_by_h_prof"] = B.groupby(["h", "inprof"]).apply(ct)
    E["runb"] = E["run"].clip(upper=6)
    out["events_runlen_h18"] = E[E.h == 18].groupby(["inprof", "runb"]).apply(ct)
    out["events_runlen_h36"] = E[E.h == 36].groupby(["inprof", "runb"]).apply(ct)
    E18 = E[(E.h == 18)].dropna(subset=["dip"]).copy()
    E18["dipq"] = E18.groupby("inprof")["dip"].transform(lambda s: pd.qcut(s, 4, labels=False, duplicates="drop"))
    out["events_dipq_h18"] = E18.groupby(["inprof", "dipq"]).apply(ct)
    return out
