import numpy as np, pandas as pd

def explore(data):
    bars = data["bars"]; days = data["days"]; trades = data["trades"]
    out = {}
    # ---- book daily returns, market part, per coin / window / year
    rows = []
    for c in days:
        for w, d in days[c].items():
            dd = d[["day", "book_return", "coin_return"]].copy()
            dd["coin"] = c; dd["w"] = w
            rows.append(dd)
    D = pd.concat(rows)
    D["day"] = pd.to_datetime(D["day"])
    D["year"] = D["day"].dt.year
    book = D.groupby("day").agg(b=("book_return", "mean"), h=("coin_return", "mean")).dropna()
    out["book mean daily, hold mean daily, n"] = pd.Series({"book": book.b.mean(), "hold": book.h.mean(),
        "book_sharpe": book.b.mean()/book.b.std()*np.sqrt(365), "hold_sharpe": book.h.mean()/book.h.std()*np.sqrt(365), "n": len(book)})
    # bar-level decomposition
    br = []
    for c in bars:
        allr = []
        for w, b in bars[c].items():
            allr.append(b["close"].pct_change().shift(-1))
        mu = pd.concat(allr).mean()
        for w, b in bars[c].items():
            r = b["close"].pct_change().shift(-1)
            a = b["postRebalance_current_allocation"].fillna(0)
            t = pd.to_datetime(b["timestamp"])
            br.append(pd.DataFrame({"coin": c, "w": w, "year": t.dt.year, "gain": a*r, "mkt": a*mu,
                                    "inpos": (a.abs() > 0).astype(int), "regime": b["regime"].values}))
    B = pd.concat(br).dropna(subset=["gain"])
    out["bar gain split total"] = pd.Series({"gain_sum": B.gain.sum(), "market_part_sum": B.mkt.sum(),
                                           "timing_sum": B.gain.sum()-B.mkt.sum(), "share_bars_in_pos": B.inpos.mean()})
    out["by coin"] = B.groupby("coin").agg(gain=("gain", "sum"), mkt=("mkt", "sum"), inpos=("inpos", "mean"))
    out["by window"] = B.groupby("w").agg(gain=("gain", "sum"), mkt=("mkt", "sum"), inpos=("inpos", "mean"))
    out["by year"] = B.groupby("year").agg(gain=("gain", "sum"), mkt=("mkt", "sum"))
    out["gain by regime on bar"] = B.groupby("regime").agg(gain=("gain", "sum"), mkt=("mkt", "sum"), n=("gain", "size"), inpos=("inpos", "mean"))
    # ---- trades concentration
    T = pd.concat([t.assign(coin=c) for c in trades for w, t in trades[c].items() if len(t)])
    p = T["net_profit_loss_percent"].sort_values(ascending=False)
    out["trades"] = pd.Series({"n": len(p), "sum": p.sum(), "top5": p.head(5).sum(), "top10": p.head(10).sum(),
                               "win_share": (p > 0).mean(), "median": p.median(), "mean_dur_days": T.duration_minutes.mean()/1440})
    # ---- cases at several horizons
    H = [6, 18, 36, 60, 120, 180]
    res = []
    grade = []
    for h in H:
        cas = []; allp = []
        for c in bars:
            grid = []
            for w, b in bars[c].items():
                cl = b["close"].values
                idx = np.arange(0, len(cl)-h, h)
                grid.extend(cl[idx+h]/cl[idx]-1)
            drift = np.mean(grid); sd = np.std(grid)
            for w, b in bars[c].items():
                cl = b["close"].values; n = len(cl)
                up = np.r_[False, cl[1:] > cl[:-1]]
                run = np.zeros(n, int)
                for i in range(1, n):
                    run[i] = run[i-1]+1 if up[i] else 0
                prior = np.r_[0, run[:-1]]
                brk = (~up) & (prior >= 1)
                brk[0] = False
                inprof = (b["regime"].values != "chop")
                fwd = np.full(n, np.nan); fwd[:n-h] = cl[h:]/cl[:n-h]-1
                t = pd.to_datetime(b["timestamp"]).dt.floor("D").values
                cell = np.arange(n)//h
                df = pd.DataFrame({"fwd": fwd, "brk": brk & inprof, "prof": inprof, "run": prior, "cell": cell, "day": t})
                df = df.dropna(subset=["fwd"])
                cs = df[df.brk].groupby("cell").head(1)
                cas.append(cs.assign(u=(cs.fwd-drift), s=(cs.fwd-drift)/sd, coin=c, w=w))
                pp = df[df.prof].groupby("cell").head(1)
                allp.append(pp.assign(u=pp.fwd-drift, coin=c, w=w))
        C = pd.concat(cas); P = pd.concat(allp)
        def tday(X):
            ds = (X.u - X.u.mean()).groupby([X.day]).sum()
            return X.u.mean()/(np.sqrt((ds**2).sum())/len(X))
        res.append({"h_bars": h, "cases": len(C), "unusual": C.u.mean(), "t_day": tday(C), "strength": C.s.mean(),
                    "total": C.fwd.mean(), "prof_cells": len(P), "prof_unusual": P.u.mean(), "prof_t": tday(P),
                    "brk_minus_prof": C.u.mean()-P.u.mean()})
        if h in (18, 60):
            C["rb"] = pd.cut(C.run, [0, 1, 2, 3, 5, 30])
            g = C.groupby("rb").agg(n=("u", "size"), unusual=("u", "mean"))
            g.index = g.index.astype(str)
            out[f"grade by run, h{h}"] = g
            out[f"cases by coin h{h}"] = C.groupby("coin").agg(n=("u", "size"), unusual=("u", "mean"))
            P["year"] = pd.to_datetime(P.day).dt.year
            out[f"profile cells by year h{h}"] = P.groupby("year").agg(n=("u", "size"), unusual=("u", "mean"), total=("fwd", "mean"))
    out["horizons: break cases vs all profile bars"] = pd.DataFrame(res).set_index("h_bars")
    return out
