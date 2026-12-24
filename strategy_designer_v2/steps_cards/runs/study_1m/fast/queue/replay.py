"""Direction 28, `queue`: was the patient order filled? Direction 5's paper orders (limits/live/patient.py, its rules unchanged) on Kraken Futures' PAST order events, each fill proven by the order's place in the queue. A cost of execution: no signal, no strategy, no gain. Public data, no key,
no order sent.   VENV_PYTHON queue/replay.py fetch [N] | cost        LEARN_CACHE/queue/ (outside git), queue/orders.csv.gz, queue/table.json, .md
RULES, written before any cost (2026-12-24). Sample: plan.py. Order: 25 USD at the best price P of its side at the moment T, behind every order resting there; `stay` not moved, `follow` placed again one second after the best price of its side leaves it behind, last in the queue there.
FILLED, reading `queue`, the one that decides, at the first of:
 a. a trade against a resting order of our side at a price worse than P (we would have come first);
 b. a trade against a resting order of our side at P that came to P after us (we stood before it). An order ahead that is made larger at the same price is still counted ahead: the dear side;
 c. an order of the other side ready to trade at P or beyond (type Limit, IoC, any but post-only) comes with a part that the orders before ours did not take: it would have met us. A POST-ONLY order that does so would have been REFUSED: no fill, counted apart. This is what the live record could not tell.
Beside, on the same orders, direction 5's own two readings by its own code: `touch` (its first rule: the other side's best price reaches ours) and `traded` (trades only, all the size shown first).
Not filled after W = 5, 15, 30, 60 minutes: at market at the other side's best price then. ALL-IN COST in bps against the middle at T: 2 (fee, waiting) or 5 (at market) + the price got. At once: 5 + half the spread. SAVING = at once minus patient.
AVERAGE over days: agitated days count for one fifth, the others for four fifths, as in a year. Error: the orders of one clock hour are one reading; calm and agitated errors joined with those weights.
MAIN LINE: `stay`, 15 minutes, reading `queue`, all coins, all orders. THE STOP (BRIEFS.md): saving under 1 bp -> the subject is closed and nothing is recorded. 1 bp or more but under 2 errors: said "not told from chance"; the recording is then for the operator to weigh. All 8 lines are shown; none replaces the main one.
Apart: calm and agitated; by year; `with` and `against` the coin's last hour (Kraken's mark, minute candles: the public orders before are not fetched for it).
PROOF of the rebuild, shown before the costs and asked for: at least 95 of 100 trades happen at the best price rebuilt just before them; orders that cross (an end missing in the history: the older is taken out) on under 1 of 100 coin-minutes. A coin-hour that fails either is thrown away and counted.
EXPECTED: the queue's reading nearer to `traded` than to `touch`; stay 15 saves 0 to 2 bps; less in agitation; `with` worse.
NOT SEEN: our order's own effect; the bot's 16 to 28 seconds of delay; more than 25 USD; busy coins.
Why this can't leak: an execution measure; what comes after T is read only to know the order's own price."""
import gzip, json, pickle, sys, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent / "limits" / "live"), str(HERE.parent / "limits"), str(HERE.parent)]
D = Path("/root/cache/learning/queue"); URL = "https://futures.kraken.com/api/"; MIN = 60000; WAITS = (5, 15, 30, 60); LEAD, LAST = 6 * MIN, 25 * MIN
def get(u):
    for i in range(7):
        try: return json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client"}), timeout=90).read())
        except Exception as e: err = e; time.sleep(min(2 ** i, 30))
    raise err
def pages(c, kind, a, z):
    u = f"{URL}history/v3/market/PF_{c}USD/{kind}?since={a}&before={z}&sort=asc&count=1000"; t, out = None, []
    while True:
        d = get(u + (f"&continuationToken={urllib.parse.quote(t)}" if t else "")); out += d["elements"]; t = d.get("continuationToken")
        if not t: return out
