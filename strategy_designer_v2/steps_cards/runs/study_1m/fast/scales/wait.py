"""The large 4-hour rise, followed after its first return: up by 2 usual moves, WAIT 4 hours, then long 16 hours.
  VENV_PYTHON wait.py      -> wait.json, wait_daily.csv.gz
What came before: clocks.py's Lift (no wait) is not real by itself (against the average coin t -1.1 and 1.9, 2.0 asked on both lists). One bar late it did better: long only t 5.7 (our
25) and 4.3 (25 of the time), against the average 2.6 and 3.4. fractal.py had said it before: a move of 4 h or less comes back, one of 16 h goes on, and its lead was read one bar late.
THESE FIGURES WERE SEEN BEFORE THIS RULE WAS WRITTEN: they choose it and prove nothing.
RULES, written before any result of this file (2026-12-24 Paris), days to 2021-12-31, 9.5 bps, funding. The rule: at a 4h close, bar up by at least 2 usual moves (spread of the 100
bars before); one bar later, long for 4 bars. Two readings: long only; against the average coin (each bar minus the members' average position).
It goes on to the study session only if ALL hold:
 1 on coins this rule never met: ranks 26 to 60 in dollars traded at the time (at_the_time.py), t at least 2.0 in BOTH readings, and a further bar late above 0 in both
 2 the three other clocks (4h bars starting 1, 2, 3 hours later), on the 25 of the time: long only t at least 2.5 on each, against the average above 0 on each
 3 neighbours on the 25 of the time (1.33, 2.67 usual moves; held 3, 5 bars), long only: Sharpe at least 0.5 at double cost on 3 of the 4
 4 beside the bot (a quarter of the risk), long only on our 25: Sharpe up by 0.1 or more. 5 a further bar late above 0 on our 25 and on the 25 of the time, both readings
Count: 224 + 2 = 226, bar 3.6 on the two lists already seen. Expected: 1 fails in the reading against the average (thin coins gave less each time); 2 and 3 hold; 4 uncertain.
Why this can't leak: closed bars only, members from the days before, one full bar of waiting, positions earn from the next bar; nothing after 2021-12-31."""
import json, warnings; warnings.filterwarnings("ignore")
from pathlib import Path
import numpy as np, pandas as pd
import at_the_time as W, together as T, clocks as K
from patterns import fast, hold
HERE = Path(__file__).resolve().parent; tt = W.U.tt
def bars(C, j): return C.resample("4h", offset=f"{j}h").last()
def rule(C, M, far=2, n=4): s, _ = K.lift(C, far); return hold((s & M).shift(1).eq(True), n, 1)
def read(C, M, p, own):
    q = T.neutral(p.where(M), C.where(M)).where(C.notna()).fillna(0).where(C.notna()) if own else p; k = M.sum(axis=1).replace(0, np.nan)
    def one(late=0, cost=fast.COST): h, r, g, c, f, t, _ = fast.run(q, {"close": C, "bar": "4h", "from": None}, late, cost); return (g - c - f).sum(axis=1).div(k).fillna(0).resample("D").sum(), g, t
    d, g, t = one(); a = d.ne(0).idxmax(); d = d[a:]; return {"t": tt(d), "sharpe": fast.sh(d), "a further bar late, t": tt(one(1)[0][a:]), "double cost, sharpe": fast.sh(one(0, 19e-4)[0][a:]), "per dollar traded, bps": round(1e4 * float(g.sum().sum() / t.sum().sum()), 1), "by year": {int(y): fast.sh(v) for y, v in d.groupby(d.index.year) if len(v) > 30}, "of 2 % a day": fast.distance(d).get("share of 2 %")}, d
if __name__ == "__main__":
    px = W.merged("1h"); H, V = px["close"], px["value"]; t25, t60 = W.members(px, "1h"), W.members(px, "1h", 60); at = lambda m, j: (lambda x: x.where(x.notna(), False).astype(bool))(m.resample("4h", offset=f"{j}h").last()); O = {}; two = lambda label, C, M, **k: [O.setdefault(f"{label}, {'against the average' if own else 'long only'}", read(C, M, rule(C, M, **k), own)) for own in (False, True)]
    C = bars(H, 0); two("ranks 26 to 60", C, at(t60 & ~t25, 0)); two("25 of the time", C, at(t25, 0)); own = bars(fast.panel("1h")["close"], 0); seen = two("our 25", own, own.notna())
    for j in (1, 2, 3): two(f"25 of the time, clock +{j} h", bars(H, j), at(t25, j))
    for f, n in ((1.33, 4), (2.67, 4), (2, 3), (2, 5)): two(f"25 of the time, {f} usual, {n} bars", C, at(t25, 0), far=f, n=n)
    d = seen[0][1]; d.rename("wait_long_only").to_csv(HERE / "wait_daily.csv.gz", float_format="%.8g"); bot = pd.read_csv(fast.HERE / "bot_daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0]; B = {}
    for n in ("our 25", "25 of the time"):
        for w in ("long only", "against the average"): k = pd.concat({"b": bot, "x": O[f"{n}, {w}"][1]}, axis=1).dropna(); u = (k / k.rolling(90, min_periods=60).std().shift(1)).dropna(); B[f"{n}, {w}"] = [round(float(k.resample("7D").sum().corr().iloc[0, 1]), 2), fast.sh(u.b), fast.sh(.75 * u.b + .25 * u.x)]
    o = {k: v[0] for k, v in O.items()}; g = lambda k, f: o[k][f]; L, A = "long only", "against the average"; late = "a further bar late, t"
    ch = {"1": all(g(f"ranks 26 to 60, {w}", "t") >= 2 and g(f"ranks 26 to 60, {w}", late) > 0 for w in (L, A)), "2": all(g(f"25 of the time, clock +{j} h, {L}", "t") >= 2.5 and g(f"25 of the time, clock +{j} h, {A}", "t") > 0 for j in (1, 2, 3)),
          "3": sum(g(f"25 of the time, {f} usual, {n} bars, {L}", "double cost, sharpe") >= .5 for f, n in ((1.33, 4), (2.67, 4), (2, 3), (2, 5))) >= 3, "4": B[f"our 25, {L}"][2] - B[f"our 25, {L}"][1] >= .1, "5": all(g(f"{c}, {w}", late) > 0 for c in ("our 25", "25 of the time") for w in (L, A))}
    out = {"readings": o, "correlation with the bot, its sharpe, with a quarter in it": B, "checks": {k: bool(v) for k, v in ch.items()}, "SENT": bool(all(ch.values()))}; (HERE / "wait.json").write_text(json.dumps(out, indent=1) + "\n")
    for k, v in o.items(): print(k, "|", *v.values(), sep=" | ")
    print(B, out["checks"], "SENT", out["SENT"])
