"""The cost of the first minutes after the hour on Kraken Futures, from record.py's books.   VENV_PYTHON cost.py   -> cost.json, cost.md
ONLY COSTS ARE READ. These days are after 2026-08-31: no return, no signal, no strategy result is computed. No order, no key.
RULES, written before the first full hour was recorded (2026-12-24, before 01:00 Paris):
- COST of a side = the fee, 5 bps, + the distance from the middle price at the hour (the answer to the call sent at the hour) to the price paid by an order sent later, 0, 5, 20, 60 or 300 seconds after,
  for 25, 250, 1,000 and 5,000 USD. A purchase and a sale are averaged: what the price itself did in between then cancels; what is left is half the spread and the depth eaten.
- DRIFT = the size of the middle price's own move since the hour, either way, beside it. For a purchase that follows a rise it is paid, for one that buys a fall it is won. Which of the two a strategy gets
  cannot be known without its signals, which are not read here: so the cost is a floor for a strategy that follows the move.
- AGITATED = the coin's last closed hour moved at least 1 of its usual hourly moves (720 hours); VERY = at least 2. CALM = the rest. The quiet moment = the same around minute 30.
- THE COST TO USE for a coin: the average at 20 seconds (the live bot's orders leave 16 to 28 s after the hour) for 250 USD, in its agitated hours once there are 5 of them; with fewer, all its hours, marked
  "few". Averages, not middles: a strategy pays the average. LEFT OUT: over 15 bps. Also shown: the 9 worst of 10.
- `over all coins`: each coin-hour counts once; and only the agitated ones: what a model that trades in agitated hours would pay on an equal share of each.
- `same coin` (added 2026-12-24 05:05 Paris, after 5 hours were seen, because the agitated cases were mostly the coins that are always dear): each agitated coin-hour's cost less the same coin's average
  calm cost, averaged over those coin-hours. It is a reading beside the table; it changes no cost to use.
- Expected: large coins 5 to 7 bps, the middle ones 7 to 10, ATOM, GRT, XMR, CRV 13 to 17; the agitated hours 10 to 50 % wider than calm ones; the first 5 seconds wider than minute 30.
- One day of December holidays is thin: a first figure, not the cost of a year; a violent hour may well not be in it.
Why this can't leak: costs only; nothing here is given to a rule that chooses trades on these days."""
import json, sys, time
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; FEE = 5.0; SIZES = [25, 250, 1000, 5000]; DRY = "--partial" in sys.argv
def load():
    R = [json.loads(l) for l in (HERE / "books.jsonl").open()]; C = pd.DataFrame([r for r in R if "calm" in r]); B = pd.DataFrame([r for r in R if "mid" in r]); bad = sum("error" in r for r in R)
    z = B[B.off == 0].drop_duplicates(["coin", "at"]).set_index(["coin", "at"]).mid; B = B[B.off >= 0].join(z.rename("m0"), on=["coin", "at"]).dropna(subset=["m0"]); B["quiet"] = B["at"] % 3600 != 0; B["drift"] = (B.mid / B.m0 - 1).abs() * 1e4
    for i, s in enumerate(SIZES): u, d = (B[k].str[i].astype(float) for k in ("buy", "sell")); r = B.mid / B.m0; B[f"c{s}"] = FEE + (((r * (1 + u / 1e4) - 1) + (1 - r * (1 - d / 1e4))) / 2) * 1e4
    if len(C): B["calm"] = (B["at"] // 3600 * 3600).to_numpy(); q = C.drop_duplicates(["coin", "hour"]).set_index(["coin", "hour"]).calm; B["calm"] = pd.MultiIndex.from_arrays([B.coin, B.calm]).map(q.to_dict())
    else: B["calm"] = np.nan
    return B, bad
def run():
    B, bad = load(); H = B[~B.quiet]; Q = B[B.quiet]; N = H["at"].nunique(); ag = H.calm >= 1; r1 = lambda x: None if x is None or np.isnan(x) else round(float(x), 1); rows = {}
    for c, g in H[H.off == 20].groupby("coin"):
        a = g[g.calm >= 1]; use = a if len(a) >= 5 else g; q = Q[(Q.coin == c) & (Q.off == 20)]; rows[c] = {"cost to use, bps": r1(use.c250.mean()), "from": f"{len(a)} agitated hours" if len(a) >= 5 else f"few: all {len(g)} hours", "9 worst of 10 under": r1(use.c250.quantile(.9)), "agitated": r1(a.c250.mean()), "calm": r1(g[g.calm < 1].c250.mean()), "minute 30": r1(q.c250.mean()), "1,000 USD": r1(use.c1000.mean()), "5,000 USD": r1(use.c5000.mean()), "drift at 20 s, either way": r1(use.drift.mean())}
    T = pd.DataFrame(rows).T.sort_values("cost to use, bps"); T["left out"] = np.where(T["cost to use, bps"].astype(float) > 15, "OUT", ""); allc = {}
    for lab, m in (("all hours", H.calm.notna()), ("calm", H.calm < 1), ("agitated (1 usual move or more)", ag), ("very (2 or more)", H.calm >= 2), ("minute 30", None)):
        g = Q if m is None else H[m]; allc[lab] = {"coin-hours": int((g.off == 20).sum()), **{f"{o} s, {s} USD": r1(g[g.off == o][f"c{s}"].mean()) for o in (0, 5, 20, 60, 300) for s in SIZES}, "drift at 5, 20, 60, 300 s": [r1(g[g.off == o].drift.mean()) for o in (5, 20, 60, 300)]}
    h = H[H.off == 20]; w = h[h.calm >= 1].join(h[h.calm < 1].groupby("coin")[[f"c{s}" for s in SIZES]].mean().add_suffix("_calm"), on="coin").dropna(subset=["c250_calm"])
    same = {"agitated coin-hours with a calm hour of the same coin": len(w), "coins": int(w.coin.nunique()), **{f"dearer than its own calm hours, 20 s, {s} USD": r1((w[f"c{s}"] - w[f"c{s}_calm"]).mean()) for s in SIZES}}
    A = pd.DataFrame(allc).T; S = {k: r1(v) for k, v in H[(H.off == 20)].groupby("coin").c250.mean().items()}; o = {"hours recorded": N, "first": str(pd.Timestamp(H["at"].min(), unit="s")), "last": str(pd.Timestamp(H["at"].max(), unit="s")), "calls failed": bad, "by coin": T.to_dict("index"), "over all coins": allc, "same coin": same, "too thin for the size (null), 5,000 USD": int(H.c5000.isna().sum())}
    (HERE / "cost.json").write_text(json.dumps(o, indent=1) + "\n"); md = lambda D: "| | " + " | ".join(map(str, D.columns)) + " |\n|" + "---|" * (len(D.columns) + 1) + "\n" + "".join(f"| {i} | " + " | ".join("" if v is None else str(v) for v in r) + " |\n" for i, r in zip(D.index, D.to_numpy().tolist())); (HERE / "cost.md").write_text(f"# Cost of a side, bps, fee included ({N} full hours, {o['first']} to {o['last']} UTC, {bad} calls failed)\n\n{md(T)}\n{md(A.drop(columns=[c for c in A if '5000' in c or c.startswith('0 s')]))}\nEach coin against itself: {same}\n"); print((HERE / "cost.md").read_text())
if __name__ == "__main__": run()
