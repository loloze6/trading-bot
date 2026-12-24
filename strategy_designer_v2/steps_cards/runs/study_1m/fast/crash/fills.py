"""Direction 30: what the bot's own orders would have been filled at in the 18 most violent hours, on Kraken Futures' past order events. A cost and a safety; no strategy, no gain. Public data, no key, no order.
  VENV_PYTHON crash/fills.py fetch      books and marks -> /root/cache/crash/books.pkl (outside git), resumes          VENV_PYTHON crash/fills.py read   -> crash/fills.json, .md
RULES, written before any book of these hours was rebuilt (2026-12-24)
- An order leaves 20 seconds after its moment T (orders.py: the start and the end of each violent hour). Book at that second: spread/book.py's `rebuild`, up to 8 pages of 1,000 events each way, 5 minutes at most. Mark: the one written on the last trade of the 2 minutes before, else the last closed
  minute of the mark's candles.
- THE ORDER TYPE'S REAL LIMITS (queue/market_orders.py): it takes the other side from the best price to 1 % beyond it, not further; it is REFUSED whole if that limit is over 20 % from the mark; refused too if the exchange says `market_is_post_only` to others within 10 seconds. What is not filled is sent
  again at the next hour, 20 seconds after, under the same limits (as the live bot does); what is still not filled then is counted at the mark of that moment.
- COST of an order, bps: the price got against the MARK at the first sending, in the direction that costs, + 5 of fee; the unfilled part carries the price's move over the hour, for or against. CHARGED by the replay: 9.5. In % of the account: share x cost; SIZE of a 20 % worst fall (orders.py).
- Accounts: 540, 10,000, 100,000 USD: the same shares, larger orders. Our own orders move nothing for others.
- Nobody left on the side the order needs: it is not filled (the live order would be refused), and the check waits.
- THE CHECK, three versions, X = 1, 2, 5 %: an order is not sent while the best price of the other side is over X % from the mark, in the direction that costs; looked at again each minute for 59 minutes, sent at the first minute it is within; if never, at the next hour the order goes as today, no check.
- EXITS and ENTRIES apart (orders.py). An order never made is not free: it is carried to the next hour's price.
- BESIDE, `any order`: 250 USD bought and sold on each of the 25 coins listed, at every moment, whether the bot had an order there or not: how often the best price is over 1, 2, 5, 10 % from the mark, how often it is refused, and the cost. The bot's orders are few at these moments; this says what an order
  would have met. Without it an absence of orders would look like safety.
FOR THE OPERATOR, the reading fixed now: the check is worth building if, over the 34 moments, the best of its three versions would have saved 0.5 % of the account or more on the bot's own orders, or if an order of the bot's largest size at these moments on an unlucky coin would lose over 0.5 % of the account
  without it and not with it. Otherwise: not worth it, said so.
EXPECTED: the bot's own orders lost under 1 % of the account in all; the best price over 1 % from the mark on 5 to 15 of 100 coin-moments, most of them in October 2025; the 1 % and 2 % checks nearly the same.
NOT SEEN: how our order is served when the exchange is overloaded (late, or not at all); the mark is itself doubtful in such minutes; liquidation; the live cap of 3 x the account.
Why this can't leak: nothing is chosen on it; what comes after T is read only to finish the order."""
import json, pickle, sys, time, urllib.parse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent / "spread"), str(HERE.parent / "queue")]
import book, replay as R
S = Path("/root/cache/crash/books.pkl"); COINS = "BTC LTC XRP BCH ETH ADA ATOM ALGO TRX DOT AVAX NEAR SUI ZEC XMR CRV AAVE INJ LDO ONDO FIL GRT TAO DOGE PEPE".split(); LATE, MIN, HOUR = 20000, 60000, 3600000; ACC, XS = (540, 10000, 100000), (1, 2, 5); sym = lambda c: "XBT" if c == "BTC" else c
ms = lambda t: int(pd.Timestamp(t).timestamp()) * 1000
def some(c, a, z, way, n):
    u = f"{R.URL}history/v3/market/PF_{sym(c)}USD/orders?since={a}&before={z}&sort={'asc' if way > 0 else 'desc'}&count=1000"; t, out = None, []
    for _ in range(n):
        d = R.get(u + (f"&continuationToken={urllib.parse.quote(t)}" if t else "")); out += d["elements"]; t = d.get("continuationToken")
        if not t: break
    return out
