"""How wide and how long is the hole of 22:00 UTC on the live bot's own 24 coins? It decides between "wait 3 minutes" and "wait 5".   VENV_PYTHON hole_width.py FOLDER_OF_BOOK_PY   -> hole_width.json (raw: /root/hole_width.jsonl)
COSTS ONLY, past books rebuilt by spread/book.py, nothing after 2026-08-31.
RULES, written before the fetch (2026-12-25, about 00:35 Paris): the 32 days since 2026-06-10 already drawn by holes.py and holes_again.py, no new draw. The 24 coins of portfolios/v28_24coins (read, not changed).
- Instants from 22:00:00 UTC: -60, 20, 60, 120, 180, 240, 300 s. Cost of a side = 5 bps + half the round trip of 250 USD.
- A WAIT IS ENOUGH if, at that instant and at every later one, (1) the average over coins and days is within 1 bp of the one at -60 s, and (2) the middle coin is over 1.5 times its -60 s on 1 day of 32 at most.
  The shortest of 2, 3, 4, 5 minutes that is enough is the answer; none: said so. Books absent or too thin for 250 USD are counted by instant: they are holes too, never averaged.
- Averages are pulled by a few huge costs: the middle and the share of coin-days over 2 times their own -60 s are shown beside.
- Expected: about 30 bps at 20 s, 2 minutes nearly enough, 3 enough.
Not measured: what the price does during the wait. Why this can't leak: costs of past books; no price kept."""
import json, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import pandas as pd
sys.path.insert(0, sys.argv[1]); import book
HERE = Path(__file__).resolve().parent; OUT = Path("/root/hole_width.jsonl"); AT = (-60, 20, 60, 120, 180, 240, 300); COINS = "AAVE ADA ALGO ATOM AVAX BCH BTC CRV DOGE DOT ETH FIL GRT INJ LDO LTC NEAR TRX XRP XLM SOL UNI LINK SHIB".split()
D = sorted({json.loads(l)["k"][0] for f in ("holes", "holes_again") for l in open(f"/root/{f}.jsonl")}); D = [d for d in D if "2026-06-10" <= d <= "2026-08-31"]; assert len(D) == 32 and len(COINS) == 24, len(D)
had = {tuple(json.loads(l)["k"]) for l in OUT.open()} if OUT.exists() else set(); K = [(d, c, s) for d in D for c in COINS for s in AT if (d, c, s) not in had]
def one(k):
    try: x, _ = book.at(k[1], int(pd.Timestamp(k[0]).timestamp() + 22 * 3600 + k[2]) * 1000)
    except Exception as e: return None
    return {"k": k, "c": None if x is None or x[250] is None else round(5 + x[250], 2)}
with ThreadPoolExecutor(16) as ex, OUT.open("a") as f:
    for i, o in enumerate(ex.map(one, K)):
        if o: f.write(json.dumps(o) + "\n"); f.flush()
        if i % 500 == 499: print(i + 1, "of", len(K), time.strftime("%T"), flush=True)
T = pd.DataFrame([dict(zip(("day", "coin", "s"), q["k"]), c=q["c"]) for q in map(json.loads, OUT.open())]); P = T.pivot(index=["day", "coin"], columns="s", values="c"); M = P.groupby("day").median(); R = M.div(M[-60], axis=0); C = P.div(P[-60], axis=0); mean = P.mean(); n15 = (R > 1.5).sum(); ok = {s: abs(mean[s] - mean[-60]) <= 1 and n15[s] <= 1 for s in AT}
o = {"asked and not served": len(D) * len(COINS) * len(AT) - len(T), "average cost": mean.round(1).to_dict(), "middle cost": P.median().round(1).to_dict(), "no book for 250 USD": P.isna().sum().to_dict(), "coin-days over 2 x their own -60 s, of 100": (100 * (C > 2).mean()).round(1).to_dict(), "days (of 32) with the middle coin over 1.5 x": n15.to_dict(), "worst day, middle coin / its -60 s": R.max().round(2).to_dict(), "worst day": R.idxmax().to_dict(), "wait that is enough, s": next((s for i, s in enumerate(AT) if s >= 120 and all(ok[t] for t in AT[i:])), "none"), "by coin, average": {c: P.xs(c, level="coin").mean().round(1).to_dict() for c in COINS}, "by coin, middle at 20 s": P[20].groupby("coin").median().round(1).to_dict()}
(HERE / "hole_width.json").write_text(json.dumps(o, indent=1) + "\n"); print(json.dumps({k: v for k, v in o.items() if k != "by coin, average"}, indent=1))
