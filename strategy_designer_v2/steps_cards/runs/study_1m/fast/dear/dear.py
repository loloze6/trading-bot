"""Direction 24, dear: would the bot earn more by leaving out, or lightening, the coins that cost the most to trade?
  VENV_PYTHON dear.py fetch -> /root/dear/quarters.jsonl (outside git, resumes)      STUDY_CACHE=DIR VENV_PYTHON dear.py read -> dear.json, cost_by_quarter.csv
Written and committed before the first book of its draw and before any result (2026-12-24). A rule on coins of the replay, not a portfolio; applied by nobody.
THE COST THE RULE SEES: that of the quarter BEFORE, by coin. Its own draw (seed 24): 12 days a quarter, 2 hours a day drawn at random, the same for the 25 coins, from 2022-04-01 (the market opened on 22 March) to 2026-06-30;
  order books of Kraken Futures rebuilt 20 seconds after the hour (../spread/book.py), 5 bps fee + average price paid beyond the middle for 250 USD. A coin with fewer than 8 books in the quarter before has no measure.
THE TWO VARIANTS, the brief's (BRIEFS.md, direction 24), nothing searched:
  (a) out: a coin whose cost of the quarter before is over 1.5 times the middle coin's (of the measured ones) is left out for the quarter, its money shared equally among the day's other coins;
  (b) lighter: each coin's share x middle cost / its cost, kept between half and twice, then the day's shares brought back to the same total.
  A coin without a measure keeps a share of 1. So the bot is unchanged until 2022-06-30. The first day of a quarter pays for the change: |new share - old share| x position held, at the coin's cost.
JUDGED on the replay without hindsight (../bot_positions_from_2022.csv.gz) with each coin's and YEAR's own cost, 250 USD (../../cost_by_year.py: another draw than the rule's, so the noise of one does not flatter the other), 82 % of
  the trades sent, funding in. Sharpe, which does not depend on size.
MARK: 2022-24: Sharpe at least 0.1 above the bot's, and not lower in more than one of the 3 years. 2025-26 is already known for the bot: shown, decides nothing.
IS IT THE COST? The same shares dealt to the coins by a random order of names (one order kept over all quarters, 1,000 times): the rule must beat 95 of 100, or it is only "other coins".
BESIDE, deciding nothing: orders of 2,500 USD in rule and bill; the coins left out; what the dear coins earned before costs a dollar traded, against the others, 2022-24.
EXPECTED: neither passes. The dear coins are few and their cost is a small part of what a daily trade brings (37.8 bps a dollar); (a) between -0.05 and +0.05, (b) 0 to +0.05.
Why this can't leak: a quarter's share uses only books of the quarter before, ended before its first day. The yearly cost used for the bill is charged after the fact and is seen by no rule."""
import json, random, sys, time; from concurrent.futures import ThreadPoolExecutor; from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parents[1]), str(HERE.parent), str(HERE.parent / "spread")]; import book
RAW = Path("/root/dear/quarters.jsonl"); COINS = "BTC LTC XRP BCH ETH ADA ATOM ALGO TRX DOT AVAX NEAR SUI ZEC XMR CRV AAVE INJ LDO ONDO FIL GRT TAO DOGE PEPE".split(); Q = pd.period_range("2022Q2", "2026Q2", freq="Q")
def plan():
    r = random.Random(24); D = {q: [(str(d.date()), h) for d in sorted(r.sample(list(pd.date_range(q.start_time, q.end_time.normalize())), 12)) for h in sorted(r.sample(range(24), 2))] for q in Q}
    return [(c, *D[q][i]) for i in range(24) for q in Q for c in COINS]
def fetch():
    had = {tuple(json.loads(l)["k"]) for l in RAW.open()} if RAW.exists() else set(); J = [j for j in plan() if j not in had]; print(len(J), "to do", flush=True); s = time.time()
    def one(j):
        T = int(pd.Timestamp(j[1]).timestamp() + j[2] * 3600 + 20) * 1000
        try: x = book.costs(*book.rebuild(book.events(j[0], T, 1), book.events(j[0], T, -1), T))
        except RuntimeError: x = "not served"
        return {"k": j, "x": x if x is None or isinstance(x, str) else {str(z): x[z] and round(x[z], 3) for z in (250, 2500)}}
    with ThreadPoolExecutor(20) as ex, RAW.open("a") as f:
        for i, o in enumerate(ex.map(one, J)):
            f.write(json.dumps(o) + "\n"); f.flush()
            if i % 500 == 499: print(i + 1, round((time.time() - s) / 60, 1), "min", flush=True)
def shares(C, way):
    """C: cost, quarter x coin. -> share of the NEXT quarter by coin (1 = as today), before the day's total is brought back"""
    m = C.median(axis=1); r = C.div(m, axis=0); w = (~(r > 1.5)).astype(float) if way == "out" else (1 / r).clip(.5, 2).fillna(1.); w.index = w.index + 1; return w
