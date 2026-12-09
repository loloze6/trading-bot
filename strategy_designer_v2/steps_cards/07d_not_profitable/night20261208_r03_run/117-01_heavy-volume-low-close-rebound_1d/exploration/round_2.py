def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].values; n = len(b)
            vol = b["volume"]; vm = vol.shift(1).rolling(20, min_periods=20).mean()
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            x = (b["high"] - b["close"]) / rng * vol / vm
            r1 = b["close"].pct_change()
            # causal rank of x among own coin-window past 250 down days not possible simply; use forecast
            d = pd.DataFrame({"coin": coin, "w": w, "pos": np.arange(n), "x": x, "r1": r1,
                              "fc": b["forecast"], "trend": b["regime_trend"].astype(str),
                              "alloc": b["postRebalance_current_allocation"],
                              "prev": b["previous_allocation"], "tv": b["postRebalance_total_value"],
                              "r20": b["close"] / b["close"].shift(20) - 1})
            for h in [1, 2, 3]:
                d[f"f{h}"] = pd.Series(c).shift(-h).values / c - 1
            d["ret_next"] = pd.Series(c).shift(-1).values / c - 1
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    dr = {h: D[D["pos"] % h == 0].groupby("coin")[f"f{h}"].mean() for h in [1, 2, 3]}
    for h in [1, 2, 3]:
        D[f"e{h}"] = D[f"f{h}"] - D["coin"].map(dr[h])
    dn = D[(D["r1"] < 0) & (D["fc"] > 0)].copy()
    dn["fb"] = pd.cut(dn["fc"], [0, 5, 10, 15, 19.99, 20.01])
    out["down cases by forecast band: n, e1,e2,e3 %, f1 %"] = dn.groupby("fb", observed=True).agg(
        n=("e1", "size"), e1=("e1", "mean"), e2=("e2", "mean"), e3=("e3", "mean"), f1=("f1", "mean")).assign(
        e1=lambda t: t.e1*100, e2=lambda t: t.e2*100, e3=lambda t: t.e3*100, f1=lambda t: t.f1*100).round(3)
    # strong cases (fc>=15) non-overlapping h=2 grid, day-clustered t
    s = dn[(dn["fc"] >= 15)]
    for h in [1, 2, 3]:
        g = s[s["pos"] % h == 0][["w", "pos", f"e{h}", "coin"]].dropna()
        out[f"fc>=15 grid h{h}: n, mean%, t"] = f"{len(g)}, {100*g[f'e{h}'].mean():.3f}, {stats.ttest_1samp(g[f'e{h}'],0).statistic:.2f}"
    # trend split of strong cases vs condition alone (down days fc<10) per trend
    t = dn.assign(strong=dn["fc"] >= 15).groupby(["trend", "strong"])[["e1", "e2"]].agg(["mean", "size"])
    out["trend x strong: e1,e2"] = (t.xs("mean", axis=1, level=1)*100).round(3).join(t.xs("size", axis=1, level=1)[["e1"]].rename(columns={"e1": "n"}))
    # 20-day prior return split for strong
    s2 = s.dropna(subset=["r20"]).copy()
    s2["r20q"] = pd.qcut(s2["r20"], 3, labels=["down20", "mid20", "up20"])
    out["strong by 20d prior return: e1,e2 %"] = s2.groupby("r20q", observed=True)[["e1", "e2"]].mean().mul(100).round(3)
    # book: drawdowns — weekly
    dd = pd.concat([d.assign(coin=c, w=w) for c, ws in data["days"].items() for w, d in ws.items()])
    br = dd.groupby(["w", "day"])["book_return"].mean().dropna()
    order = sorted(br.index.get_level_values(0).unique(), key=lambda s: int(s[1:]))
    br = pd.concat([br.loc[w] for w in order])
    v = (1 + br).cumprod(); ddn = v / v.cummax() - 1
    out["book max dd %, yearly %"] = f"{100*ddn.min():.1f}, {100*(v.iloc[-1]**(365/len(v))-1):.1f}"
    # where loss: position pnl by forecast band and turnover cost share
    D["pnl"] = D["alloc"] * D["ret_next"]
    D["turn"] = (D["alloc"] - D["prev"]).abs()
    D["fb"] = pd.cut(D["fc"], [-0.01, 0.01, 5, 10, 15, 19.99, 20.01])
    out["by forecast band: gross pnl bps/coin-day, turnover/coin-day, fee bps(0.17%*turn)"] = D.groupby("fb", observed=True).agg(
        pnl=("pnl", "mean"), turn=("turn", "mean"), n=("pnl", "size")).assign(
        pnl=lambda t: t.pnl*1e4, fee=lambda t: t.turn*17, turn=lambda t: t.turn).round(3)
    # mean alloc held when forecast>0
    out["mean alloc in position"] = round(D.loc[D["alloc"] > 0, "alloc"].mean(), 3)
    return out
