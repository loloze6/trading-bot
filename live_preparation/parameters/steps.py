"""Kraken Futures' smallest order per coin and its price (public API, no key): writes steps_<date>.json.
Why this cannot leak: read for sizing only; no strategy decision reads it."""
import json, ssl, sys, urllib.request, datetime
from pathlib import Path
COINS = ["AAVE","ADA","ALGO","ATOM","AVAX","BCH","BTC","CRV","DOGE","DOT","ETH","FIL","GRT","INJ","LDO","LTC","NEAR",
         "ONDO","PEPE","SUI","TAO","TRX","XMR","XRP","ZEC","XLM","SOL","DASH","UNI","LINK","FET","SHIB"]
ctx = ssl.create_default_context(cafile=sys.argv[1]) if len(sys.argv) > 1 else None
g = lambda u: json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client"}), context=ctx, timeout=60).read())
ins = {i["symbol"]: i for i in g("https://futures.kraken.com/derivatives/api/v3/instruments")["instruments"]}
tk = {t["symbol"]: t for t in g("https://futures.kraken.com/derivatives/api/v3/tickers")["tickers"]}
out = {}
for c in COINS:
    s = "PF_" + ("XBT" if c == "BTC" else c) + "USD"; i = ins.get(s, {}); t = tk.get(s, {})
    p = i.get("contractValueTradePrecision")
    out[c] = {"symbol": s, "step": 10 ** (-p) if p is not None else None, "price": t.get("last") or t.get("markPrice"),
              "margin": (i.get("marginLevels") or [None])[0], "listed": i.get("openingDate")}
f = Path(__file__).parent / f"steps_{datetime.date.today()}.json"
f.write_text(json.dumps(out, indent=1)); print(f)
