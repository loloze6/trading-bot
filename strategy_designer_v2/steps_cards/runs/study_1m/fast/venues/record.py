"""Direction 23: the same order on several exchanges at the same minute.   VENV_PYTHON venues/record.py HOURS      -> venues/books.jsonl (appends), venues/contracts.json
Public books only: no account, no key, no order. One picture every 10 minutes, 20 seconds after :00, :10 ... (the bot's orders leave 16 to 28 seconds after the hour). A coin is asked on all places at once, then the next.
For each: the average price paid beyond THAT place's middle price for 25, 250, 2,500 and 25,000 USD, bps, buying and selling apart, walking the book served; null when the book served is too short (counted, never averaged as 0).
Fees are not in it (cost.py). Contract sizes come from each place's own list, read at the start; a price per 1,000 coins (kPEPE, 1000PEPE) changes nothing in bps, the size in dollars is right by the contract's own size.
CHECK written before: each place's middle price is kept against Kraken's (bps): over 1 % apart for a coin = another coin or a wrong size of price: left out and said.
Binance (451, "restricted location") and Bybit (403) refuse this machine: left there, not asked again."""
import json, sys, time, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
HERE = Path(__file__).resolve().parent; SIZES = [25, 250, 2500, 25000]; COINS = "AAVE ADA ALGO ATOM AVAX BCH BTC CRV DOGE DOT ETH FIL GRT INJ LDO LINK LTC NEAR SHIB SOL TRX UNI XLM XRP ONDO PEPE SUI TAO XMR ZEC".split()      # the live bot's 24 (portfolios/v8_24coins), then the 6 other research coins
def ask(u, body=None):
    r = urllib.request.Request(u, data=json.dumps(body).encode() if body else None, headers={"User-Agent": "research-client", "Content-Type": "application/json"}); return json.loads(urllib.request.urlopen(r, timeout=15).read())
def contracts():
    """place -> coin -> [name there, coins in one unit of size]"""
    M = {}; f = float; short = lambda b: b[4:] if b.startswith("1000") else b
    M["Kraken Futures"] = {}; have = {i["symbol"].upper() for i in ask("https://futures.kraken.com/derivatives/api/v3/instruments")["instruments"] if i.get("tradeable")}
    for c in COINS: s = f"PF_{ {'BTC': 'XBT'}.get(c, c)}USD".replace(" ", ""); M["Kraken Futures"] |= {c: [s, 1.]} if s in have else {}
    M["OKX"] = {i["ctValCcy"]: [i["instId"], f(i["ctVal"]) * f(i["ctMult"])] for i in ask("https://eea.okx.com/api/v5/public/instruments?instType=SWAP")["data"] if i["settleCcy"] == "USDT" and i["ctValCcy"] in COINS and i["instId"] == f"{i['ctValCcy']}-USDT-SWAP"}
    M["OKX X-Perps"] = {}      # the contract OKX offers in the European Economic Area: its own book, in dollars, five years to its end
    for i in ask("https://eea.okx.com/api/v5/public/instruments?instType=FUTURES")["data"]:
        c = i["instId"].split("-")[0]
        if i.get("ruleType") == "xperp" and c in COINS and i["state"] == "live": M["OKX X-Perps"][c] = [i["instId"], f(i["ctVal"]) * f(i["ctMult"])]
    M["Hyperliquid"] = {short(u["name"]) if not u["name"].startswith("k") else u["name"][1:]: [u["name"], 1.] for u in ask("https://api.hyperliquid.xyz/info", {"type": "meta"})["universe"] if not u.get("isDelisted")}
    M["Bitget"] = {short(i["baseCoin"]): [i["symbol"], 1.] for i in ask("https://api.bitget.com/api/v2/mix/market/contracts?productType=USDT-FUTURES")["data"] if i["symbolStatus"] == "normal"}
    M["Gate"] = {short(i["name"][:-5]): [i["name"], f(i["quanto_multiplier"])] for i in ask("https://api.gateio.ws/api/v4/futures/usdt/contracts") if not i["in_delisting"] and i["name"].endswith("_USDT")}
    M["KuCoin"] = {{"XBT": "BTC"}.get(i["baseCurrency"], short(i["baseCurrency"])): [i["symbol"], f(i["multiplier"])] for i in ask("https://api-futures.kucoin.com/api/v1/contracts/active")["data"] if i["quoteCurrency"] == "USDT" and i["type"] == "FFWCSX" and not i["isInverse"]}
    M["dYdX"] = {k[:-4]: [k, 1.] for k, i in ask("https://indexer.dydx.trade/v4/perpetualMarkets")["markets"].items() if i["status"] == "ACTIVE" and k.endswith("-USD")}
    M["Deribit"] = {short(i["base_currency"]): [i["instrument_name"], 1.] for i in ask("https://www.deribit.com/api/v2/public/get_instruments?currency=USDC&kind=future&expired=false")["result"] if i["instrument_name"].endswith("PERPETUAL")}
    return {p: {c: m[c] for c in COINS if c in m} for p, m in M.items()}
