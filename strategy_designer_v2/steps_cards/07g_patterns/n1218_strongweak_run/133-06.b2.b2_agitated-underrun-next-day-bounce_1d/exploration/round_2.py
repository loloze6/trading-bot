def explore(data):
    import numpy as np, pandas as pd
    out = {}
    try:
        out["top_keys"] = ", ".join(map(str, list(data.keys())))
        bars = data.get("bars", {})
        info = []
        for c, wd in bars.items():
            try:
                ws = list(wd.keys())
                nrows = sum(len(wd[w]) for w in ws)
                ncol = len(wd[ws[0]].columns) if ws else 0
                info.append({"coin": str(c), "n_windows": len(ws), "rows": nrows, "ncols": ncol})
            except Exception as e:
                info.append({"coin": str(c), "n_windows": -1, "rows": -1, "ncols": -1})
        out["structure"] = pd.DataFrame(info) if info else "no bars"
    except Exception as e:
        out["structure_err"] = str(e)[:200]
        return out
    # find a sample frame
    sample = None
    for c, wd in bars.items():
        for w, b in wd.items():
            if b is not None and len(b) > 0:
                sample = b; break
        if sample is not None: break
    if sample is None:
        out["note"] = "no non-empty bars frame"
        return out
    cols = list(sample.columns)
    out["n_cols"] = len(cols)
    out["cols_main"] = ", ".join([c for c in cols if not c.startswith("other_") and not c.startswith("debug")][:40])
    out["n_other_close"] = sum(c.startswith("other_close_") for c in cols)
    # build panel: own close per coin per timestamp, from all coins' bars
    rows = []
    for c, wd in bars.items():
        for w, b in wd.items():
            if b is None or len(b) < 3 or "close" not in b.columns: continue
            ts = pd.to_datetime(b["timestamp"]) if "timestamp" in b.columns else pd.Series(pd.to_datetime(b.index))
            cl = b["close"].astype(float).values
            r = pd.Series(cl).pct_change().values
            nxt = (pd.Series(cl).shift(-1) / pd.Series(cl) - 1).values
            g = lambda k, d: b[k].values if k in b.columns else np.full(len(b), d)
            rows.append(pd.DataFrame({"coin": str(c), "win": str(w), "ts": ts.values, "r": r, "nxt": nxt,
                "agit": g("regime_agitation", "?"), "trend": g("regime_trend", "?"),
                "alloc": pd.to_numeric(pd.Series(g("postRebalance_current_allocation", np.nan)), errors="coerce").values,
                "fc": pd.to_numeric(pd.Series(g("forecast", np.nan)), errors="coerce").values}))
    D = pd.concat(rows, ignore_index=True)
    # group mean of others by timestamp (equal weight across coins present)
    s = D.groupby("ts")["r"].agg(["sum", "count"])
    D = D.join(s, on="ts")
    D["om"] = (D["sum"] - D["r"]) / (D["count"] - 1)
    D = D.dropna(subset=["r", "nxt", "om"])
    D = D[D["count"] >= 4]
    D["ex"] = D["nxt"] - D.groupby("coin")["nxt"].transform("mean")
    D["cam"] = D["r"] - D["om"]
    D["dkey"] = pd.to_datetime(D["ts"]).dt.floor("D")
    D["wd"] = pd.to_datetime(D["ts"]).dt.weekday
    out["n_rows"] = len(D)
    out["agit_counts"] = D["agit"].value_counts()
    def summ(mask, name):
        x = D[mask]
        g = x.groupby("dkey")["ex"].sum()
        n = len(g)
        t = g.mean() / (g.std(ddof=1) / np.sqrt(n)) if n > 2 else np.nan
        return {"group": name, "cases": len(x), "days": n, "mean_ex_bp": x["ex"].mean() * 1e4, "t_day": t}
    try:
        res = []
        for ag in ["agitated", "calm"]:
            for mk in ["down", "up"]:
                m0 = (D.agit == ag) & ((D.om < 0) if mk == "down" else (D.om >= 0))
                if m0.sum() < 20: continue
                q = D.loc[m0, "cam"].quantile([0.2, 0.8]).values
                res.append(summ(m0 & (D.cam <= q[0]), f"{ag}/{mk}/cam bot20"))
                res.append(summ(m0 & (D.cam >= q[1]), f"{ag}/{mk}/cam top20"))
                res.append(summ(m0, f"{ag}/{mk}/all"))
        out["cam_by_regime_mkt"] = pd.DataFrame(res)
    except Exception as e:
        out["e1"] = str(e)[:200]
    try:
        res = []
        D["omq"] = pd.qcut(D["om"], 5, labels=False, duplicates="drop")
        for q in sorted(D.omq.dropna().unique()):
            for ag in ["agitated", "calm"]:
                res.append(summ((D.omq == q) & (D.agit == ag), f"om_q{int(q)}/{ag}"))
        out["market_move_quintile"] = pd.DataFrame(res)
    except Exception as e:
        out["e2"] = str(e)[:200]
    try:
        res = []
        D["camq"] = pd.qcut(D["cam"], 5, labels=False, duplicates="drop")
        for tr in ["rising", "falling", "choppy"]:
            for q in [0, 4]:
                res.append(summ((D.camq == q) & (D.trend == tr), f"{tr}/cam q{q}"))
        out["cam_by_trend"] = pd.DataFrame(res)
    except Exception as e:
        out["e3"] = str(e)[:200]
    try:
        out["weekday"] = pd.DataFrame([summ(D.wd == k, f"wd{k}") for k in range(7)])
    except Exception as e:
        out["e4"] = str(e)[:200]
    try:
        held = D.alloc.abs() > 1e-9
        out["held_share"] = float(held.mean())
        out["fc_pos_share"] = float((D.fc > 0).mean())
        out["held_summary"] = pd.DataFrame([summ(held, "held"), summ(D.fc > 0, "fc>0"),
                                            summ((D.fc > 0) & (D.fc >= D.loc[D.fc > 0, "fc"].median()), "fc>0 top half"),
                                            summ((D.fc > 0) & (D.fc < D.loc[D.fc > 0, "fc"].median()), "fc>0 bottom half")])
    except Exception as e:
        out["e5"] = str(e)[:200]
    try:
        days = data.get("days", {})
        br = []
        for c, wd in days.items():
            for w, d in wd.items():
                if d is None or len(d) == 0: continue
                br.append(pd.DataFrame({"win": str(w), "day": d["day"].astype(str).values,
                                        "br": d["book_return"].values, "cr": d["coin_return"].values}))
        B = pd.concat(br).dropna()
        Bd = B.groupby(["win", "day"])[["br", "cr"]].mean()
        out["book_sharpe"] = float(Bd.br.mean() / Bd.br.std() * np.sqrt(365))
        out["hold_sharpe"] = float(Bd.cr.mean() / Bd.cr.std() * np.sqrt(365))
        out["book_by_window"] = Bd.groupby(level=0).agg(mean_bp=("br", lambda s: s.mean() * 1e4), hold_bp=("cr", lambda s: s.mean() * 1e4), n=("br", "size"))
    except Exception as e:
        out["e6"] = str(e)[:200]
    return out
