"""Dig 21, part 2, second reading: what an order costs on Kraken's 28 stock, fund and index contracts open to Europe.   VENV_PYTHON contract_costs.py read MINUTES | funding | table [FILE]     public pages, no key, no order
read: every 10 minutes for MINUTES, each contract's public order book; the cost of buying and of selling 250 and 2,500 USD at once, against the middle of the book, in bps (the fee is not in) -> contract_costs.csv, a line a contract a look. A book too thin for the size: empty.
funding: every hourly rate Kraken publishes since the contract opened (relativeFundingRate, share of the position an hour; above 0 = who is long pays) -> contract_funding.csv, a line a contract: hours, mean, in % a year, worst day. No price is read.
The 28 are NAMED below (Kraken's list for clients in the EEA, 2026-12-18); no coin can enter. Why this can't leak: costs of the day, no rule and no gain."""
import csv, json, statistics as st, sys, time, urllib.request as u; from collections import defaultdict; from datetime import datetime, timezone; from pathlib import Path
H = Path(__file__).resolve().parents[1]; NAMES = "AAPLX AMZNX COINX CRCLX GOOGLX HOODX METAX MSTRX NVDAX SPCXX TSLAX AMD INTC MRVL MU NBIS PLTR SAMSUNG SKHY SNDK SPYX QQQX GLDX EWY EWZ SOXL SOXS US100".split(); assert len(NAMES) == 28 and not {"ICP", "CVX", "QNT", "MANA"} & set(NAMES)
def get(x):
    for i in range(3):
        try: return json.load(u.urlopen(u.Request("https://futures.kraken.com/derivatives/api/" + x, headers={"User-Agent": "research-client"}), timeout=20))
        except Exception as e: err = e; time.sleep(2 + 3 * i)
    print("not read", x, repr(err)[:120], flush=True); return {}
def cost(side, usd, mid):
    left = usd; q = 0.0
    for p, s in side:
        t = min(left, p * s); q += t / p; left -= t
        if left <= 1e-9: return abs(usd / q / mid - 1) * 1e4
    return None
def look(out):
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M"); there = out.exists(); rows = []
    for n in NAMES:
        b = get(f"v3/orderbook?symbol=PF_{n}USD").get("orderBook") or {}; B, A = sorted(b.get("bids", []), key=lambda x: -x[0]), sorted(b.get("asks", []), key=lambda x: x[0])
        if not B or not A: rows.append([now, n] + [None] * 5); continue
        m = (B[0][0] + A[0][0]) / 2; rows.append([now, n, round((A[0][0] - B[0][0]) / m * 1e4, 2)] + [None if c is None else round(c, 2) for c in (cost(A, 250, m), cost(B, 250, m), cost(A, 2500, m), cost(B, 2500, m))]); time.sleep(.3)
    with open(out, "a", newline="") as fh: w = csv.writer(fh); there or w.writerow(["utc", "contract", "spread", "buy 250", "sell 250", "buy 2500", "sell 2500"]); w.writerows(rows)
    print(now, "read", sum(r[2] is not None for r in rows), "of 28", flush=True)
def table(f):
    D = defaultdict(list)
    for r in csv.DictReader(open(f)): D[r["contract"]].append(r)
    F = {r["contract"]: r for r in csv.DictReader(open(H / "contract_funding.csv"))} if (H / "contract_funding.csv").exists() else {}; print("| Contract | Looks | Spread | 250 USD | 2,500 USD | worst look, 2,500 | Funding, % a year, long pays |\n|---|---|---|---|---|---|---|")
    v = lambda rs, *k: [float(r[q]) for r in rs for q in k if r[q]]; md = lambda x: f"{st.median(x):.1f}" if x else "-"
    for n in sorted(D, key=lambda n: st.median(v(D[n], "buy 2500", "sell 2500") or [999])): r = D[n]; z = v(r, "buy 2500", "sell 2500"); print(f"| {n} | {len(v(r, 'spread'))} | {md(v(r, 'spread'))} | {md(v(r, 'buy 250', 'sell 250'))} | {md(z)} | {max(z) if z else '-'} | {F.get(n, {}).get('% a year', '-')} |")
if __name__ == "__main__":
    k = sys.argv[1]
    if k == "read":
        out = Path(sys.argv[3]) if len(sys.argv) > 3 else H / "contract_costs.csv"; end = time.time() + 60 * float(sys.argv[2])
        while True:
            t = time.time(); look(out)
            if t + 600 > end + 30: break
            time.sleep(max(0, 600 - (time.time() - t)))
    if k == "funding":
        R = []
        for n in NAMES:
            x = [(r["timestamp"][:10], r["relativeFundingRate"]) for r in get(f"v4/historicalfundingrates?symbol=PF_{n}USD").get("rates", []) if r.get("relativeFundingRate") is not None]; d = defaultdict(float)
            for a, b in x: d[a] += b
            if x: m = st.mean(b for _, b in x); w = max(d, key=lambda a: abs(d[a])); R.append({"contract": n, "from": x[0][0], "to": x[-1][0], "hours": len(x), "mean, bps a day": round(m * 24e4, 3), "% a year": round(m * 24 * 365 * 100, 1), "share of hours long pays": round(sum(b > 0 for _, b in x) / len(x), 2), "worst day": w, "worst day, bps": round(d[w] * 1e4, 1)})
            else: R.append({"contract": n, "hours": 0})
            time.sleep(.4)
        with open(H / "contract_funding.csv", "w", newline="") as fh: w = csv.DictWriter(fh, list(R[0])); w.writeheader(); w.writerows(R)
        print(len(R), "contracts, with rates:", sum(r["hours"] > 0 for r in R))
    if k == "table": table(sys.argv[2] if len(sys.argv) > 2 else H / "contract_costs.csv")
