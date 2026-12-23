"""One-minute candles to 2021-12 of every OTHER coin Binance spot ever listed against USDT, the ones since removed included: a clean second set of coins for a rule already chosen (others.py).
  STUDY_CACHE=DIR VENV_PYTHON runs/study_1m/fast/limits/fetch_others.py
Left out: the 25 research coins, the 4 final coins (never read: not even downloaded), tokens that hold leverage (UP, DOWN, BULL, BEAR), coins tied to a currency, and those listed after 2021-08 (90 days are needed before a first trade).
Why this can't leak: the list is every pair with a file, whatever happened to it later; months stop at 2021-12 (asserted on the rows)."""
import os, re, sys
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
import pandas as pd, fetch_minutes as fm
sys.path.insert(0, str(fm.HERE.parents[1]))
import fast, fetch_binance_daily as fb
FINAL = {"ICP", "CVX", "QNT", "MANA"}; TIED = {"USDC", "TUSD", "PAX", "USDP", "BUSD", "USDS", "USDSB", "DAI", "SUSD", "UST", "EUR", "GBP", "AUD", "FDUSD", "PAXG", "WBTC", "BKRW", "BVND", "UAH", "RUB", "TRY", "BRL", "NGN", "ZAR", "IDRT", "BIDR", "BTCST", "USTC", "AEUR", "EURI", "USD1", "XUSD", "USDE", "BFUSD"}
def names():
    p = [x.split("/")[-2] for x in fb.ls("data/spot/monthly/klines/", "/")]; p = [x[:-4] for x in p if x.endswith("USDT") and x.isascii()]
    p = [c for c in p if c not in set(fast.COINS) | FINAL | TIED and not re.search(r"(UP|DOWN|BULL|BEAR)$", c) or c in ("JUP", "SUPER")]
    with ThreadPoolExecutor(24) as ex: K = dict(zip(p, ex.map(lambda c: [k[-11:-4] for k in fb.ls(f"data/spot/monthly/klines/{c}USDT/1m/") if k.endswith(".zip")], p)))
    return {c: [m for m in k if m <= "2021-12"] for c, k in K.items() if k and min(k) <= "2021-08"}
if __name__ == "__main__":
    N = names(); print(len(N), "coins", sum(map(len, N.values())), "months", flush=True)
    with ProcessPoolExecutor(4) as ex:
        for r in ex.map(fm.coin, [("others", "spot", c, k, "2022-01-01") for c, k in N.items()]): print(*r, flush=True)
