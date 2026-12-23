"""Size, fifth question: is "with the last day's move in calm, against it in agitation" (sign.py) true on coins it was not found on, and is it stronger when the state is used whole, not only its two ends?
  VENV_PYTHON sign2.py other|smooth|near      -> sign2.json
RULES AND BAR, written and committed before any result (the time is the commit's). Known when written: STATE SIGN = move of the last 24 hours in usual moves, cut at 1; x +1 in the calmest fifth, x -1 in the most agitated, 0 between;
held 24 hours (mean of 6 signals); 4-hour bars. 25 coins: Kraken 2016 to 2021 Sharpe 1.09, t 2.59, six years of six up; Binance 1.36, t 2.69. Best of 99 tries, under its bar of 3.3.
- other: the same rule, unchanged, limits of the 25 coins, on the 124 other coins of elsewhere.py (each only in the quarters it was among the 40 most traded). HOLDS if t is at least 2 after costs. 1 variant.
  Beside it, not judged: calm alone and agitation alone, to see which side holds.
- smooth: the state's rank in the year before (0 = calmest, 1 = most agitated), weight = 1 - 2 x rank, no setting to choose. On the 25 coins (Kraken, Binance) and on the others. 1 variant.
- 101 variants in all: **bar for up to 300: t at least 3.6** after costs on Kraken 2016 to 2021, sharpe above 0 in 3 of the 4 years 2018 to 2021, still earning one bar late.
- near (rule 11, no new variant, none may replace the rule): each length (24 h of the move, 24 h of the state, 24 h held, fifth) a third shorter and longer.
- Expected: others: t 1 to 2 (calm breaks gave 0.96 there); smooth: more days at work, more trades, a Sharpe near the same (0.8 to 1.3).
Why this can't leak: as in sign.py; the rank compares with the year before the month."""
import json, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd
import minutes, fast, states, candles
from breaks import limits, HERE
def keep(r): f = HERE / "sign2.json"; o = json.loads(f.read_text()) if f.exists() else {}; o.update(r); f.write_text(json.dumps(o, indent=1, default=float) + "\n")
def rank(q, ref):
    out = pd.DataFrame(np.nan, q.index, q.columns); g = np.linspace(0, 1, 101); M = q.index.to_period("M")
    for m in M.unique():
        z = ref[m.start_time - pd.Timedelta("365D"):m.start_time - pd.Timedelta("1h")].stack()
        if len(z) > 2000: v = q[M == m]; out.loc[v.index] = np.where(v.notna(), np.interp(v.to_numpy(), np.quantile(z, g), g), np.nan)
    return out
def ratio(C, w=24): a = C.pct_change(fill_method=None).abs(); u = a.rolling(720, min_periods=600).mean(); return a.rolling(w, min_periods=int(w * .84)).mean() / u, u
def signal(C, kind="ends", n=24, w=24, hold=6, share=.2, ref=None):
    q, u = ratio(C, w); ref = q if ref is None else ref; m = ((C / C.shift(n) - 1) / (u * n ** .5)).clip(-1, 1)
    if kind == "smooth": k = 1 - 2 * rank(q, ref)
    else: lo, hi = limits(ref, share).reindex(q.index), limits(ref, 1 - share).reindex(q.index); calm, agi = q.lt(lo, axis=0) * 1., q.gt(hi, axis=0) * 1.; k = {"ends": calm - agi, "calm": calm, "agitated": -agi}[kind]
    x = (m * k).where(q.notna()); x = x[x.index.hour % 4 == 3]; x.index = x.index - pd.Timedelta("3h"); return x.fillna(0).rolling(hold, min_periods=1).mean()
