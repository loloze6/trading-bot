"""How late would a bot see a Binance notice? Asks the public list of the listing and delisting catalogues every 15 seconds and writes, for each NEW notice, its publishDate and the time it was first seen.
  /root/venv/bin/python events/watch_notices.py HOURS   -> /root/events_data/seen.jsonl.   Reads titles and times only; no price, no order, no key."""
import json, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); from fetch_notices import API, get
end = time.time() + 3600 * float(sys.argv[1]); known, first = set(), True; F = open("/root/events_data/seen.jsonl", "a")
while time.time() < end:
    for c in (48, 161):
        a = time.time(); x = get(f"{API}/catalog/list/query?catalogId={c}&pageNo=1&pageSize=20").get("articles") or []; b = time.time()
        for i in x:
            if i["code"] not in known and not first: d = get(f"{API}/detail/query?articleCode={i['code']}"); F.write(json.dumps({"code": i["code"], "cat": c, "title": i["title"], "published": int(d.get("publishDate") or 0) / 1e3, "asked": a, "seen": b}) + "\n"); F.flush()
            known.add(i["code"])
    first = False; time.sleep(15)
