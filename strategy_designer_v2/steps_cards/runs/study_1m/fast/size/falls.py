"""THE CANDIDATE of direction 8: FALLS IN AGITATION (found by parts.py: 5 variants, 106 in all; bar t 3.6; t 4.39 on the 25 coins, Kraken 2016 to 2021).
  VENV_PYTHON falls.py             the rule judged by fast.py to 2021, its neighbours, and the attacks -> falls.json, falls_daily.csv
  VENV_PYTHON falls.py final       2022-01-01 to 2026-08-31, ONCE, only after the study session's yes (fast.panel(final=...) refuses a second time)
THE RULE. Every 4 hours (00, 04 ... 20 UTC), for each coin, on closed hours:
  usual = the average hourly |move| of the last 720 hours (600 needed); swing = the same over the last 24 (20 needed); ratio = swing / usual
  agitated = ratio above the 80th percentile of all coins' hourly ratios in the 365 days before the month
  fell = its close is under its close 24 hours before; m = that move / (usual x root 24), at most 1 in size
  if agitated and fell: a piece of size |m|, else 0. The position is the mean of the last 6 pieces (24 hours), as a share of the coin's equal part of the account. Market orders at the bar's end.
WHY it would pay: after a day of large moves and a fall, those who must sell (margin, fear) sell to whoever has cash; the buyer is paid for taking it when nobody wants it.
ATTACKS, written before their results, nothing is chosen from them:
- risen years: the same positions moved in time by a random number of days (30 or more, 1,000 draws). The rule must beat 99 draws of 100. And what is left once the market's own return, at the share usually held, is taken out.
- the fall itself: bought after a fall with NO agitation, and in agitation after a RISE (both are controls): if they earn as much, the state or the fall says nothing.
- days and coins: without the 10 best days, the 5 best coins. Costs of 20 and 30 bps a side (books are thin in a panic).
- neighbours (rule 11): each length and the fifth, a third shorter and longer.
FINAL, its pass mark (BRIEFS.md, rule 5): Sharpe after costs at least 0.5 and still earning one bar late.
Why this can't leak: only closed hours; the limit comes from the year before the month; fast.py makes the position earn from the next bar."""
import json, sys
import numpy as np, pandas as pd
import minutes, fast, candles
from breaks import limits, HERE
from attack import t_
def signal(C, n=24, w=24, hold=6, share=.2, when="falls"):
    a = C.pct_change(fill_method=None).abs(); u = a.rolling(720, min_periods=600).mean(); q = a.rolling(w, min_periods=int(w * .84)).mean() / u; m = ((C / C.shift(n) - 1) / (u * n ** .5)).clip(-1, 1); agi = q.gt(limits(q, 1 - share), axis=0)
    x = {"falls": (-m).clip(lower=0).where(agi, 0), "falls, no agitation": (-m).clip(lower=0).where(~agi & q.notna(), 0), "agitation, rises": m.clip(lower=0).where(agi, 0)}[when].fillna(0); x = x[x.index.hour % 4 == 3]; x.index = x.index - pd.Timedelta("3h"); return x.rolling(hold, min_periods=1).mean()
def four(p1): p = {k: p1[k].resample("4h").agg(f) for k, f in fast.AGG.items() if k in p1 and k != "volume"}; return {**p, "bar": "4h", "from": p1["from"], "read": p1.get("read", "to 2021")}
def short(r):
    o, l = r["as decided"], r["1 bar late"]; b = o["beside the bot"]; return {"bps a dollar": o["earned per dollar traded, bps (cost 9.5)"], "sharpe before costs": o["sharpe before costs"], "sharpe": o["sharpe"], "t": o["t"], "one bar late": l["sharpe"], "double cost": o["at double cost, sharpe"], "years": list(o["sharpe by year"].values()), "a day %": o["a day, % of the account"], "worst fall %": o["worst fall %"], "at work %": o["money at work %"], "bot": [b["correlation, 7 days"], b["bot"], b["with a quarter of the risk in it"]] if b else None}