def hourly(c): t0, M = minutes.load(c, "other"); return states.hours(t0, M).close
def show(k, r):
    o, l = r["as decided"], r["1 bar late"]; print(k, "|", *(o[x] for x in ("earned per dollar traded, bps (cost 9.5)", "sharpe before costs", "sharpe", "t")), "| late", l["sharpe"], "| x2 cost", o["at double cost, sharpe"], "| right", o["right, of 100"], "| fall", o["worst fall %"], "| at work %", o["money at work %"], "|", *o["sharpe by year"].values(), "| bot", o["beside the bot"]["correlation, 7 days"], o["beside the bot"]["bot"], o["beside the bot"]["with a quarter of the risk in it"], flush=True)
def others():
    U = json.loads((HERE / "universe.json").read_text()); cs = sorted(p.stem for p in (minutes.DIR / "other").glob("*.npz"))
    with ProcessPoolExecutor(4) as ex: C = pd.concat(dict(zip(cs, ex.map(hourly, cs))), axis=1).asfreq("h")
    C = C[:fast.CHOOSE]; m = pd.DataFrame({c: np.isin(C.index.to_period("Q").astype(str), [q for q in U if c in U[q]]) for c in cs}, C.index); age = C.notna().cumsum() > 90 * 24; return C, m & age
V = {"Kraken": lambda b: fast.panel(b), "Binance": lambda b: candles.panel(b)}
if __name__ == "__main__":
    w = sys.argv[1]; R = {}
    if w in ("other", "smooth"):
        C, ok = others(); ref = ratio(candles.panel("1h")["close"])[0]; ok4 = ok[ok.index.hour % 4 == 0]; C4 = C.resample("4h").last(); px = {"close": C4["2018":].asfreq("4h"), "bar": "4h", "from": None, "read": "to 2021"}
        # equal money over the coins IN the list that bar: the position is scaled by (coins ever open) / (coins in the list), as fast.py divides by the first
        live = C4.ffill().notna() & C4[::-1].ffill()[::-1].notna(); f = (live.sum(axis=1) / (ok4 & live).sum(axis=1).replace(0, np.nan))
        for k in (("ends", "calm", "agitated") if w == "other" else ("smooth",)):
            p = signal(C, k, ref=ref).where(ok4, 0)["2018":]; h, r, g, c, u, t, n = fast.run(p, px); d = ((g - c - u).mul(f.reindex(g.index).shift(1), axis=0).sum(axis=1) / n).fillna(0).resample("D").sum(); h1, _, g1, c1, u1, _, _ = fast.run(p, px, 1); d1 = ((g1 - c1 - u1).mul(f.reindex(g.index).shift(1), axis=0).sum(axis=1) / n).fillna(0).resample("D").sum()
            R[f"other coins: {k}"] = o = {"earned per dollar traded, bps": round(1e4 * g.sum().sum() / t.sum().sum(), 1), "sharpe": fast.sh(d), "t": round(d.mean() / d.std() * len(d) ** .5, 2), "one bar late, sharpe": fast.sh(d1), "by year": {int(y): fast.sh(v) for y, v in d.groupby(d.index.year)}, "coins up": f"{int(((g - c - u).sum() > 0).sum())} of {int((h != 0).any().sum())}", "coins in the list a day": round(float(ok4["2018":].sum(axis=1).mean()), 1)}; print(k, o, flush=True)
    if w == "smooth":
        for v in V: R[f"{v}: smooth"] = r = fast.judge(signal(V[v]("1h")["close"], "smooth"), V[v]("4h"), "smooth", save=False, verbose=False); show(f"{v} smooth", r)
    if w == "near":
        print("| bps a dollar, sharpe gross, sharpe, t")
        for v in V:
            C, p4 = V[v]("1h")["close"], V[v]("4h")
            for a in ({}, {"n": 16}, {"n": 36}, {"w": 16}, {"w": 36}, {"hold": 4}, {"hold": 9}, {"share": .133}, {"share": .3}): R[f"{v}: {a}"] = r = fast.judge(signal(C, **a), p4, "x", save=False, verbose=False); show(f"{v} {a or 'the rule'}", r)
    keep(R)