def slim(e):
    """one event of an order -> (time, event uid, what, uid, side, type, price, size, old price, old size, last change before, reason, error)"""
    k, v = next(iter(e["event"].items())); n, o = v.get("newOrder"), v.get("oldOrder"); x = n or v.get("order") or o; f = lambda q, w: float(q[w]) if q and q.get(w) not in (None, "") else None; y = o or (x if k == "OrderCancelled" else None)
    return e["timestamp"], e["uid"], k, x["uid"], 1 if x["direction"] == "Buy" else -1, x.get("orderType"), f(x, "limitPrice"), f(x, "quantity"), f(y, "limitPrice"), f(y, "quantity"), (y or {}).get("lastUpdateTimestamp"), v.get("reason"), v.get("orderError")
def trade(e): x = e["event"]["Execution"]["execution"]; m = x["makerOrder"]; return e["timestamp"], float(x["price"]), float(x["quantity"]), 1 if m["direction"] == "Buy" else -1, m["uid"], x["takerOrder"]["uid"]
def grab(j, ex):
    f = D / f"{j['hour'][:13].replace(' ', '_')}_{j['coin']}.pkl.gz"
    if f.exists(): return 0
    h = int(pd.Timestamp(j["hour"]).timestamp() * 1000); a, z = h - LEAD, h + LAST + 61 * MIN; cut = list(range(a, z, 4 * MIN)) + [z]; got = list(ex.map(lambda q: pages(j["coin"], "orders", q[0], q[1] + 1), zip(cut, cut[1:]))); seen, O = set(), []
    for p in got:
        for e in p:
            if e["uid"] not in seen: seen.add(e["uid"]); O.append(slim(e))
    E = [trade(e) for e in pages(j["coin"], "executions", a, z)]; m = get(f"{URL}charts/v1/mark/PF_{j['coin']}USD/1m?from={h // 1000 - 3700}&to={h // 1000 + LAST // 1000 + 60}")["candles"]; O.sort(key=lambda r: r[0]); E.sort(key=lambda r: r[0]); tmp = f.with_suffix(".tmp")
    with gzip.open(tmp, "wb", 3) as g: pickle.dump({"job": j, "start": a, "end": z, "orders": O, "trades": E, "mark": [(x["time"], float(x["close"])) for x in m]}, g)
    tmp.replace(f); return len(O)
def fetch(n=None):
    D.mkdir(parents=True, exist_ok=True); J = json.loads((HERE / "plan.json").read_text())[:n]; w, tot = time.time(), 0
    with ThreadPoolExecutor(24) as ex, ThreadPoolExecutor(3) as two:
        for i, k in enumerate(two.map(lambda j: grab(j, ex), J), 1): tot += k; print(i, len(J), "coin-hours,", round(tot / 1e6, 2), "M events,", round((time.time() - w) / 60, 1), "min", flush=True)
def book(X):
    """Best prices after each millisecond that changed them: rows (time, buyers' price, size, sellers' price, size); ghosts taken out, times counted. An order first seen already there is there from the start."""
    S = {1: {}, -1: {}}; own = {}; rows, last, ghosts = [], None, 0; seen = set(); best = {1: None, -1: None}
    def put(u, s, p, q, t):
        own[u] = (s, p, q, t); L = S[s].setdefault(p, {}); L[u] = q
        if best[s] is None or s * (p - best[s]) > 0: best[s] = p
    def out(u):
        if u not in own: return
        s, p, q, _ = own.pop(u); L = S[s][p]; L.pop(u, None)
        if not L:
            del S[s][p]
            if p == best[s]: best[s] = (max if s > 0 else min)(S[s]) if S[s] else None
    for r in X["orders"]:      # there before the window: the first event on it is not its placing
        if r[3] not in seen:
            seen.add(r[3])
            if r[2] in ("OrderUpdated", "OrderCancelled") and r[8] and r[9] and r[5] != "IoC" and (r[10] or 0) < X["start"]: put(r[3], r[4], r[8], r[9], r[10] or 0)
    O = X["orders"]; i = 0
    while i < len(O):
        t = O[i][0]
        while i < len(O) and O[i][0] == t:
            _, _, k, u, s, ty, p, q, *_, why, _ = O[i]; i += 1
            if k in ("OrderRejected", "OrderEditRejected") or p is None or ty not in ("Post", "Limit"): continue
            if k == "OrderCancelled" or why == "full_fill" or not q: out(u)
            else: out(u); put(u, s, p, q, t)
        while best[1] is not None and best[-1] is not None and best[1] >= best[-1]:      # the older of two that cross is dead
            b, a = (max((own[u][3], u) for u in S[s][best[s]]) for s in (1, -1)); out((b if b[0] <= a[0] else a)[1]); ghosts += 1
        if best[1] is not None and best[-1] is not None:
            top = (best[1], sum(S[1][best[1]].values()), best[-1], sum(S[-1][best[-1]].values()))
            if top != last: rows.append((t, *top)); last = top
    return np.array(rows, float), ghosts