if __name__ == "__main__":
    if sys.argv[1:] == ["final"]: p1 = fast.panel("1h", final="size_falls_in_agitation"); fast.HERE = HERE; r = fast.judge(signal(p1["close"]), four(p1), "size_falls_in_agitation"); sys.exit()
    R = {}; rng = np.random.default_rng(0)
    for v, p1 in (("Kraken", fast.panel("1h")), ("Binance", candles.panel("1h"))):
        C, p4 = p1["close"], four(p1); x = signal(C); j = fast.judge(x, p4, "falls", save=False, verbose=False); R[v] = short(j); print(v, json.dumps(j["as decided"]) if v == "Kraken" else R[v], flush=True)
        h, r, g, c, f, t, n = fast.run(x, p4); day = lambda z: z.sum(axis=1).div(n).fillna(0).resample("D").sum(); d = day(g - c - f); on = h.abs().sum(axis=1) > 0; d = d[on.idxmax().normalize():]; o = R[v + ", attacks"] = {}
        if v == "Kraken": d.rename("falls").to_csv(HERE / "falls_daily.csv", float_format="%.6g")
        s0 = h.index.get_loc(d.index[0]) if d.index[0] in h.index else 0; hn, rn, nn = h.to_numpy()[s0:], r.to_numpy()[s0:], n.to_numpy()[s0:, None]; L = len(hn); base = (hn * rn / nn).sum(); B = [(np.roll(hn, 6 * int(rng.integers(30, L // 6 - 30)), axis=0) * rn / nn).sum() for _ in range(1000)]
        o["gain before costs % | same positions at random days: mean, 99th of 100, draws above"] = [round(100 * base, 1), round(100 * np.mean(B), 1), round(100 * np.quantile(B, .99), 1), int((np.array(B) >= base).sum())]
        mk = day(r)[d.index]; b = d.cov(mk) / mk.var(); o["share of the market carried, t of the rest"] = [round(b, 3), t_(d - b * mk)]; o["holding the market, sharpe"] = fast.sh(mk)
        q = (g - c - f).sum().sort_values(ascending=False); o["best coins"] = {a: round(float(z), 2) for a, z in q[:5].items()}; o["coins up"] = f"{int((q > 0).sum())} of {int((h.abs().sum() > 0).sum())}"; s = d.sort_values(ascending=False); o["without the 10 best days, t"] = t_(s[10:]); o["without the 5 best coins, t"] = t_(day((g - c - f).drop(columns=q.index[:5]))[d.index]); o["best 10 days"] = {str(i.date()): round(100 * z, 1) for i, z in s[:10].items()}; o["worst 5 days"] = {str(i.date()): round(100 * z, 1) for i, z in s[-5:].items()}
        for k in (20, 30): o[f"{k} bps a side, sharpe, t"] = [fast.sh(z := d - (k / 9.5 - 1) * day(c)[d.index]), t_(z)]
        o["days with money at work, of 100"] = round(100 * float((h.abs().sum(axis=1).resample("D").sum()[d.index] > 0).mean())); print(json.dumps(o, indent=1), flush=True)
        for k in ("falls, no agitation", "agitation, rises"): R[f"{v}: control, {k}"] = short(fast.judge(signal(C, when=k), p4, "x", save=False, verbose=False)); print(v, "control:", k, R[f"{v}: control, {k}"], flush=True)
        for a in ({"n": 16}, {"n": 32}, {"w": 16}, {"w": 32}, {"hold": 4}, {"hold": 8}, {"share": .133}, {"share": .267}): z = R[f"{v}: {a}"] = short(fast.judge(signal(C, **a), p4, "x", save=False, verbose=False)); print(v, a, z["sharpe"], z["t"], "late", z["one bar late"], "x2", z["double cost"], z["years"], flush=True)
    (HERE / "falls.json").write_text(json.dumps(R, indent=1, default=float) + "\n")