def snap(c, t, n=8):
    """book and mark at the millisecond t: (bids, asks) to 3 % from the best, mark, post-only market?"""
    try:
        f, b = some(c, t + 1, t + 5 * MIN, 1, n), some(c, t - 5 * MIN, t + 1, -1, n); B, A = book.rebuild(f, b, t); near = lambda L: [x for x in L if abs(x[0] / L[0][0] - 1) <= .03][:400] if L else []
        po = any("OrderRejected" in e["event"] and e["event"]["OrderRejected"].get("orderError") == "market_is_post_only" and abs(e["timestamp"] - t) <= 10000 for e in f + b); x = R.get(f"{R.URL}history/v3/market/PF_{sym(c)}USD/executions?since={t - 2 * MIN}&before={t + 1}&sort=desc&count=1")["elements"]; m = x and x[0]["event"]["Execution"]["execution"].get("markPrice")
        if not m: k = R.get(f"{R.URL}charts/v1/mark/PF_{sym(c)}USD/1m?from={t // 1000 - 300}&to={t // 1000}")["candles"]; k = [q for q in k if q["time"] + MIN <= t]; m = k[-1]["close"] if k else None
        return {"bids": near(B), "asks": near(A), "mark": float(m) if m else None, "post only": po, "events": len(f) + len(b)}
    except Exception as e: return {"error": f"{type(e).__name__}: {str(e)[:80]}"}
def bad(q): return q is None or "error" in q or not q["mark"] or not (q["bids"] or q["asks"])      # one side empty is a fact of the crash, not a missing book (seen before any cost: 23 books, all of 2025-10-10 22h)
def away(q, s): L = q["asks"] if s > 0 else q["bids"]; return s * (L[0][0] / q["mark"] - 1) * 100 if L else float("inf")
def send(q, s, usd):
    """-> share filled, average price"""
    L = q["asks"] if s > 0 else q["bids"]
    if not L: return 0., None
    lim = L[0][0] * (1 + .01 * s)
    if q["post only"] or s * (lim / q["mark"] - 1) > .20: return 0., None
    left, qty = usd, 0.
    for p, z in L:
        if s * (p - lim) > 0: break
        x = min(left, p * z); qty += x / p; left -= x
        if left <= 1e-9: break
    return (usd - left) / usd, (usd - left) / qty if qty else None
def cost(B, c, T, s, usd, X=None):
    """bps against the first mark; {cost, filled at the first sending, minute sent, distance of the best price at first}; None if a book is missing"""
    q0 = B.get((c, T + LATE)); q1 = B.get((c, T + HOUR + LATE))
    if bad(q0): return None
    M, m, q = q0["mark"], 0, q0
    if X is not None:
        while m < 60 and (bad(q) or away(q, s) > X): m += 1; q = B.get((c, T + LATE + m * MIN)) if m < 60 else None
    f, p = send(q, s, usd) if m < 60 else (0., None); bps = lambda v: s * (v / M - 1) * 1e4 + 5; tot = f * bps(p) if f else 0.
    if f < 1 - 1e-9:
        if bad(q1): return None
        g, w = send(q1, s, usd * (1 - f)); tot += (1 - f) * (g * bps(w) if g else 0.) + (1 - f) * (1 - g) * (s * (q1["mark"] / M - 1) * 1e4 + 5)
    return {"cost": tot, "filled": f, "minute": m, "away": away(q0, s)}
def times(): return [ms(t) for t in json.loads((HERE / "moments.json").read_text())]
def fetch():
    B = pickle.loads(S.read_bytes()) if S.exists() else {}; first = json.loads((HERE / "listed.json").read_text()); w = time.time()
    def go(J, n):
        J = [j for j in dict.fromkeys(J) if j not in B or "error" in B[j]]; print(len(J), "books to fetch", flush=True)
        with ThreadPoolExecutor(20) as ex:
            for i, (j, q) in enumerate(zip(J, ex.map(lambda j: snap(*j, n), J)), 1):
                B[j] = q
                if i % 50 == 0 or i == len(J): t = S.with_suffix(".tmp"); t.write_bytes(pickle.dumps(B)); t.replace(S); print(i, len(J), round((time.time() - w) / 60, 1), "min", flush=True)
    T = times(); live = lambda c, t: t >= ms(first[c]); go([(c, t + LATE + k * HOUR) for t in T for c in COINS if live(c, t) for k in (0, 1)], 8)
    for m in range(1, 60):      # the check's minutes: only while a side is still over 1 % away
        J = []
        for t in T:
            for c in COINS:
                if live(c, t) and not bad(B.get((c, t + LATE))) and any(all(bad(q := B.get((c, t + LATE + k * MIN))) or away(q, s) > 1 for k in range(m)) for s in (1, -1)): J.append((c, t + LATE + m * MIN))
        if not J: break
        go(J, 2)
