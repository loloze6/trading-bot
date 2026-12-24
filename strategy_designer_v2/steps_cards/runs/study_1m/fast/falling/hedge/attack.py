"""Attack on the one variant that met its three conditions: the bot less the basket (hedge.py). Written and committed before it is run (2026-12-24). No new variant; nothing here may replace the rule.   VENV_PYTHON -W ignore attack.py
KNOWN: 2022-24 Sharpe 2.32 to 2.70, falling months 0.70 to 2.93 a month, rising 10.36 to 6.63, all months +0.09 +/- 0.62; to 2021 the same hedge took the Sharpe from 2.99 to 2.63. Doing better than bare when coins fall is
half given: the hedge sells what falls. The real question is whether the book is BETTER, or only different.
1 MISSING DAYS: the 18 days without a line in the bot's file are put back, the book at 0 and the hedge at its real gain. The three conditions must still hold.
2 AT AN EQUAL WORST FALL of 20 %: gain a day of the bare and the hedged book, 2022-24 and before. BETTER only if higher in both.
3 IS THE SHARPE'S LEAD MORE THAN LUCK: blocks of 20 days drawn again (2,000 draws, the same days for both books): share of the draws in which the hedged book is not better. More than luck if under 5 of 100, over 2022-24 and over
  all years together.
4 BY YEAR: Sharpe of both, and the hedge's own account.
5 WITHOUT the 3 falling months that helped it most: the lead in falling months still at 2.5 errors?
6 CAN IT BE HAD: share of the hedge's money on coins outside the bot's 25; a hedge on the coins of that list which Kraken's file of funding covers that day is only counted, not tested.
READING: a hedge worth having must hold 1, 2 and 3. If only 1 holds, it moves gain from rising to falling months at no gain, and it is said so.
EXPECTED: 1 holds; 2 fails before 2022; 3 fails."""
import json
import numpy as np, pandas as pd, hedge as H
from hedge import fast, NEW, LAST, HERE
C, M = H.prices(); b = H.books()["the bot"]; h, u = H.hedge(b, C, M, "basket"); own = h.gain - h.cost - h.fund; k = .20 / (float(b[NEW:].std()) * 365 ** .5); full = pd.date_range(h.index[0], LAST); A = (b.reindex(full).fillna(0) + own.reindex(full).fillna(0)) * k; B0 = b.reindex(full).fillna(0) * k; K = H.month_kinds(C, M).move; O = {}
se = lambda x: float(x.std() / len(x) ** .5); mo = lambda x: x.resample("MS").sum(); fall = lambda x: x[(K < 0).reindex(x.index)]
a, z = mo(A[NEW:]), mo(B0[NEW:]); f, g = fall(a), fall(a - z); O["1 missing days put back, 2022-24"] = {"falling months": [round(100 * f.mean(), 2), round(100 * se(f), 2)], "beside bare": [round(100 * g.mean(), 2), round(100 * se(g), 2)], "all months, beside bare": [round(100 * (a - z).mean(), 2), round(100 * se(a - z), 2)], "sharpe": [fast.sh(B0[NEW:]), fast.sh(A[NEW:])]}; q = O["1 missing days put back, 2022-24"]; q["HOLDS"] = bool(f.mean() >= 2.5 * se(f) and g.mean() >= 2.5 * se(g) and q["sharpe"][1] >= q["sharpe"][0])
E = {"2022-24": (NEW, LAST), "before": (str(full[0].date()), "2021-12-31")}; day = lambda x: fast.distance(x)["a day at a 20 % fall, %"]; O["2 a day at a 20 % worst fall, %: bare, hedged"] = {e: [day(B0[s:t]), day(A[s:t])] for e, (s, t) in E.items()}; O["2 HOLDS"] = bool(all(y > x for x, y in O["2 a day at a 20 % worst fall, %: bare, hedged"].values()))
def luck(x, y):
    x, y = x.to_numpy(), y.to_numpy(); n = len(x) // 20; g = np.random.default_rng(0); X, Y = x[:n * 20].reshape(n, 20), y[:n * 20].reshape(n, 20); i = g.integers(0, n, (2000, n)); s = lambda v: v.mean((1, 2)) / v.std((1, 2)) * 365 ** .5; d = s(Y[i]) - s(X[i]); return {"lead": round(fast.sh(pd.Series(y)) - fast.sh(pd.Series(x)), 2), "error": round(float(d.std()), 2), "not better, of 100 draws": round(100 * float((d <= 0).mean()), 1)}
O["3 the lead in Sharpe"] = {"2022-24": luck(B0[NEW:], A[NEW:]), "before": luck(B0[:"2021-12-31"], A[:"2021-12-31"]), "all years": luck(B0, A)}; O["3 HOLDS"] = bool(all(O["3 the lead in Sharpe"][e]["not better, of 100 draws"] < 5 for e in ("2022-24", "all years")))
O["4 by year: bare, hedged, the hedge alone % of the account"] = {int(y): [fast.sh(B0[str(y)]), fast.sh(A[str(y)]), round(100 * k * float(own[str(y)].sum()), 1)] for y in range(2019, 2025)}
w = g.drop(g.nlargest(3).index); O["5 without its 3 best falling months, beside bare"] = [round(100 * w.mean(), 2), round(100 * se(w), 2), "still 2.5 errors" if w.mean() >= 2.5 * se(w) else "under 2.5 errors"]
S = H.lists(C, M, "basket")[NEW:]; ours = [c for c in S if c in fast.COINS]; U = fast.cs.funding(S.index, list(S.columns)); O["6 share of the hedge's money, of 100: on the bot's 25 coins, on coins with a funding rate that day"] = [round(100 * float(S[ours].sum(axis=1).mean())), round(100 * float(S.where(U.notna().to_numpy(), 0).sum(axis=1).mean()))]
(HERE / "tables/attack.json").write_text(json.dumps(O, indent=1) + "\n"); [print(x, v) for x, v in O.items()]
