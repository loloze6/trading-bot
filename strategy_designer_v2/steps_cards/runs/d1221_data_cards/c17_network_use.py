"""Cards #17 and #18 (use of a coin's network; price against what holders paid): coverage of the free sources
(session D, 2026-12-21; record: runs/D1221_DATA_CARDS_RUN.md).
THE RULES (fixed before measuring):
  N1 Coin Metrics' free catalog (community-api.coinmetrics.io/v4/catalog-v2/asset-metrics), the 24 coins: for active
     addresses (AdrActCnt), transactions (TxCnt), fees (FeeTotNtv), market value over realised value (CapMVRVCur):
     which coins have it, from and to which day.
  N2 Blockchair's daily dumps (gz.blockchair.com/<chain>/blocks/), the 5 chains of our coins (bitcoin, bitcoin-cash,
     litecoin, dogecoin, ethereum): the first and newest daily file named in the listing, at the moment of the call.
Why this cannot leak: it reads catalogs after the fact; no decision reads it. Writes c17_network_use.json.
  python3 -I .../c17_network_use.py"""
import json, re, urllib.request, datetime as dt
from pathlib import Path
HERE = Path(__file__).resolve().parent
COINS = "aave,ada,algo,atom,avax,bch,btc,crv,doge,dot,eth,fil,grt,inj,ldo,ltc,near,trx,xrp,xlm,sol,uni,link,shib"
get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=90).read()
out = {"asked_utc": dt.datetime.now(dt.timezone.utc).isoformat(), "coinmetrics": {}, "blockchair": {}}
for m in ("AdrActCnt", "TxCnt", "FeeTotNtv", "CapMVRVCur"):
    r = json.loads(get(f"https://community-api.coinmetrics.io/v4/catalog-v2/asset-metrics?assets={COINS}&metrics={m}&page_size=100"))["data"]
    out["coinmetrics"][m] = {a["asset"]: [f["min_time"][:10], f["max_time"][:10]] for a in r for x in a["metrics"] for f in x["frequencies"] if f["frequency"] == "1d"}
for chain in ("bitcoin", "bitcoin-cash", "litecoin", "dogecoin", "ethereum"):
    html = get(f"https://gz.blockchair.com/{chain}/blocks/").decode("utf-8", "replace")
    days = sorted(set(re.findall(r"_blocks_(\d{8})\.tsv\.gz", html)))
    out["blockchair"][chain] = {"files": len(days), "first": days[0] if days else None, "newest": days[-1] if days else None}
(HERE / "c17_network_use.json").write_text(json.dumps(out, indent=1))
for m, v in out["coinmetrics"].items():
    print(m, len(v), sorted(v.items(), key=lambda x: x[1][0]))
print(out["blockchair"], out["asked_utc"])
