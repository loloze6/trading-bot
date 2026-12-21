"""Stage (d), candidate #35: Binance listing and delisting announcements, with their publication time (record:
runs/NIGHT_20261218_DATA_MECHANISM_RUN.md).

History: Binance's announcement catalogues, "New Cryptocurrency Listing" (48) and "Delisting" (161), every title; the
titles that name one of the 24 live coins (its ticker as a whole word, not inside a pair such as "XXX/BTC"); for each,
its detail (`publishDate`: the minute Binance published it, the point in time a backtest may read it).
Kinds, from the title: a spot listing ("Will List"), a futures contract ("Futures" or "Perpetual"), a delisting
("Delist" or "Removal"), other (margin, pairs, earn, ...). Counts per coin and kind, and how many fall in the choose
years (2016-2021).

  python3 -I .../binance_events.py      -> binance_events.json   (public endpoints, no key)
Why this cannot leak: it reads published notices with their own publication time; no decision reads it.
"""
import collections
import json
import re
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
BOT = HERE.parents[4] / "trading-bot"
COINS = [c[:-3] for c in json.loads((BOT / "portfolios/v8_24coins/portfolio.json").read_text())["coins"]]
API = "https://www.binance.com/bapi/composite/v1/public/cms/article"
CATALOGS = {48: "listing catalogue", 161: "delisting catalogue"}


def get(url):
    for attempt in range(4):
        try:
            with urllib.request.urlopen(url, timeout=30) as r:
                return json.load(r)["data"]
        except Exception:
            time.sleep(2 * (attempt + 1))
    raise RuntimeError(url)


def kind(title):
    t = title.lower()
    if "delist" in t or "removal" in t or "remove" in t:
        return "delisting"
    if "futures" in t or "perpetual" in t:
        return "futures contract"
    if "will list" in t or "lists" in t:
        return "spot listing"
    return "other"


def names(title, coin):
    # the ticker as a whole word, not inside a pair (XXX/YYY)
    return re.search(rf"(?<![/A-Z0-9]){coin}(?![/A-Z0-9])", title) is not None


titles = []
for cat in CATALOGS:
    page = 1
    while True:
        arts = get(f"{API}/catalog/list/query?catalogId={cat}&pageNo={page}&pageSize=50")["articles"] or []
        titles += [(cat, a["code"], a["title"]) for a in arts]
        if len(arts) < 50:
            break
        page += 1
        time.sleep(0.3)

events = []
for cat, code, title in titles:
    coins = [c for c in COINS if names(title, c)]
    if not coins:
        continue
    pub = int(get(f"{API}/detail/query?articleCode={code}")["publishDate"])
    time.sleep(0.3)
    events.append({"published": datetime.fromtimestamp(pub / 1000, timezone.utc).isoformat(timespec="minutes"),
                   "catalogue": CATALOGS[cat], "kind": kind(title), "coins": coins, "title": title})

per = collections.defaultdict(collections.Counter)
choose = collections.Counter()
first = {}
for e in events:
    for c in e["coins"]:
        per[c][e["kind"]] += 1
        if e["published"][:4] <= "2021":
            choose[c] += 1
        first[c] = min(first.get(c, e["published"]), e["published"])
out = {"titles_read": {CATALOGS[c]: sum(1 for t in titles if t[0] == c) for c in CATALOGS},
       "first_title_date": min(e["published"] for e in events) if events else None,
       "events_on_our_coins": len(events),
       "per_coin": {c: {"kinds": dict(per[c]), "in_choose_years": choose[c], "first": first.get(c)} for c in COINS},
       "coins_with_an_event_in_choose_years": sum(1 for c in COINS if choose[c]),
       "events": sorted(events, key=lambda e: e["published"])}
(HERE / "binance_events.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
print(json.dumps({k: v for k, v in out.items() if k != "events"}, indent=1))
