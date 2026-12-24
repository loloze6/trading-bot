"""The held patterns with their length in HOURS kept, decided every hour; and the large 4-hour rise, followed 16 hours.
  VENV_PYTHON clocks.py test | run | show      -> clocks.json, clocks.md
RULES, written before any result of this file (2026-12-24 Paris), days to 2021-12-31.
 A. The 10 patterns of patterns.py unchanged, same hours (1d for 1 to 8, 4h for 9 and 10), but on every clock: the day (or the 4 hours) ending at each hour is a bar like another.
    One part of the money on each clock (24 parts for a day, 4 for 4 hours; at 15min 16, patterns 9 and 10 only). 12 variants. fractal.py says the hours decide, not the bars:
    so this must work about as well as the usual clock where the pattern is real, with more, smaller bets.
    Better is said if t is higher than on the usual clock by 0.5 on both venues. These patterns are known on all years: a pass here says the clock does not matter, not that they are new.
 B. "Lift": a 4h bar up by at least 2 usual moves (spread of the 100 bars before) -> long the next 4 bars. Written once. Four readings: long only, and against the average coin (each
    hour minus the coins' average position), each on our 25 (Kraken; Binance beside) and on the 25 most traded of the time (at_the_time.py). 4 variants.
    The rise of those years is the first explanation to exclude: LIFT IS REAL only if long only has t of 3.6 or more on both lists, one bar late above 0, 3 of the 4 years, AND against
    the average coin t is at least 2.0 on both lists. Long only alone: said to be the rise of the market. Neighbours shown for rule 11, never replacing it: 1.33 and 2.67 usual moves,
    held 3 and 5 bars.
- Count: 182 + 12 + 4 = 198, and crowd's 26 for the bet of B (its "excited" is nearly the same: t 3.0 alone, 0.47 against the others): 224. Bar 3.6.
- Expected: A about as good at 1d patterns, no better; B long only t about 4 on the 25, 2.5 on the list of the time; against the others 1 to 2: not real by itself.
Why this can't leak: a bar of any clock is used from the hour it ends; the rest as patterns.py; `test` changes the future and nothing before moves."""
import json, sys, warnings; warnings.filterwarnings("ignore")
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
import patterns as P, together as T, at_the_time as W
from patterns import candles, fast, hold
HERE = Path(__file__).resolve().parent; NAMES = ["run_break_fade", "heavy_low_close", "wide_low_close", "wide_low_agit", "agit_down_bar", "packed_fall", "calm_slide", "flat_after_rise", "heavy_breakout", "heavy_up_rising"]
def every_clock(px, hours, names):
    bar = pd.Timedelta(px["bar"]); w = int(pd.Timedelta(hours=hours) / bar); idx = px["close"].index; out = {n: 0 for n in names}
    for j in range(w):
        q = {k: px[k].resample(f"{hours}h", offset=bar * j).sum(min_count=1) if a == "sum" else px[k].resample(f"{hours}h", offset=bar * j).agg(a) for k, a in fast.AGG.items()}; S = P.positions(q)
        for n in names: s, k, way = S[n]; p = hold(s, k, way); p.index = p.index + (w - 1) * bar; out[n] = out[n] + p.reindex(idx, method="ffill").fillna(0) / w
    return {n: p.where(px["close"].notna()) for n, p in out.items()}
def lift(C, far=2, bars=4):
    r = C.pct_change(fill_method=None); u = r.rolling(100, min_periods=80).std().shift(1); return r >= far * u, bars
def part_a(a):
    venue, bar, hours = a; px = (candles.panel if venue == "Binance" else fast.panel)(bar); out = {}
    for n, p in every_clock(px, hours, NAMES[:8] if hours == 24 else NAMES[8:]).items():
        o = fast.judge(p, px, n, save=False, verbose=False); z, l = o["as decided"], o["1 bar late"]; b = z["beside the bot"]
        out[f"{n}, every {bar}|{venue}"] = {"t": z["t"], "late t": l["t"], "sharpe": z["sharpe"], "double cost": z["at double cost, sharpe"], "per dollar": z["earned per dollar traded, bps (cost 9.5)"], "years": z["sharpe by year"], "beyond": P.beyond(p, px), "corr": b["correlation, 7 days"], "adds": round(b["with a quarter of the risk in it"] - b["bot"], 2), "of 2 % a day": z["distance to 2 % a day"]["alone"].get("share of 2 %"), "usual clock": f"{'1d' if hours == 24 else '4h'} {n}"}
    return out
