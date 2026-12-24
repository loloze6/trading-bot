"""How often is an order waiting at the best price really filled on Kraken Futures, and what does the whole operation cost? Paper orders on the recorded stream; none is ever sent.
  STUDY_CACHE=DIR VENV_PYTHON limits/live/paper.py      -> orders.csv.gz (one row an order, added to, committed), table.json
Agreed with the study session on 2026-12-24 (fills and costs only on days after 2026-08-31; no strategy, no forecast, no price after the operation is over).
RULES, written before any figure (2026-12-24, 01:30 Paris):
- At each full hour, on each of the 25 coins, an order of 25 USD at the best price of its side, behind all the size shown there. Its side is drawn at random (`drawn`; the seed is the hour and the coin). The other side is computed too and shown apart: twice the orders, not independent.
- FILLED (`strict`, the one that counts) when trades at its price, by those who come to trade against it, have eaten the size that was in front and then its own; or when a trade goes beyond its price; or when the other side's best price reaches it.
  `kinder`: the size in front can never exceed what is shown at that price, so it also shrinks when others withdraw.
- Waits W = 1, 5, 15, 60 minutes. COST against the middle price at the hour, bps: filled: 2 (fee) + its price against the middle (it earns half the spread); not filled: at market at the end of W: 5 (fee) + the other side's best price then against the middle at the hour.
  Beside: the same order at market at the hour: 5 + half the spread. GAIN = at market at once minus waiting.
- Split: the coin's move over the hour before the order, from the middle prices recorded: `with` (a purchase after a rise), `against` (a purchase after a fall). Nothing after the wait is read.
- An order with a hole in the recording during its 60 minutes is thrown away and counted.
- Error: the orders of one hour move together, so it is measured between hours (each hour's average, one number); under 24 hours no conclusion is drawn.
- Expected: strict, 1 minute 25 to 40 of 100, an hour 80 to 90; the cost of waiting an hour within 2 bps of market at once either way; `against` filled less often at once than... not known. On finding 5 (candles: waiting costs the bot more), the row to look at is `with`: most of its trades follow the move.
Not seen: our own order's effect on the others; the delay of a real order (tens of milliseconds, or the bot's 16 to 28 seconds).
Why this can't leak: an execution measure; each order reads what came after it only to know its own fill."""
import glob, gzip, io, json, sys, zlib
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import sim
HERE, HOUR, WAITS, USD, MIN = Path(__file__).resolve().parent, 3600000, (1, 5, 15, 60), 25., 60000
def walk(T0, s, top, tr, q, lv):
    """one order. top: the book at the hour (buyers' price, size, sellers' price, size); tr: trades after (time, price, size, side); q: best prices after (time, buyers', sellers'); lv: size shown at our price (time, size). -> minutes to the fill, strict and kinder"""
    B = top[0] if s > 0 else top[2]; own = USD / B; out = []; ev = [(t, 0, p, z, w) for t, p, z, w in tr] + [(t, 1, x, y, 0) for t, x, y in q] + [(t, 2, z, 0, 0) for t, z in lv]; ev.sort(key=lambda e: (e[0], e[1]))      # same millisecond: the trade first, then the book it left
    for kind in (0, 1):
        ahead = top[1] if s > 0 else top[3]; left = own; done = np.nan
        for t, k, a, b, c in ev:
            if k == 0:
                if s * (B - a) > 1e-12 * B: done = t; break
                if abs(a - B) <= 1e-12 * B and c == -s:
                    eat = min(ahead, b); ahead -= eat; left -= b - eat
                    if left <= 1e-12: done = t; break
            elif k == 1:
                if (b <= B if s > 0 else a >= B): done = t; break
            elif kind: ahead = min(ahead, a)
        out.append((done - T0) / MIN)
    return B, *out
def hour(T0, X):
    """all the coins' orders of the hour T0; X: the rows of the stream around it"""
    R = []
    for c, g in X.groupby("coin", sort=False):
        g = g[(g.t >= T0) & (g.t <= T0 + 60 * MIN)]; H = g[(g.k == "H") & (g.t == T0)]
        if not len(H): continue
        top = H.iloc[0][["a", "b", "c", "d"]].astype(float).tolist(); M = (top[0] + top[2]) / 2; Q = g[g.k == "Q"]; tr = g[g.k == "T"]; hole = bool((g.k == "G").any()); qt = Q.t.to_numpy(); lv = g[g.k == "L"]; draw = 1 if zlib.crc32(f"{T0}{c}".encode()) % 2 else -1
        for s in (1, -1):
            z = lv[(lv.c == s) & (lv.a == (top[0] if s > 0 else top[2]))]; B, f, f2 = walk(T0, s, top, tr[["t", "a", "b", "c"]].to_numpy(float), Q[["t", "a", "c"]].to_numpy(float), z[["t", "b"]].to_numpy(float)); r = {"hour": T0, "coin": c, "side": s, "drawn": int(s == draw), "hole": int(hole), "mid": M, "half": 1e4 * (top[2] - top[0]) / 2 / M, "front": round((top[1] if s > 0 else top[3]) * B), "min": round(f, 4), "min2": round(f2, 4)}
            for W in WAITS: j = np.searchsorted(qt, T0 + W * MIN, side="right") - 1; e = (top if j < 0 else Q.iloc[j][["a", "b", "c", "d"]].astype(float).tolist()); r[f"out{W}"] = round(1e4 * s * ((e[2] if s > 0 else e[0]) / M - 1), 3)       # the other side's price at the end of the wait
            R.append(r)
    return R
