import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    H = 2
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float)
            o = b["open"].astype(float); v = b["volume"].astype(float)
            r1 = c.pct_change()
            sd20 = r1.rolling(20).std().shift(1)
            rng = (h - l).replace(0, np.nan)
            f = pd.DataFrame({
                "coin": coin, "win": w, "wn": int(w[1:]),
                "cl": (c - l) / rng,
                "vr": v / v.rolling(20).mean().shift(1),
                "r1s": r1 / sd20,
                "r10s": c.pct_change(10) / (sd20 * np.sqrt(10)),
                "body": (c - o) / rng,
                "uwick": (h - np.maximum(c, o)) / rng,
                "fwd": c.shift(-H) / c - 1,
                "fwd1": c.shift(-1) / c - 1,
                "fwd5": c.shift(-5) / c - 1,
                "rc": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm"),
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "pos": b["postRebalance_current_allocation"].astype(float),
                "fc": b["forecast"].astype(float),
            })
            f["grid"] = (np.arange(len(f)) % H) == 0
            rows.append(f)
    A = pd.concat(rows, ignore_index=True)
    drift = A[A.grid].groupby("coin")["fwd"].mean()
    A["sex"] = -(A["fwd"] - A["coin"].map(drift))
    G = A[A.grid & A.rc & A.fwd.notna()].copy()
    G["third"] = pd.cut(G.wn, [0, 6, 12, 18], labels=["w1-6", "w7-12", "w13-18"])
    out = {}

    def clus_t(x):
        s = x.groupby(G.loc[x.index, "day"]).sum()
        n = len(x); m = x.mean()
        dev = (x - m).groupby(G.loc[x.index, "day"]).sum()
        se = np.sqrt((dev ** 2).sum()) / n
        return m, m / se, s.size

    # graded slopes: regression of sex on standardized feature, day-clustered t
    res = {}
    G["clmvr"] = G.cl - np.log(G.vr)
    G["cl_body"] = (G.cl + (G.body + 1) / 2) / 2
    G["thin_hi"] = np.where(G.cl > 0.5, -np.log(G.vr), np.nan)
    G["uw_neg"] = -G.uwick
    for col in ["cl", "body", "uw_neg", "vr", "r10s", "r1s", "clmvr", "cl_body", "thin_hi"]:
        g = G.dropna(subset=[col, "sex"])
        z = (g[col] - g[col].mean()) / g[col].std()
        prod = z * (g.sex - g.sex.mean())
        beta = prod.sum() / (z ** 2).sum()
        dev = (z * (g.sex - g.sex.mean() - beta * z)).groupby(g.day).sum()
        se = np.sqrt((dev ** 2).sum()) / (z ** 2).sum()
        rho = stats.spearmanr(g[col], g.sex).correlation
        res[col] = {"n": len(g), "beta_per_sd": beta, "t_clus": beta / se, "spearman": rho,
                    "b_w1_6": np.polyfit(z[g.third == "w1-6"], g.sex[g.third == "w1-6"], 1)[0] if (g.third == "w1-6").sum() > 10 else np.nan,
                    "b_w7_12": np.polyfit(z[g.third == "w7-12"], g.sex[g.third == "w7-12"], 1)[0] if (g.third == "w7-12").sum() > 10 else np.nan,
                    "b_w13_18": np.polyfit(z[g.third == "w13-18"], g.sex[g.third == "w13-18"], 1)[0] if (g.third == "w13-18").sum() > 10 else np.nan}
    out["slopes"] = pd.DataFrame(res).T

    # combined score quintiles cl - log vr, with fwd1 and fwd5 too
    g = G.dropna(subset=["clmvr"]).copy()
    g["b"] = pd.qcut(g.clmvr, 5, labels=False)
    g["s1"] = -g.fwd1; g["s5"] = -g.fwd5
    t = g.groupby("b").agg(n=("sex", "size"), sex=("sex", "mean"), s1=("s1", "mean"), s5=("s5", "mean"))
    t["t_clus"] = [clus_t(g.sex[g.b == k])[1] for k in t.index]
    out["q_cl_minus_logvr"] = t

    # body x vr 2x2 and 3x3 cl x vr
    g = G.dropna(subset=["cl", "vr"]).copy()
    g["clb"] = pd.qcut(g.cl, 3, labels=["clLo", "clMid", "clHi"])
    g["vrb"] = pd.qcut(g.vr, 3, labels=["vrLo", "vrMid", "vrHi"])
    out["cl3_x_vr3_mean"] = g.pivot_table(index="clb", columns="vrb", values="sex", aggfunc="mean")
    out["cl3_x_vr3_n"] = g.pivot_table(index="clb", columns="vrb", values="sex", aggfunc="size")

    # by coin, the tested situation
    s = G[(G.cl > 0.5) & (G.vr < 1)]
    out["tested_sit_by_coin"] = s.groupby("coin")["sex"].agg(["size", "mean"])
    out["tested_sit_by_third"] = s.groupby("third")["sex"].agg(["size", "mean"])

    # book: position persistence -- how many consecutive days in position
    B = A[A.rc].copy()
    B["inpos"] = B.pos.abs() > 1e-9
    out["share_in_pos_rc"] = B.inpos.mean()
    # gain of position per bar by bars since entry
    runs = []
    for (coin, w), bb in A.groupby(["coin", "win"]):
        ip = (bb.pos.abs() > 1e-9).values
        k = np.zeros(len(ip), int)
        for i in range(len(ip)):
            k[i] = (k[i - 1] + 1 if i > 0 and ip[i] else (1 if ip[i] else 0))
        gain = bb.pos.values * bb.fwd1.values
        runs.append(pd.DataFrame({"age": k, "gain": gain, "fc": bb.fc.values}))
    R = pd.concat(runs)
    R = R[R.age > 0].dropna()
    out["pos_gain_by_age_bps"] = R.groupby(R.age.clip(upper=6))["gain"].agg(["size", "mean"]).assign(mean_bps=lambda d: d["mean"] * 1e4)
    out["pos_gain_by_fc_zero"] = R.groupby(R.fc == 0)["gain"].agg(["size", "mean"])
    return out
