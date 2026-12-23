"""Binance's public notices, with the millisecond each was PUBLISHED (publishDate), its title and its text. Free, no key.
  /root/venv/bin/python events/fetch_notices.py       -> /root/events_data/notices.jsonl (resumable), then events/notices.csv.gz (code, catalogue, published, title)
Catalogues: 48 listings, 161 delistings, 49 news, 157 maintenance, 128 airdrops. Only notices are read here, no price: notices after 2021 are kept for the final read.
Why this can't leak: a notice is dated by its own publishDate, never by the trading start it names."""
import csv, gzip, json, time, threading, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
HERE = Path(__file__).resolve().parent; D = Path("/root/events_data"); D.mkdir(exist_ok=True); F = D / "notices.jsonl"
API = "https://www.binance.com/bapi/composite/v1/public/cms/article"; CATS = [48, 161, 49, 157, 128]
def get(u):
    for k in range(6):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client"}), timeout=30) as r: return json.load(r)["data"]
        except Exception as e: err = e; time.sleep(2 * (k + 1))
    return {"error": str(err)}
def text(b):
    out = []
    def walk(n):
        if isinstance(n, dict):
            if n.get("text"): out.append(n["text"])
            for c in n.get("child") or []: walk(c)
        elif isinstance(n, list): [walk(c) for c in n]
    try: walk(json.loads(b))
    except Exception: return (b or "")[:6000]
    return " ".join(out)[:6000]
def pages(c):
    a, p = [], 1
    while True:
        x = get(f"{API}/catalog/list/query?catalogId={c}&pageNo={p}&pageSize=50").get("articles") or []; a += [(c, i["code"], i["title"]) for i in x]; p += 1
        if len(x) < 50: return a
if __name__ == "__main__":
    with ThreadPoolExecutor(5) as ex: L = [x for y in ex.map(pages, CATS) for x in y]
    print({c: sum(x[0] == c for x in L) for c in CATS}, flush=True)
    done = {json.loads(l)["code"] for l in open(F)} if F.exists() else set(); lock = threading.Lock(); f = open(F, "a"); bad = []
    def one(x):
        c, code, t = x; d = get(f"{API}/detail/query?articleCode={code}")
        if not d or not d.get("publishDate"): bad.append(code); return
        with lock: f.write(json.dumps({"cat": c, "code": code, "title": t, "ms": int(d["publishDate"]), "text": text(d.get("body"))}, ensure_ascii=False) + "\n"); f.flush()
    todo = list({x[1]: x for x in L if x[1] not in done}.values())[::-1]; print("to read", len(todo), flush=True)
    with ThreadPoolExecutor(6) as ex: list(ex.map(one, todo))
    f.close(); R = sorted((json.loads(l) for l in open(F)), key=lambda r: r["ms"]); print("read", len(R), "failed", len(bad), bad[:5])
    with gzip.open(HERE / "notices.csv.gz", "wt", newline="") as g:
        w = csv.writer(g); w.writerow(["code", "cat", "ms", "title"]); [w.writerow([r["code"], r["cat"], r["ms"], r["title"]]) for r in R]
