import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values
            n = len(df)
            raw = df.get("debug_info.components.scaled_rise.last_history_value")
            r1 = pd.Series(c).pct_change().values
            vol30 = pd.Series(r1).rolling(30, min_periods=20).std().values
            for i in range(0, n, 5):
                rec = {"coin": coin, "w": w, "year": pd.Timestamp(df["timestamp"].iloc[i]).year,
                       "trend": df["regime_trend"].iloc[i], "agit": df["regime_agitation"].iloc[i],
                       "fc": df["forecast"].iloc[i], "z": r1[i] / vol30[i] if vol30[i] and not np.isnan(vol30[i]) else np.nan,
                       "day": pd.Timestamp(df["timestamp"].iloc[i]).normalize()}
                for h in (1, 3, 5, 10, 20):
                    rec[f"f{h}"] = c[i + h] / c[i] - 1 if i + h < n else np.nan
                rows.append(rec)
    d = pd.DataFrame(rows)
    # coin mean on its 5-grid over all windows
    for h in (1, 3, 5, 10, 20):
        d[f"x{h}"] = d[f"f{h}"] - d.groupby("coin")[f"f{h}"].transform("mean")
    rc = d[(d.trend == "rising") & (d.agit == "calm")].copy()
    act = rc[rc.fc > 0]
    out = {}
    out["n_grid_rc"] = len(rc); out["n_act"] = len(act)
    def sl(g, y="x5", x="fc"):
        g = g.dropna(subset=[y, x])
        if len(g) < 8: return pd.Series({"n": len(g)})
        r = stats.linregress(g[x], g[y])
        return pd.Series({"n": len(g), "slope": r.slope, "t": r.slope / r.stderr, "mean_x": g[y].mean(),
                          "t_mean": g[y].mean() / (g[y].std() / np.sqrt(len(g)))})
    out["horizons_act"] = pd.DataFrame({h: sl(act, f"x{h}") for h in (1, 3, 5, 10, 20)}).T
    out["by_coin"] = act.groupby("coin").apply(sl)
    out["by_year"] = act.groupby("year").apply(sl)
    rc2 = rc.dropna(subset=["z"]).copy()
    rc2["zq"] = pd.qcut(rc2["z"], 5, labels=False)
    out["rc_by_z_quintile"] = rc2.groupby("zq").agg(zmean=("z", "mean"), n=("x5", "count"),
        x5=("x5", "mean"), x10=("x10", "mean"), x20=("x20", "mean"), f5=("f5", "mean"))
    out["rc_all_z_slope"] = pd.DataFrame({h: sl(rc2, f"x{h}", "z") for h in (1, 3, 5, 10, 20)}).T
    act2 = act.copy(); act2["q"] = pd.qcut(act2["fc"].rank(method="first"), 4, labels=False)
    out["act_by_fc_quart"] = act2.groupby("q").agg(fc=("fc", "mean"), n=("x5", "count"), x5=("x5", "mean"), x10=("x10", "mean"))
    out["rc_fc0_vs_pos"] = rc.assign(pos=rc.fc > 0).groupby("pos")[["x5", "x10", "f5"]].mean()
    return out
