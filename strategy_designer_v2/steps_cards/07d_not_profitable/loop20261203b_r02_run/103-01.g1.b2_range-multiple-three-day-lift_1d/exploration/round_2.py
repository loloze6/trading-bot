def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.copy().reset_index(drop=True)
            b["coin"] = coin; b["wn"] = int(w[1:]); b["pos"] = range(len(b))
            b["inreg"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            b["alloc"] = b["postRebalance_current_allocation"].fillna(0)
            v = b["postRebalance_total_value"]
            b["bookret_next"] = v.shift(-1) / v - 1
            b["coinret_next"] = b["close"].shift(-1) / b["close"] - 1
            for h in (3, 5, 10):
                b[f"fwd{h}"] = b["close"].shift(-h) / b["close"] - 1
            rng = b["high"] - b["low"]
            b["rm"] = rng / rng.rolling(20).mean()
            b["dayret"] = b["close"] / b["close"].shift(1) - 1
            b["ret20"] = b["close"] / b["close"].shift(20) - 1
            b["ret5"] = b["close"] / b["close"].shift(5) - 1
            b["ret60"] = b["close"] / b["close"].shift(60) - 1
            b["ma200"] = b["close"].rolling(200, min_periods=60).mean()
            b["gap200"] = b["close"] / b["ma200"] - 1
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    for h in (3, 5, 10):
        g = B[B["pos"] % h == 0]
        d = g.groupby("coin")[f"fwd{h}"].mean()
        B[f"ex{h}"] = B[f"fwd{h}"] - B["coin"].map(d)
    def tday(df, col):
        s = df.groupby("timestamp")[col].apply(lambda x: (x - df[col].mean()).sum())
        n = len(df)
        se = np.sqrt((s**2).sum()) / n if n > 1 else np.nan
        return df[col].mean() / se if se and se > 0 else np.nan
    def summ(df, h):
        c = f"ex{h}"; df = df[df[c].notna()]
        return pd.Series({"n": len(df), "ex%": df[c].mean()*100, "t_day": tday(df, c), "p5%": df[c].quantile(0.05)*100})
    R = B[B["inreg"]].copy()
    # horizons on grids
    res = {}
    for h in (3, 5, 10):
        G = R[R["pos"] % h == 0]
        res[f"h{h} wide"] = summ(G[G.rm > 1], h)
        res[f"h{h} narrow"] = summ(G[G.rm <= 1], h)
        res[f"h{h} wide down"] = summ(G[(G.rm > 1) & (G.dayret < 0)], h)
        res[f"h{h} narrow down"] = summ(G[(G.rm <= 1) & (G.dayret < 0)], h)
        res[f"h{h} wide up"] = summ(G[(G.rm > 1) & (G.dayret > 0)], h)
        res[f"h{h} wide ret5<0"] = summ(G[(G.rm > 1) & (G.ret5 < 0)], h)
        res[f"h{h} narrow ret5<0"] = summ(G[(G.rm <= 1) & (G.ret5 < 0)], h)
        res[f"h{h} wide ret5>0"] = summ(G[(G.rm > 1) & (G.ret5 > 0)], h)
    out["grid cases by condition"] = pd.DataFrame(res).T
    # all-bars (overlapping) larger sample, informative
    res2 = {}
    for nm, m in {"wide": R.rm > 1, "wide down": (R.rm > 1) & (R.dayret < 0), "wide up": (R.rm > 1) & (R.dayret > 0),
                  "narrow down": (R.rm <= 1) & (R.dayret < 0), "narrow up": (R.rm <= 1) & (R.dayret > 0)}.items():
        res2[nm] = summ(R[m], 3)
    out["overlapping 3d (info only)"] = pd.DataFrame(res2).T
    # w18 fall: profile of held days
    W = R[R.wn == 18]
    out["w18 by coin"] = W.groupby("coin").agg(days=("alloc", "size"), alloc=("alloc", "mean"), book=("bookret_next", lambda x: x.sum()*100), hold=("coinret_next", lambda x: x.sum()*100), ret60=("ret60", "mean"), gap200=("gap200", "mean"))
    # simulated variants: position kept only if last signal day (rm>1 within past 3 bars incl today) met condition
    def variant(cond):
        parts = []
        for (c, w), b in B.groupby(["coin", "wn"]):
            b = b.sort_values("pos")
            sig = (b.rm > 1) & b.inreg
            lastcond = pd.Series(np.where(sig, cond.loc[b.index].astype(float), np.nan), index=b.index).ffill(limit=2).fillna(0)
            parts.append(lastcond)
        return pd.concat(parts)
    def book(mask):
        x = R.copy(); x["r"] = x.alloc * x.coinret_next * mask.loc[x.index]
        x = x[x.coinret_next.notna()]
        d = x.groupby(["wn", "timestamp"])["r"].mean().sort_index()
        val = (1 + d).cumprod(); dd = (val / val.cummax() - 1).min()
        yr = val.iloc[-1] ** (365 / len(d)) - 1
        w18 = d.loc[18].sum() if 18 in d.index.get_level_values(0) else np.nan
        return pd.Series({"mean bps": d.mean()*1e4, "sharpe": d.mean()/d.std()*np.sqrt(365), "maxdd%": dd*100, "yearly%": yr*100, "calmar": yr/-dd, "w18 sum%": w18*100, "inpos share": (x.alloc*mask.loc[x.index] > 0).mean()})
    one = pd.Series(1.0, index=B.index)
    out["book variants (approx, gross)"] = pd.DataFrame({
        "as tested": book(one),
        "only wide down days": book(variant(B.dayret < 0)),
        "only after ret5<0": book(variant(B.ret5 < 0)),
        "only after ret5>0": book(variant(B.ret5 > 0)),
        "rm<=2 only": book(variant(B.rm <= 2)),
    }).T
    return out
