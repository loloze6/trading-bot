def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    h = 2
    rows = []
    for coin, wins in data["bars"].items():
        rr = []
        for w, b in wins.items():
            c = b["close"].values
            idx = np.arange(0, len(c) - h, h)
            rr.extend(c[idx + h] / c[idx] - 1)
        drift = np.mean(rr)
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            pc = b["close"].shift(1)
            rng = b["high"] - b["low"]
            mr = rng.shift(1).rolling(30, min_periods=20).mean()
            ret = b["close"] / pc - 1
            cl = (b["close"] - b["low"]) / rng.replace(0, np.nan)
            sz = (b["close"] - pc) / mr
            score = sz.clip(lower=0) * cl
            reg = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            fwd = b["close"].shift(-h) / b["close"] - 1
            pos = np.arange(len(b))
            f = b["forecast"]
            # plan cases: rise of -forecast by >=2 from lowest since last bet, reset when flat
            nf = (-f).clip(lower=0).values
            case = np.zeros(len(b), bool); lo = 0.0; lastcell = -1
            for i in range(len(b)):
                if nf[i] == 0:
                    lo = 0.0; continue
                if nf[i] - lo >= 2:
                    cell = i // h
                    if cell != lastcell:
                        case[i] = True; lastcell = cell
                    lo = nf[i]
                else:
                    lo = min(lo, nf[i])
            yr = pd.to_datetime(b["timestamp"]).dt.year
            d = pd.DataFrame({"coin": coin, "win": w, "year": yr, "reg": reg, "ret": ret, "sz": sz, "cl": cl,
                              "score": score, "nf": -f, "case": case, "grid": pos % h == 0,
                              "un": fwd - drift, "tot": fwd, "t": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                              "alloc": b["postRebalance_current_allocation"]})
            rows.append(d[fwd.notna() & sz.notna()])
    D = pd.concat(rows)
    def summ(g):
        x = g["un"]; m = x.mean()
        dev = g.assign(dv=g["un"] - m).groupby("t")["dv"].sum()
        se = np.sqrt((dev**2).sum()) / len(x) if len(x) > 1 else np.nan
        return pd.Series({"n": len(x), "days": g["t"].nunique(), "mean_un_long_%": 100*m,
                          "t_long": m/se if se else np.nan, "mean_tot_%": 100*g["tot"].mean()})
    out = {}
    R = D[D.reg]
    upR = R[R.ret > 0]
    out["corr -forecast vs score, regime up days (all bars)"] = pd.Series({
        "spearman": stats.spearmanr(upR["nf"], upR["score"])[0],
        "share up days with -forecast>0": (upR["nf"] > 0).mean(),
        "share down days with -forecast>0": (R[R.ret <= 0]["nf"] > 0).mean(),
        "n_up": len(upR)})
    C = D[D.case]
    out["plan cases (explore half): by up/down day and in regime"] = C.groupby([C.reg, C.ret > 0]).apply(summ)
    G = R[R.grid]
    G = G.assign(clb=pd.cut(G["cl"], [-0.01, 0.25, 0.5, 0.75, 1.01], labels=["c0-25", "c25-50", "c50-75", "c75-100"]))
    out["regime grid: all days by close location"] = G.groupby("clb").apply(summ)
    Gu = G[G.ret > 0]
    out["regime grid: up days by close location"] = Gu.groupby("clb").apply(summ)
    hi = Gu[Gu.cl > 0.75]
    out["up days close top quarter, by coin"] = hi.groupby("coin").apply(summ)
    out["up days close top quarter, by year"] = hi.groupby("year").apply(summ)
    out["spearman cl vs un, regime grid all days"] = pd.Series(stats.spearmanr(G["cl"], G["un"]), index=["rho", "p"])
    out["spearman cl vs un, up days"] = pd.Series(stats.spearmanr(Gu["cl"], Gu["un"]), index=["rho", "p"])
    # book: realised short returns per forecast-size tercile
    act = R[R.alloc < 0]
    out["book: share of regime bars short"] = len(act) / len(R)
    return out
