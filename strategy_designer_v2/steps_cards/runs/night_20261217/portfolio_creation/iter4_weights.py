"""Iteration 4: weights by risk (no return estimated), on T18's books and on complete-linkage bets.

  /home/user/venv/bin/python runs/night_20261217/portfolio_creation/iter4_weights.py

Why this cannot leak: the books admitted, the bets and every covariance, volatility and tail are read on windows 1-18
only; the kind and step 5's answer on the common record are whole-record verdicts, alike for every variant. The
weights are fixed once and the portfolios judged on windows 19-32.
"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from scipy.optimize import minimize
from scipy.cluster.hierarchy import linkage, leaves_list
from scipy.spatial.distance import squareform
sys.path.insert(0, str(Path(__file__).resolve().parent))
import frame as F  # noqa: E402
import iter3_one_bet as I3  # noqa: E402
import combine as cb  # noqa: E402

W1 = F.W_FIRST


def X(keys):
    """Each book's daily series x (rule 6 on it alone), columns by key, all days (0 where it has none)."""
    return pd.concat({k: F.portfolio({k: 1.0}) for k in keys}, axis=1).fillna(0.0)


def erc(S, b=None):
    """Equal (or budgeted b) risk contribution on covariance S (Spinu's convex form)."""
    n = len(S); b = np.ones(n) / n if b is None else b
    f = lambda y: 0.5 * y @ S @ y - b @ np.log(y)
    g = lambda y: S @ y - b / y
    r = minimize(f, np.ones(n) / np.sqrt(np.diag(S).mean()) / n, jac=g, bounds=[(1e-10, None)] * n, method="L-BFGS-B",
                 options={"maxiter": 5000, "ftol": 1e-15, "gtol": 1e-12})
    return r.x / r.x.sum()


def es_parity(Xm, alpha=0.05, horizon=1, iters=300):
    """Equal contribution to the expected shortfall of the portfolio (its worst alpha of days, or of `horizon`-day
    sums): contribution_k = -mean(w_k x_k over the tail); multiplicative updates to equalize."""
    A = Xm if horizon == 1 else Xm.rolling(horizon).sum().dropna()
    A = A.to_numpy(); n = A.shape[1]; w = np.ones(n) / n
    for _ in range(iters):
        p = A @ w; q = np.quantile(p, alpha); tail = p <= q
        rc = -(A[tail] * w).mean(axis=0)
        rc = np.maximum(rc, 1e-12)
        w = w * (rc.mean() / rc) ** 0.5; w /= w.sum()
    return w


def hrp(Xm):
    """López de Prado's hierarchical risk parity: single-linkage tree on sqrt((1-rho)/2), quasi-diagonal order,
    recursive bisection with inverse-variance weights."""
    C = Xm.corr().fillna(0).to_numpy(); np.fill_diagonal(C, 1); S = Xm.cov().to_numpy()
    D = np.sqrt(np.clip((1 - C) / 2, 0, None)); order = list(leaves_list(linkage(squareform(D, checks=False), "single")))
    w = np.ones(len(C)); items = [order]
    def cvar(ix):
        s = S[np.ix_(ix, ix)]; iv = 1 / np.diag(s); iv /= iv.sum(); return iv @ s @ iv
    while items:
        items = [i[j:k] for i in items for j, k in ((0, len(i) // 2), (len(i) // 2, len(i))) if len(i) > 1]
        for a in range(0, len(items), 2):
            l, r = items[a], items[a + 1]; vl, vr = cvar(l), cvar(r); al = 1 - vl / (vl + vr)
            w[l] *= al; w[r] *= 1 - al
    return w / w.sum()


if __name__ == "__main__":
    out = {}
    PAY = F.pool(("paying",)); adm, boxes = F.admitted(PAY, W1)
    T18 = I3.greedy(adm, boxes); base = F.portfolio(T18)
    print(F.line("T18 (rule 5)", F.judge(base), len(T18)), flush=True)
    keys = list(T18); Xa = X(keys); X1 = F.part(Xa, "first")
    # linearity check: rule 6 with T18's weights = the weighted sum of the x's
    lin = (Xa[keys] * pd.Series(T18)).sum(axis=1).reindex(base.index)
    print("linearity check, max |difference| of daily returns:", float((lin - base).abs().max()))
    S = X1.cov().to_numpy()
    V = {"EQ": np.ones(len(keys)) / len(keys), "IV": (1 / X1.std()).to_numpy(), "ERC": erc(S),
         "ES": es_parity(X1), "ES20": es_parity(X1, horizon=20)}
    for n, w in V.items():
        w = dict(zip(keys, w / w.sum())); j = F.judge(F.portfolio(w), base)
        out[n] = {"judge": j, "weights": {F.short(k): round(x, 4) for k, x in sorted(w.items(), key=lambda kv: -kv[1])}}
        print(F.line(n + " (T18's books)", j, len(w)), flush=True)
    # bets: complete linkage, each bet = its members at an equal share
    D = I3.distance(adm, boxes); G = I3.clusters(adm, D, "complete")
    Xall = X(adm); X1all = F.part(Xall, "first")
    Bx = pd.concat({i: X1all[g].mean(axis=1) for i, g in enumerate(G)}, axis=1)
    SB = Bx.cov().to_numpy()
    VB = {"B-EQ": np.ones(len(G)) / len(G), "B-ERC": erc(SB), "B-ES20": es_parity(Bx, horizon=20)}
    for n, wb in VB.items():
        w = {k: wb[i] / wb.sum() / len(g) for i, g in enumerate(G) for k in g}
        j = F.judge(F.portfolio(w), base); out[n] = {"judge": j, "bets": len(G)}
        print(F.line(n + " (26 bets of 118 books)", j, len(w)), flush=True)
    w = dict(zip(adm, hrp(X1all))); j = F.judge(F.portfolio(w), base); out["HRP"] = {"judge": j}
    print(F.line("HRP (118 books)", j, len(w)), flush=True)
    w = dict(zip(keys, hrp(X1[keys]))); j = F.judge(F.portfolio(w), base); out["HRP-T18"] = {"judge": j}
    print(F.line("HRP (T18's books)", j, len(w)), flush=True)
    for n in ("ERC", "ES20"):
        print(n, "weights:", out[n]["weights"])
    print("T18 weights:", {F.short(k): round(x, 4) for k, x in T18.items()})
    (Path(__file__).resolve().parent / "iter4_weights.json").write_text(json.dumps(out, indent=1, default=str))
