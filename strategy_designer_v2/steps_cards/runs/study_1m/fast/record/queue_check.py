"""Direction 26: could the past say whether a waiting order would have been filled? Counts only, no price shown, no return.   VENV_PYTHON record/queue_check.py -> record/queue_check.json
For 2 thin coins and 2 days, one hour: every execution of the public history names the resting order it hit. Is that order's placing (or last change) found in the public history of orders, with its time? If so, the orders ahead of ours at a price are known one by one, and a fill can be
proven instead of supposed. Shown: executions, those naming a resting order, those whose order is found among the orders alive or placed in the hour and the 15 minutes before, pages and seconds it took."""
import json, time, urllib.request
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
def get(u):
    for i in range(4):
        try: return json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client"}), timeout=60).read())
        except Exception as e: err = e; time.sleep(2 ** i)
    raise err
def pages(sym, kind, a, z):
    u = f"https://futures.kraken.com/api/history/v3/market/{sym}/{kind}?since={a}&before={z}&sort=asc&count=1000"; t, n, out = None, 0, []
    while True:
        d = get(u + (f"&continuation_token={urllib.request.quote(t)}" if t else "")); n += 1; out += d["elements"]; t = d.get("continuationToken")
        if not t or n >= 400: return out, n, bool(t)
def one(a):
    s, day = a; z = int(time.mktime(time.strptime(day, "%Y-%m-%dT%H:%M"))) * 1000; w = time.time(); E, n1, c1 = pages(s, "executions", z, z + 3600000); O, n2, c2 = pages(s, "orders", z - 900000, z + 3600000); seen = set()
    for x in O:
        for k, v in x["event"].items():
            for q in ("order", "newOrder", "oldOrder"):
                if isinstance(v.get(q), dict): seen.add(v[q]["uid"])
    m = [x["event"]["Execution"]["execution"].get("makerOrder") for x in E]; m = [x for x in m if x]; return f"{s} {day}", {"executions": len(E), "name the resting order": len(m), "and carry its time": sum("timestamp" in x or "lastUpdateTimestamp" in x for x in m), "its placing found in the hour's orders": sum(x["uid"] in seen for x in m), "order events": len(O), "pages": n1 + n2, "cut": c1 or c2, "seconds": round(time.time() - w)}
if __name__ == "__main__":
    J = [(f"PF_{c}USD", d) for c in ("GRT", "ALGO") for d in ("2024-06-12T12:00", "2026-12-22T12:00")]
    with ThreadPoolExecutor(6) as ex: o = dict(ex.map(one, J))
    Path(__file__).with_name("queue_check.json").write_text(json.dumps(o, indent=1) + "\n"); print(json.dumps(o, indent=1))
