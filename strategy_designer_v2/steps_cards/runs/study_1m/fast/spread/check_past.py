"""Is the rebuilt book right in the PAST years too? (book.py's `check` covers December 2026 only.)      VENV_PYTHON check_past.py -> check_past.json (raw rows: /root/spread/check_past.jsonl)
Written and committed after the first table of sample.py (2022 14.6 bps, 2023 12.9, bot's weights) and before this test's first result. The table is a surprise in 2023, so it is attacked where it can be wrong:
  TOO HIGH if orders are missing: sample.py looks 60 seconds each way, 1,000 events; an order nobody touched for longer is not seen, and makers may have been slower in 2022.
SAMPLE: seed 181, 300 coin-hours a year drawn among sample.jsonl's (20 seconds after the hour, a book found), 2022 to 2026.
TEST 1, WIDER: the same instant with 15 minutes each way and up to 6 pages. Cost of 250 and 2,500 USD, narrow against wide. A wider look back also keeps more ghosts, which pull the cost DOWN: so the strict wide book too
  (forward only: every order in it is proved alive by a later event, no ghost can enter except by a wrong time stamp).
TEST 2, TRADES (another feed, `executions`): the makers of the trades of the next 15 minutes whose order was placed and last changed before the instant were surely in the book then. Share of them the narrow book misses, and
  how often one is BETTER than the narrow book's best price on its side (then the spread was overstated, by how much).
RULE, fixed: a year's cost stands if the wide strict book's average for 250 USD is within 1 bp of the narrow one's; otherwise the year's figure is corrected by the difference and said so.
Why this can't leak: costs only, no gain, no signal; what comes after the instant serves to know what was in the book at it."""
import json, os, random; from concurrent.futures import ThreadPoolExecutor
import numpy as np, pandas as pd, book
RAW = "/root/spread/check_past.jsonl"
def one(k):
    c, d, h = k; T = (int(pd.Timestamp(d).timestamp()) + h * 3600 + 20) * 1000; n = book.rebuild(book.events(c, T, 1), book.events(c, T, -1), T); f, w = (book.events(c, T, s, 6, 900000) for s in (1, -1)); W, S = book.rebuild(f, w, T), book.rebuild(f, [], T)
    ex = trades(c, T); r = {"k": k, "n": book.costs(*n), "w": book.costs(*W), "s": book.costs(*S), "forward, seconds": (f[-1]["timestamp"] - T) / 1000 if f else None, "makers": 0, "missed": 0, "better": []}
    seen = set()
    for m in ex:
        if m["uid"] in seen or m["timestamp"] > T or m["lastUpdateTimestamp"] > T: continue
        seen.add(m["uid"]); p, buy = float(m["limitPrice"]), m["direction"] == "Buy"; L = n[0] if buy else n[1]; r["makers"] += 1; r["missed"] += not any(abs(q[0] / p - 1) < 1e-9 for q in L)
        if L and r["n"] and (p > L[0][0] * (1 + 1e-9) if buy else p < L[0][0] * (1 - 1e-9)): r["better"].append(abs(p / L[0][0] - 1) * 1e4)
    return r
def trades(c, T):
    u = book.URL; q = f"sort=asc&since={T + 1}&before={T + 900000}&count=1000"; import urllib.request, time
    for i in range(6):
        try: return [e["event"]["Execution"]["execution"]["makerOrder"] for e in json.loads(urllib.request.urlopen(urllib.request.Request(u.format("XBT" if c == "BTC" else c).replace("/orders?", "/executions?") + q, headers={"User-Agent": "research-client"}), timeout=60).read())["elements"] if "Execution" in e["event"]]
        except Exception: time.sleep(2 ** i + random.random())
    raise RuntimeError((c, T))
if __name__ == "__main__":
    R = [json.loads(l) for l in open("/root/spread/sample.jsonl")]; R = [q["k"] for q in R if q.get("20")]; r = random.Random(181); J = [k for y in range(2022, 2027) for k in r.sample([k for k in R if k[1][:4] == str(y)], 300)]
    J = [J[300 * y + i] for i in range(300) for y in range(5)]; had = {tuple(json.loads(l)["k"]) for l in open(RAW)} if os.path.exists(RAW) else set()     # the years in turn, written as it goes, resumes
    with ThreadPoolExecutor(32) as ex, open(RAW, "a") as f:
        for x in ex.map(one, [k for k in J if tuple(k) not in had]): f.write(json.dumps(x) + "\n"); f.flush()
    X = [json.loads(l) for l in open(RAW)]
    out = {}
    for y in range(2022, 2027):
        x = [q for q in X if q["k"][1][:4] == str(y)]; o = {}
        for z in (250, 2500):
            g = np.array([[5 + q[a][str(z)] for a in "nws"] for q in x if all(q[a] and q[a][str(z)] is not None for a in "nws")]); o[f"{z}: books, narrow, wide, wide strict"] = [len(g)] + [round(float(v), 1) for v in g.mean(0)]; d = g[:, 2] - g[:, 0]; o[f"{z}: wide strict less narrow, ± 1 error"] = [round(float(d.mean()), 2), round(float(d.std() / len(d) ** .5), 2)]
        m = sum(q["makers"] for q in x); b = [v for q in x for v in q["better"]]; o["makers proved alive"] = m; o["missed by the narrow book, of 100"] = round(100 * sum(q["missed"] for q in x) / max(m, 1), 1); o["better than its best price, of 100"] = round(100 * len(b) / max(m, 1), 1); o["instants with one, of 100"] = round(100 * np.mean([bool(q["better"]) for q in x]), 1); o["by, bps, middle"] = round(float(np.median(b)), 1) if b else None; o["wide strict within 1 bp"] = abs(o["250: wide strict less narrow, ± 1 error"][0]) <= 1; out[y] = o
    print(pd.DataFrame(out).to_string()); (book.HERE / "check_past.json").write_text(json.dumps(out, indent=0, default=str) + "\n")
