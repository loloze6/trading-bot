"""After patterns.py: the clock instead of the bar count, the coin against the others, and scales together.
  VENV_PYTHON together.py test | run      -> together.json, together.md
What led here: under 4 hours moves come back, from 16 hours they go on (fractal.py); so a pattern should keep its CLOCK lengths when decided more often, not its bars. And a coin's
own part (minus the average coin) goes on from 16 h to 16 h with t 5 to 7: bets on it hold no market, so are unlike the bot's.
RULES, written before any result of this file (2026-12-24 Paris). 24 variants:
 A clock kept (2)     heavy_breakout of patterns.py (24 h high, volume 1.5 x the 5 days before, held 12 h) decided every 1 h, every 15 min.
 B own part (12)      1h bars. z = the coin's move over L = 16, 24, 48 h, in usual moves (100 h), minus the coins' average z, cut at +-2, halved; followed, held K = 16, 24 h by averaging
                      the last K decisions; each hour minus the coins' average position (no net market). All, or only where |z| > 1. 5 coins or more.
 C scales together (6) 1h wide_low_close and agit_down_bar, large only (both passed on Kraken), only while the coin is up over 5 days / only while down (4). 4h heavy_breakout only while
                      up over 60 days / only while down (2).
 D the other way (1)  4h close under the lowest low of 24 h on the same heavy volume: short 12 h.
 E no market (3)      4h heavy_breakout, heavy_up_rising, flat_after_rise, each hour minus the coins' average position.
- Count of the direction: 70 + 72 cells + 24 = 166: t after costs at least 3.6 on fast.panel (15min: Binance). One bar late Sharpe above 0. Sharpe above 0 in 3 of the 4 years 2018-2021.
  Binance must give t 2 or more too, and above 0 one bar late (a gain on Kraken spot alone is the bounce of thin trades).
- WORTH CARRYING ON only if it also brings something the bot has not: beside the bot (a quarter of the risk) the Sharpe goes up by 0.1 or more on both venues. The bot already
  holds two 4h breakout strategies: A, C (4h) and E start from them.
- Expected: A passes, its correlation with the bot 0.3, adds little; B before costs strong, after costs t 1 to 2; C no better than its parts; D nothing; E half of the gain left.
Why this can't leak: all from closed bars, the average coin of the same bar; positions earn from the next bar; `test` changes the future and nothing before moves."""
import json, sys, warnings; warnings.filterwarnings("ignore")
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
import patterns as P
from patterns import avg, candles, fast, hold
HERE = Path(__file__).resolve().parent
def rows(x, k, other=np.nan): return x.where(np.broadcast_to(k.to_numpy()[:, None], x.shape), other)     # keep the bars where k
def neutral(p, C): p = p.where(C.notna()); return rows(p.sub(p.mean(axis=1), axis=0), p.count(axis=1).ge(5), 0).where(C.notna())
def breakout(px, per_day, down=False):
    hi, lo, C, V = px["high"], px["low"], px["close"], px["volume"]; w = per_day; heavy = V >= 1.5 * avg(V, 5 * w, 1); e = hi.shift(1).rolling(w, min_periods=int(.8 * w)).max(); f = lo.shift(1).rolling(w, min_periods=int(.8 * w)).min()
    return ((C < f) if down else (C > e)) & heavy
