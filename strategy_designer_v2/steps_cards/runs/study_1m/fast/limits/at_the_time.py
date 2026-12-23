"""Rule 17: the candidate, unchanged, to 2021, on the 25 coins most traded AT THE TIME (dead ones in), and its neighbours (rule 11).
  STUDY_CACHE=DIR VENV_PYTHON runs/study_1m/fast/limits/at_the_time.py members | read | neighbours
RULES, written before any result (2026-12-24):
- Members: scales/at_the_time.py's rule on my minutes: each day the 25 most traded (dollars) over the 30 days before, among the 20 research coins with minutes and the 236 others (fetch_others.py; the 4 final coins never read), listed 90 days.
  An order is sent only on a member of that day; the money is shared equally among that day's members. Days 2018-08-26 to 2021-12-31, as scales' file.
- `k4 half` (the candidate) and `market k4 half` (strategy D's version of it) are read. IT STANDS if on the 20 bps fill: Sharpe at least 0.5 after costs, and one hour late above 0. If not, there is no candidate.
- Shown: ours against the others inside the members, gain a fill; t by separate fall (fills less than 24 hours apart, all coins together, are one fall); the longest time without a new high; double cost; the distance to 2 % a day.
- `neighbours` (rule 11; no variants, none may replace the candidate), on the members too: each setting a third shorter and longer, alone: k 2.67, 3.3, 4.7, 5.33 (the middle two asked by the study session); the way back 1/3, 2/3; out after 3, 5 hours; the wait 40, 80 minutes; the usual move over 20, 40 days. Asked: most have Sharpe above 0.5 on the 20 bps fill.
- Expected: weaker than on our coins, above 0.5.
Why this can't leak: members come from the days before; the rest is the candidate's."""
import json, os, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd, sim, book, c_falls, d_market, fast
F, A = sim.CACHE / "members.pkl", "2018-08-26"; OURS = book.COINS
def load(c, _): return sim.load(c, "choose" if c in OURS else "others")
def value(c): a = load(c, 0); D = -(-len(a["c"]) // 1440); ix = pd.to_datetime(a["t0"] * 60, unit="s") + pd.to_timedelta(np.arange(D), unit="D"); v = np.zeros(D * 1440); v[:len(a["c"])] = a["v"] * a["c"]; s = pd.Series(v.reshape(D, 1440).sum(1), index=ix); d0 = a["first"] // 1440; s.iloc[:d0] = np.nan; return s.rename(c), pd.Series(np.arange(D) * 1440 >= a["first"] + 90 * 1440, index=ix, name=c)
def near_rule(a, k, back, H, wait, days):
    B = sim.bars(a); c = B["c"]; s = pd.Series(np.log(c)).diff().rolling(24 * days, min_periods=20 * days).std().to_numpy(); return sim.orders(B["i"], 1., np.isfinite(s) / H, c * (1 - k * s), wait, B["i"] + 60 * H, tgt=c * (1 - k * s * (1 - back)))
def falls(T, th="g"):
    k = T[T.em >= 0].copy(); k["net"] = (k.g - k.fee) * k["size"]; k["when"] = k.day + pd.to_timedelta(k.em % 1440, unit="min") + pd.to_timedelta(k.em // 1440 - k.i // 1440, unit="D"); k = k.sort_values("when"); e = k.net.groupby((k.when.diff() > pd.Timedelta("24h")).cumsum()).sum(); w = k.groupby("coin").net.sum()
    return {"fills": len(k), "separate falls": len(e), "falls that gain, of 100": round(100 * float((e > 0).mean())), "t by separate fall": round(float(e.mean() / e.std() * len(e) ** .5), 2), "gain a fill after costs, bps: ours, the others": [book.bps((g := k[m]).net.sum() / g["size"].sum()) for m in (k.coin.isin(OURS), ~k.coin.isin(OURS))], "coins that earn": f"{int((w > 0).sum())} of {len(w)}"}
def without_high(d): e = d.cumsum(); hi = e.cummax(); u = (e < hi - 1e-12); return int(u.groupby((~u).cumsum()).sum().max())
if __name__ == "__main__":
    if sys.argv[1] == "members":
        C = OURS + sorted(f.stem for f in (sim.CACHE / "others").glob("*.npz"))
        with ProcessPoolExecutor(4) as ex: R = list(ex.map(value, C))
        V = pd.concat([v for v, _ in R], axis=1); old = pd.concat([o for _, o in R], axis=1).reindex(V.index).fillna(False).astype(bool); m = V.rolling(30, min_periods=20).mean().shift(1).where(old & V.notna()).rank(axis=1, ascending=False) <= 25; m.to_pickle(F)
        print("members a day by year", m[A:].sum(axis=1).groupby(lambda i: i.year).mean().round(1).to_dict(), "| ours, of 100", (100 * m[OURS].sum(axis=1) / m.sum(axis=1))[A:].groupby(lambda i: i.year).mean().round().to_dict()); print("most often members:", m[A:].sum().sort_values(ascending=False).head(40).to_dict()); sys.exit()
    M = pd.read_pickle(F); M = M.loc[:, M.any()]; book.MEMBERS, book.LOAD, book.FROM, book.COINS = M, load, A, list(M.columns); S = []
    if sys.argv[1] == "read":
        out = {}
        for n, r in (("k4 half", c_falls.rule), ("market k4 half", d_market.rule)):
            o, T, d = book.result(r, f"members {n}", c_falls.V["k4 half"], verbose=False); S.append(o); out[n] = falls(T[T.day >= A]) | {"longest time without a new high, days": without_high(d), "distance, a tick": o["distance to 2 % a day"], "distance, 20 bps": o["20 bps beyond"]["distance to 2 % a day"], "20 bps, sharpe": o["20 bps beyond"]["sharpe"], "late": o["20 bps beyond, late"]["sharpe"]}
            out[n]["STANDS"] = bool(out[n]["20 bps, sharpe"] >= .5 and out[n]["late"] > 0); print(n, out[n])
        book.table(S); (sim.HERE / "at_the_time.json").write_text(json.dumps(out, indent=1) + "\n")
    else:
        base = (4, .5, 4, 60, 30); assert near_rule.__defaults__ is None
        for j, vs in ((None, [0]), (0, (2.67, 3.3, 4.7, 5.33)), (1, (1 / 3, 2 / 3)), (2, (3, 5)), (3, (40, 80)), (4, (20, 40))):
            for v in vs: p = list(base); p[j or 0] = v if j is not None else p[0]; S.append(book.result(near_rule, " ".join(f"{x:.3g}" for x in p), tuple(p), readings=("as decided", "20 bps beyond", "as Kraken filled", "late", "20 bps beyond, late", "20 bps beyond, double cost"), save=False, verbose=False)[0])
        print("k, way back, hours, wait, days of the usual move"); book.table(S); (sim.HERE / "neighbours.json").write_text(json.dumps([{"k, way back, hours, wait, days": o["name"], "sharpe": o["sharpe"], "20 bps": o["20 bps beyond"]["sharpe"], "20 bps late": o["20 bps beyond, late"]["sharpe"], "20 bps double cost": o["20 bps beyond, double cost"]["sharpe"]} for o in S], indent=0) + "\n")