def read():
    import cost_by_year as cy; T, x = cy.T, cy.x; R = [json.loads(l) for l in RAW.open()]; lost = sum(q["x"] == "not served" for q in R); B = pd.DataFrame([{"coin": q["k"][0], "q": pd.Period(q["k"][1], "Q"), **{z: 5 + q["x"][z] for z in ("250", "2500") if q["x"][z] is not None}} for q in R if isinstance(q["x"], dict)])
    C = {z: B.groupby(["q", "coin"])[z].agg(["mean", "size"]).pipe(lambda g: g["mean"].where(g["size"] >= 8)).unstack()[COINS] for z in ("250", "2500")}; C["250"].round(1).to_csv(HERE / "cost_by_quarter.csv")
    y = x.assign(f=cy.f); P = lambda c: y.assign(net=y.gross - y.traded * c * 1e-4 * T.SENT - y.held * y.f, bill=c).groupby(["day", "coin"]).agg(net=("net", "sum"), held=("held", "sum"), c=("bill", "first"))
    G = {"250": P(cy.own(cy.small)), "2500": P(cy.own(cy.large))}; N = {z: g.net.unstack()[COINS] for z, g in G.items()}; H = {z: (g.held.abs() * g.c * 1e-4 * T.SENT).unstack()[COINS] for z, g in G.items()}; days = N["250"].index; dq = days.to_period("Q")
    def book_of(w, z):
        W = np.ones((len(days), len(COINS))) if w is None else w.reindex(index=dq.unique(), columns=COINS).fillna(1.).reindex(dq).to_numpy().copy(); n = N[z].to_numpy(); W[np.isnan(n)] = np.nan; W = W / np.nanmean(W, axis=1, keepdims=True); d = np.nanmean(W * n, axis=1); first = np.flatnonzero(np.r_[False, dq[1:] != dq[:-1]])
        if w is not None:
            for i in first: d[i] -= np.nansum(np.abs(np.nan_to_num(W[i], nan=1) - np.nan_to_num(W[i - 1], nan=1)) * np.nan_to_num(H[z].to_numpy()[i])) / np.isfinite(n[i]).sum()
        return pd.Series(d, days)
    sh = lambda d: float(d.mean() / d.std() * 365 ** .5); L = lambda d: {"2022-24": sh(d[:"2024"]), **{str(k): sh(d[str(k)]) for k in range(2022, 2027)}, "2025-26": sh(d["2025":])}; ref = pd.Series(dtype=float); assert (book_of(None, "250") - cy.book(cy.own(cy.small))).abs().max() < 1e-9
    out = {"books": len(R), "not served": lost, "quarters": [str(C["250"].index[0]), str(C["250"].index[-1])]}; rows = {}; rng = np.random.default_rng(24)
    for z in ("250", "2500"):
        b = L(book_of(None, z)); rows[f"{z}: the bot"] = b
        for way in ("out", "lighter"):
            w = shares(C[z], way); r = L(book_of(w, z)); rows[f"{z}: {way}"] = r; o = {"gain 2022-24": round(r["2022-24"] - b["2022-24"], 3), "years lower of 3": sum(r[k] < b[k] for k in ("2022", "2023", "2024")), "gain 2025-26, shown only": round(r["2025-26"] - b["2025-26"], 3)}
            g = []
            for _ in range(1000): p = rng.permutation(COINS); v = shares(C[z][list(p)].set_axis(COINS, axis=1), way); g.append(sh(book_of(v, z)[:"2024"]) - b["2022-24"])
            o |= {"names dealt at random: middle, 95 of 100": [round(float(v), 3) for v in np.quantile(g, [.5, .95])], "beats, of 100": round(100 * float(np.mean(np.array(g) < o["gain 2022-24"])), 1)}; o["PASSES"] = o["gain 2022-24"] >= .1 and o["years lower of 3"] <= 1 and o["beats, of 100"] >= 95; out[f"{z}: {way}"] = o
            if way == "out": out[f"{z}: left out"] = {str(q): [c for c in COINS if w.loc[q, c] == 0] for q in w.index}
    print(pd.DataFrame(rows).T.round(2).to_string()); out["sharpe"] = {k: {a: round(v, 2) for a, v in r.items()} for k, r in rows.items()}
    w = shares(C["250"], "out"); a = x[(x.day < "2025") & (x.day >= "2022-07-01")]; s = w.stack().reindex(pd.MultiIndex.from_arrays([a.day.dt.to_period("Q"), a.coin])).fillna(1).to_numpy(); out["before costs, bps a dollar traded, 2022-07 to 2024: dear coins, others"] = [round(1e4 * float(a.gross[s == v].sum() / a.traded[s == v].sum()), 1) if (s == v).any() else None for v in (0, 1)]
    for k, v in out.items():
        if k != "sharpe": print(k, v)
    (HERE / "dear.json").write_text(json.dumps(out, indent=0) + "\n")
if __name__ == "__main__": {"fetch": fetch, "read": read}[sys.argv[1]]()
