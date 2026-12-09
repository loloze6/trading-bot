def explore(data):
    import pandas as pd, numpy as np, json, ast
    from scipy import stats
    rows = []
    def parse(x):
        if isinstance(x, dict): return x
        if isinstance(x, str):
            try: return json.loads(x)
            except Exception:
                try: return ast.literal_eval(x)
                except Exception: return None
        return None
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(b)
            age = np.full(n, np.nan)
            comp = b["debug_info.components"] if "debug_info.components" in b else None
            if comp is not None:
                for i, x in enumerate(comp.values):
                    d = parse(x)
                    if d and "state_age" in d:
                        v = d["state_age"]
                        if isinstance(v, dict):
                            age[i] = v.get("last_history_value", np.nan)
            for i in range(n):
                r = {"coin": coin, "win": w, "pos": i,
                     "trend": b.at[i, "regime_trend"], "agit": b.at[i, "regime_agitation"],
                     "fc": b.at[i, "forecast"], "alloc": b.at[i, "postRebalance_current_allocation"],
                     "age": age[i], "year": pd.Timestamp(b.at[i, "timestamp"]).year}
                for h in (5, 10, 20):
                    r[f"f{h}"] = c[i+h]/c[i]-1 if i+h < n else np.nan
                r["p30"] = c[i]/c[i-30]-1 if i >= 30 else np.nan
                r["p5"] = c[i]/c[i-5]-1 if i >= 5 else np.nan
                rows.append(r)
    df = pd.DataFrame(rows)
    out = {}
    out["age parsed share"] = float(df["age"].notna().mean())
    out["trend counts"] = df["trend"].value_counts()
    # drift per coin over all windows, 20-bar grid
    g = df[df.pos % 20 == 0].dropna(subset=["f20"]).copy()
    drift = g.groupby("coin")["f20"].mean()
    g["x20"] = g["f20"] - g["coin"].map(drift)
    fall = g[g.trend == "falling"].copy()
    fall["agen"] = -fall["age"] - 20
    def summ(s, by):
        t = s.groupby(by)["x20"].agg(["count", "mean", "std"])
        t["t"] = t["mean"]/(t["std"]/np.sqrt(t["count"]))
        return t
    fall["ageq"] = pd.cut(fall["agen"], [-1, 20, 40, 70, 101, 1000])
    out["falling: excess f20 by days since state began"] = summ(fall, "ageq")
    fall["p30q"] = pd.qcut(fall["p30"], 5, duplicates="drop")
    out["falling: excess f20 by past 30d return"] = summ(fall.dropna(subset=["p30"]), "p30q")
    out["falling: excess f20 by agitation"] = summ(fall, "agit")
    out["all trends: excess f20 by trend x agit"] = summ(g, ["trend", "agit"])
    fall["fcq"] = pd.qcut(fall["fc"], 5, duplicates="drop")
    out["falling: excess f20 by forecast quintile"] = summ(fall, "fcq")
    out["falling: excess f20 by year"] = summ(fall, "year")
    out["falling: by coin"] = summ(fall, "coin")
    out["falling alloc sign share long"] = float((fall["alloc"] > 0).mean())
    # 5-day grid in falling: after big 5d move
    g5 = df[df.pos % 5 == 0].dropna(subset=["f5", "p5"]).copy()
    d5 = g5.groupby("coin")["f5"].mean()
    g5["x20"] = g5["f5"] - g5["coin"].map(d5)
    f5 = g5[g5.trend == "falling"].copy()
    f5["p5q"] = pd.qcut(f5["p5"], 5)
    out["falling: excess f5 by past 5d return"] = summ(f5, "p5q")
    a5 = g5[g5.trend != "unknown"].copy()
    a5["p5q"] = pd.qcut(a5["p5"], 5)
    out["all known: excess f5 by trend & past5 quintile"] = summ(a5, ["trend", "p5q"])
    return out
