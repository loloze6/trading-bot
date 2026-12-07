import numpy as np, pandas as pd, json, ast
from scipy import stats

def parse_comp(v):
    if isinstance(v, dict): d = v
    elif isinstance(v, str):
        try: d = json.loads(v)
        except Exception:
            try: d = ast.literal_eval(v)
            except Exception: return np.nan
    else: return np.nan
    try: return float(d["stretch_age"]["last_history_value"])
    except Exception: return np.nan

def clustered(y, x, day):
    X = np.column_stack([np.ones(len(x)), x])
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    e = y - X @ beta
    XtXi = np.linalg.inv(X.T @ X)
    S = np.zeros((2, 2))
    for _, idx in pd.Series(np.arange(len(y))).groupby(day.values):
        g = (X[idx.values] * e[idx.values][:, None]).sum(0)
        S += np.outer(g, g)
    V = XtXi @ S @ XtXi
    return beta[1], beta[1] / np.sqrt(V[1, 1]), len(y)

def explore(data):
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            o, h, l, c = b["open"], b["high"], b["low"], b["close"]
            atr = (h - l).rolling(14, min_periods=7).mean()
            fa = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).astype(int)
            grp = (fa != fa.shift()).cumsum()
            age = fa.groupby(grp).cumsum()
            comp = b["debug_info.components"].map(parse_comp) if "debug_info.components" in b else np.nan
            dd = c / c.cummax() - 1
            dd60 = c / c.rolling(60, min_periods=20).max() - 1
            d = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                              "ts": pd.to_datetime(b["timestamp"]), "fa": fa, "age": age, "sage": comp,
                              "shadow_atr": (np.minimum(o, c) - l) / atr,
                              "dd60": dd60, "nwin": len(b)})
            for hz in [1, 3, 5, 10]:
                d[f"f{hz}"] = c.shift(-hz) / c - 1
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    D["day"] = D["ts"].dt.floor("D"); D["year"] = D["ts"].dt.year
    out = {}
    F0 = D[D["fa"] == 1]
    out["sage vs my age"] = pd.DataFrame({
        "corr": [F0[["sage", "age"]].dropna().corr().iloc[0, 1]],
        "sage_mean": [F0["sage"].mean()], "sage_max": [F0["sage"].max()],
        "age_mean": [F0["age"].mean()], "age_max": [F0["age"].max()],
        "sage_na_share": [F0["sage"].isna().mean()], "win_len_median": [D.groupby(["coin","win"])["nwin"].first().median()]})
    res = []
    for hz in [1, 3, 5, 10]:
        G = D[D["pos"] % hz == 0].copy()
        drift = G.groupby("coin")[f"f{hz}"].mean(); sd = G.groupby("coin")[f"f{hz}"].std()
        G["ex"] = (G[f"f{hz}"] - G["coin"].map(drift)) / G["coin"].map(sd)
        G["exr"] = G[f"f{hz}"] - G["coin"].map(drift)
        F = G[G["fa"] == 1]
        for var in ["age", "sage", "dd60", "shadow_atr"]:
            S = F[["ex", var, "day"]].dropna()
            if len(S) < 20: continue
            b_, t, n = clustered(S["ex"].values, S[var].values, S["day"])
            res.append({"h": hz, "var": var, "slope": b_, "t": t, "n": n, "days": S["day"].nunique()})
        # binned
        for lo, hi in [(0, 10), (10, 20), (20, 40), (40, 1000)]:
            s = F[(F["age"] > lo) & (F["age"] <= hi)]["exr"].dropna()
            res.append({"h": hz, "var": f"age({lo},{hi}] mean raw excess", "slope": s.mean(), "t": s.mean()/(s.std()/np.sqrt(len(s))) if len(s)>2 else np.nan, "n": len(s), "days": np.nan})
    out["slopes h"] = pd.DataFrame(res)
    G = D[D["pos"] % 5 == 0].copy()
    drift = G.groupby("coin")["f5"].mean(); sd = G.groupby("coin")["f5"].std()
    G["ex"] = (G["f5"] - G["coin"].map(drift)) / G["coin"].map(sd)
    F = G[G["fa"] == 1].dropna(subset=["ex"])
    F["old"] = F["age"] > 20
    out["h5 age>20 vs <=20 by coin"] = F.groupby(["coin", "old"])["ex"].agg(["mean", "count"]).unstack()
    out["h5 age>20 vs <=20 by year"] = F.groupby(["year", "old"])["ex"].agg(["mean", "count"]).unstack()
    out["h5 by dd60 tercile"] = F.groupby(pd.qcut(F["dd60"], 3))["ex"].agg(["mean", "count"])
    out["h5 sage bins"] = F.groupby(pd.cut(F["sage"], [-1000, 0, 10, 30, 60, 120, 1000]))["ex"].agg(["mean", "count"])
    # long shadow top tercile, h1 all fa days
    A = D[D["fa"] == 1].copy()
    A["ex1"] = A["f1"] - A["coin"].map(D.groupby("coin")["f1"].mean())
    A["ex5"] = A["f5"] - A["coin"].map(D.groupby("coin")["f5"].mean())
    out["all fa days shadow tercile h1/h5 excess"] = A.groupby(pd.qcut(A["shadow_atr"], 3))[["ex1", "ex5"]].mean()
    return out
