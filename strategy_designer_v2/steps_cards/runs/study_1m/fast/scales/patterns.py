"""Do the patterns the replay holds most also pay at smaller scales, their lengths kept in bars?
  VENV_PYTHON patterns.py test | run      -> patterns.json (every variant), patterns.md
RULES, written before any result of this file (2026-12-24 Paris):
- The 10 patterns: the most held of v28's replay without hindsight (honest.held.json.gz), one per family, that can be scaled (weekend, weekday and settlement-hour ones
  cannot: left out). Written simply, position 1 or -1, no sizing; levels are the plans' own or round. ALL WERE CONFIRMED ON ALL YEARS, 2022 ON INCLUDED: at their own scale
  (1d for 1-8, 4h for 9-10) a good result proves nothing; at the other scales they are new.
  Words: usual = spread of the last 20 bars; agitated = usual above its own average of 60 bars; falling / rising = below / above the close 60 bars ago; low close = in the lowest
  quarter of the bar's range; wide = range at least 1.5 x the average of the last 20.
  1 run_break_fade   falling by more than half a usual 60-bar move; first up bar after 2 or more down bars           short 1 bar
  2 heavy_low_close  volume at least 2 x the average of the 20 bars before; low close                               long 1
  3 wide_low_close   wide; low close                                                                                long 1
  4 wide_low_agit    the same, agitated                                                                             long 1
  5 agit_down_bar    agitated; a fall of more than 1 usual move                                                     long 1
  6 packed_fall      agitated, falling; half or more of the leg down from the highest close of 60 bars came in the last 3, leg at least 2 x a usual 3-bar move   long 5
  7 calm_slide       calm, falling; a fall of 1.5 usual moves or more two bars ago, close now at or under that bar's close                    short 20
  8 flat_after_rise  up over the 5 bars before; close within a quarter of the range from the open; range at least its 20-bar average         long 10
  9 heavy_breakout   close above the highest high of the 6 bars before, volume at least 1.5 x the average of the 30 before                   long 3
 10 heavy_up_rising  up bar, up over the 30 bars before, volume at least 1.5 x the average of the 30 before                                  long 6
- Scales: 1d, 4h, 1h, 15min = 40 variants; and at 4h, 1h, 15min only where the next move is forecast large (share/large_moves.py: horizon 1, 4 or 24 h, the first at least as
  long as the holding; largest fifth) = 30 more. Total here 70.
- Prices: fast.panel (Kraken spot) at 1d, 4h, 1h; Binance beside it at every scale; 15min on Binance alone. A signal while a position runs prolongs it.
- PASSES if all of: t after costs at least 3.6 (the count of the direction, with the 72 cells of fractal.py my next rules are picked from, goes over 100); one bar late still
  above 0 after costs; Sharpe above 0 in 3 of the 4 years 2018-2021; on both venues above 0. Also shown, not asked: t of what is left once holding the same coins is taken
  out (a straight line on the days of holding), because these years rose.
- Expected: at 1d and 4h some earn, as already known; at 1h and 15min gains of 1 to 15 bps a trade before costs, none after 19: the falls bought back (2 to 6) with the right
  sign, the breakouts (9, 10) with the wrong one.
- CORRECTED after the first run (the figures "after" and "late, after" were 9.5 bps too high, see EXIT); Sharpe and t were right and did not change. Rules unchanged.
Why this can't leak: every quantity uses bars closed at the decision; the position earns from the next bar; `test` changes the future and checks no position before moves."""
import json, sys, warnings; warnings.filterwarnings("ignore")
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent), str(HERE / "share")]
import candles, fast, large_moves as lm
def hold(sig, n, way): return way * sig.astype(float).rolling(n, min_periods=1).max()
def avg(x, n, lag=0): return x.shift(lag).rolling(n, min_periods=int(n * .8)).mean()
def positions(px):
    O, H, L, C, V = (px[k] for k in ("open", "high", "low", "close", "volume")); r = C.pct_change(fill_method=None); u = r.rolling(20, min_periods=16).std(); ub = u.shift(1); agit = u > avg(u, 60); calm = u < avg(u, 60)
    R = H - L; low = (C - L) <= .25 * R.where(R > 0); wide = R >= 1.5 * avg(R, 20); r60 = C / C.shift(60) - 1; down = r < 0; leg = C.rolling(60, min_periods=48).max(); fall = (leg - C) / leg; last3 = (C.shift(3) - C) / leg
    hh = H.shift(1).rolling(6, min_periods=5).max(); v30 = avg(V, 30, 1)
    S = {"run_break_fade": ((r60 < -.5 * u * 60 ** .5) & (r > 0) & down.shift(1).eq(True) & down.shift(2).eq(True), 1, -1), "heavy_low_close": ((V >= 2 * avg(V, 20, 1)) & low, 1, 1), "wide_low_close": (wide & low, 1, 1), "wide_low_agit": (wide & low & agit, 1, 1),
         "agit_down_bar": (agit & (r < -ub), 1, 1), "packed_fall": (agit & (r60 < 0) & (last3 >= .5 * fall) & (fall >= 2 * u * 3 ** .5), 5, 1), "calm_slide": (calm & (r60 < 0) & (r.shift(2) <= -1.5 * ub.shift(2)) & (C <= C.shift(2)), 20, -1),
         "flat_after_rise": ((C.shift(1) > C.shift(6)) & ((C - O).abs() <= .25 * R) & (R >= avg(R, 20)), 10, 1), "heavy_breakout": ((C > hh) & (V >= 1.5 * v30), 3, 1), "heavy_up_rising": ((r > 0) & (C > C.shift(30)) & (V >= 1.5 * v30), 6, 1)}
    return S
