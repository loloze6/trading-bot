"""The operator's question (2026-12-24): could the goal be reached by aiming at a profit per DAY, 2 % for instance, a part of a coin's usual move?
  STUDY_CACHE=DIR VENV_PYTHON runs/study_1m/per_day.py
Definitions, written before the result:
- Days: 2022 to 2026-08-31, traded prices (joined), 25 research coins; the bot = finding 11's replay (paid costs on the trades sent, funding, 20 % fall).
- A coin's daily move = the absolute change from one close to the next. SHARE CAPTURED while in position = what the daily strategies earned before costs
  / the sum of |position| x |move|: 100 % = always right, 0 % = a coin toss. The same as being right (1 + share) / 2 of the time, moves counted by size.
- HOW OFTEN RIGHT for 2 %: one bet a day, up or down, the whole account x leverage, closed the next day: 9.5 bps in and 9.5 out. Right or wrong does not
  depend on the size of the move. The rate at which the money grows 2 % a day on average (compounded), on the coins' real moves; then 4,000 years
  drawn at that rate, for the falls. Three bets: BTC; one average coin (the draw changes coin each day); all 25 coins at once in one direction.
- WHAT SHARPE for 2 % a day: the bot's own days, their average raised to a Sharpe S, one size; years of 365 days drawn in blocks of 20: the S at which the middle year
  grows 2 % a day with a middle worst fall of 20, 40 and 60 %.
Nothing is chosen. Why this can't leak: a description of past days."""
import json, os, sys
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import capacity as cp, cross_section as cs, joined_replay as jo, traded as T
A, Z = "2022-01-01", "2026-08-31"; out = {}; rng = np.random.default_rng(1)
C, V, old = cs.load(Z); keep = [c for c in jo.cn.common_record_coins() if c in C]; M = C[keep].pct_change(fill_method=None)[A:Z].where(old[keep][A:Z]); a = M.abs()
out["a coin's daily move, %"] = {"BTC": round(100 * a.BTC.mean(), 2), "average coin": round(100 * float(a.stack().mean()), 2), "25 coins together": round(100 * float(M.mean(axis=1).abs().mean()), 2)}
d = T.priced(T.parts()["joined"]); d = d * cp.at20(lambda s: d * s)
for n, x in (("2022 to 2026-08", d), ("2025 to 2026-08", d["2025":])):
    out[f"the bot, {n}"] = {"average a day, %": round(100 * x.mean(), 3), "usual swing a day, %": round(100 * x.std(), 2), "days up, of 100": round(100 * float((x > 0).mean())), "days at +2 % or more, of 100": round(100 * float((x >= .02).mean()), 1), "days at -2 % or less": round(100 * float((x <= -.02).mean()), 1), "average day / average coin's move, %": round(100 * x.mean() / float(a.loc[x.index[0]:].stack().mean()), 1)}
J = {x: r for x, ws, r in jo.jobs()}; rows = []
for k, r in J.items():
    if r["bar"] != "1d": continue
    x = pd.read_csv(jo.OUT / f"{jo.name(k)}.csv.gz", parse_dates=["day"]); c = x.coin.str.removesuffix("USD"); x["m"] = M.stack().reindex(pd.MultiIndex.from_arrays([x.day, c])).to_numpy(); x = x[(x.prev_pos.abs() > .01) & x.m.notna()]; x["g"] = x.prev_pos * x.m
    rows.append((k[:60], len(x), x.g.sum(), (x.prev_pos.abs() * x.m.abs()).sum(), (x.g > 0).sum(), x.day.nunique()))
R = pd.DataFrame(rows, columns="k n g m right days".split()); R["share"] = R.g / R.m; big = R[R.days >= 200].sort_values("share", ascending=False)
out["daily strategies in position"] = {"strategies": len(R), "share captured, all together, %": round(100 * R.g.sum() / R.m.sum(), 1), "right, of 100 coin-days": round(100 * R.right.sum() / R.n.sum(), 1), "strategies with 200 days or more": len(big), "best three, share % and right of 100 (picked after the fact)": [[round(100 * s, 1), round(100 * r / n, 1)] for s, r, n in big[["share", "right", "n"]].head(3).to_numpy()], "middle one, share %": round(100 * float(big.share.median()), 1)}
c2 = 2 * 9.5e-4; bets = {"BTC": a.BTC.dropna().to_numpy(), "one average coin": a.stack().to_numpy(), "25 coins together": M.mean(axis=1).abs().dropna().to_numpy()}
for n, m in bets.items():
    for L in (1, 2, 3):
        up, dn = np.log1p(L * (m - c2)), np.log(np.maximum(1 + L * (-m - c2), 1e-3)); g = lambda h: h * up.mean() + (1 - h) * dn.mean(); h = (np.log(1.02) - dn.mean()) / (up.mean() - dn.mean()); q = -dn.mean() / (up.mean() - dn.mean())
        if h > 1: out[f"2 % a day on {n}, x{L}"] = "impossible even if always right"; continue
        i = rng.integers(0, len(m), (4000, 365)); w = rng.random((4000, 365)) < h; e = np.cumsum(np.where(w, up[i], dn[i]), axis=1); f = 1 - np.exp((e - np.maximum(np.maximum.accumulate(e, axis=1), 0)).min(axis=1))
        out[f"2 % a day on {n}, x{L}"] = {"right, of 100 days": round(100 * h, 1), "only to pay the costs and not lose": round(100 * q, 1), "worst fall in the year, %: middle, 1 in 10": [round(100 * float(np.median(f))), round(100 * float(np.quantile(f, .9)))]}
z = ((d - d.mean()) / d.std()).to_numpy(); s0 = rng.integers(0, len(z) - 20, (3000, 19)); ix = (s0[:, :, None] + np.arange(20)).reshape(3000, -1)[:, :365]; Y = z[ix]
def at(S, size): e = np.cumsum(np.log(np.maximum(1 + size * (Y + S / 365 ** .5), 1e-3)), axis=1); return float(np.median(e[:, -1])) / 365, float(np.median(1 - np.exp((e - np.maximum(np.maximum.accumulate(e, axis=1), 0)).min(axis=1))))
def size_for(S, fall):
    lo, hi = 0, .5
    for _ in range(18): m = (lo + hi) / 2; lo, hi = (m, hi) if at(S, m)[1] < fall else (lo, m)
    return lo
for fall in (.2, .4, .6):
    lo, hi = 1, 30
    for _ in range(12): S = (lo + hi) / 2; ok = at(S, size_for(S, fall))[0] >= np.log(1.02); lo, hi = (lo, S) if ok else (S, hi)
    out[f"Sharpe for 2 % a day with a middle worst fall of {int(100*fall)} %"] = round(hi, 1)
g = {round(100 * f): round(100 * (np.exp(at(1.77, size_for(1.77, f))[0]) - 1), 2) for f in (.2, .4, .6, .8)}; out["the bot's Sharpe (1.77): growth a day, %, at a middle worst fall of"] = g
print(json.dumps(out, indent=1)); (HERE / "per_day.json").write_text(json.dumps(out, indent=1) + "\n")
