"""Dig 6, follow-up (c): fact A14 (rise R2), "four signals keep one sign at 4 hours in all five years 2022-26", put to the years BEFORE, 2018 to 2021.   VENV_PYTHON outside/four.py -> outside/four.json, outside/four.md
Written before any of it was computed (2026-12-24). Definitions: rise/observe.py's, unchanged (rank among its last 180 days, link with the average coin's next move over its usual swing, 4 / 24 / 120 hours, errors by slides inside the year), but 4 coins at least in place of 8 (6 of ours were listed in mid-2018). Prices: Binance spot, our 25 coins from their listing.
 agitation, falls: prices only: CLEAN here (never read on these years by this dig; `size/` did look at falls to 2021, coin by coin).
 model: its walk-forward sayings to 2021 (said_trees_4h_real: size x way, averaged over 20 coins, not put back on each coin's swing): NOT clean: it was built and chosen on these years. Shown, no mark.
 crowd: Binance's accounts file begins 2020-09 for BTC, 2021-12 for the others: BTC's own crowd, 2020-10 to 2021-12, against BTC's and the average coin's next move: a weak test, by itself.
MARK, for each of agitation, falls, crowd: 2018-21 joined (crowd: its 15 months), 4 hours, the sign of 2022-26 (+, +, -) and 2 errors; and for the first two the sign in 3 years of 4. Three marks: luck passes one of them about once in 13.
GUESS: agitation passes (to 2021 the coins rose in agitation), falls passes, the crowd does not.
Why this can't leak: as rise/observe.py: ranks, means and spreads look back only; the model's saying of an hour was made by a model taught on earlier hours."""
import json, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; import fetch as F, night as Q
sys.path.insert(0, str(HERE.parent / "rise")); del sys.modules["fetch"]; import fetch as RF, observe as O; rng = np.random.default_rng(10); HZ = (4, 24, 120)
def crowd():
    f = F.D / "btc_metrics_old.pkl"
    if not f.exists():
        with ThreadPoolExecutor(12) as ex: x = [g for g in ex.map(RF.one_metrics, [("BTC", str(d.date())) for d in pd.date_range("2020-09-01", "2021-12-31")]) if g is not None]
        x = pd.concat(x); x[~x.index.duplicated(keep="last")].sort_index().to_pickle(f)
    return np.log(pd.read_pickle(f).all_n)
def main():
    P = pd.read_pickle(Q.K).reindex(columns=F.COINS); C = P[P.index.minute == 0].reindex(pd.date_range("2017-12-01 01:00", "2021-12-01 00:00", freq="h")).ffill(limit=3); n = pd.read_pickle(F.D / "coins.pkl")[F.COINS]; n = n[n.index.minute == 0]["2021-12-01 01:00":"2022-01-10"]; C = pd.concat([C["2017":"2021-11-01 00:00"], pd.read_pickle(F.D / "coins.pkl")[F.COINS].pipe(lambda x: x[x.index.minute == 0])["2021-11-01 01:00":"2022-01-10"]])
    avg = lambda x: x.mean(axis=1).where(x.notna().sum(axis=1) >= 4); r = np.log(C).diff(); M = 720; a = avg(C.pct_change(fill_method=None)); usual = a.rolling(M, min_periods=360).std(); own = np.log(C / C.shift(24)) / (r.rolling(M, min_periods=360).std() * 24 ** .5)
    S = {"agitation": np.log(avg(r.abs().rolling(24, min_periods=16).mean() / r.abs().rolling(M, min_periods=360).mean())), "falls": avg((own < -1.4).astype(float).where(own.notna())), "model (not clean)": pd.read_pickle("/root/cache/learning/said_trees_4h_real.pkl")}; m = S["model (not clean)"]; m = (m["size"] * m["way"]).mean(axis=1); m.index += pd.Timedelta("1h"); S["model (not clean)"] = m.reindex(C.index); S["crowd (BTC's own)"] = O.z(crowd().reindex(C.index))
    b = C["BTC"]; bu = r["BTC"].rolling(M, min_periods=360).std(); FOL = {h: avg(C.shift(-h) / C - 1) / (usual * h ** .5) for h in HZ}; FB = {h: (b.shift(-h) / b - 1) / (bu * h ** .5) for h in HZ}; Y = C.index.year; out, T = {}, "Link with the next move (errors by slides); then bps after the highest fifth less the period's average.\n"
    def link(x, y):
        q = (x.notna() & y.notna()).to_numpy(); u, v = x.to_numpy()[q], y.clip(-4, 4).to_numpy()[q]
        if len(u) < 1500: return None
        k = np.corrcoef(u, v)[0, 1]; e = np.std([np.corrcoef(np.roll(u, i), v)[0, 1] for i in rng.integers(len(u) // 20, len(u) * 19 // 20, 300)]); return [round(float(k), 3), round(float(k / e), 1)]
    for h in HZ:
        T += f"\n**Next {h} hours**\n\n| Signal | 2018 | 2019 | 2020 | 2021 | 2018-21 | after the highest fifth, bps |\n|---|---|---|---|---|---|---|\n"
        for n, s in {**S, "crowd (BTC's own), against BTC": S["crowd (BTC's own)"]}.items():
            f = FB[h] if "against" in n else FOL[h]; k = 2 * s.rolling(4320, min_periods=1440).rank(pct=True) - 1; w = (Y >= 2018) & (Y <= 2021); o = {str(y): link(k[Y == y], f[Y == y]) for y in range(2018, 2022)} | {"2018-21": link(k[w], f[w])}; m = 1e4 * avg(C.shift(-h) / C - 1); o["high"] = round(float(m[w & (k > .6)].mean() - m[w & k.notna()].mean())); out[f"{n}|{h}"] = o; T += f"| {n} | " + " | ".join(f"{v[0]:+.3f} ({v[1]:+.1f})" if v else "" for q, v in o.items() if q != "high") + f" | {o['high']:+d} |\n"
    ok = lambda n, s: bool((v := out[f"{n}|4"]["2018-21"]) and v[0] * s > 0 and abs(v[1]) >= 2 and (n[:5] == "crowd" or sum(out[f"{n}|4"][str(y)][0] * s > 0 for y in range(2018, 2022) if out[f"{n}|4"][str(y)]) >= 3)); out["marks"] = {"agitation": ok("agitation", 1), "falls": ok("falls", 1), "crowd": ok("crowd (BTC's own)", -1)}; T += f"\nMARKS: {out['marks']}\n"; (HERE / "four.json").write_text(json.dumps(out, indent=1) + "\n"); (HERE / "four.md").write_text(T); print(T)
if __name__ == "__main__": main()
