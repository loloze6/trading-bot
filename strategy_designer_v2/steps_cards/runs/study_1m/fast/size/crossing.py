"""Crossing 4 (CROSSINGS.md): does the STATE (calm, between, agitated) say when the beliefs of direction 4 work?   VENV_PYTHON size/crossing.py   -> size/crossing.json
RULES AND BAR, written and committed before any result (the time is the commit's). Signals as shared by patterns (patterns/share/signals, their belief's way, 4h and 1h, Kraken, to 2021), sorted in two families by their own definition in beliefs.py:
- follow: triangle, flag, breakout, breakout_vol, inside, golden, macd, squeeze, round_cross, soldiers.   return: support, hammer, engulfing, doji, rsi, rsi_div, bollinger, round_stop.   (Left out: double, shoulders, fib: both at once.)
- MEASURE: a family's position = the average of its signals; its gain before costs per unit held, less what the coin gives on average (so rising years are no merit), in each state (states.py's: last day's swing beside the coin's own month, fifths of
  the year before). Prediction: follow earns more in calm than in agitation; return the reverse. TRUE if the order holds in at least 14 of the 18 signals at 4h, and at 1h.
- 2 STRATEGIES at 4h, judged by fast.py: the follow family only out of agitation; the return family only in agitation. Counted: 165 (patterns) + 107 (size) + 2 = 274: bar t 3.6, one bar late, 3 of 4 years. Beside them the same families at all times.
  If the first passes, it goes on to the 25 coins most traded at the time.
- Expected: the order is true for follow, unsure for return (FALLS says only falls come back); follow out of agitation: Sharpe +0.2 on the family's own, under the bar, and like the bot.
Why this can't leak: signals stamped at the bar's close, the state from hours closed by then; fast.py earns from the next bar."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); import minutes, fast, sign2; from breaks import limits
FAM = {"follow": "triangle flag breakout breakout_vol inside golden macd squeeze round_cross soldiers".split(), "return": "support hammer engulfing doji rsi rsi_div bollinger round_stop".split()}; N = ("calm", "between", "agitated")
def load(n, bar, C):
    z = pd.read_csv(HERE.parent / f"patterns/share/signals/{n}_{bar}.csv.gz", parse_dates=["known_at"]); assert z.known_at.max() <= pd.Timestamp("2022-01-01"); w = z.pivot_table(index="known_at", columns="coin", values="way", aggfunc="last"); w.index = w.index - pd.Timedelta(hours=fast.H[bar]); return w.reindex(C.index).reindex(columns=C.columns).ffill().fillna(0).where(C.notna(), 0)
H = fast.panel("1h")["close"]; q = sign2.ratio(H)[0]; S1 = q.lt(limits(q, .2), axis=0) * 1 - q.gt(limits(q, .8), axis=0) * 1; S1 = S1.where(q.notna() & limits(q, .2).notna().to_numpy()[:, None]); R = {}
for bar in ("4h", "1h"):
    px = fast.panel(bar); C = px["close"]; s = S1 if bar == "1h" else S1[S1.index.hour % 4 == 3].pipe(lambda x: x.set_axis(x.index - pd.Timedelta("3h"))); s = s.reindex(C.index); r = C.ffill().pct_change(fill_method=None).shift(-1).where(C.notna()); r = r - r.mean(); k24 = 24 / fast.H[bar]; order = {}; W = {}
    print(f"\n{bar}: gain before costs, bps a day held, less the coin's average | calm, between, agitated | share of time held in each %")
    for f, ns in FAM.items():
        P = {n: load(n, bar, C) for n in ns}; W[f] = sum(P.values()) / len(P)
        for n, p in {**P, f"ALL {f}": W[f]}.items():
            v = []
            for z in (1, 0, -1): m = s == z; v.append(round(1e4 * k24 * float((p * r).where(m).sum().sum() / p.abs().where(m).sum().sum()), 1))
            ok = v[0] > v[2] if f == "follow" else v[2] > v[0]; order[n] = ok; R[f"{bar} {n}"] = dict(zip(N, v)); print(f"{f:7} {n:14}", *v, "as predicted" if ok else "-")
    c = {f: sum(order[n] for n in ns) for f, ns in FAM.items()}; R[f"{bar}, as predicted"] = {**c, "of": {f: len(n) for f, n in FAM.items()}, "TRUE": sum(c.values()) >= 14}; print(R[f"{bar}, as predicted"])
    if bar == "4h":
        for n, p in {"follow, always": W["follow"], "follow, out of agitation": W["follow"].where(s > -1, 0).where(s.notna(), 0), "return, always": W["return"], "return, in agitation": W["return"].where(s == -1, 0)}.items():
            j = fast.judge(p, px, n, save=False, verbose=False); a, b = j["as decided"], j["1 bar late"]; R[n] = o = {"sharpe before costs": a["sharpe before costs"], "sharpe": a["sharpe"], "t": a["t"], "one bar late": b["sharpe"], "bps a dollar": a["earned per dollar traded, bps (cost 9.5)"], "years": list(a["sharpe by year"].values()), "bot": a.get("beside the bot")}; print(n, o)
(HERE / "crossing.json").write_text(json.dumps(R, indent=1, default=float) + "\n")
