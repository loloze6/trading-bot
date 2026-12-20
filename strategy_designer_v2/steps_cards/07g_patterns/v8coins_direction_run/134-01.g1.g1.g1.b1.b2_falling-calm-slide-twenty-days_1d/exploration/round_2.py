import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            vol = r1.rolling(20).std()
            z1 = r1 / vol
            hi = b["high"].astype(float); lo = b["low"].astype(float)
            df = pd.DataFrame({
                "coin": coin, "win": w, "wn": int(str(w)[1:]), "pos": np.arange(len(b)),
                "z1": z1, "slide": (c / c.shift(2) - 1) / vol,
                "zprev2": z1.shift(2),
                "rng": (hi - lo) / c / vol,
                "clpos": (c - lo) / (hi - lo).replace(0, np.nan),
                "reg": b["regime_trend"].astype(str) + " " + b["regime_agitation"].astype(str),
                "yr": pd.to_datetime(b["timestamp"]).dt.year,
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
            })
            for h in [5, 10, 20]:
                df[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    for h in [5, 10, 20]:
        g = A[(A["pos"] % h == 0)].dropna(subset=[f"f{h}"])
        A[f"x{h}"] = A[f"f{h}"] - A["coin"].map(g.groupby("coin")[f"f{h}"].mean())
    out = {}

    def ev(mask, h):
        E = A[mask].dropna(subset=[f"x{h}"]).copy()
        E["cell"] = E["pos"] // h
        return E.sort_values("pos").groupby(["coin", "win", "cell"]).head(1)

    def dt(y, day):
        s = pd.Series(y.values).groupby(day.values).sum()
        n = len(y); m = y.mean()
        se = np.sqrt((( (pd.Series(y.values) - m).groupby(day.values).sum())**2).sum()) / n
        return m, m / se if se > 0 else np.nan, s.size

    res = []
    for name, mask in {
        "fc sharp rise z>=2": (A["reg"] == "falling calm") & (A["z1"] >= 2),
        "fc sharp fall z<=-2": (A["reg"] == "falling calm") & (A["z1"] <= -2),
        "fc any |z|>=2": (A["reg"] == "falling calm") & (A["z1"].abs() >= 2),
        "rc sharp fall z<=-2": (A["reg"] == "rising calm") & (A["z1"] <= -2),
        "cc sharp fall": (A["reg"] == "choppy calm") & (A["z1"] <= -2),
        "ca sharp rise": (A["reg"] == "choppy agitated") & (A["z1"] >= 2),
        "fc slide after fall": (A["reg"] == "falling calm") & (A["zprev2"] <= -2) & (A["slide"] < 0),
        "fc wide range>=3": (A["reg"] == "falling calm") & (A["rng"] >= 3),
    }.items():
        for h in [5, 10, 20]:
            E = ev(mask, h)
            if len(E) < 3: continue
            m, t, nd = dt(E[f"x{h}"], E["day"])
            early = E[E["yr"] <= 2019][f"x{h}"].mean(); late = E[E["yr"] > 2019][f"x{h}"].mean()
            res.append({"case": name, "h": h, "n": len(E), "days": nd, "mean_x": round(m, 4),
                        "t_day": round(t, 2), "to2019": round(early, 4), "from2020": round(late, 4),
                        "ncoins": E["coin"].nunique()})
    out["events_long_side_excess"] = pd.DataFrame(res)

    # grading: falling calm, |z1| bins vs x10 (all grid bars, regime fc)
    G = A[(A["reg"] == "falling calm") & (A["pos"] % 10 == 0)].dropna(subset=["x10", "z1"]).copy()
    G["zb"] = pd.cut(G["z1"], [-99, -2, -1, 0, 1, 2, 99])
    out["fc_z1_bins_x10"] = G.groupby("zb")["x10"].agg(["count", "mean"]).round(4)
    out["fc_absz_spearman_x10"] = round(stats.spearmanr(G["z1"].abs(), G["x10"]).correlation, 3)
    G["rb"] = pd.qcut(G["rng"], 4, duplicates="drop")
    out["fc_range_q_x10"] = G.groupby("rb")["x10"].agg(["count", "mean"]).round(4)

    # book: largest gain/loss days context
    D = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"] = coin; D.append(d)
    D = pd.concat(D).dropna(subset=["book_return"])
    D = D[D["book_return"] != 0]
    out["book_nonzero_days"] = len(D)
    q = D["book_return"].quantile([0.05, 0.95])
    out["book_top5pct_coinret_mean"] = round(D[D["book_return"] >= q[0.95]]["coin_return"].mean(), 4)
    out["book_bot5pct_coinret_mean"] = round(D[D["book_return"] <= q[0.05]]["coin_return"].mean(), 4)
    out["book_by_coin"] = D.groupby("coin")["book_return"].agg(["count", "mean", "sum"]).round(5)
    return out