def book(p, n):
    """[(price, size)] bids, asks, as served"""
    x = lambda L, a=0, b=1: [(float(q[a]), float(q[b])) for q in L]
    if p == "Kraken Futures": o = ask(f"https://futures.kraken.com/derivatives/api/v3/orderbook?symbol={n}")["orderBook"]; return x(o["bids"]), x(o["asks"])
    if p.startswith("OKX"): o = ask(f"https://eea.okx.com/api/v5/market/books?instId={n}&sz=400")["data"][0]; return x(o["bids"]), x(o["asks"])
    if p == "Hyperliquid": o = ask("https://api.hyperliquid.xyz/info", {"type": "l2Book", "coin": n})["levels"]; return x(o[0], "px", "sz"), x(o[1], "px", "sz")
    if p == "Bitget": o = ask(f"https://api.bitget.com/api/v2/mix/market/merge-depth?symbol={n}&productType=USDT-FUTURES&limit=max")["data"]; return x(o["bids"]), x(o["asks"])
    if p == "Gate": o = ask(f"https://api.gateio.ws/api/v4/futures/usdt/order_book?contract={n}&limit=100"); return x(o["bids"], "p", "s"), x(o["asks"], "p", "s")
    if p == "KuCoin": o = ask(f"https://api-futures.kucoin.com/api/v1/level2/depth100?symbol={n}")["data"]; return x(o["bids"]), x(o["asks"])
    if p == "dYdX": o = ask(f"https://indexer.dydx.trade/v4/orderbooks/perpetualMarket/{n}"); return x(o["bids"], "price", "size"), x(o["asks"], "price", "size")
    if p == "Deribit": o = ask(f"https://www.deribit.com/api/v2/public/get_order_book?instrument_name={n}&depth=100")["result"]; return x(o["bids"]), x(o["asks"])
def walk(L, usd, mid, unit):
    left = usd; q = 0.
    for p, s in L:
        t = min(left, p * s * unit); q += t / p; left -= t
        if left <= 1e-9: return round(abs(usd / q / mid - 1) * 1e4, 3)
    return None
def one(a):
    p, c, (n, unit) = a; t = time.time()
    try:
        try: b, k = book(p, n)
        except urllib.error.HTTPError as e:
            if e.code != 429: raise
            time.sleep(3); b, k = book(p, n)      # asked too often: once more, three seconds later
        b, k = sorted(b, reverse=True), sorted(k); mid = (b[0][0] + k[0][0]) / 2; return {"place": p, "coin": c, "mid": mid, "half": round((k[0][0] / mid - 1) * 1e4, 3), "buy": [walk(k, z, mid, unit) for z in SIZES], "sell": [walk(b, z, mid, unit) for z in SIZES], "ms": int(1000 * (time.time() - t))}
    except Exception as e: return {"place": p, "coin": c, "error": f"{type(e).__name__} {str(e)[:60]}"}
def picture(M, f=HERE / "books.jsonl"):
    t = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()); R = []
    with ThreadPoolExecutor(9) as ex:
        for c in COINS: R += list(ex.map(one, [(p, c, m[c]) for p, m in M.items() if c in m]))
    with f.open("a") as g: g.writelines(json.dumps({"t": t} | r) + "\n" for r in R)
    return R
if __name__ == "__main__":
    M = contracts(); (HERE / "contracts.json").write_text(json.dumps(M, indent=1) + "\n"); print({p: [len(m), [c for c in COINS if c not in m]] for p, m in M.items()}, flush=True); end = time.time() + 3600 * float(sys.argv[1])
    if float(sys.argv[1]) == 0: t = time.time(); R = picture(M, Path("/tmp/claude-0/s/379103095904/scratchpad/one.jsonl")); print(round(time.time() - t), "s for a picture;", [r for r in R if "error" in r][:5]); sys.exit()
    while True:
        w = 600 - (time.time() - 20) % 600
        if time.time() + w > end: break
        time.sleep(w); R = picture(M); print(time.strftime("%H:%M:%S"), len(R), "books,", sum("error" in r for r in R), "errors", flush=True)
