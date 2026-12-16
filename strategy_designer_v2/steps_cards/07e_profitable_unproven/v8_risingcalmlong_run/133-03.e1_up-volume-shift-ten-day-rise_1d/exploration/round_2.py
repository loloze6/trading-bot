def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    FC = "debug_info.components.up_share_change.post_pipeline_value"
    RAW = "debug_info.components.up_share_change.last_history_value"
    out = {}
    # coin mean returns over all windows per horizon (holding)
    def fwd(b, h): return b["close"].shift(-h) / b["close"] - 1
    cm = {}
    for c, ws in bars.items():
        for h in [5, 10]:
            vals = []
            for w, b in ws.items():
                b = b.reset_index(drop=True)
                idx = np.arange(0, len(b), h)
                vals.append(fwd(b, h).values[idx])
            v = np.concatenate(vals); cm[(c, h)] = np.nanmean(v)
    G = []
    D = []
    for c, ws in bars.items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            r1 = b["close"].pct_change()
            up = (r1 > 0).astype(float); vol = b["volume"]
            upv = (vol * up)
            share10 = upv.rolling(10).sum() / vol.rolling(10).sum()
            share30 = upv.rolling(30).sum() / vol.rolling(30).sum()
            share20prev = upv.shift(10).rolling(20).sum() / vol.shift(10).rolling(20).sum()
            ret10 = b["close"] / b["close"].shift(10) - 1
            ret30 = b["close"] / b["close"].shift(30) - 1
            upfrac10 = up.rolling(10).mean()
            vr = vol.rolling(10).mean() / vol.rolling(60, min_periods=30).mean()
            sd = r1.rolling(30).std()
            inreg = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).values
            frame = pd.DataFrame({"coin": c, "share10": share10, "share30": share30,
                                  "chg": share10 - share20prev, "ret10s": ret10 / (sd * np.sqrt(10)),
                                  "ret30s": ret30 / (sd * np.sqrt(30)), "upfrac10": upfrac10,
                                  "volratio": vr, "fc": b[FC] if FC in b else np.nan, "inreg": inreg,
                                  "pos": b["postRebalance_current_allocation"].fillna(0)})
            for h in [5, 10]:
                idx = np.arange(0, len(b), h)
                g = frame.iloc[idx].copy(); g["h"] = h
                g["fwd"] = fwd(b, h).values[idx]
                g["ex"] = g["fwd"] - cm[(c, h)]
                g["day"] = pd.to_datetime(b["timestamp"]).dt.normalize().values[idx]
                G.append(g)
            # daily book attribution in regime by position size tercile
            nxt = r1.shift(-1)
            bk = b["postRebalance_total_value"].shift(-1) / b["postRebalance_total_value"] - 1
            D.append(pd.DataFrame({"coin": c, "inreg": inreg, "pos": frame["pos"], "nxt": nxt, "bk": bk,
                                   "fc": frame["fc"], "ret10s": frame["ret10s"], "share10": share10}))
    G = pd.concat(G); G = G[G.inreg & G.fwd.notna()]
    res = []
    for h in [5, 10]:
        g = G[G.h == h]
        for v in ["share10", "share30", "chg", "ret10s", "ret30s", "upfrac10", "volratio", "fc"]:
            gg = g.dropna(subset=[v, "ex"])
            r, p = stats.spearmanr(gg[v], gg["ex"])
            sl = stats.linregress((gg[v] - gg[v].mean()) / gg[v].std(), gg["ex"])
            res.append({"h": h, "var": v, "n": len(gg), "spearman": r, "p": p, "slope_per_sd": sl.slope, "t": sl.slope / sl.stderr})
    out["univariate in-regime grid (excess fwd)"] = pd.DataFrame(res).round(4)
    # partial: share10 / chg controlling ret10s
    mres = []
    for h in [5, 10]:
        g = G[G.h == h].dropna(subset=["share10", "chg", "ret10s", "ret30s", "ex"])
        for v in ["share10", "chg"]:
            X = np.column_stack([np.ones(len(g)), (g[v]-g[v].mean())/g[v].std(), (g.ret10s-g.ret10s.mean())/g.ret10s.std(), (g.ret30s-g.ret30s.mean())/g.ret30s.std()])
            y = g.ex.values
            beta, *_ = np.linalg.lstsq(X, y, rcond=None)
            resid = y - X @ beta
            s2 = resid @ resid / (len(y) - X.shape[1])
            se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
            mres.append({"h": h, "var": v, "n": len(g), "b_var": beta[1], "t_var": beta[1]/se[1], "b_ret10": beta[2], "t_ret10": beta[2]/se[2], "b_ret30": beta[3], "t_ret30": beta[3]/se[3]})
    out["multivariate (std vars)"] = pd.DataFrame(mres).round(4)
    for v in ["share10", "ret10s"]:
        g = G[G.h == 10].dropna(subset=[v]).copy()
        g["q"] = pd.qcut(g[v], 4, labels=False)
        out[f"{v} quartile h10"] = g.groupby("q").agg(n=("ex", "size"), ex_mean=("ex", "mean"), ex_med=("ex", "median"), vmean=(v, "mean")).round(4)
    D = pd.concat(D); D = D[D.inreg & D.nxt.notna()]
    D["pq"] = pd.cut(D.pos, [-1, 1e-6, 0.5, 1.0, 10], labels=["flat", "0-0.5", "0.5-1", ">1"])
    out["by position size, in regime"] = D.groupby("pq", observed=True).agg(n=("nxt", "size"), nxt_bps=("nxt", lambda x: x.mean()*1e4), bk_sum=("bk", "sum"), pos_mean=("pos", "mean")).round(4)
    out["corr fc vs ret10s, share10 (in regime, fc not null)"] = D.dropna(subset=["fc", "ret10s", "share10"])[["fc", "ret10s", "share10"]].corr(method="spearman").round(3)
    return out