def big(h1, idx, bar, n):
    """largest-fifth flag of the hourly forecast, as known at the close of each bar"""
    hrs = fast.H[bar] * n; h = next((x for x in (1, 4, 24) if x >= hrs), 24); f = lm.largest(lm.expected(h1, h)); f.index = f.index + pd.Timedelta("1h"); return f.reindex(idx + pd.Timedelta(bar), method="ffill", limit=None).set_axis(idx).eq(True)
def beyond(pos, px):
    day = lambda p: (lambda h, r, g, c, f, t, n: (g - c - f).sum(axis=1).div(n).fillna(0).resample("D").sum())(*fast.run(p, px)); y, x = day(pos), day(px["close"].notna() * 1.0); y, x = y["2017-06":], x["2017-06":]
    X = np.column_stack([np.ones(len(x)), x]); b, *_ = np.linalg.lstsq(X, y, rcond=None); e = y - X @ b; s = (e.var() * np.linalg.inv(X.T @ X)[0, 0]) ** .5; return round(float(b[0] / s), 2)
EXIT = 9.5   # fast.judge's "after costs" of a trade leaves out the cost of the exit when the position ends flat (one round trip on +100 bps reads 90.4, its days are charged 19); all trades here end flat
def one(a):
    venue, bar = a; src = candles.panel if venue == "Binance" else fast.panel; px = src(bar); S = positions(px); h1 = src("1h") if bar != "1d" else None; F = {}; out = {}
    for n, (s, k, way) in S.items():
        for only in (False, True)[:1 if bar == "1d" else 2]:
            if only:
                if k not in F: F[k] = big(h1, px["close"].index, bar, k)
                s = s & F[k]
            p = hold(s, k, way); o = fast.judge(p, px, n, save=False, verbose=False)
            if "as decided" not in o: continue
            z, l = o["as decided"], o.get("1 bar late", {}); out[f"{bar} {n}{' large' if only else ''}|{venue}"] = {"trades a day": z["trades a day"], "right": z["right, of 100"], "right on largest": z["right on the 20 % largest"], "before": z["gain a trade before costs, bps of its size"], "after": round(z["after costs"] - EXIT, 1), "sharpe": z["sharpe"], "t": z["t"], "late, after": round(l["after costs"] - EXIT, 1), "late t": l.get("t"), "years": z["sharpe by year"], "t beyond holding": beyond(p, px), "maker t": z["at the maker cost, ONLY IF FILLED"]["t"], "bot": z.get("beside the bot")}
    return out
if __name__ == "__main__":
    if sys.argv[1] == "test":
        px = candles.panel("1h", ["BTC", "ETH", "LTC"]); z = pd.Timestamp("2020-07-10 05:00"); rng = np.random.default_rng(0); q = dict(px)
        for k in ("open", "high", "low", "close", "volume"): d = px[k].copy(); m = d.index > z; d[m] *= rng.uniform(.8, 1.2, (int(m.sum()), d.shape[1])); q[k] = d
        for (n, (s, k, w)), (s2, _, _) in zip(positions(px).items(), positions(q).values()): assert hold(s, k, w)[:z].equals(hold(s2, k, w)[:z]) and not s[z:].equals(s2[z:]), n; print(n, "signals on 3 coins at 1h:", int(s.sum().sum()))
        print("the future changes nothing before it: ok"); sys.exit()
    out = {}
    with ProcessPoolExecutor(4) as ex:
        for o in ex.map(one, [("Binance", "15min"), ("Kraken", "1h"), ("Binance", "1h"), ("Kraken", "4h"), ("Binance", "4h"), ("Kraken", "1d"), ("Binance", "1d")]): out |= o
    (HERE / "patterns.json").write_text(json.dumps(out, indent=1) + "\n"); T = ["# The held patterns at every scale, days to 2021 (`patterns.py`)", "", "bps a trade; 19 bps pay a round trip, taken off in \"after\". Main venue: Kraken spot, Binance at 15min.", "", "| Pattern | Trades a day | Right, of 100 | Before | After | Sharpe | t | Late: after | t beyond holding | t at the maker cost, only if filled | Binance: before, t |", "|" + "---|" * 11]
    for k, o in out.items():
        n, v = k.split("|")
        if v == "Binance" and not n.startswith("15min"): continue
        b = out.get(f"{n}|Binance", {}); y = [o["years"].get(i) or 0 for i in (2018, 2019, 2020, 2021)]; ok = o["t"] >= 3.6 and (o["late, after"] or -1) > 0 and sum(q > 0 for q in y) >= 3 and b.get("after", -1) > 0
        T.append(f"| {n}{' PASSES' if ok else ''} | {o['trades a day']} | {o['right']} | {o['before']} | {o['after']} | {o['sharpe']} | {o['t']} | {o['late, after']} | {o['t beyond holding']} | {o['maker t']} | {b.get('before')}, {b.get('t')} |")
    (HERE / "patterns.md").write_text("\n".join(T) + "\n"); print("\n".join(T))