def read():
    B = pickle.loads(S.read_bytes()); O = json.loads((HERE / "orders.json").read_text()); first = json.loads((HERE / "listed.json").read_text()); T = times(); rows = []; lost = 0
    for o in O:
        for a in ACC:
            r = {v: cost(B, o["coin"], ms(o["T"]), o["side"], o["share"] * a, X) for v, X in (("today", None), *((f"check {x} %", x) for x in XS))}
            if any(v is None for v in r.values()): lost += a == ACC[0]; continue
            rows.append({"T": o["T"], "coin": o["coin"], "side": o["side"], "share": o["share"], "exit": o["exit"] / o["share"], "account": a, "away": r["today"]["away"], "filled": r["today"]["filled"], **{k: v["cost"] for k, v in r.items()}, **{f"{k}, minute": v["minute"] for k, v in r.items() if k != "today"}})
    D = pd.DataFrame(rows); V = ["today"] + [f"check {x} %" for x in XS]; out = {"orders": len(O), "orders without a book": lost, "books": len(B), "books missing": sum(map(bad, B.values()))}; pc = lambda q, v, w=1.: round(float((q.share * w * q[v]).sum() / 100), 3)
    for a, g in D.groupby("account"): out[f"account {a}: % of the account lost against the mark, all moments"] = {"charged by the replay": round(float(g.share.sum() * 9.5 / 100), 3), **{v: pc(g, v) for v in V}, "exits": {v: pc(g, v, g.exit) for v in V}, "entries": {v: pc(g, v, 1 - g.exit) for v in V}, "not filled at once, share of the money, %": round(100 * float((g.share * (1 - g.filled)).sum() / g.share.sum()), 1)}
    g = D[D.account == ACC[1]]; out["by moment, 10,000 USD"] = {t: {"orders": len(q), "ordered, % of the account": round(100 * float(q.share.sum()), 1), "charged": round(float(q.share.sum() * 9.5 / 100), 3), **{v: pc(q, v) for v in V}, "farthest best price from the mark, %": round(float(q.away.max()), 1)} for t, q in g.groupby("T")}
    out["10 dearest orders today, 10,000 USD"] = [{**{k: r[k] for k in ("T", "coin", "side")}, "share %": round(100 * r["share"], 2), "exit": round(r["exit"], 2), "best from the mark %": round(r["away"], 2), "filled": round(r["filled"], 2), "cost bps": {v: round(r[v]) for v in V}, "lost, % of the account": round(r["share"] * r["today"] / 100, 3)} for r in g.assign(z=g.share * g.today).nlargest(10, "z").to_dict("records")]
    A = [{"T": pd.Timestamp(t, unit="ms"), "coin": c, "side": s, **{k: x[k] for k in ("away", "filled")}, "refused": x["filled"] == 0, "today": x["cost"], **{f"check {X} %": (cost(B, c, t, s, 250, X) or {}).get("cost") for X in XS}} for t in T for c in COINS if t >= ms(first[c]) for s in (1, -1) if (x := cost(B, c, t, s, 250))]; A = pd.DataFrame(A)
    sm = lambda q: {"orders": len(q), **{f"best price over {k} % from the mark, of 100": round(100 * float((q.away > k).mean()), 1) for k in (.5, 1, 2, 5, 10)}, "not filled at all, of 100": round(100 * float(q.refused.mean()), 1), "cost today, bps: middle, 95, 99 of 100, most": [round(float(q.today.quantile(k))) for k in (.5, .95, .99, 1)], "average cost, bps": {v: round(float(q[v].mean()), 1) for v in V}, "of the orders over 1 % away: average cost": {v: round(float(q[v][q.away > 1].mean())) if (q.away > 1).any() else None for v in V}}
    out["any order of 250 USD, all"] = sm(A); out["any order, by moment: best price over 1 % away, of 100; dearest, bps"] = {str(t): [round(100 * float((q.away > 1).mean())), round(float(q.today.max()))] for t, q in A.groupby("T")}; out["any order, without the moments of 2025-10-10"] = sm(A[A["T"].dt.date.astype(str) != "2025-10-10"]); big = max(o["share"] for o in O); w = A.nlargest(1, "today").iloc[0]
    out["the bot's largest order on the unluckiest coin and side"] = {"share %": round(100 * big, 1), "where": f"{w['T']} {w.coin} {'bought' if w.side > 0 else 'sold'}", **{v: round(big * float(w[v]) / 100, 2) for v in V}}
    m = out["account 10000: % of the account lost against the mark, all moments"]; best = max(m["today"] - m[v] for v in V[1:]); u = out["the bot's largest order on the unluckiest coin and side"]; out["WORTH BUILDING by the rule"] = {"saved on its own orders by the best version, % of the account": round(best, 3), "first condition": best >= .5, "second condition": bool(u["today"] > .5 and min(u[v] for v in V[1:]) <= .5)}
    (HERE / "fills.json").write_text(json.dumps(out, indent=1, default=float) + "\n"); print(json.dumps(out, indent=1, default=float)); D.round(5).to_csv(HERE / "orders_filled.csv", index=False)
if __name__ == "__main__": {"fetch": fetch, "read": read}[sys.argv[1]]()
