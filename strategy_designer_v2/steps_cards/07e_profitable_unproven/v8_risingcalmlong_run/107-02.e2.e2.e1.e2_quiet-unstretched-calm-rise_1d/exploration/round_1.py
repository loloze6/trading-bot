import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    out = {}
    B = data["bars"]; T = data["trades"]
    # coin mean daily return over all windows (holding)
    coin_mu = {}
    for c in B:
        rs = []
        for w, b in B[c].items():
            rs.append(b["close"].pct_change().dropna())
        coin_mu[c] = pd.concat(rs).mean()
    rows = []
    for c in B:
        for w, b in B[c].items():
            b = b.reset_index(drop=True)
            nxt = b["close"].shift(-1) / b["close"] - 1
            bk = b["postRebalance_total_value"].shift(-1) / b["postRebalance_total_value"] - 1
            reg = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            pos = b["postRebalance_current_allocation"]
            ts = pd.to_datetime(b["timestamp"])
            d = pd.DataFrame({"coin": c, "win": w, "year": ts.dt.year, "reg": reg, "pos": pos,
                              "cr": nxt, "br": bk, "fc": b["forecast"], "mu": coin_mu[c],
                              "ts": ts})
            rows.append(d.iloc[:-1])
    D = pd.concat(rows)
    R = D[D.reg]
    out["coin-days in regime / total"] = f"{len(R)} / {len(D)}"
    # daily book (mean across coins per day)
    day = R.groupby("ts").agg(br=("br", "mean"), cr=("cr", "mean"), n=("coin", "size"))
    out["book day stats"] = pd.Series({"days": len(day), "book mean bps": day.br.mean()*1e4,
        "hold mean bps": day.cr.mean()*1e4,
        "book sharpe": day.br.mean()/day.br.std()*np.sqrt(365),
        "hold sharpe": day.cr.mean()/day.cr.std()*np.sqrt(365),
        "corr book-hold": day[["br","cr"]].corr().iloc[0,1]})
    R = R.copy()
    R["mkt"] = R.pos * R.mu
    R["tim"] = R.pos * (R.cr - R.mu)
    mk = R.groupby("ts")[["mkt", "tim", "br"]].mean()
    out["decomp bps/day (market rise, timing, book)"] = (mk.mean()*1e4).round(2)
    def grp(k):
        g = R.groupby(k).agg(n=("br", "size"), book_bps=("br", lambda x: x.mean()*1e4),
                             hold_bps=("cr", lambda x: x.mean()*1e4), pos=("pos", "mean"),
                             book_sum=("br", "sum"), tim_bps=("tim", lambda x: x.mean()*1e4))
        return g.round(2)
    out["by coin"] = grp("coin")
    out["by window"] = grp("win")
    out["by year"] = grp("year")
    # forecast >0 vs ==0 days
    R["fpos"] = R.fc > 0
    out["fc>0 vs 0"] = grp("fpos")
    # forward returns at several horizons, grid per window, regime cases
    res = []
    for h in [1, 5, 10, 20, 40]:
        cs = []
        for c in B:
            # coin drift over h on grid all windows
            allr = []
            for w, b in B[c].items():
                cl = b["close"].values
                idx = np.arange(0, len(cl) - h, h)
                allr += list(cl[idx + h] / cl[idx] - 1)
            mu = np.mean(allr) if allr else np.nan
            for w, b in B[c].items():
                b = b.reset_index(drop=True)
                cl = b["close"].values
                r1 = pd.Series(cl).pct_change()
                up20 = (r1 > 0).rolling(20).mean().values
                ret20 = (pd.Series(cl) / pd.Series(cl).shift(20) - 1).values
                vol20 = r1.rolling(20).std().values
                reg = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).values
                for i in range(0, len(cl) - h, h):
                    if reg[i]:
                        cs.append((b["forecast"].iloc[i], cl[i+h]/cl[i]-1-mu, up20[i], ret20[i], vol20[i]))
        X = pd.DataFrame(cs, columns=["fc", "ex", "up20", "ret20", "vol20"]).dropna()
        line = {"h": h, "n": len(X), "mean_ex%": X.ex.mean()*100}
        for v in ["fc", "up20", "ret20", "vol20"]:
            s = stats.linregress(X[v], X.ex)
            line["t_" + v] = s.slope / s.stderr if s.stderr > 0 else np.nan
        hi = X[X.fc > 0].ex; lo = X[X.fc == 0].ex
        line["ex_fc>0%"] = hi.mean()*100; line["n_fc0"] = len(lo); line["ex_fc0%"] = lo.mean()*100 if len(lo) else np.nan
        res.append(line)
    out["horizon scan (regime grid, excess)"] = pd.DataFrame(res).round(3)
    # trades concentration
    tr = []
    for c in T:
        for w, t in T[c].items():
            tt = t.copy(); tt["coin"] = c; tr.append(tt)
    TT = pd.concat(tr)
    p = TT["net_profit_loss_percent"].sort_values(ascending=False)
    out["trades"] = pd.Series({"n": len(p), "sum%": p.sum(), "top5 sum%": p.head(5).sum(),
                               "top10 sum%": p.head(10).sum(), "win share": (p > 0).mean(),
                               "median dur days": TT.duration_minutes.median()/1440})
    return out
