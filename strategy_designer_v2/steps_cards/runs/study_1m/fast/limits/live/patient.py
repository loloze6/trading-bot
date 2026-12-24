"""What does an order that MUST be done really cost when it is patient? Paper orders on the recorded stream of Kraken Futures (record.py); none is ever sent.
  STUDY_CACHE=DIR VENV_PYTHON limits/live/patient.py      -> patient/<UTC day>.csv.gz (one row an order, committed), patient.json
Asked by the study session, 2026-12-24 02:40 Paris: the bot earns 76 % a year at 4 bps a side and 55 % at 9.5, so the cost decides.
RULES, written before any figure of this file or of paper.py (2026-12-24, 02:50 Paris):
- Every 5 minutes of the record (00, 05, ...), each of the 25 coins, one purchase and one sale of 25 USD, decided at that moment. M = the middle price then.
- `stay`: at the best price of our side, behind all the size shown, not moved. `follow`: the same, but when the best price of our side leaves ours behind, one second later the order is placed again at the best price then, behind all the size shown there.
- Filled when trades at our price, by those who come to trade against it, have eaten the size in front and then ours; or a trade goes beyond our price; or the other side's best price reaches it. Withdrawals in front of us are NOT counted (we may be nearer than we think: the figure is on the dear side).
- WAITS: 5, 15, 30, 60 minutes. Not filled at the end: at market, at the other side's best price then. ALL-IN COST, bps against M: price got + fee (2 waiting, 5 at market: Kraken's public first level). All orders in, the unfilled ones too. 8 lines (2 ways x 4 waits), all shown.
- Beside: at market at once: half the spread + 5. GAIN = that minus the patient cost.
- Apart: orders the way the price just moved (`with`: a purchase after a rise) and the other way (`against`), over the last hour, and over the last 5 minutes. Finding 5's reason (the price goes on) would show in `with`.
- An order with a hole in the recording of its coin during its 60 minutes is thrown away and counted.
  Two recorders run; one covers the other's cuts (stitch.py; written at 03:10 Paris, still before any figure): a hole is a time that neither has.
- Error: all orders of one clock hour are ONE reading (coins move together, waits overlap); a gain is told from 0 only beyond 2 errors AND with 24 hours or more. The night of 24 December is quiet: not a normal market.
- Expected: `stay` 60 minutes: 80 to 90 of 100 filled, gain 0 to 3 bps; larger where the spread is wide; `with` worse than `against`; `follow` fills more and gains less on each fill.
- The study session expects the opposite (02:36 Paris, still before any figure): patient is NOT cheaper. Finding 5: resting 2, 5, 15 minutes then paying cost 11.2, 12.6, 14.4 bps against 8.4 at once, the unfilled orders having run away. That was the bot's own trades, which follow the move, on
  Kraken's trade candles (they open at an old trade: its level is in doubt, its warning is not). `with` is the line closest to it.
- ADDED AFTER THE FIRST FIGURES (2026-12-24, 05:10 Paris; 1,084 orders, 3 clock hours): the same 8 lines `proven`: the third way of being filled (the other side's best price reaches ours, no trade) no longer counts. It made 825 of the 980 fills and most of the gain (60 minutes, not moved: 4.2 bps with it, 0.9 without).
  Neither is the truth: a seller who comes to our price would have met our order, or, if he only accepts to wait, been refused and gone a tick higher. The truth lies between the two; the record cannot say where, only a real order can. A conclusion must hold in BOTH.
- BUSY coins apart (asked by the study session, 2026-12-24 09:05 Paris; the list written before any figure by this split): the 13 of our 25 that direction 28 could not replay from past orders, and SOL, recorded since 10:00 Paris only (stream3, stream4). QUIET: its 12. `all` stays the 25 coins, without SOL.
  Direction 28 proved fills by the place in the queue on the quiet ones: our first rule is 2.7 bps too kind at 15 minutes, `proven` 0.8 too hard: read near `proven`.
- ONE QUESTION LEFT, frozen 2026-12-24 15:01 Paris, before any figure of the hours it reads: does waiting save on BTC, ETH and XRP together (half spread under 1 bp)? Seen on the first 12 clock hours, among several splits: `stay proven` 15 minutes gains 1.45 (error 0.58).
  Read ONCE, on decisions from 13:00 UTC on 24 December to 00:55 UTC on the 25th only: `stay proven` 15. Holds if the gain is beyond 2 errors there; otherwise the subject closes with "nothing measurable". Either way it is said that this is Christmas night, and the recorders stop.
Not seen: our order's own effect; the delay of a real order; sizes above 25 USD.
Why this can't leak: an execution measure; each order reads what came after only to know its own price."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from numba import njit
sys.path.insert(0, str(Path(__file__).resolve().parent)); import paper, sim, stitch
HERE, WAITS, MIN, USD = Path(__file__).resolve().parent, (5, 15, 30, 60), 60000, 25.; QUIET = "ALGO ATOM BCH CRV DOT GRT INJ LDO NEAR ONDO TRX XMR".split(); WAYS = {"stay": (False, True), "follow": (True, True), "stay proven": (False, False), "follow proven": (True, False)}       # follows?, filled when the other side's price reaches ours?
@njit(cache=True)
def walk(t, k, a, b, c, d, i0, T0, s, follow, own_usd, end, touch=True):
    """events from i0 (first after the decision): k 0 trade (price, size, side), 1 best prices (buyers' price, size, sellers' price, size). The state before i0 is in event i0-1 of kind 1 (given as the first row). -> minute of the fill, price"""
    B0, F0, S0, G0 = a[i0], b[i0], c[i0], d[i0]; P = B0 if s > 0 else S0; ahead = F0 if s > 0 else G0; left = own_usd / P; eps = 1e-12; move = -1.0
    for j in range(i0 + 1, len(t)):
        if t[j] > end: break
        if move >= 0 and t[j] >= move:                        # placed again at the best price known at that second
            P = B0 if s > 0 else S0; ahead = F0 if s > 0 else G0; left = own_usd / P; move = -1.0
        if t[j] <= T0:
            continue
        if k[j] == 0:
            if s * (P - a[j]) > eps * P: return (t[j] - T0) / 60000, P
            if abs(a[j] - P) <= eps * P and c[j] == -s:
                e = min(ahead, b[j]); ahead -= e; left -= b[j] - e
                if left <= 1e-12: return (t[j] - T0) / 60000, P
        else:
            B0, F0, S0, G0 = a[j], b[j], c[j], d[j]
            if touch and (S0 <= P * (1 + eps) if s > 0 else B0 >= P * (1 - eps)): return (t[j] - T0) / 60000, P
            away = B0 > P * (1 + eps) if s > 0 else S0 < P * (1 - eps)
            if follow and away and move < 0: move = t[j] + 1000.0
            if not away: move = -1.0
    return np.nan, np.nan
def coin(c, g, grid):
    """g: the coin's rows in order; grid: the decision times (ms)"""
    g = g[g.k.isin(["Q", "T"])]; g = g.assign(o=(g.k == "Q") * 1).sort_values(["t", "o"], kind="stable") if len(g) else g; q = g[g.k == "Q"].dropna(subset=["a", "c"]); R = []
    if len(q) < 10: return R
    g = g.dropna(subset=["a"]); t, k = g.t.to_numpy(float), g.o.to_numpy(np.int64); a, b, cc, d = (pd.to_numeric(g[x], errors="coerce").to_numpy(float) for x in "abcd"); isq = np.where(k == 1)[0]; qt = t[isq]; at = lambda T: isq[np.searchsorted(qt, T, side="right") - 1]
    for T0 in grid:
        if T0 < qt[0] + 1000 or T0 + 60 * MIN > t[-1]: continue
        i = at(T0); M = (a[i] + cc[i]) / 2; past = lambda m: (M / ((a[j] + cc[j]) / 2) - 1) * 1e4 if T0 - m * MIN >= qt[0] and (j := at(T0 - m * MIN)) >= 0 else np.nan; m60, m5 = past(60), past(5)
        for s in (1, -1):
            r = {"t": int(T0 // 1000), "coin": c, "side": s, "half": 1e4 * (cc[i] - a[i]) / 2 / M, "front": round((b[i] * a[i] if s > 0 else d[i] * cc[i])), "m60": s * m60, "m5": s * m5}
            for n, (f, x) in WAYS.items(): z, p = walk(t, k, a, b, cc, d, i, float(T0), s, f, USD, T0 + 60. * MIN, x); r[f"{n} min"], r[f"{n} at"] = z, 1e4 * s * (p / M - 1)
            for W in WAITS: j = at(T0 + W * MIN); r[f"out{W}"] = 1e4 * s * ((cc[j] if s > 0 else a[j]) / M - 1)
            R.append(r)
    return R
def cost(O, way, W): f = (O[f"{way} min"] <= W).to_numpy(); return f, np.where(f, 2 + O[f"{way} at"], 5 + O[f"out{W}"])
def lines(O):
    if not len(O): return None
    h = (O.t // 3600).to_numpy(); once = 5 + O.half; out = {"orders": len(O), "clock hours": int(len(np.unique(h))), "at market at once, bps": round(float(once.mean()), 2)}
    for way in WAYS:
        for W in WAITS:
            f, c = cost(O, way, W); g = pd.Series(once.to_numpy() - c).groupby(h).mean(); u = ~f
            out[f"{way} {W}"] = {"filled, of 100": round(100 * float(f.mean())), "all-in cost": round(float(c.mean()), 2), "of the filled": round(float(c[f].mean()), 2) if f.any() else None, "of the unfilled": round(float(c[u].mean()), 2) if u.any() else None, "gain": round(float((once - c).mean()), 2), "its error, by hours": round(float(g.std() / len(g) ** .5), 2) if len(g) > 2 else None}
    return out
def table(O, thrown):
    A = O[O.coin != "SOL"]
    return {"from": str(pd.to_datetime(O.t.min(), unit="s")), "last decision": str(pd.to_datetime(O.t.max(), unit="s")), "thrown away for a hole": thrown, "all": lines(A), "busy": lines(O[~O.coin.isin(QUIET)]), "quiet": lines(O[O.coin.isin(QUIET)]), "busy, with the last hour": lines(O[~O.coin.isin(QUIET) & (O.m60 > 0)]), "busy, against the last hour": lines(O[~O.coin.isin(QUIET) & (O.m60 < 0)]), "with the last hour": lines(A[A.m60 > 0]), "against the last hour": lines(A[A.m60 < 0]), "with the last 5 minutes": lines(A[A.m5 > 0]), "against the last 5 minutes": lines(A[A.m5 < 0]),
            "by coin": {c: {"orders": len(q), "half spread": round(float(q.half.mean()), 2), "in front, USD": int(q.front.median()), "at once": round(float(5 + q.half.mean()), 1)} | {f"stay {W}: filled": round(100 * float((q["stay min"] <= W).mean())) for W in WAITS} | {f"{y} {W}: cost": round(float(cost(q, y, W)[1].mean()), 1) for y in ("stay", "stay proven") for W in WAITS} for c, q in O.groupby("coin")}}
if __name__ == "__main__":
    rows, asked = [], 0
    for c, g in stitch.coins(paper.salvage, srcs=("stream", "stream2", "stream3", "stream4")).items():
        grid = np.arange(-(-g.t.min() // (5 * MIN)) * 5 * MIN, g.t.max() - 60 * MIN, 5 * MIN); r = pd.DataFrame(coin(c, g, grid)); G = np.sort(g.t[g.k == "G"].to_numpy()) / 1000; asked += len(r)
        if len(r) and len(G): i = np.searchsorted(G, r.t); r = r[(np.append(G, np.inf)[i] > r.t + 3600) & (i % 2 == 0)]      # holes are pairs of rows: from, to
        rows.append(r)
    thrown = asked - sum(map(len, rows))
    O = pd.concat(rows, ignore_index=True); D = HERE / "patient"; D.mkdir(exist_ok=True); had = [pd.read_csv(f) for f in D.glob("*.csv.gz")]
    if had: H = pd.concat(had); O = pd.concat([H[~H.t.isin(O.t.unique())], O], ignore_index=True)
    if not len(O): sys.exit(f"no order without a hole yet; thrown away: {thrown}")
    O = O.sort_values(["t", "coin", "side"])
    for y, q in O.groupby(pd.to_datetime(O.t, unit="s").dt.strftime("%Y%m%d")): q.round({k: 3 for k in q if k not in ("t", "coin", "side")}).to_csv(D / f"{y}.csv.gz", index=False)
    T = table(O, thrown); (HERE / "patient.json").write_text(json.dumps(T, indent=1) + "\n"); print({k: T[k] for k in ("from", "last decision", "thrown away for a hole")})
    for n in ("busy", "busy, with the last hour", "busy, against the last hour", "quiet", "all", "with the last hour", "against the last hour", "with the last 5 minutes", "against the last 5 minutes"):
        if T[n]: print(f"\n{n}: {T[n]['orders']} orders, {T[n]['clock hours']} clock hours, at market at once {T[n]['at market at once, bps']}"); print(pd.DataFrame({k: v for k, v in T[n].items() if isinstance(v, dict)}).T.to_string())
    print("\n" + pd.DataFrame(T["by coin"]).T.to_string())