def read(T0, src="stream"):
    """the rows from the hour to 61 minutes later"""
    d = []
    for h in (T0 - HOUR, T0, T0 + HOUR):
        for f in sorted(glob.glob(str(sim.CACHE.parent / src / f"{pd.to_datetime(h, unit='ms'):%Y%m%d_%H}_*.csv.gz"))):
            x = pd.read_csv(io.StringIO(salvage(f)), names=["t", "coin", "k", "a", "b", "c", "d"], low_memory=False)
            d.append(x[(x.t >= T0) & (x.t <= T0 + 61 * MIN)])
    return pd.concat(d).sort_values("t", kind="stable") if d else None
def salvage(f):
    """a file whose end is not written yet, or was cut: everything up to there"""
    out = []
    try:
        with gzip.open(f, "rt") as g:
            for l in g: out.append(l)
    except (EOFError, OSError, zlib.error): return "".join(out[:-1])
    return "".join(out)
def costs(O, W, col="min"): f = O[col] <= W; own = 1e4 * O.side * 0 - O.half; return f, np.where(f, 2 + own, 5 + O[f"out{W}"])
def table(O):
    m = O.drop_duplicates(["hour", "coin"]).set_index(["hour", "coin"]).mid; before = pd.Series([m.get((h - HOUR, c), np.nan) for h, c in zip(O.hour, O.coin)], O.index); O = O.assign(move=O.side * np.sign(O.mid / before - 1)); ok = O[O.hole == 0]
    def g(q):
        if not len(q): return None
        o = {"orders": len(q), "hours": int(q.hour.nunique()), "at market at once, bps": round(float((5 + q.half).mean()), 2)}
        for W in WAITS:
            for n, col in (("", "min"), (", kinder", "min2")):
                f, c = costs(q, W, col); d = pd.Series((5 + q.half).to_numpy() - c, q.hour.to_numpy()).groupby(level=0).mean(); o[f"{W} min{n}"] = {"filled, of 100": round(100 * float(f.mean())), "cost, bps": round(float(c.mean()), 2), "gain": round(float((5 + q.half - c).mean()), 2), "its error": round(float(d.std() / len(d) ** .5), 2) if len(d) > 2 else None}
        return o
    D = ok[ok.drawn == 1]; return {"from": str(pd.to_datetime(O.hour.min(), unit="ms")), "to": str(pd.to_datetime(O.hour.max(), unit="ms")), "thrown away for a hole": int((O.hole == 1).sum()), "drawn side": g(D), "both sides": g(ok), "with the last hour's move": g(ok[ok.move > 0]), "against it": g(ok[ok.move < 0]), "by coin, both sides": {c: {"orders": len(q), "half spread, bps": round(float(q.half.mean()), 2), "in front, USD (middle)": int(q.front.median())} | {f"filled in {W} min": round(100 * float((q["min"] <= W).mean())) for W in WAITS} | {f"gain {W} min": round(float((5 + q.half - costs(q, W)[1]).mean()), 1) for W in (15, 60)} for c, q in ok.groupby("coin")}}
if __name__ == "__main__":
    f = HERE / "orders.csv.gz"; O = pd.read_csv(f) if f.exists() else pd.DataFrame({"hour": []}); had = set(O.hour); now = int(pd.Timestamp.now("UTC").timestamp() * 1000); S = sorted({x.name[:11] for x in (sim.CACHE.parent / "stream").glob("*.csv.gz")}); new = []
    for h in S:
        T0 = int(pd.Timestamp(h[:8] + " " + h[9:11] + ":00").timestamp() * 1000)
        if T0 in had or T0 + 61.5 * MIN > now: continue
        r = pd.DataFrame([q for src in ("stream", "stream2") if (X := read(T0, src)) is not None for q in hour(T0, X)])
        if len(r): r = r.sort_values("hole", kind="stable").drop_duplicates(["coin", "side"]); new += r.to_dict("records"); print(h, "orders", len(r), "with a hole in both recorders", int(r.hole.sum()))
    if new: O = pd.concat([O, pd.DataFrame(new)]) if len(O) else pd.DataFrame(new); O.to_csv(f, index=False, float_format="%.8g")
    if len(O): t = table(O.reset_index(drop=True)); (HERE / "table.json").write_text(json.dumps(t, indent=1) + "\n"); print(json.dumps({k: v for k, v in t.items() if k != "by coin, both sides"}, indent=1)); print(pd.DataFrame(t["by coin, both sides"]).T.to_string())
