import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            vr = r.rolling(20).std() / r.shift(20).rolling(365, min_periods=100).std()
            d = pd.DataFrame({
                "coin": coin, "win": w, "ts": pd.to_datetime(b["timestamp"]),
                "pos": b["postRebalance_current_allocation"].astype(float),
                "fc": b["forecast"].astype(float),
                "reg": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm"),
                "vr": vr, "vol20": r.rolling(20).std(),
                "ret20": c/c.shift(20) - 1,
                "f10": c.shift(-10)/c - 1, "f20": c.shift(-20)/c - 1, "f30": c.shift(-30)/c - 1,
                "i": np.arange(len(b)),
            })
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    # all-window drift per coin for each horizon (non-overlapping grid, all bars)
    res = {}
    for h, step in [("f10", 10), ("f20", 20), ("f30", 30)]:
        drift = D[D.i % step == 0].groupby("coin")[h].mean()
        sd = D[D.i % step == 0].groupby("coin")[h].std()
        G = D[(D.i % step == 0) & D.reg].dropna(subset=[h, "vr"]).copy()
        G["ex"] = G[h] - G.coin.map(drift)
        G["q"] = -np.log(G.vr)  # quietness
        s = stats.linregress(G.q, G.ex)
        sig = G[G.fc > 0]
        dd = sig.groupby(sig.ts.dt.floor("D")).ex.sum()
        res[h] = {"n_grid": len(G), "slope_quiet": s.slope, "t_quiet": s.slope / s.stderr,
                  "n_signal": len(sig), "unusual_mean": sig.ex.mean(),
                  "t_unusual_day": dd.mean() / (dd.std() / np.sqrt(len(dd))) * len(dd) / len(sig) * np.sqrt(len(sig)/len(dd)) if len(dd) > 2 else np.nan,
                  "total_mean": sig[h].mean(),
                  "strength": (sig.ex / sig.coin.map(sd)).mean(),
                  "flat_ex_mean": G[G.fc <= 0].ex.mean(), "n_flat": (G.fc <= 0).sum()}
    out["by horizon: quietness slope and signal size (own step grid)"] = pd.DataFrame(res).T
    # tercile of quietness vs excess f20, step 20 grid
    drift20 = D[D.i % 20 == 0].groupby("coin")["f20"].mean()
    G = D[(D.i % 20 == 0) & D.reg].dropna(subset=["f20", "vr"]).copy()
    G["ex"] = G.f20 - G.coin.map(drift20)
    G["terc"] = pd.qcut(G.vr, 3, labels=["quiet", "mid", "loud"])
    out["f20 excess by vr tercile (step-20 grid, regime)"] = G.groupby("terc").agg(
        n=("ex", "size"), ex=("ex", "mean"), vr=("vr", "mean"), ret20=("ret20", "mean"))
    # per coin and per window sign of quietness slope at 20d using step-10 grid (more cases)
    drift20b = D[D.i % 20 == 0].groupby("coin")["f20"].mean()
    H = D[(D.i % 10 == 0) & D.reg].dropna(subset=["f20", "vr"]).copy()
    H["ex"] = H.f20 - H.coin.map(drift20b)
    H["q"] = -np.log(H.vr)
    pc = {}
    for k, g in H.groupby("coin"):
        if len(g) >= 8:
            pc[k] = {"n": len(g), "corr": np.corrcoef(g.q, g.ex)[0, 1], "ex_mean": g.ex.mean()}
    out["per coin corr(quiet, f20 excess), step-10 grid"] = pd.DataFrame(pc).T
    pw = {}
    for k, g in H.groupby("win"):
        if len(g) >= 6:
            pw[k] = {"n": len(g), "corr": np.corrcoef(g.q, g.ex)[0, 1]}
    out["per window corr(quiet, f20 excess)"] = pd.DataFrame(pw).T
    # without BTC
    Hn = H[H.coin != "BTCUSD"]
    s = stats.linregress(Hn.q, Hn.ex)
    out["f20 quiet slope excluding BTC (step-10 grid)"] = f"slope {s.slope:.4f} t {s.slope/s.stderr:.2f} n {len(Hn)}"
    # absolute vol vs relative: within regime, does low absolute vol20 predict?
    s2 = stats.linregress(-np.log(H.vol20), H.ex)
    out["f20 on -log(vol20) absolute"] = f"slope {s2.slope:.4f} t {s2.slope/s2.stderr:.2f} n {len(H)}"
    return out