def part_b(_):
    out = {}
    for name, px in (("our 25, Kraken", fast.panel("4h")), ("our 25, Binance", candles.panel("4h")), ("25 of the time", W.merged("4h"))):
        C = px["close"]; M = W.members(px, "4h") if "ours" in px else C.notna(); ours = set(fast.COINS)
        for far, bars in ((2, 4), (1.33, 4), (2.67, 4), (2, 3), (2, 5)):
            s, k = lift(C, far, bars); p = hold(s & M, k, 1)
            for way, q in (("long only", p), ("against the average", T.neutral(p.where(M), C.where(M)).where(C.notna()).fillna(0).where(C.notna()))):
                n = M.sum(axis=1).replace(0, np.nan); D = lambda late=0, cost=fast.COST: (lambda h, r, g, c, f, t, m: ((g - c - f).sum(axis=1).div(n).fillna(0).resample("D").sum(), g, t))(*fast.run(q, {"close": C, "bar": "4h", "from": None}, late, cost)); d, g, t = D(); a = d.ne(0).idxmax(); d = d[a:]
                out[f"{way}, {far} usual, {bars} bars|{name}"] = {"t": W.U.tt(d), "sharpe": fast.sh(d), "late t": W.U.tt(D(1)[0][a:]), "double cost": fast.sh(D(0, 19e-4)[0][a:]), "per dollar": round(1e4 * float(g.sum().sum() / t.sum().sum()), 1), "years": {int(y): fast.sh(v) for y, v in d.groupby(d.index.year) if len(v) > 30}, "of 2 % a day": fast.distance(d).get("share of 2 %")}
    return out
if __name__ == "__main__":
    if sys.argv[1] == "test":
        px = candles.panel("1h", ["BTC", "ETH", "LTC"]); z = pd.Timestamp("2020-07-10 05:00"); rng = np.random.default_rng(0); q = dict(px)
        for k in fast.AGG: d = px[k].copy(); m = d.index > z; d[m] *= rng.uniform(.8, 1.2, (int(m.sum()), d.shape[1])); q[k] = d
        A, B = every_clock(px, 24, NAMES[:8]), every_clock(q, 24, NAMES[:8])
        for n in A: assert np.allclose(A[n][:z].fillna(9), B[n][:z].fillna(9)) and not A[n][z:].equals(B[n][z:]), n
        assert (lift(px["close"])[0][:z] == lift(q["close"])[0][:z]).all().all(); print("the future changes nothing before it"); sys.exit()
    if sys.argv[1] == "show": d = json.loads((HERE / "clocks.json").read_text()); A, B = d["A"], d["B"]
    else:
      jobs = [("Kraken", "1h", 24), ("Binance", "1h", 24), ("Kraken", "1h", 4), ("Binance", "1h", 4), ("Binance", "15min", 4)]
      with ProcessPoolExecutor(4) as ex: b = ex.submit(part_b, 0); A = {k: v for o in ex.map(part_a, jobs) for k, v in o.items()}; B = b.result()
      (HERE / "clocks.json").write_text(json.dumps({"A": A, "B": B}, indent=1) + "\n")
    old = json.loads((HERE / "patterns.json").read_text())
    L = ["# Hours kept, every clock (`clocks.py`), days to 2021", "", "**A. Kraken / Binance** (15min: Binance)", "", "| Pattern | t, usual clock | t, every clock | One bar late | Per dollar, bps | Sharpe at double cost | t beyond holding | Added to the bot's Sharpe | Of 2 % a day |", "|" + "---|" * 9]
    for n in dict.fromkeys(k.split("|")[0] for k in A):
        o = [(v, A[f"{n}|{v}"]) for v in ("Kraken", "Binance") if f"{n}|{v}" in A]; j = lambda f: " / ".join(str(x[f]) for _, x in o); L.append(f"| {n} | {' / '.join(str(old[x['usual clock'] + '|' + v]['t']) for v, x in o)} | " + " | ".join(j(f) for f in ("t", "late t", "per dollar", "double cost", "beyond", "adds", "of 2 % a day")) + " |")
    L += ["", "**B. Lift: a 4h bar up by 2 usual moves, followed 16 h**", "", "| Reading | Coins | t | One bar late | Per dollar, bps | Sharpe at double cost | 2018, 19, 20, 21 | Of 2 % a day |", "|" + "---|" * 8] + [f"| {k.split('|')[0]} | {k.split('|')[1]} | {o['t']} | {o['late t']} | {o['per dollar']} | {o['double cost']} | {', '.join(str(o['years'].get(y, o['years'].get(str(y)))) for y in range(2018, 2022))} | {o['of 2 % a day']} |" for k, o in B.items()]
    (HERE / "clocks.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
