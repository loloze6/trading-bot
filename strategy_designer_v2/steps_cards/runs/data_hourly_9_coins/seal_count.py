import sys, pandas as pd
sys.path.insert(0, "/home/user/trading-bot/trading-bot/tools"); sys.path.insert(0, "/home/user/trading-bot/trading-bot")
from ingest_kraken_archive import _holdout_bounds
lo, hi = _holdout_bounds()
for c in "ALGO ATOM BCH CRV DOT FIL GRT LDO PEPE".split():
    for tf in ("1h", "4h"):
        t = pd.to_datetime(pd.read_csv(f"/home/user/trading-bot/trading-bot/local_data/kraken_{c}USD_{tf}.csv", usecols=["timestamp"])["timestamp"])
        print(c, tf, "rows inside the seal:", int(((t >= lo) & (t < hi)).sum()))
