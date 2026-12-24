"""The hole of 22:00 UTC, evening by evening, live, on the bot's 24 coins, from 2026-12-25 to 2027-01-02.   VENV_PYTHON evening.py record (started a little before 21:55 UTC; ends at 22:06) | evening.py read -> evenings.json
ONLY COSTS ARE READ: these days are after 2026-08-31, no return, no signal, no strategy result is computed on them. Public order books, no order, no key.
- One round of books each 10 s from 21:59:00 to 22:03:00, each 30 s before and after, from 21:55 to 22:06; a line as in record.py (cost from that moment's own middle price). Raw: ~/evening_books.jsonl.
RULES, written before the first evening (2026-12-25, 00:31 Paris):
- Usual = the middle, coin by coin, of 21:55 to 21:59. Cost of a side = 5 bps + the average of a purchase and a sale of 250 USD. A HOLE = the middle coin at 20 s over twice its usual (as holes.py: total cost, fee in).
- OVER = the first moment from which the middle coin stays under 1.25 times its usual until 22:06; EVERY COIN OVER = the same for the worst coin, at 1.5 times. The second decides how long an order should wait.
- An evening with fewer than 9 in 10 of its rounds is not counted. A book too thin for 250 USD counts as over twice.
- Expected: a hole every evening, 1 January included; over within 1 to 2 minutes.
Why this can't leak: only distances in the book at one moment are read."""
import json, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
import record
HERE = Path(__file__).resolve().parent; RAW = Path.home() / "evening_books.jsonl"; COINS = "AAVE ADA ALGO ATOM AVAX BCH BTC CRV DOGE DOT ETH FIL GRT INJ LDO LTC NEAR TRX XRP XLM SOL UNI LINK SHIB".split(); OFF = list(range(-300, -60, 30)) + list(range(-60, 180, 10)) + list(range(180, 361, 30))
if sys.argv[1] == "record":
    h = int(time.time() // 86400) * 86400 + 22 * 3600; assert h - 1800 < time.time() < h + 300, "not the hour"
    with ThreadPoolExecutor(24) as ex:
        for o in OFF:
            if time.time() > h + o + 3: continue      # missed: never recorded as if on time
            time.sleep(max(0, h + o - time.time())); R = list(ex.map(lambda c: record.book(c, h, o), COINS))
            with RAW.open("a") as f: f.writelines(json.dumps(r) + "\n" for r in R)
else:
    R = [json.loads(l) for l in RAW.open()]; out = {}
    for at in sorted({r["at"] for r in R}):
        B = [r for r in R if r["at"] == at and "mid" in r]; c = lambda r, i: np.inf if r["buy"][i] is None or r["sell"][i] is None else 5 + (r["buy"][i] + r["sell"][i]) / 2; P = pd.DataFrame([{"coin": r["coin"], "off": r["off"], "c": c(r, 1), "g": c(r, 3)} for r in B]).drop_duplicates(["coin", "off"]); X = P.pivot(index="off", columns="coin", values="c"); n = len(P) / (len(OFF) * 24)
        u = X[X.index < -60].median(); Q = X / u; m = Q.median(axis=1); w = Q.max(axis=1); first = lambda s, q: next((int(o) for o in s.index if o >= 0 and (s[s.index >= o] < q).all()), "not by 22:06")
        t = X[(X.index >= 0) & (X.index <= 60)].max().sort_values(ascending=False); out[time.strftime("%F", time.gmtime(at))] = {"rounds held": round(n, 3), "counted": n >= .9, "errors": sum("error" in r for r in R if r["at"] == at), "hole": bool(m.get(20, np.nan) > 2), "middle coin, bps": {str(o): round(float(X.loc[o].median()), 1) for o in (-60, 0, 10, 20, 30, 40, 60, 90, 120, 180, 300) if o in X.index}, "average, bps, at 20 s": round(float(X.loc[20].mean()), 1) if 20 in X.index else None, "over, s": first(m, 1.25), "every coin over, s": first(w, 1.5), "coins over twice at 20 s": int((Q.loc[20] > 2).sum()) if 20 in Q.index else None, "dearest in the first minute": {k: round(float(v), 1) for k, v in t.head(5).items()}, "last coin over": str(Q[Q.index >= 60].max().idxmax())}
    (HERE / "evenings.json").write_text(json.dumps(out, indent=1) + "\n"); print(json.dumps(out, indent=1))
