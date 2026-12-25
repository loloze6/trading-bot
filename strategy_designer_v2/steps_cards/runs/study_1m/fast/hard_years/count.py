"""Hard years: how many books earn in both hard stretches, against no skill. Rules in RUN.md, written before.   VENV_PYTHON -W ignore hard_years/count.py   -> tables/count.json, books.csv"""
import json, sys, numpy as np, pandas as pd; from pathlib import Path
H = Path(__file__).resolve().parent; sys.path.insert(0, str(H)); LOC = H.parents[5] / "trading-bot/local_data"
S = pd.read_csv("/root/lasting/twins_step5/later/sample.csv").set_index("key"); Z = pd.read_pickle("/root/lasting/prep.pkl"); NET, GR = (Z[k][S.index][:"2026-08-31"] for k in ("net", "gross")); w = S.weight.to_numpy(float); w = w / w.sum(); DR = (S.half == "drawn").to_numpy(); rg = np.random.default_rng(20261225); K = 365 ** .5
MK = pd.concat([pd.read_csv(LOC / f"kraken_{c}USD_1d.csv", usecols=["timestamp", "close"], index_col=0).close.rename(c) for c in "BTC LTC XRP BCH ETH ADA ATOM ALGO TRX DOT AVAX NEAR SUI ZEC XMR CRV AAVE INJ LDO ONDO FIL GRT TAO DOGE PEPE".split()], axis=1); MK.index = pd.to_datetime(MK.index, format="ISO8601", utc=True).tz_localize(None).normalize(); MK = MK[~MK.index.duplicated()].sort_index().asfreq("D").pct_change(fill_method=None).mean(axis=1).reindex(NET.index)
ST = {"hard": (("2022-01-01", "2022-12-31"), ("2025-01-01", "2026-08-31")), "good": (("2020-01-01", "2021-12-31"), ("2023-01-01", "2024-12-31"))}
def parts(a, z):
    g, n, m = GR[a:z].to_numpy(), NET[a:z].to_numpy(), MK[a:z].to_numpy(); ok = ~np.isnan(g) & ~np.isnan(m)[:, None]; g0 = np.where(ok, g, 0); c = ok.sum(0); M = np.where(ok, m[:, None], 0); mm = M.sum(0) / np.maximum(c, 1); gm = g0.sum(0) / np.maximum(c, 1); b = ((M - mm) * (g0 - gm) * ok).sum(0) / np.maximum(((M - mm) ** 2 * ok).sum(0), 1e-12); e = np.where(ok, g - gm - b * (M - mm), 0); mo = (NET[a:z].index.year * 12 + NET[a:z].index.month).to_numpy(); u = np.unique(mo); E = np.array([e[mo == q].sum(0) for q in u]); C = np.array([ok[mo == q].sum(0) for q in u]); cost = np.nansum(np.where(ok, g - n, 0), 0) / np.maximum(c, 1); sd = np.where(ok, np.where(ok, n, 0) - (gm - cost), 0); sd = np.sqrt((sd ** 2).sum(0) / np.maximum(c - 1, 1))
    return {"mkt": b * mm, "cost": cost, "sd": np.where(sd > 1e-9, sd, np.nan), "E": E, "C": C, "net": gm - cost, "gross": gm, "alpha": gm - b * mm, "b": b, "active": np.isfinite(sd)}
q_ = lambda x, p, W: float(np.interp(p, np.cumsum(W[o := np.argsort(x)]) - W[o] / 2, x[o]))
def stats(s1, s2, mask):
    W = w[mask] / w[mask].sum(); lo = np.where(np.isnan(s1) | np.isnan(s2), -9, np.minimum(s1, s2))[mask]; return np.array([100 * W[lo > 0].sum(), q_(lo, .9, W), q_(lo, .975, W), lo.max(), 100 * W[(s1[mask] > 0)].sum(), 100 * W[(s2[mask] > 0)].sum()])
N = ("earn in both, of 100", "90th of 100", "97.5th of 100", "the best", "earn in the first, of 100", "earn in the second, of 100")
def draws(P, net, n=5000, add=None):
    R = []
    for _ in range(n):
        s = []
        for i, p in enumerate(P): k = np.bincount(rg.integers(0, len(p["E"]), len(p["E"])), minlength=len(p["E"])); r = (k @ p["E"]) / np.maximum(k @ p["C"], 1); s.append((p["mkt"] + r - (p["cost"] if net else 0)) / p["sd"] * K + (0 if add is None else add))
        R.append(s)
    return R
def main():
    out = {}
    for nm, (x, y) in ST.items():
        P = [parts(*x), parts(*y)]
        for lab, net in (("net", True), ("before costs", False)):
            re = [p["net" if net else "gross"] / p["sd"] * K for p in P]; D = draws(P, net)
            for who, mask in (("every book", np.ones(len(S), bool)), ("drawn alone", DR)):
                a = stats(*re, mask); B = np.array([stats(*s, mask) for s in D]); out[f"{nm} years, {lab}, {who}"] = {n: {"real": round(float(a[i]), 2), "chance, middle": round(float(np.median(B[:, i])), 2), "1 draw in 40 above": round(float(np.quantile(B[:, i], .975)), 2), "draws at or above the real, of 100": round(100 * float((B[:, i] >= a[i] - 1e-12).mean()), 1)} for i, n in enumerate(N)}
            if nm == "hard" and net: T = pd.DataFrame({"half": S.half, "family": S.family, "bar": S.bar, "weight": S.weight, "net 2022": re[0], "net 2025-26": re[1], "alpha 2022": P[0]["alpha"] / P[0]["sd"] * K, "alpha 2025-26": P[1]["alpha"] / P[1]["sd"] * K, "b 2022": P[0]["b"] / P[0]["sd"]}, index=S.index)
            if net: # what it could see
                th = np.quantile([stats(*s, np.ones(len(S), bool))[0] for s in D], .975); see = {}
                for N_ in (3, 5, 7, 10, 15, 20): hit = []; [hit.append(stats(*[v + (rg.random(len(S)) < 1 / N_) * 0 for v in s], np.ones(len(S), bool))[0]) for s in ()]; h = 0; J = 400; A = draws(P, True, J); h = sum(stats(*(lambda z: [v + z for v in s])(np.where(rg.random(len(S)) < 1 / N_, 1., 0.)), np.ones(len(S), bool))[0] > th for s in A); see[f"1 in {N_}"] = round(h / J, 2)
                out[f"{nm} years, net: found, true Sharpe of 1 given to"] = see
    T.round(3).to_csv(H / "tables/books.csv"); (H / "tables/count.json").write_text(json.dumps(out, indent=1) + "\n"); print(json.dumps(out, indent=1))
if __name__ == "__main__": main()
