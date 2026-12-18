def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            oth = pd.concat([b[f"other_close_{k}"].astype(float) for k in range(1, 12) if f"other_close_{k}" in b], axis=1)
            lr_c = np.log(c).diff()
            lr_o = np.log(oth).diff()
            mkt_d = pd.concat([lr_c, lr_o], axis=1).mean(axis=1)
            oth_d = lr_o.mean(axis=1)
            breadth = np.sign(pd.concat([lr_c, lr_o], axis=1)).mean(axis=1).rolling(3).mean()
            m3 = mkt_d.rolling(3).sum()
            z = m3 / m3.abs().shift(1).rolling(60, min_periods=20).mean()
            own3 = lr_c.rolling(3).sum()
            o3 = oth_d.rolling(3).sum()
            gap = own3 - o3
            gz = gap / gap.abs().shift(1).rolling(60, min_periods=20).mean()
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)), "ts": b["timestamp"],
                               "z": z, "gz": gz, "breadth": breadth, "trend": b["regime_trend"], "agit": b["regime_agitation"]})
            for h in (1, 3, 5, 10, 20):
                df[f"r{h}"] = c.shift(-h) / c - 1
                # relative fwd: coin minus others
                df[f"rel{h}"] = (np.log(c).shift(-h) - np.log(c)) - (np.log(oth).shift(-h).sub(np.log(oth))).mean(axis=1)
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    A["day"] = pd.to_datetime(A["ts"]).dt.floor("D")
    out = {}

    def stat(D, val):
        D = D.dropna(subset=[val])
        if len(D) < 10: return (len(D), np.nan, np.nan)
        s = D.groupby("day")[val].sum()
        m = D[val].mean()
        t = s.mean() / (s.std(ddof=1) / np.sqrt(len(s)))
        return (len(D), round(m * 100, 3), round(t, 2))

    res = []
    for h in (1, 3, 5, 10, 20):
        G = A[A["pos"] % h == 0].copy()
        drift = G.groupby("coin")[f"r{h}"].transform("mean")
        G["ex"] = G[f"r{h}"] - drift
        G = G.dropna(subset=["z", "ex"])
        G = G[G["z"] != 0]
        G["sx"] = np.sign(G["z"]) * G["ex"]
        G["stot"] = np.sign(G["z"]) * G[f"r{h}"]
        G["az"] = G["z"].abs()
        q = pd.qcut(G["az"], 3, labels=["small", "mid", "big"])
        for lab in ["small", "mid", "big"]:
            for side in ["up", "down"]:
                S = G[(q == lab) & ((G["z"] > 0) if side == "up" else (G["z"] < 0))]
                n, m, t = stat(S, "sx")
                res.append({"h": h, "size": lab, "mkt": side, "n": n, "mean_signed_ex%": m, "t": t})
        # laggard: gap sign opposite to market move -> relative fwd signed by -gap
        G2 = G.dropna(subset=["gz", f"rel{h}"])
        G2["srel"] = -np.sign(G2["gz"]) * G2[f"rel{h}"]
        G2["lag"] = np.sign(G2["gz"]) != np.sign(G2["z"])
        for lag in [True, False]:
            S = G2[G2["lag"] & (G2["az"] > 1)] if lag else G2[~G2["lag"] & (G2["az"] > 1)]
            n, m, t = stat(S, "srel")
            res.append({"h": h, "size": "big_mkt", "mkt": "laggard_rel_rev" if lag else "leader_rel_rev", "n": n, "mean_signed_ex%": m, "t": t})
            S2 = S.copy(); n, m, t = stat(S2, "sx")
            res.append({"h": h, "size": "big_mkt", "mkt": "laggard_mktdir" if lag else "leader_mktdir", "n": n, "mean_signed_ex%": m, "t": t})
    out["by_h_size_side"] = pd.DataFrame(res)

    G = A[A["pos"] % 5 == 0].copy()
    G["ex"] = G["r5"] - G.groupby("coin")["r5"].transform("mean")
    G = G.dropna(subset=["z", "ex"])
    G["sx"] = np.sign(G["z"]) * G["ex"]
    G["reg"] = G["trend"].astype(str) + "_" + G["agit"].astype(str)
    r = []
    for k, S in G.groupby("reg"):
        for side, SS in [("up", S[S.z > 0]), ("down", S[S.z < 0])]:
            n, m, t = stat(SS, "sx"); r.append({"reg": k, "mkt": side, "n": n, "m%": m, "t": t})
    out["h5_by_regime"] = pd.DataFrame(r)
    r = []
    for k, S in G.groupby("coin"):
        n, m, t = stat(S, "sx"); r.append({"coin": k, "n": n, "m%": m, "t": t})
    for k, S in G.groupby("win"):
        n, m, t = stat(S, "sx"); r.append({"coin": k, "n": n, "m%": m, "t": t})
    out["h5_by_coin_win"] = pd.DataFrame(r)
    return out