def market(X):
    """Keeps the trades whose resting order is in the history of orders; the others (found before any cost: 105 in one millisecond of 2025-10-10, 41 % away from the price, no order on either side: positions given over by the exchange) are no market trade. -> how many were left out"""
    known = {r[3] for r in X["orders"]}; n = len(X["trades"]); X["trades"] = [t for t in X["trades"] if t[4] in known]; return n - len(X["trades"])
def arrivals(X):
    """Everything that can fill a resting order, in time: (time, kind, side of the resting order it meets, price, uid). kind: 0 a trade; 1 a Limit of the other side, or an IoC left with an unfilled part; 2 a post-only of the other side; 3 an order of our side coming to a price (it stands behind those already there)."""
    A = [(t, 0, s, p, u) for t, p, q, s, u, _ in X["trades"]]; done = {}
    for t, p, q, s, u, v in X["trades"]: done[v] = done.get(v, 0) + q
    for t, _, k, u, s, ty, p, q, op, oq, _, why, err in X["orders"]:
        if p is None: continue
        rest = q and done.get(u, 0) < q * (1 - 1e-9)      # a part of it was not taken by the orders before ours
        if ty not in ("Post", "Limit"):
            if (k == "OrderPlaced" and rest) or (k == "OrderRejected" and err == "ioc_would_enter_book"): A.append((t, 1, -s, p, u))
        elif k == "OrderPlaced" or (k == "OrderUpdated" and op is not None and p != op):
            A.append((t, 3, s, p, u))
            if ty == "Post": A.append((t, 2, -s, p, u))
            elif rest: A.append((t, 1, -s, p, u))
    A.sort(key=lambda r: (r[0], r[1] != 3)); return A
def fill(A, at, T, s, P, end):
    """our order of side s at P, placed at T -> time of the fill (nan), rule (a, b, c), post-only orders refused before it"""
    behind, no = set(), 0; i = np.searchsorted(at, T, side="right"); e = P * 1e-12
    for t, k, z, p, u in A[i:]:
        if t > end: break
        if z != s: continue
        d = s * (P - p)      # above 0: worse than our price for our side; an arrival of the other side with d >= 0 reaches us
        if k == 3:
            if abs(d) <= e: behind.add(u)
            else: behind.discard(u)
        elif k == 0:
            if d > e: return t, "a", no
            if abs(d) <= e and u in behind: return t, "b", no
        elif d >= -e:
            if k == 1: return t, "c", no
            no += 1
    return np.nan, "", no
