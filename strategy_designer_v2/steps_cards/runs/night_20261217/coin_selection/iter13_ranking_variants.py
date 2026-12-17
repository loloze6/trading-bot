"""Iteration 13: topic 71's three options for the ranking, tested point in time: remove it, enhance it, use it inside
the tested coins.

At every window start from 2022, on the eligible coins (365 days of record before the date):
  net_c  = S - costS_c         S: one expected Sharpe for every coin (the ranking's assumption 1), here v8's mean Sharpe
                               before costs over the eligible coins on all days before the date; costS_c: the coin's cost
                               in Sharpe units on its record, 365 days before (iteration 2)
  score  = sum(net) / sqrt(sum_ij rho_ij)   greedy, from the best net; cut where the score peaks (topic 69, step C)
Two correlations rho: "price" (the ranking as built: the coins' daily price returns, 365 days) and "v8" (enhanced: v8's
net returns on the two coins, 365 days; a pair with fewer than 120 common days gets the mean of the others).
Two pools: the pool of 28 (the ranking as used in the replay) and the tested coins (topic 71: "use it inside the tested
coins"). The cut's list held until the next review. Against the present choice, all eligible, random lists of the
cut's size (300).

Coins read: the pool (28); market prices of the same coins. Judged 2022-01 to 2026-08.
Why this cannot leak: every input (S, costS, correlations, coin factors) from the days before the review; judged after.
"""
import json
import numpy as np
import pandas as pd
import cslib as lib
import rules
import iter2_traits as it

N, G = rules.N, rules.G
R = it.R


def greedy(net, rho):
    coins = list(net.index)
    taken, best_order, scores = [], [], []
    while coins:
        def sc(c):
            s = taken + [c]
            return net[s].sum() / np.sqrt(rho.loc[s, s].values.sum())
        c = max(coins, key=sc)
        scores.append(sc(c))
        taken.append(c)
        coins.remove(c)
    k = int(np.argmax(scores)) + 1
    return taken, scores, k


def corr(X, el, d0):
    x = X[(X.index >= d0 - pd.Timedelta(days=365)) & (X.index < d0)][el]
    c = x.corr(min_periods=120)
    m = np.nanmean(c.values[~np.eye(len(el), dtype=bool)])
    return c.fillna(m).where(~np.eye(len(el), dtype=bool), 1.0)


def make(kind):
    def select(tr, el):
        d0 = tr.attrs["d0"]
        g = G[G.index < d0][el]
        S = float((g.mean() / g.std() * np.sqrt(365)).mean())
        net = S - tr.loc[el, "costS"].fillna(tr.costS.median())
        rho = corr(R if kind == "price" else N, el, d0)
        order, scores, k = greedy(net, rho)
        select.log[str(d0.date())] = {"S": round(S, 3), "order": order, "cut": k, "score_peak": round(scores[k - 1], 3)}
        return order[:k]
    select.log = {}
    return select


_traits = rules.traits


def traits_with_date(d0):
    tr = _traits(d0)
    tr.attrs["d0"] = d0
    return tr


rules.traits = traits_with_date
res = {}
for pool_name, pool in (("pool 28", lib.POOL), ("tested", lib.POOL_TESTED)):
    for kind in ("price", "v8"):
        sel = make(kind)
        s, r, p = rules.run(sel, pool=pool, draws=300)
        m = rules.report(s, r)
        name = f"ranking ({kind} correlations), {pool_name}, cut at the score's peak"
        res[name] = {"from 2022": m, "log": sel.log}
        n = np.mean([len(v) for v in p.values()])
        newin = np.mean([len([c for c in v if c in lib.NEW]) for v in p.values()])
        print(f"{name:62s} coins {n:4.1f} (new {newin:3.1f})  rule {m['rule']['sharpe']:.2f} / {m['rule']['at20']:.3f}  tested {m['tested']['sharpe']:.2f} / "
              f"{m['tested']['at20']:.3f}  all {m['all']['sharpe']:.2f} / {m['all']['at20']:.3f}  random {m['random, median']['sharpe']:.2f} / "
              f"{m['random, median']['at20']:.3f}  luck {m['luck']['sharpe']:.3f} / {m['luck']['at20']:.3f}  windows {m['windows_rule_above_tested']}", flush=True)
        last = list(sel.log.values())[-1]
        print("   last review:", last["cut"], "of", len(last["order"]), "kept; order:", last["order"])
(lib.HERE / "iter13_ranking_variants.json").write_text(json.dumps(res, indent=1, default=str))
