"""Finding 42, part 1: the costs, on a sample of 60 coin-hours, from Kraken Futures' public order events (no key), with the checker's own book.
  CACHE=DIR VENV_PYTHON spread_check.py [read]    -> spread_check.json     (CACHE/by_coin.csv: the study's fast/spread/by_coin.csv; needs rebuild_traded.py for what the bot trades)
Drawn before any answer (seed 42): 12 a year 2022 to 2026, the coin with a chance equal to its share of the money the bot trades that year, a day (from 2022-04-01, to 2026-08-31) and an hour at random; 20 seconds after it.
The book: every order placed or changed in the 3 minutes before (newest first, 25,000 events at most) and not ended, and every order whose next event in the half minute after shows it was there; of two that cross, the older is dead.
(First written with 10 minutes and one minute: the run stalled and was stopped before any figure was seen.)
Cost = 5 bps + the average price beyond the middle for 250 and 2,500 USD, both sides averaged. HOLDS if the mean difference with the study's coin-year figure is within 2 errors.
Why this can't leak: it measures a cost at a past moment; no gain is computed."""
import json, os, random, sys; from concurrent.futures import ThreadPoolExecutor; from pathlib import Path
import numpy as np, pandas as pd
from candle_check import get
C = Path(os.environ["CACHE"]); B = pd.read_csv(C / "by_coin.csv", index_col=0); num = lambda s: pd.to_numeric(s.astype(str).str.split("±").str[0], errors="coerce")
def events(c, a, b, way):
    out, tok = [], None
    for _ in range(25):
        r = get(f"https://futures.kraken.com/api/history/v3/market/PF_{'XBT' if c == 'BTC' else c}USD/orders?since={a}&before={b}&sort={way}&count=1000" + (f"&continuationToken={tok}" if tok else "")); out += r["elements"]; tok = r.get("continuationToken")
        if not tok: return out, True
    return out, False
def book(c, T):
    back, full = events(c, T - 180000, T + 1, "desc"); fwd, _ = events(c, T + 1, T + 30000, "asc"); live = {}
    for e in back[::-1]:
        k, v = next(iter(e["event"].items()))
        if k == "OrderPlaced": o = v["order"]
        elif k == "OrderUpdated": o = v["newOrder"]
        elif k == "OrderCancelled": live.pop(v["order"]["uid"], None); continue
        else: continue
        if o["orderType"] == "IoC" or float(o["quantity"]) <= 0: live.pop(o["uid"], None)
        else: live[o["uid"]] = o
    seen = set()
    for e in fwd:
        k, v = next(iter(e["event"].items())); o = v.get("oldOrder") or v.get("order")
        if k not in ("OrderUpdated", "OrderCancelled", "OrderPlaced") or o["uid"] in seen: continue
        seen.add(o["uid"])
        if k != "OrderPlaced" and o["lastUpdateTimestamp"] <= T and float(o["quantity"]) > 0: live[o["uid"]] = o
    s = {d: sorted(([float(o["limitPrice"]), float(o["quantity"]), o["lastUpdateTimestamp"]] for o in live.values() if o["direction"] == d), key=lambda z: -z[0] if d == "Buy" else z[0]) for d in ("Buy", "Sell")}; b, a = s["Buy"], s["Sell"]; dead = 0
    while b and a and b[0][0] >= a[0][0]: (b if b[0][2] < a[0][2] else a).pop(0); dead += 1
    if not b or not a: return None
    m = (b[0][0] + a[0][0]) / 2; r = {"spread": (a[0][0] - b[0][0]) / m * 1e4, "dead": dead, "whole": full, "mid": m}
    for z in (250, 2500):
        cost = []
        for side, g in ((b, -1), (a, 1)):
            need, paid, got = z, 0., 0.
            for p, q, _ in side:
                t = min(need, p * q); paid += t; got += t / p; need -= t
                if need <= 1e-9: break
            cost.append(g * (paid / got / m - 1) * 1e4 if need <= 1e-9 else np.nan)
        r[z] = 5 + float(np.mean(cost))
    return r
def one(j):
    c, T = j; f = C / "sp" / f"{c}_{T}.json"; f.parent.mkdir(exist_ok=True)
    if f.exists(): return c, T, json.loads(f.read_text())
    try: r = book(c, T)
    except RuntimeError: return c, T, None            # Kraken's server does not answer for that minute: counted, not replaced
    k = get(f"https://futures.kraken.com/api/charts/v1/mark/PF_{'XBT' if c == 'BTC' else c}USD/1m?from={T // 60000 * 60}&to={T // 60000 * 60 + 59}")["candles"]
    if r and k: r["mark off the middle"] = (float(k[0]["open"]) / r["mid"] - 1) * 1e4
    r = {str(k): v for k, v in r.items()} if r else r; f.write_text(json.dumps(r)); return c, T, r
if __name__ == "__main__":
    x = pd.read_pickle(C / "keep.pkl")[1]; t = x.turn.groupby([x.index.get_level_values("day").year, x.index.get_level_values("coin").str[:-3]]).sum(); rnd = random.Random(42); J = []
    for y in range(2022, 2027):
        w = t[y][[c for c in t[y].index if num(B[str(y)]).get(c, np.nan) > 0]]; D = [str(d.date()) for d in pd.date_range("2022-04-01" if y == 2022 else f"{y}-01-01", "2026-08-31" if y == 2026 else f"{y}-12-31")]
        for _ in range(12): J.append((rnd.choices(list(w.index), list(w))[0], int(pd.Timestamp(rnd.choice(D)).timestamp() + 3600 * rnd.randrange(24) + 20) * 1000))
    if "read" in sys.argv: R = [one(j) if (C / "sp" / f"{j[0]}_{j[1]}.json").exists() else (*j, None) for j in J]      # what the server never gave: counted, not replaced
    else:
        with ThreadPoolExecutor(6) as ex: R = list(ex.map(one, J))
    rows = [dict(coin=c, at=str(pd.Timestamp(T, unit="ms")), year=pd.Timestamp(T, unit="ms").year, **({str(k): v for k, v in r.items()} if r else {})) for c, T, r in R]; d = pd.DataFrame(rows)
    for z, col in ((250, "{}"), (2500, "{}, 2,500")): d[f"study {z}"] = [num(B[col.format(y)])[c] for c, y in zip(d.coin, d.year)]
    out = {"moments": len(d), "without a book": int(d["250"].isna().sum()), "book read whole over 3 minutes": int(d.whole.fillna(False).sum())}
    for z in ("250", "2500"):
        g = d[d[z].notna()]; e = g[z] - g[f"study {z}"]; out[z + " USD"] = {"filled": len(g), "mine, study's": [round(float(g[z].mean()), 2), round(float(g[f"study {z}"].mean()), 2)], "difference, error": [round(float(e.mean()), 2), round(float(e.std() / len(e) ** .5), 2)], "middle": [round(float(g[z].median()), 2), round(float(g[f"study {z}"].median()), 2)], "by year: mine, study's, n": {int(y): [round(float(h[z].mean()), 1), round(float(h[f"study {z}"].mean()), 1), len(h)] for y, h in g.groupby("year")}}
    k = d["mark off the middle"].abs(); out["mark's distance from the middle of the book, bps: middle case by year"] = {int(y): round(float(v.median()), 1) for y, v in k.groupby(d.year)}; print(json.dumps(out, indent=1)); print(d.drop(columns=["mid"]).round(2).to_string()); d.drop(columns=["mid"]).round(2).to_csv(C / "spread_check.csv"); Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=1) + "\n")
