"""The true cost of a market order on Kraken Futures, by coin and year: the sample, then its reading.
  VENV_PYTHON sample.py fetch      -> /root/spread/sample.jsonl (outside git; resumes)        VENV_PYTHON sample.py read   -> sample.json, by_coin.csv
Written and committed before the first book of the sample was rebuilt (2026-12-24). A cost, not a strategy: no gain is computed here, 2025 and 2026 included; the middle price is not kept.
THE SAMPLE, fixed: seed 18. 12 days drawn in each of 2022 (from 1 April; the market opened on 22 March), 2023, 2024; 4 days in 2025 and 4 in 2026 (to 31 August). Hours 0, 4, 8, 12, 16, 20 UTC and four others drawn
  once. The 25 research coins, from the day each has a book. Three instants: 20 seconds (the bot's orders leave 16 to 28 seconds after the hour), 1 and 5 minutes after the hour.
THE BOOK: book.py, one page of 1,000 events each way, 60 seconds at most (checked on 510 live books: 3.63 bps against 3.61 for 250 USD, 96 of 100 within 1 bp). STRICT beside it: only the orders a later event proves alive;
  the truth is between the two (book.py, ghosts; added after the first 1,100 coin-hours showed crossed books, before any table was made, and everything fetched again).
COST A SIDE = 5 bps (Kraken Futures' taker fee today; whether it was the same in 2022 is not checked here) + the average price paid beyond the middle for 250 and 2,500 USD. Compared with the 9.5 bps charged.
READING: by year, the average over coins (each coin the same weight) and weighted by what the bot trades of each coin that year (bot_positions_from_2022.csv.gz: share of money traded, no gain read); the middle and the 95th
  of 100; at 20 s, 1 min, 5 min; hour 0 (where the daily strategies trade) beside the others; books too small to fill the order, counted, never averaged. Errors by day (days are the draws).
THE ANSWER, fixed: for a year or a coin, 9.5 IS RIGHT if the cost of 250 USD at 20 seconds, less 2 errors to more 2 errors, holds 9.5 or is under it; TOO LOW if the whole of it is above.
EXPECTED: 2022 dearer than charged (12 to 20 bps, thin coins 30 and more), 2023 about 10 to 12, 2024 about 8, 2025 and 2026 about 8 to 9 as the live bot pays.
NOT SEEN: days drawn at random are ordinary days; the bot trades more when prices move, when books are thinner: the cost of its own trades can be higher. Its own hours are the next thing to look at if 9.5 is near the edge."""
import csv, json, random, sys, time; from concurrent.futures import ThreadPoolExecutor; from pathlib import Path
import numpy as np, pandas as pd, book
OUT = Path("/root/spread/sample.jsonl"); COINS = "BTC LTC XRP BCH ETH ADA ATOM ALGO TRX DOT AVAX NEAR SUI ZEC XMR CRV AAVE INJ LDO ONDO FIL GRT TAO DOGE PEPE".split(); AT = (20, 60, 300)
def plan():
    r = random.Random(18); H = sorted([0, 4, 8, 12, 16, 20] + r.sample([h for h in range(24) if h % 4], 4)); D = {}
    for y, a, z, n in ((2022, "2022-04-01", "2022-12-31", 12), (2023, "2023-01-01", "2023-12-31", 12), (2024, "2024-01-01", "2024-12-31", 12), (2025, "2025-01-01", "2025-12-31", 4), (2026, "2026-01-01", "2026-08-31", 4)): D[y] = sorted(r.sample([str(d.date()) for d in pd.date_range(a, z)], n))
    return H, D
