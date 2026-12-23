"""Notices to events: which kind, which coins, when published. Titles and text only, no price.
  /root/venv/bin/python events/classify.py     -> events/share/binance_events.csv (kind, coin, utc published to the millisecond, code, title)
The 4 final coins (ICP, CVX, QNT, MANA) are never taken.
A coin is a ticker in capitals that Binance has had as a pair (list of pairs of its archive), as a whole word in the TITLE. Titles that take back or postpone are left out.
Kinds (first rule that fits):
  delist     catalogue 161 or 49, "Will Delist A, B" / "Delisting of", coins, not pairs only (a title with "Trading Pairs", "Futures", "Margin", "Leveraged Tokens" is not one)
  futures    "Futures Will Launch / Lists ... Perpetual Contract", dollar-margined first contract of a coin (coin-margined, quarterly, leverage changes: left out)
  bnb        "Introducing X ... on Binance Launchpad / Launchpool": the coin is BNB
  margin     "Margin" with "Enabled / Adds / Added", not "Pairs" alone, not a delisting
  list       "Binance Will List X" / "Binance Lists X" / "Will Open Trading for X", spot (no futures, options, pairs, leveraged tokens, stock tokens)
  support    "Will Support the X (X) Hard Fork / Upgrade / Swap / Airdrop / Mainnet / Redenomination", not "Completes", not "Complete"
Why this can't leak: an event carries its publishDate; the pair list only tells which words are tickers."""
import csv, json, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; D = Path("/root/events_data")
NOT = set("BUSD USDT USDC TUSD PAX USDS USDSB EUR GBP AUD TRY RUB UAH NGN ZAR BRL BIDR IDRT BKRW VAI DAI UST USD THE FOR AND NEW API NFT ETF VIP P2P OTC UTC KYC IEO APR DOWN UP ALL ONE_ BVND COIN FAN TOP GAS_ BSC BEP ERC ICP CVX QNT MANA".split())
def tickers():
    f = D / "tickers.json"
    if not f.exists():
        import os; os.environ.setdefault("STUDY_CACHE", str(D)); sys.path.insert(0, str(HERE.parents[1])); from fetch_binance_daily import ls
        P = [p.split("/")[-2] for p in ls("data/spot/monthly/klines/", "/")]; f.write_text(json.dumps(sorted({re.sub("(USDT|BUSD|USDC|BTC|BNB|ETH)$", "", p) for p in P if p.isascii()} - {""})))
    return set(json.loads(f.read_text())) - NOT
def coins(t, T):
    b = [c for c in re.findall(r"\(([A-Z0-9]{2,10})\)", t) if c in T]
    if b: return list(dict.fromkeys(b))
    return list(dict.fromkeys(w for w in re.findall(r"(?<![/A-Za-z0-9$])([A-Z0-9]{2,10})(?![/A-Za-z0-9])", t) if w in T and not w.isdigit()))
def kind(r):
    t = r["title"]; l = t.lower()
    if re.search("postpone|delayed|update[sd]? (to|on)|cancel|resume|correction|competition|win |prize|giveaway|celebrat|completes|complete$|completed|fee|promotion|learn|earn |savings|staking|loan|stock token|leveraged token|options", l) and not re.search("launchpool|token sale|will list|binance lists", l): return None
    if re.search("delist|removal of|will remove", l): return None if not re.search("will delist|delisting of", l) or re.search("pair|futures|margin|leveraged|contract|loan|earn|network|options|fiat|distribut", l) else "delist"
    if "futures" in l or "perpetual" in l: return "futures" if re.search("launch|list", l) and re.search("perpetual|usdt|contract", l) and not re.search("quarterly|coin-margined|leverage and margin|maximum leverage|busd-margined|index|dated|options|tick|will increase|stock|tradfi|equity", l) else None
    if re.search("launchpad|launchpool", l): return "bnb" if re.search("introducing .*(launchpad|launchpool)|introducing launchpool|token sale events? on binance launchpad|will host the .* token sale", l) else None
    if "margin" in l: return "margin" if re.search("enable|adds|added|add ", l) and not re.search("pairs", l) else None
    if re.search("will list|binance lists|lists |will open trading for", l) and not re.search("option|pairs|leveraged|token \\(up|innovation zone rule|listing (fee|tip)|gift", l): return "list"
    if re.search("support", l) and re.search("hard ?fork|upgrade|swap|airdrop|mainnet|redenominat|rebrand|migration|fork", l): return "support"
def main():
    T = tickers(); R = sorted({r["code"]: r for r in map(json.loads, open(D / "notices.jsonl"))}.values(), key=lambda r: r["ms"]); out = []
    for r in R:
        k = kind(r)
        if not k: continue
        for c in (["BNB"] if k == "bnb" else coins(r["title"], T)): out.append((k, c, r["ms"], r["code"], r["title"]))
    with open(HERE / "share/binance_events.csv", "w", newline="") as f: w = csv.writer(f); w.writerow(["kind", "coin", "published_ms", "code", "title"]); w.writerows(out)
    return out
if __name__ == "__main__":
    import collections, time; o = main(); y = lambda ms: time.gmtime(ms / 1e3).tm_year
    print(collections.Counter((k, y(m)) for k, c, m, *_ in o if y(m) <= 2021)); seen = set()
    for k in sorted({x[0] for x in o}):
        L = [x for x in o if x[0] == k and y(x[2]) <= 2021 and not (x[3] in seen or seen.add(x[3]))]; print("==", k, len(L)); [print("  ", time.strftime("%F", time.gmtime(x[2] / 1e3)), [z[1] for z in o if z[3] == x[3]], x[4][:100]) for x in L[:: max(1, len(L) // 25)]]
