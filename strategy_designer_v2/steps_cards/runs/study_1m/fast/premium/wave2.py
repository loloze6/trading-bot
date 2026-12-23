"""Wave 2: US buyers lead (built on wave 1's best line), and who leads a rise, spot or the perpetual.  VENV_PYTHON wave2.py -> wave2.json

WHAT IS KNOWN BEFORE (look_us.json, days to 2021): a wide Coinbase gap (z over 2) is followed by +138 bps in 24 h, over 3 by +247, an ordinary hour by +28; 5 of 6 other
measures of the same gap agree (t 1.5 to 2.95); Binance's prices give the same. A negative gap says nothing: its shorts lost 16 % while the longs won 415 %.
THE RULES, written and committed before the run (2026-12-24). So that no reference is picked by its result, all are used at once:
  A = z of the average of the z's available that hour: Coinbase BTC against Kraken, Bitfinex, Binance and Deribit's index, Coinbase ETH against Kraken (each a 4-hour average gap)
  O = z of the average of A and of the coin's own gap (Coinbase against Kraken), A alone for a coin Coinbase does not list
    avg24, avg72          every coin, |A| over 2, kept 24 h, 72 h             avg24 long, avg72 long    the same, buying only (a choice made AFTER the look: said with any result)
    lin24, lin24 long     every coin, A / 2 cut at -1..1, averaged over 24 h; the same, buying only
    own24, own24 long     each coin, |O| over 2, kept 24 h; the same, buying only
    volume24              every coin: Coinbase's share of BTC's volume (Coinbase, Kraken, Binance; 4 hours) has z over 2: with BTC's move of the same 4 hours, kept 24 h
    spotled24             a coin's move of 24 h has |z| over 1 while its Binance premium (24 h average) leans the other way (z under 0 on a rise, over 0 on a fall): with the move
    perpled24             the same move while the premium leans the same way, |z| over 1: against the move.     Both also the other way round.
- 13 variants, 63 with those before: THE BAR IS t 3.3 after costs, earning one hour late, 3 of the 4 years 2018 to 2021 above 0 (spotled, perpled: from 2020, see wave1.py).
- A rule that is mostly long in years when everything rose must beat holding: "beyond holding" = the day's return minus (its average long money x the average coin's day).
  Asked: t 2 there too. Not a softer bar: one more condition.
- WRONG if none passes; then the US gap is a weak true effect at best, to be handed to direction 2 (learning) as a signal, not a strategy.
Why this can't leak: as wave1.py. Coinbase's volume of an hour is final with its candle, 5 minutes late: "one hour late" covers it."""
import json, sys, numpy as np, pandas as pd, wave1 as w
from concurrent.futures import ProcessPoolExecutor
fast = w.fast; px = fast.panel("1h"); C = px["close"]; ix, co = C.index, C.columns; K = C.ffill()
def build():
    b, cc, bf, d = w.load("binance"), w.load("coinbase"), w.load("bitfinex")["close"], w.load("deribit"); cb = cc["close"].reindex(ix); every = lambda s: pd.DataFrame(np.repeat(s.reindex(ix).to_numpy()[:, None], len(co), 1), ix, co).where(C.notna())
    gap = lambda a, k: w.z((a / k.reindex(ix) - 1).rolling(4).mean())
    A = w.z(pd.concat([gap(cb.BTC, K.BTC), gap(cb.BTC, bf.BTC), gap(cb.BTC, b["spot", "close"].BTC), gap(cb.BTC, d["index"].BTC), gap(cb.ETH, K.ETH)], axis=1).mean(axis=1))
    O = pd.DataFrame({c: w.z(pd.concat([A, gap(cb[c], K[c])], axis=1).mean(axis=1)) if c in cb else A for c in co})
    v = cc["volume"].BTC.reindex(ix).fillna(0); s = v.rolling(4).sum() / (v + px["volume"].BTC.fillna(0) + (b["spot", "value"].BTC / b["spot", "close"].BTC).reindex(ix).fillna(0)).rolling(4).sum(); mv = np.sign(K.BTC.pct_change(4, fill_method=None))
    P = sum(b["premium", k] for k in ("open", "high", "low", "close")) / 4; p = w.z(P.reindex(index=ix, columns=co).rolling(24, min_periods=20).mean()); r = w.z(K.pct_change(24, fill_method=None)); u = np.sign(r).where(r.abs() > 1)
    keep = lambda e: e.ffill(limit=23).fillna(0); spot = keep(u.where(np.sign(p) == -u)); perp = keep(-u.where((np.sign(p) == u) & (p.abs() > 1)))
    a, a3, l, o = every(w.extreme(A, 24)), every(w.extreme(A, 72)), every((A / 2).clip(-1, 1).fillna(0).rolling(24, min_periods=1).mean()), w.extreme(O, 24)
    return {"avg24": a, "avg72": a3, "avg24 long": a.clip(lower=0), "avg72 long": a3.clip(lower=0), "lin24": l, "lin24 long": l.clip(lower=0), "own24": o, "own24 long": o.clip(lower=0),
            "volume24": every(keep(mv.where(w.z(s) > 2))), "spotled24": spot, "spotled24 reversed": -spot, "perpled24": perp, "perpled24 reversed": -perp}
def beyond(pos, delay=0):
    h, r, g, c, f, t, n = fast.run(pos, px, delay); d = ((g - c - f).sum(axis=1) / n).fillna(0).resample("D").sum(); m = (r.sum(axis=1) / n).fillna(0).resample("D").sum(); on = (h.abs().sum(axis=1).resample("D").sum() > 0).idxmax()
    x = (d - (h.sum(axis=1) / n).fillna(0)[on:].mean() * m)[on:]; return round(float(x.mean() / x.std() * len(x) ** .5), 2)
def one(j): n, pos = j; o = w.line(fast.judge(pos, px, n, save=False, verbose=False)); o["t beyond holding"] = beyond(pos); return n, o
if __name__ == "__main__":
    with ProcessPoolExecutor(4) as ex: R = dict(ex.map(one, build().items()))
    w.table(R); print("\nt beyond holding:", {k: v["t beyond holding"] for k, v in R.items()}); print("beside the bot:"); [print(" ", k, v["beside the bot"]) for k, v in R.items() if v["t"] > 1.5]; (w.HERE / "wave2.json").write_text(json.dumps(R, indent=0) + "\n")
