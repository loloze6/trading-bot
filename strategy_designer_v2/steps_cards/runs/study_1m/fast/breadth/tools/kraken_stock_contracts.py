"""Dig 21: Kraken stock, fund and index contracts, by NAMED category (never the coins): spread now, traded in 24 hours, opening month. Public pages, no key."""
import json,urllib.request as u
from collections import defaultdict
def g(x): return json.load(u.urlopen(u.Request(x,headers={"User-Agent":"research-client"}),timeout=25))
CAT={"xStocks","Equities","Indices","Pre-IPO"};I=[i for i in g("https://futures.kraken.com/derivatives/api/v3/instruments")["instruments"] if i.get("category") in CAT and i["symbol"].startswith("PF_")];S={i["symbol"] for i in I};T={t["symbol"]:t for t in g("https://futures.kraken.com/derivatives/api/v3/tickers")["tickers"] if t["symbol"] in S}
D=defaultdict(list)
for i in I:
    t=T.get(i["symbol"],{});b,a=t.get("bid"),t.get("ask");D[i["category"]].append((i["symbol"][3:-3],round((a-b)/(a+b)*2e4,1) if a and b else None,round((t.get("volumeQuote") or 0)/1e3),i["openingDate"][:7]))
for c,l in D.items(): print(c,len(l),"(name, spread bps, k$ 24h, opened)",sorted(l,key=lambda q:-q[2])[:45])
i=next(i for i in I if i["category"]=="xStocks");print({k:i[k] for k in ("symbol","mtf","platformsPermitted","isin","feeScheduleUid","minimumTradeSize","contractValueTradePrecision","tradfi","openingDate") if k in i});print({tuple(sorted(i.get("platformsPermitted",[]))) for i in I},{i.get("mtf") for i in I})