def one(f):
    """-> orders of a coin-hour, proof of the rebuild"""
    import patient
    X = pickle.load(gzip.open(f)); off = market(X); j = X["job"]; h = int(pd.Timestamp(j["hour"]).timestamp() * 1000); B, ghosts = book(X); bt = B[:, 0]; pr = {"hour": j["hour"], "coin": j["coin"], "day": j["day"], "events": len(X["orders"]), "trades": len(X["trades"]), "ghosts": ghosts, "not of the market": off}; good = n = 0
    for t, p, q, s, *_ in X["trades"]:
        i = np.searchsorted(bt, t) - 1      # the book just before that millisecond
        if t >= h and i >= 0: n += 1; v = B[i, 1] if s > 0 else B[i, 3]; good += s * (v - p) >= -1e-9 * p and (abs(v - p) <= 1e-9 * p or any(t2 == t and s2 == s and abs(p2 - v) <= 1e-9 * v for t2, p2, _, s2, *_ in X["trades"]))      # at the best price, or beyond it in a sweep that began there
    pr |= {"trades checked": n, "at the best price": good}
    if len(B) < 10: return pd.DataFrame(), pr
    grid = [h + 5 * k * MIN for k in range(6)]; q = pd.DataFrame(B, columns=["t", "a", "b", "c", "d"]).assign(k="Q"); tr = pd.DataFrame([(t, p, z, -s, np.nan) for t, p, z, s, *_ in X["trades"]], columns=["t", "a", "b", "c", "d"]).assign(k="T"); end = pd.DataFrame([[X["end"], *B[-1, 1:]]], columns=["t", "a", "b", "c", "d"]).assign(k="Q"); R = pd.DataFrame(patient.coin(j["coin"], pd.concat([q, tr, end], ignore_index=True), grid))
    if not len(R): return R, pr
    A = arrivals(X); at = np.array([r[0] for r in A], float); mk = pd.Series(dict(X["mark"])).sort_index(); mark = lambda T: mk[mk.index <= T - MIN].iloc[-1] if (mk.index <= T - MIN).any() else np.nan; more = []
    for T, s in zip(R.t * 1000, R.side):
        i = np.searchsorted(bt, T, side="right") - 1; M = (B[i, 1] + B[i, 3]) / 2; P = B[i, 1] if s > 0 else B[i, 3]; Z = T + 60 * MIN; t, why, no = fill(A, at, T, s, P, Z); r = {"queue min": (t - T) / MIN, "queue at": 1e4 * s * (P / M - 1), "why": why, "refused": no, "hour move": s * 1e4 * (mark(T) / mark(T - 60 * MIN) - 1)}; now, p = T, P
        while True:      # follow: the best price of our side leaves ours behind -> one second later, last in the queue at the best price then
            k = np.searchsorted(bt, now, side="right") - 1; v = B[:, 1] if s > 0 else B[:, 3]; leave = np.nan
            for m in range(k, len(B)):
                if bt[m] > Z: break
                if s * (v[m] - p) > 1e-12 * p and (m + 1 >= len(B) or bt[m + 1] > max(bt[m], now) + 1000 or s * (v[np.searchsorted(bt, max(bt[m], now) + 1000, side="right") - 1] - p) > 1e-12 * p): leave = max(bt[m], now) + 1000; break
            t, *_ = fill(A, at, now, s, p, min(Z, leave) if leave == leave else Z)
            if t == t or leave != leave or leave > Z: break
            now = leave; p = v[np.searchsorted(bt, now, side="right") - 1]
        r["queue follow min"], r["queue follow at"] = (t - T) / MIN, 1e4 * s * (p / M - 1); more.append(r)
    return pd.concat([R.reset_index(drop=True), pd.DataFrame(more)], axis=1).assign(hour=j["hour"], day=j["day"]), pr
LINES = {"queue": ("queue min", "queue at"), "touch": ("stay min", "stay at"), "traded": ("stay proven min", "stay proven at"), "follow, queue": ("queue follow min", "queue follow at"), "follow, touch": ("follow min", "follow at"), "follow, traded": ("follow proven min", "follow proven at")}
def cost(O, line, W): m, p = LINES[line]; f = (O[m] <= W).to_numpy(); return f, np.where(f, 2 + O[p], 5 + O[f"out{W}"])
def mean(O, x, w={"agitated": .2, "calm": .8}):
    """average with a year's share of agitated days, and its error, clock hours as readings"""
    g = pd.Series(np.asarray(x, float)).groupby([O.day.to_numpy(), O.hour.to_numpy()]).mean(); a = v = tot = 0
    for d, k in w.items():
        if d in g.index.get_level_values(0): q = g[d]; a += k * q.mean(); v += k ** 2 * q.var() / len(q); tot += k
    return round(float(a / tot), 2), round(float(v ** .5 / tot), 2)
