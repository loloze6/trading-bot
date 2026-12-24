"""In how many seconds is the money back after a large trade, on Kraken Futures? Reads refill.py's records.   VENV_PYTHON refill_read.py   -> refill.json, refill.md      ONLY COSTS ARE READ (days after 2026-08-31).
RULES, written before the recording began (2026-12-24, about 06:45 Paris; only a trial of 100 seconds, 10 trades, had been looked at, to see that the program works):
- EXTRA COST at a moment after the trade = the distance paid on the eaten side by an order of 250, 1,000 or 5,000 USD, less the same distance before the trade, less the same difference in the control moments
  of that coin (what a book does by itself). Each from its own moment's middle price: the price's own move is not in it.
- Averaged coin by coin, then each coin the same weight; coins with 10 trades or more. The error = between coins.
- HALF BACK, BACK = the first moment where the extra cost for 5,000 USD is under half, under a tenth, of the one at 0.1 s, and stays so at the next moment. No answer if the extra cost at 0.1 s is under 2 errors.
- THE OLD PRICE: the share of trades where at least half the money is again at the old prices or better, beside the control. If the cost is back but the old price is not, the price itself has moved: waiting then
  spares the emptied book, not the move, and cutting the order does not win that part back.
- Three sizes of trade: 1,000 to 5,000 USD, 5,000 to 25,000, more. ALONE = no other large trade of the same coin in the 60 s before.
- Expected: half back in 1 s, back in 5 to 10 s for large coins, 20 s or more for the thin ones; the old price not back in more than half the cases after trades over 25,000 USD.
- One day of holidays, thinner than usual. A trade here is anyone's: those who trade large choose moments when the book is full, so an order sent at a fixed time may find it emptier."""
import json
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; OFF = [0.1, 0.5, 1, 2, 5, 10, 20, 30, 60]; SIZES = [250, 1000, 5000]; r2 = lambda x: None if x is None or np.isnan(x) else round(float(x), 2)
def main():
    A = [json.loads(l) for l in (Path.home() / "refill_events.jsonl").open()]; R = [r for r in A if "kind" in r]; f = lambda x: np.array([[np.nan if v is None else v for v in (y or [None] * 3)] for y in x], float)
    X = np.stack([f(r["c"]) - f([r["before"]]) for r in R]); M = np.array([[np.nan if v is None else v for v in r["m"]] for r in R], float); D = pd.DataFrame([{k: r[k] for k in ("coin", "at", "kind", "usd")} for r in R])
    ctl = (D.kind == "control").to_numpy(); D["prev"] = D[~ctl].sort_values("at").groupby("coin")["at"].diff(); base = {c: np.nanmean(X[ctl & (D.coin == c)], 0) for c in D.coin.unique() if (ctl & (D.coin == c)).sum() >= 10}
    def table(m):
        C = {c: np.nanmean(X[m & (D.coin == c)], 0) - base[c] for c in base if (m & (D.coin == c)).sum() >= 10}
        if len(C) < 2: return {"trades": int(m.sum()), "coins": len(C)}
        Z = np.stack(list(C.values())); a, e = Z.mean(0), Z.std(0, ddof=1) / len(Z) ** .5; x = a[:, 2]; ok = x[0] > 2 * e[0, 2]; first = lambda q: next((OFF[i] for i in range(len(OFF)) if (x[i:i + 2] < q * x[0]).all()), "over 60") if ok else "no answer"
        old = lambda s: [r2(v) for v in np.nanmean([np.where(np.isnan(M[s & (D.coin == c)]), np.nan, M[s & (D.coin == c)] >= .5).mean(0) for c in C], 0)]
        return {"trades": int(m.sum()), "coins": len(C), "half back, s": first(.5), "back, s": first(.1), "seconds": OFF, **{f"extra cost {s} USD, bps": [r2(v) for v in a[:, i]] for i, s in enumerate(SIZES)}, "error, 5000 USD": [r2(v) for v in e[:, 2]], "old price back, share": old(m), "old price back, control": old(ctl), "by coin, 5000 USD at 0.1, 1, 5, 20 s": {c: [r2(v[i, 2]) for i in (0, 2, 4, 6)] for c, v in C.items()}}
    t = ~ctl; u = D.usd; o = {"hours": r2((D["at"].max() - D["at"].min()) / 3600), "breaks of the feed": sum("broke" in r for r in A), "all": table(t), "1,000 to 5,000 USD": table(t & (u < 5000)), "5,000 to 25,000": table(t & (u >= 5000) & (u < 25000)), "over 25,000": table(t & (u >= 25000)), "alone": table(t & ~(D.prev < 60))}
    (HERE / "refill.json").write_text(json.dumps(o, indent=1) + "\n"); k = lambda v: "" if v is None else str(v); L = [f"# Seconds until the money is back after a large trade ({o['hours']} hours, {o['breaks of the feed']} breaks)\n", "| trades | n | coins | half back, s | back, s | extra cost for 5,000 USD at " + ", ".join(map(str, OFF)) + " s, bps | old price back (control) at 1, 5, 20, 60 s |", "|---|---|---|---|---|---|---|"]
    for n, v in o.items():
        if isinstance(v, dict): q, w = v.get("old price back, share"), v.get("old price back, control"); L.append(f"| {n} | {v['trades']} | {v['coins']} | {k(v.get('half back, s'))} | {k(v.get('back, s'))} | {', '.join(map(k, v.get('extra cost 5000 USD, bps', [])))} | {', '.join(f'{q[i]} ({w[i]})' for i in (2, 4, 6, 8)) if q else ''} |")
    (HERE / "refill.md").write_text("\n".join(L) + "\n"); print("\n".join(L)); print(o["all"].get("by coin, 5000 USD at 0.1, 1, 5, 20 s"))
if __name__ == "__main__": main()
