"""Dig 6, follow-up (a): the hour after the US close (O1) on Kraken's own MARK, minute by minute, and the bot's bets near it.   VENV_PYTHON outside/kraken.py fetch | read -> outside/kraken.json, outside/kraken.md
Written before any of it was computed (2026-12-24). Public candles, no key, 2022-03-22 (their first day) to 2026-08-31. OBSERVED YEARS: a check of the price source, not a new proof.
fetch: mark candles of 5 minutes for our 25 coins, of 1 minute for BTC and ETH -> /root/cache/outside/mark_5m_<COIN>.pkl, mark_1m_<COIN>.pkl. Price AT a time = the open of the candle that starts then.
1 THE HOUR on the mark, Monday to Thursday, 17:00 to 18:00 New York, by year, beside Binance spot's on the same days; coins over 0.
2 MINUTE BY MINUTE: BTC and ETH, and by 5 minutes the average coin, from 16:00 to 20:00: the mean path since 16:00. Is it a jump at one minute (a fault of a price, an auction) or a slope? Late by 1, 5, 15 minutes: what is left.
3 WHAT A TIMED ORDER SAVES: a buyer who must buy between 16:00 and 20:00: price at each half hour less the price at 18:00.
4 THE BOT: its bets (../bot_positions_from_2022.csv.gz): at which hours do they open, change, close; share of the money traded between 17:00 and 20:00 New York and at 00:00 UTC; then WHAT WOULD MOVE: for each change of position at 00:00 UTC, Monday to Friday 00:00 UTC, the price at 17:00 New York before (21:00 UTC in summer, 22:00 in winter: 3 and 2 hours before) for a buy, against the price at 00:00: bps saved a dollar bought, a dollar sold waiting not at all. An upper bound: the bot decides on the close of the UTC day, so to buy earlier it would have to know its decision 2 to 3 hours before.
GUESS: the same size on the mark within 1 bp; a slope of an hour, not a minute; the bot trades at 00:00 UTC, after the hour, so nothing to win without deciding earlier.
Why this can't leak: a fixed hour of the clock; prices at their own time."""
import json, sys, time, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor
import numpy as np, pandas as pd
import fetch as F
from pathlib import Path
HERE = Path(__file__).resolve().parent; A, Z = (int(pd.Timestamp(t).timestamp()) for t in ("2022-03-22", "2026-09-01"))
def one(a):
    c, r, t = a; n = {"5m": 300, "1m": 60}[r] * 1990; b = F.get(f"https://futures.kraken.com/api/charts/v1/mark/PF_{ {'BTC': 'XBT'}.get(c, c)}USD/{r}?from={t}&to={min(t + n, Z) - 1}", 1); return [(q["time"], float(q["open"])) for q in json.loads(b)["candles"]] if b else []
def fetch():
    w = time.time()
    for r, cs in (("5m", F.COINS), ("1m", ["BTC", "ETH"])):
        for c in cs:
            f = F.D / f"mark_{r}_{c}.pkl"
            if f.exists(): continue
            n = {"5m": 300, "1m": 60}[r] * 1990
            with ThreadPoolExecutor(12) as ex: x = [q for l in ex.map(one, [(c, r, t) for t in range(A, Z, n)]) for q in l]
            s = pd.Series(dict(x)).sort_index(); s.index = pd.to_datetime(s.index, unit="ms"); s = s[:F.END]; s.to_pickle(f); print(r, c, len(s), s.index[0], round((time.time() - w) / 60, 1), "min", flush=True)
if __name__ == "__main__" and sys.argv[1] == "fetch": fetch()
