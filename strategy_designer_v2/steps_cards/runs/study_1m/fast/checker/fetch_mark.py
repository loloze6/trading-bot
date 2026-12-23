"""Kraken Futures' hourly MARK price of the 25 coins, 2022-03-01 to 2026-08-31 (public, no key).  CACHE=DIR VENV_PYTHON fetch_mark.py    -> CACHE/mark/COIN.pkl
Why this can't leak: finished candles; finding 11, for which they are read, was read on these days; nothing after 2026-08-31 is asked for."""
import json, os, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import pandas as pd
from my_judge import COINS
D = Path(os.environ["CACHE"]) / "mark"; D.mkdir(exist_ok=True); A, Z = 1646092800, 1788220799
def ask(c, a, b):
    s = {"BTC": "XBT"}.get(c, c); u = f"https://futures.kraken.com/api/charts/v1/mark/PF_{s}USD/1h?from={a}&to={b}"
    for k in range(6):
        try: return json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client"}), timeout=60).read())["candles"]
        except Exception as e: err = e; time.sleep(2 ** k)
    raise RuntimeError(f"{c} {a}: {err}")
def coin(c):
    if (D / f"{c}.pkl").exists(): return c, "there"
    r = []; step = 1500 * 3600
    for a in range(A, Z, step): r += ask(c, a, min(a + step - 1, Z))
    s = pd.DataFrame(r)[["time", "open", "close"]].astype(float); s.index = pd.to_datetime(s.time, unit="ms"); s = s[~s.index.duplicated()].sort_index()[:"2026-08-31 23:00"]; s[["open", "close"]].to_pickle(D / f"{c}.pkl"); full = (s.index[-1] - s.index[0]).total_seconds() / 3600 + 1
    return c, str(s.index[0]), str(s.index[-1]), len(s), int(full - len(s))
if __name__ == "__main__":
    with ThreadPoolExecutor(5) as ex:
        for x in ex.map(coin, COINS): print(*x, flush=True)