def make(px, names=None, h1=None):
    C, bar = px["close"], px["bar"]; out = {}
    if bar in ("1h", "15min"): w = 24 if bar == "1h" else 96; out[f"A breakout by the clock, every {bar}"] = hold(breakout(px, w), w // 2, 1)
    if bar == "1h":
        r = C.pct_change(fill_method=None); u = r.rolling(100, min_periods=80).std()
        for L in (16, 24, 48):
            z = (C / C.shift(L) - 1) / (u * L ** .5); z = rows(z.sub(z.mean(axis=1), axis=0), z.count(axis=1).ge(5))
            for far in (False, True):
                q = (z.clip(-2, 2) / 2).where(z.abs() > 1, 0) if far else z.clip(-2, 2) / 2
                for K in (16, 24): out[f"B own part, past {L} h, held {K} h{', far only' if far else ''}"] = neutral(q.fillna(0).rolling(K, min_periods=1).mean(), C)
        S = P.positions(px); up = C > C.shift(120); dn = C < C.shift(120); F = P.big(px, C.index, "1h", 1)
        for n in ("wide_low_close", "agit_down_bar"):
            for k, m in (("up", up), ("down", dn)): out[f"C {n} large, coin {k} over 5 days"] = hold(S[n][0] & F & m, 1, 1)
    if bar == "4h":
        S = P.positions(px); b = S["heavy_breakout"][0]
        out["C heavy_breakout 4h, coin up over 60 days"] = hold(b & (C > C.shift(360)), 3, 1); out["C heavy_breakout 4h, coin down over 60 days"] = hold(b & (C < C.shift(360)), 3, 1); out["D breakdown 4h, short"] = hold(breakout(px, 6, True), 3, -1)
        for n in ("heavy_breakout", "heavy_up_rising", "flat_after_rise"): s, k, w = S[n]; out[f"E {n} 4h, no market"] = neutral(hold(s, k, w), C)
    return out
def job(a):
    venue, bar, i = a; px = (candles.panel if venue == "Binance" else fast.panel)(bar); out = {}
    for j, (n, p) in enumerate(make(px).items()):
        if j % 2 != i: continue
        o = fast.judge(p, px, n, save=False, verbose=False); z, l = o["as decided"], o["1 bar late"]; b = z.get("beside the bot", {})
        out[f"{n}|{venue}"] = {"t": z["t"], "sharpe": z["sharpe"], "before costs": z["sharpe before costs"], "late t": l["t"], "trades a day": z["trades a day"], "right": z["right, of 100"], "per dollar": z["earned per dollar traded, bps (cost 9.5)"], "late per dollar": l["earned per dollar traded, bps (cost 9.5)"], "years": z["sharpe by year"], "beyond": P.beyond(p, px), "maker t": z["at the maker cost, ONLY IF FILLED"]["t"], "corr": b.get("correlation, 7 days"), "adds": round(b["with a quarter of the risk in it"] - b["bot"], 2) if b else None}
    return out
if __name__ == "__main__":
    if sys.argv[1] == "test":
        for bar in ("1h", "4h"):
            px = candles.panel(bar, ["BTC", "ETH", "LTC", "XRP", "ADA", "TRX"]); z = pd.Timestamp("2020-07-10 04:00"); rng = np.random.default_rng(0); q = dict(px)
            for k in P.fast.AGG: d = px[k].copy(); m = d.index > z; d[m] *= rng.uniform(.8, 1.2, (int(m.sum()), d.shape[1])); q[k] = d
            A, B = make(px), make(q)
            for n in A: assert np.allclose(A[n][:z].fillna(9), B[n][:z].fillna(9), atol=1e-12) and not A[n][z:].equals(B[n][z:]), n
            print(bar, len(A), "positions: the future changes nothing before it")
        sys.exit()
    out = {}
    with ProcessPoolExecutor(4) as ex:
        for o in ex.map(job, [(v, b, i) for b in ("15min", "1h", "4h") for v in ("Kraken", "Binance") for i in (0, 1) if not (b == "15min" and (v == "Kraken" or i))]): out |= o
    (HERE / "together.json").write_text(json.dumps(out, indent=1) + "\n"); T = ["# Clock, own part, scales together: days to 2021 (`together.py`)", "", "Kraken spot / Binance spot (15min: Binance alone). Per dollar traded: 9.5 bps are the cost.", "", "| Variant | Trades a day | Right, of 100 | Per dollar, bps | One bar late | t | t one bar late | t beyond holding | t at the maker cost, only if filled | Correlation with the bot | Added to the bot's Sharpe |", "|" + "---|" * 11]
    for n in dict.fromkeys(k.split("|")[0] for k in out):
        k, b = out.get(f"{n}|Kraken"), out.get(f"{n}|Binance"); m = k or b; two = lambda f: " / ".join(str(o[f]) for o in (k, b) if o); y = [m["years"].get(i) or 0 for i in range(2018, 2022)]
        ok = m["t"] >= 3.6 and m["late t"] > 0 and sum(v > 0 for v in y) >= 3 and b["t"] >= 2 and b["late t"] > 0; more = ok and all((o["adds"] or 0) >= .1 for o in (k, b) if o)
        T.append(f"| {n}{' PASSES' if ok else ''}{', ADDS' if more else ''} | " + " | ".join(two(f) for f in ("trades a day", "right", "per dollar", "late per dollar", "t", "late t", "beyond", "maker t", "corr", "adds")) + " |")
    (HERE / "together.md").write_text("\n".join(T) + "\n"); print("\n".join(T))
