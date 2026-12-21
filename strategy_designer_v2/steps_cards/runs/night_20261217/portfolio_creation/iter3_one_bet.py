"""Iteration 3: the timeline (brief order against random orders) and "one bet" by complete-linkage clustering.

  /home/user/venv/bin/python runs/night_20261217/portfolio_creation/iter3_one_bet.py

Why this cannot leak: every rule input (boxes, box t, pair correlations, the clustering, a book's Sharpe) is read on
windows 1-18 only (frame.py); the kind and step 5's answer on the common record are whole-record verdicts, alike for
all. The portfolios are judged on windows 19-32 (and shown on the whole period).
"""
import json, sys
from pathlib import Path
import numpy as np
from scipy.cluster.hierarchy import linkage, fcluster
from scipy.spatial.distance import squareform
sys.path.insert(0, str(Path(__file__).resolve().parent))
import frame as F  # noqa: E402
import combine as cb  # noqa: E402

W1 = F.W_FIRST
PAY = F.pool(("paying",))


def greedy(adm, boxes, windows=W1):
    chosen = []
    for k in adm:
        if not any((sh := set(boxes[o]) & set(boxes[k])) and F.related(o, k, {p for p, _ in sh}, windows) for o in chosen):
            chosen.append(k)
    w, _ = cb.rule5({k: boxes[k] for k in chosen}); return w


def distance(adm, boxes, windows=W1):
    n = len(adm); D = np.ones((n, n)); np.fill_diagonal(D, 0)
    for i in range(n):
        for j in range(i + 1, n):
            sh = set(boxes[adm[i]]) & set(boxes[adm[j]])
            if sh:
                m, c = F.corr_days(adm[i], adm[j], {p for p, _ in sh}, windows)
                if m >= cb.MIN_DAYS and c == c:
                    D[i, j] = D[j, i] = 1 - c
    return D


def clusters(adm, D, method="complete", cut=1 - cb.RELATED):
    lab = fcluster(linkage(squareform(D, checks=False), method), cut + 1e-12, "distance")
    G = {}
    for k, l in zip(adm, lab):
        G.setdefault(l, []).append(k)
    return list(G.values())


def sharpe1(k):
    d = F.part(F.portfolio({k: 1.0}), "first"); return cb.sharpe(d)


def fill(G, boxes, how, D=None, idx=None):
    if how == "split":
        gb = {i: sorted({b for k in g for b in boxes[k]}) for i, g in enumerate(G)}
        gw, _ = cb.rule5(gb)
        return {k: gw[i] / len(g) for i, g in enumerate(G) for k in g}
    reps = []
    for g in G:
        if len(g) == 1:
            reps.append(g[0])
        elif how == "medoid":
            reps.append(max(g, key=lambda k: (np.mean([1 - D[idx[k], idx[o]] for o in g if o != k]), k)))
        elif how == "best":
            reps.append(max(g, key=lambda k: (sharpe1(k), k)))
    w, _ = cb.rule5({k: boxes[k] for k in reps}); return w


if __name__ == "__main__":
    out = {}
    adm, boxes = F.admitted(PAY, W1)
    T18 = greedy(adm, boxes); base = F.portfolio(T18)
    jb = F.judge(base); out["T18"] = jb; print(F.line("T18 (brief order)", jb, len(T18)), flush=True)
    rng = np.random.default_rng(20261217); R = []
    for i in range(100):
        order = list(adm); rng.shuffle(order)
        w = greedy(order, boxes); j = F.judge(F.portfolio(w), base)
        R.append({"books": len(w), **{h: j[h]["at_20"] for h in ("whole", "first", "second")},
                  "sharpe2": j["second"]["sharpe"], "beats2": j["beats"]["second"][0]})
    import pandas as pd
    R = pd.DataFrame(R); out["random orders"] = R.describe(percentiles=[.1, .5, .9]).round(4).to_dict()
    print(R.describe(percentiles=[.1, .5, .9]).round(3).to_string())
    for h in ("whole", "first", "second"):
        print(f"brief order's rank among 100 random on {h}: {(R[h] < jb[h]['at_20']).mean():.0%} of random below it")
        out[f"brief order percentile {h}"] = float((R[h] < jb[h]["at_20"]).mean())
    sh = {k: sharpe1(k) for k in adm}
    out["G-best"] = F.judge(F.portfolio(gb := greedy(sorted(adm, key=lambda k: (-sh[k], k)), boxes)), base)
    print(F.line("G-best (rule 4 greedy, best Sharpe on 1-18 first)", out["G-best"], len(gb)))
    out["G-worst"] = F.judge(F.portfolio(gw := greedy(sorted(adm, key=lambda k: (sh[k], k)), boxes)), base)
    print(F.line("G-worst (rule 4 greedy, worst Sharpe on 1-18 first; reference)", out["G-worst"], len(gw)))
    D = distance(adm, boxes); idx = {k: i for i, k in enumerate(adm)}
    for method in ("complete", "average", "single"):
        G = clusters(adm, D, method)
        sizes = sorted((len(g) for g in G), reverse=True)
        print(f"\n{method} linkage: {len(adm)} admitted -> {len(G)} bets; largest {sizes[:6]}")
        for how in ("medoid", "split", "best"):
            w = fill(G, boxes, how, D, idx); j = F.judge(F.portfolio(w), base)
            out[f"K-{how} ({method})"] = {"judge": j, "bets": len(G), "largest": sizes[:6], "books": len(w)}
            print(F.line(f"K-{how} ({method})", j, len(w)), flush=True)
    (Path(__file__).resolve().parent / "iter3_one_bet.json").write_text(json.dumps(out, indent=1, default=str))
