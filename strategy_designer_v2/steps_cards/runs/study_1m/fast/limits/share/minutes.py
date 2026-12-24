"""One-minute candles and the fill simulator of direction 5, for the other directions.
  sys.path.insert(0, ".../fast/limits/share"); import minutes     (STUDY_CACHE set; files made by ../fetch_minutes.py choose, 3 minutes, and ../fetch_others.py, 15 minutes)
  a = minutes.load("ETH")             Binance spot to 2021-12-31, or load("LUNA", "others"): every minute from the first candle's day: o h l c, v (coins), tick, nxt (next minute with a candle), t0 (first minute, epoch minutes)
  B = minutes.bars(a, 60)             closed bars; B["i"] = the last minute of each: a decision there acts from the next minute
  O = minutes.orders(i, side, size, lim, valid, x, tgt, stop, rest);  minutes.walk(a, O, through, lag);  minutes.days(a, O)       the exact rules are in ../sim.py's header; `stop` is a protection sold at market
  A market order at minute i: lim = 1e12 for a purchase, 1e-12 for a sale (paid at the next minute's open, 9.5 bps).
Through: 0 = a tick beyond, 20e-4 = 20 bps beyond (a result must pass on both), "kraken" = drawn from Kraken's fills of 2022.
Why this can't leak: load() refuses rows after 2021; walk() only goes forward from the decision."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from sim import load, bars, near, orders, walk, days, MAKER, MARKET  # noqa
