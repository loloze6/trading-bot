"""Direction 28: which coins can be fetched? Events an hour of Kraken Futures' public history of orders, 25 coins, 4 hours of 3 days (one a year), from one page each. No price, no cost.   VENV_PYTHON queue/rates.py -> queue/rates.json"""
import json, statistics as st, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
COINS = "BTC LTC XRP BCH ETH ADA ATOM ALGO TRX DOT AVAX NEAR SUI ZEC XMR CRV AAVE INJ LDO ONDO FIL GRT TAO DOGE PEPE".split()
def one(a):
    c, d, h = a; t = int(time.mktime(time.strptime(f"{d}T{h:02d}:20", "%Y-%m-%dT%H:%M"))) * 1000; u = f"https://futures.kraken.com/api/history/v3/market/PF_{'XBT' if c == 'BTC' else c}USD/orders?since={t}&before={t + 3600000}&sort=asc&count=1000"
    for i in range(4):
        try: e = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client"}), timeout=60).read())["elements"]; return c, d, (len(e) / max(e[-1]["timestamp"] - t, 1) * 3600000 if len(e) == 1000 else len(e))
        except Exception: time.sleep(2 ** i)
    return c, d, None
if __name__ == "__main__":
    w = time.time(); J = [(c, d, h) for c in COINS for d in ("2024-05-14", "2025-05-13", "2026-05-12") for h in (2, 8, 14, 20)]
    with ThreadPoolExecutor(12) as ex: R = list(ex.map(one, J))
    out = {c: {d[:4]: round(st.mean([r[2] for r in R if r[0] == c and r[1] == d and r[2] is not None] or [float("nan")]) / 1000) for d in ("2024-05-14", "2025-05-13", "2026-05-12")} for c in COINS}; out = dict(sorted(out.items(), key=lambda k: max(k[1].values()))); print("pages of 1,000 events an hour:"); [print(c, v) for c, v in out.items()]; print(len(J), "pages in", round(time.time() - w), "s")
    Path(__file__).with_name("rates.json").write_text(json.dumps(out, indent=1) + "\n")