def lines(O):
    once = 5 + O.half.to_numpy(); o = {"orders": len(O), "clock hours": int(O.hour.nunique()), "at market at once": mean(O, once)}
    for l in LINES:
        for W in WAITS: f, c = cost(O, l, W); o[f"{l} {W}"] = {"filled": mean(O, 100. * f)[0], "cost": mean(O, c)[0], "saving": mean(O, once - c)[0], "error": mean(O, once - c)[1], "of the filled": round(float(c[f].mean()), 1) if f.any() else None, "of the unfilled": round(float(c[~f].mean()), 1) if (~f).any() else None}
    return o
def costs():
    from multiprocessing import Pool
    F = sorted(D.glob("*.pkl.gz"))
    with Pool(4) as p: G = p.map(one, F, chunksize=2)
    V = pd.DataFrame([g[1] for g in G]); V["ok"] = (V["at the best price"] >= .95 * V["trades checked"]) & (V.ghosts <= .01 * 92); O = pd.concat([g[0] for g, k in zip(G, V.ok) if k and len(g[0])], ignore_index=True)
    proof = {"coin-hours": len(V), "thrown away": int((~V.ok).sum()), "trades checked": int(V["trades checked"].sum()), "at the best price, of 100": round(100 * float(V["at the best price"].sum() / V["trades checked"].sum()), 1), "ghosts": int(V.ghosts.sum()), "trades with no order behind them, left out": int(V["not of the market"].sum()), "events, millions": round(V.events.sum() / 1e6, 1)}; print(proof, flush=True); V.to_csv(HERE / "proof.csv", index=False)
    m = O["hour move"]; Y = O.hour.str[:4]; S = {"all": O, "calm days": O[O.day == "calm"], "agitated days": O[O.day == "agitated"], "with the last hour": O[m > 0], "against the last hour": O[m < 0], **{y: O[Y == y] for y in ("2024", "2025", "2026")}}; T = {"proof": proof} | {k: lines(q) for k, q in S.items()}
    a = T["all"]["queue 15"]; T["MAIN"] = {"saving": a["saving"], "error": a["error"], "answer": "under 1 bp: closed, nothing is recorded" if a["saving"] < 1 else "1 bp or more, told from chance" if a["saving"] >= 2 * a["error"] else "1 bp or more, NOT told from chance"}; T["fills by rule (stay, 60 minutes)"] = O.why.replace("", "not filled").value_counts().to_dict(); T["orders whose price a post-only order would have met, refused"] = int((O.refused > 0).sum())
    T["by coin"] = {c: {"orders": len(q), "at once": round(float(5 + q.half.mean()), 1), **{f"{l} 15": round(float(cost(q, l, 15)[1].mean()), 1) for l in ("queue", "touch", "traded")}, "filled 15": round(100 * float(cost(q, "queue", 15)[0].mean()))} for c, q in O.groupby("coin")}
    O.round(3).to_csv(HERE / "orders.csv.gz", index=False); (HERE / "table.json").write_text(json.dumps(T, indent=1) + "\n"); s = [f"Proof: {proof}\n\nMAIN: {T['MAIN']}\n"]
    for k in S:
        L = T[k]; s.append(f"\n**{k}**: {L['orders']} orders, {L['clock hours']} hours, at market at once {L['at market at once'][0]} ± {L['at market at once'][1]}\n\n| Line, minutes | " + " | ".join(LINES) + " |\n|" + "---|" * 7 + "\n" + "\n".join(f"| {W} | " + " | ".join(f"{L[f'{l} {W}']['filled']:.0f} filled, saves {L[f'{l} {W}']['saving']} ± {L[f'{l} {W}']['error']}" for l in LINES) + " |" for W in WAITS) + "\n")
    s.append("\n" + pd.DataFrame(T["by coin"]).T.to_string() + f"\n\n{T['fills by rule (stay, 60 minutes)']} refused: {T['orders whose price a post-only order would have met, refused']}\n"); (HERE / "table.md").write_text("".join(s)); print("".join(s))
if __name__ == "__main__": fetch(int(sys.argv[2]) if len(sys.argv) > 2 else None) if sys.argv[1] == "fetch" else costs()
