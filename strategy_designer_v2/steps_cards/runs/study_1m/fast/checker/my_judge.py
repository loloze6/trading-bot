"""The checker's own judge, written from the words of fast.py's header, bar by bar and coin by coin. Imports nothing of the study.
Rules: a position decided at a bar's close earns from the next bar (delay: one more); a coin without a bar keeps its position; equal money a coin over the
coins open (between their first and last bar); 9.5 bps of every change of position; the day's funding spread over its hours, longs pay.
Why this can't leak: made-up signals on past prices, to 2021-12-31 only; nothing is chosen."""
import csv, gzip, math
from collections import defaultdict
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parents[6]; DATA = ROOT / "trading-bot/local_data/joined"; FUND = ROOT / "live_preparation/funding/data/binance"
COINS = "BTC LTC XRP BCH ETH ADA ATOM ALGO TRX DOT AVAX NEAR SUI ZEC XMR CRV AAVE INJ LDO ONDO FIL GRT TAO DOGE PEPE".split()
HOURS = {"1h": 1, "4h": 4, "1d": 24}; DEFAULT = .000237

def closes(bar, end="2021-12-31"):
    out = {}
    for c in COINS:
        first, d = None, {}
        for r in csv.DictReader(open(DATA / f"kraken_{c}USD_{bar}.csv")):
            t = pd.Timestamp(r["timestamp"]); first = first or t
            if r["timestamp"][:10] > end: break
            if t >= first + pd.Timedelta(days=90) and t.year >= 2016 and t not in d: d[t] = float(r["close"])
        if d: out[c] = pd.Series(d)
    x = pd.DataFrame(out); return x.reindex(pd.date_range(x.index[0], x.index[-1], freq=bar))

def funding(c):
    """Binance's own file: each settlement's rate, summed over the UTC day."""
    f, day = FUND / f"{c}.csv.gz", defaultdict(float)
    if f.exists():
        for r in csv.reader(gzip.open(f, "rt")):
            if r[0][:2] == "20": day[r[0][:10]] += float(r[1])
    return day

def judge(pos, C, bar, delay=0, cost=9.5e-4, default=DEFAULT, wait_for_a_price=False):
    """wait_for_a_price: a delayed order is filled at the next price that exists, never at a hole's stale one."""
    idx = C.index; days = [str(t.date()) for t in idx]; pnl, opened = np.zeros(len(idx)), np.zeros(len(idx)); trades, turnover = [], 0.0
    for c in C.columns:
        p = C[c].to_numpy(); s = pos[c].to_numpy(); seen = np.flatnonzero(~np.isnan(p))
        if not len(seen): continue
        a, z = seen[0], seen[-1]; f = funding(c); last, held, want, tr = p[a], 0.0, [0.0] * (delay + 1), None
        for i in range(a, len(idx)):
            # the position held over bar i was decided at the close of bar i - 1 - delay
            new = want.pop(0) if not (wait_for_a_price and delay and i > a and np.isnan(p[i - 1])) else held
            if len(want) > delay: want.pop(0)
            paid = abs(new - held) * cost; turnover += abs(new - held); move = 0.0
            if i <= z:
                opened[i] += 1
                if not np.isnan(p[i]): move, last = p[i] / last - 1, p[i]
            carry = new * f.get(days[i], default) * HOURS[bar] / 24; pnl[i] += new * move - paid - carry
            if np.sign(new) != np.sign(held):
                if tr: tr["net"] -= abs(held) * cost; trades.append(tr); paid -= abs(held) * cost      # the way out belongs to the trade that ends
                tr = {"g": 0.0, "net": 0.0, "size": 0.0, "n": 0} if new else None
            if tr: tr["g"] += new * move; tr["net"] += new * move - paid - carry; tr["size"] += abs(new); tr["n"] += 1
            held = new
            if i > z and not held: break
            decided = (0.0 if math.isnan(s[i]) else max(-1.0, min(1.0, s[i]))) if i <= z and not np.isnan(p[i]) else (0.0 if i > z else decided)
            want.append(decided)
        if tr: trades.append(tr)
    d = pd.Series(np.divide(pnl, opened, out=np.zeros(len(pnl)), where=opened > 0), idx).resample("D").sum(); size = sum(t["size"] / t["n"] for t in trades)
    return d, {"trades": len(trades), "right": 100 * np.mean([t["g"] > 0 for t in trades]), "gain": 1e4 * sum(t["g"] for t in trades) / size, "net": 1e4 * sum(t["net"] for t in trades) / size, "turnover": turnover}