def fetch():
    H, D = plan(); print(H, D, flush=True); had = {tuple(json.loads(l)["k"]) for l in OUT.open()} if OUT.exists() else set(); order = [d for i in range(12) for y in D for d in D[y][i:i + 1]]     # a day of each year in turn: a partial file is balanced
    J = [(c, d, h) for d in order for h in H for c in COINS if (c, d, h) not in had]; print(len(J), "coin-hours to do", flush=True)
    def one(j):
        c, d, h = j; t0 = int(pd.Timestamp(d).timestamp() + h * 3600) * 1000; o = {"k": j}
        for s in AT:
            x, y = book.at(c, t0 + s * 1000)
            o[s] = x and {str(k): None if v is None else round(v, 3) for k, v in x.items() if k != "mid"} | {f"strict {k}": None if not y or y[k] is None else round(y[k], 3) for k in (250, 2500)}
            if s == AT[0] and x is None: o |= {a: None for a in AT}; break       # no book: not listed yet, or closed
        return o
    s = time.time()
    with ThreadPoolExecutor(24) as ex, OUT.open("a") as f:
        for i, o in enumerate(ex.map(one, J)):
            f.write(json.dumps(o) + "\n"); f.flush()
            if i % 250 == 249: print(i + 1, "of", len(J), round((time.time() - s) / 60, 1), "min", flush=True)
def read():
    R = [json.loads(l) for l in OUT.open()]; T = pd.DataFrame([{"coin": q["k"][0], "day": q["k"][1], "hour": q["k"][2], "s": s, "half": x["half"], "c250": x["250"], "c2500": x["2500"], "s250": x["strict 250"], "s2500": x["strict 2500"]} for q in R for s in AT if (x := q.get(str(s)))]); T["year"] = T.day.str[:4].astype(int); FEE = 5
    P = pd.read_csv(book.HERE.parent / "bot_positions_from_2022.csv.gz", usecols=["day", "coin", "traded"]); W = P.groupby([P.day.str[:4].astype(int), "coin"]).traded.sum().unstack(0); out = {"days read": {int(y): int(v) for y, v in T.groupby("year").day.nunique().items()}, "coins": {int(y): int(v) for y, v in T.groupby("year").coin.nunique().items()}}
    def avg(t, z, w=None):
        g = t.dropna(subset=[z]).groupby(["day", "coin"])[z].mean().unstack(); m = g.mean(); w = pd.Series(1.0, m.index) if w is None else w.reindex(m.index).fillna(0); w = w / w.sum(); dev = (g - m).mul(w, axis=1).sum(axis=1); return FEE + float((m * w).sum()), float((dev ** 2).sum() ** .5 / len(g))
    say = lambda x: f"{x[0]:.1f} ± {x[1]:.1f}"; rows = {}
    for y, t in T.groupby("year"):
        a = t[t.s == 20]; w = W.get(y); o = {f"{z} USD, {s} s": say(avg(t[t.s == s], c)) for z, c in ((250, "c250"), (2500, "c2500")) for s in AT}; o |= {"250, as the bot trades": say(avg(a, "c250", w)), "2,500, as the bot trades": say(avg(a, "c2500", w)), "250 strict": say(avg(a, "s250")), "250 strict, as the bot trades": say(avg(a, "s250", w)), "2,500 strict": say(avg(a, "s2500")), "250, hour 0": say(avg(a[a.hour == 0], "c250")), "250, other hours": say(avg(a[a.hour != 0], "c250")), "250: middle, 95 of 100": [round(FEE + float(v), 1) for v in a.c250.quantile([.5, .95])], "half the spread": round(float(a.half.mean()), 2), "too small for 250, 2,500, of 100": [round(100 * float(a[c].isna().mean()), 1) for c in ("c250", "c2500")]}
        m, e = avg(a, "c250", w); o["9.5 is"] = "TOO LOW" if m - 2 * e > 9.5 else "right or high"; rows[int(y)] = o
    out["by year, bps a side, fee included"] = rows; print(pd.DataFrame(rows).to_string()); a = T[T.s == 20]; B = pd.DataFrame({(int(y)): {c: say(avg(t, "c250")) for c, t in g.groupby("coin")} for y, g in a.groupby("year")}).reindex(COINS); B2 = pd.DataFrame({f"{int(y)}, 2,500": {c: round(FEE + float(t.c2500.mean()), 1) for c, t in g.groupby("coin")} for y, g in a.groupby("year")}).reindex(COINS); B = B.join(B2); print("\n250 USD at 20 s, then 2,500\n" + B.to_string()); B.to_csv(book.HERE / "by_coin.csv")
    out["days"] = plan()[1]; out["hours"] = plan()[0]; (book.HERE / "sample.json").write_text(json.dumps(out, indent=0) + "\n")
if __name__ == "__main__": {"fetch": fetch, "read": read}[sys.argv[1]]()
