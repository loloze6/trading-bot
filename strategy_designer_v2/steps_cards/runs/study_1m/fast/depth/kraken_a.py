"""Step A, asked by the study session (2026-12-24): does Kraken Futures' own order book say what Binance's says? If not, rule 2 cannot be tried on Kraken's books of 2022.   VENV_PYTHON kraken_a.py fetch | read -> kraken_a.json
WHAT. 60 days drawn at random in 2023-02..2024-12 (seed 29), two moments a day 12 hours apart (hour drawn), every coin of the study both books have. Kraken's book rebuilt at H - 1 minute (window 60 min, 20 pages each way: the only window that passed kraken_tool.py, 0.83
  with the live books), imbalance of the money within 1 % of the price. Binance's: the hour (H - 61, H - 1 min], averaged as rule 2 reads it, and its last row alone.
  Habit taken out alike on both sides: each coin's average over the drawn moments of the same half-year. Then the average of the coins (8 at least), as rule 2.
MARK, written before any book is fetched: link of the two coins' averages, Kraken's single book against Binance's hour, over the ~120 moments: 0.5 OR MORE: go to (B), after telling the study session its time and its odds. UNDER 0.5: stop: another book, another rule.
  The mark is on the link found, its likely range (days redrawn, 5 to 95 of 100) beside it. The two moments of a day averaged, each year, the coins one by one: shown, decide nothing.
EXPECTED: 0.2 to 0.4: arbitrage ties the prices of the two places, not who waits in their books. I expect a stop, 2 chances in 3.
CAN'T LEAK: no price move and no gain is read or computed; nothing after 2024-12-31 (asserted)."""
import json, sys; from concurrent.futures import ThreadPoolExecutor, as_completed; from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent / "spread"), str(HERE)]; import book, measure as M; from kraken_tool import imb, WIN
F = Path("/root/depth/kraken_a.jsonl")
def binance():
    I = {k: {} for k in ("mean", "last")}
    for c in M.COINS: b = pd.read_pickle(M.D / f"book_{c}.pkl"); [I[k].__setitem__(c, ((b[k][-1] - b[k][1]) / (b[k][-1] + b[k][1])).where(b["n"].squeeze() >= 30)) for k in I]
    return {k: pd.DataFrame(v) for k, v in I.items()}
def moments(): r = np.random.default_rng(29); d = np.sort(r.choice(pd.date_range("2023-02-01", "2024-12-31"), 60, replace=False)); h = r.integers(1, 12, 60); return [pd.Timestamp(x) + pd.Timedelta(hours=int(q) + e) for x, q in zip(d, h) for e in (0, 12)]
def fetch():
    B = binance()["mean"]; T = moments(); assert max(T) < pd.Timestamp("2025-01-01"); have = {(q["c"], q["H"]) for q in map(json.loads, F.open())} if F.exists() else set(); W = [(c, H) for H in T for c in M.COINS if H in B.index and np.isfinite(B.at[H, c]) and (c, str(H)) not in have]; print(len(W), "books to rebuild", flush=True); sp, pg = WIN["60 min"]
    def one(w):
        c, H = w; t = int((H - pd.Timedelta("1min")).timestamp() * 1000)
        try: return {"c": c, "H": str(H), "x": imb(*book.rebuild(book.events(c, t, 1, pg, sp), book.events(c, t, -1, pg, sp), t))}
        except RuntimeError: return {"c": c, "H": str(H), "error": 1}
    with ThreadPoolExecutor(20) as ex, F.open("a") as f:
        for i, q in enumerate(as_completed([ex.submit(one, w) for w in W])):
            r = q.result(); f.write(json.dumps(r) + "\n"); f.flush()
            if i % 100 == 0: print(i, pd.Timestamp.now("UTC").strftime("%H:%M"), flush=True)
def read():
    Q = [json.loads(l) for l in F.open()]; K = pd.DataFrame([{"H": pd.Timestamp(q["H"]), "c": q["c"], "k": q["x"][0]} for q in Q if q.get("x")]).pivot(index="H", columns="c", values="k"); B = {k: v.reindex(index=K.index, columns=K.columns) for k, v in binance().items()}; ok = K.notna() & B["mean"].notna() & B["last"].notna(); half = K.index.year * 10 + (K.index.month > 6)
    X = {n: v.where(ok) for n, v in {"k": K, **B}.items()}; X = {n: v - v.groupby(half).transform("mean") for n, v in X.items()}; m = pd.DataFrame({n: v.mean(axis=1) for n, v in X.items()})[ok.sum(axis=1) >= 8]; c = lambda d, a="k", b="mean": round(float(d[a].corr(d[b])), 2)
    day = m.index.normalize(); u = day.unique(); G = {d: g for d, g in m.groupby(day)}; r = np.random.default_rng(0); bo = [pd.concat([G[d] for d in r.choice(u, len(u))]).corr().loc["k", "mean"] for _ in range(1000)]; one = pd.DataFrame({n: v.stack() for n, v in X.items()}); L = c(m)
    o = {"books": int(ok.sum().sum()), "not rebuilt": sum(not q.get("x") for q in Q), "moments": len(m), "LINK, coins averaged": L, "range 5 to 95 of 100": [round(float(np.percentile(bo, p)), 2) for p in (5, 95)], "verdict": "0.5 reached: (B)" if L >= .5 else "under 0.5: stop", "against Binance's row of the same minute": c(m, "k", "last"), "two moments of the day averaged": c(m.groupby(day).mean()), "2023": c(m[m.index.year == 2023]), "2024": c(m[m.index.year == 2024]), "coins one by one": c(one), "size of the swings, Kraken and Binance": [round(float(m[n].std()), 3) for n in ("k", "mean")], "Binance's own row against its hour": c(m, "last", "mean"), "by coin": {q: round(float(X["k"][q].corr(X["mean"][q])), 2) for q in K}}
    (HERE / "kraken_a.json").write_text(json.dumps(o, indent=0) + "\n"); print(json.dumps(o, indent=0))
if __name__ == "__main__": {"fetch": fetch, "read": read}[sys.argv[1]]()
