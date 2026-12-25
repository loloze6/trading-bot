"""Dig 21 `breadth`, before the author counts: what the usual counts of 'separate bets' say on MADE-UP moves whose count is known. No market data read.   VENV_PYTHON -W ignore breadth_madeup.py -> breadth_madeup.json
TRUE COUNT = from the true links C, not the sample. Two definitions: SWING = N / (1 + (N-1) x average link): how many unlinked equal bets swing like the list held all LONG. MIXED = N^2 / sum of C_ij^2: the same when the bets are long and short in any direction.
COUNTS from T days: swing; mixed as it comes; mixed with the noise taken off (each squared link less (1 - r^2)^2 / (T - 1)); half and half (link of the first half of days x link of the second: noise has mean 0); the number of directions that make 90 % of the swing; the count of the calmest mix (1' C^-1 1, slightly regularised). Lists: 24 coins with one strong common move, 500 stocks with a market, 11 sectors; whole and with each day's average taken out. Then: two days of crisis added; one split not corrected in one stock of ten.
Why this can't leak: no price is read."""
import json; import numpy as np; from pathlib import Path
R = np.random.default_rng(21)
def true(N, m, s, k): L = np.zeros((N, 1 + k)); L[:, 0] = m; L[np.arange(N), 1 + np.arange(N) % k] = s; C = L @ L.T; np.fill_diagonal(C, 1); return C
def out(C): N = len(C); P = np.eye(N) - 1 / N; D = P @ C @ P; d = np.sqrt(np.diag(D)); return D / np.outer(d, d)
sw = lambda C: len(C) / (1 + (C.sum() - len(C)) / len(C)); mx = lambda C: len(C) ** 2 / (C ** 2).sum()
def counts(X):
    T, N = X.shape; C = np.corrcoef(X.T); o = ~np.eye(N, dtype=bool); a, b = np.corrcoef(X[::2].T), np.corrcoef(X[1::2].T); r2 = C[o] ** 2; e = np.linalg.eigvalsh(C)[::-1]
    return {"swing": sw(C), "mixed as it comes": mx(C), "mixed, noise taken off": N ** 2 / (N + max((r2 - (1 - r2) ** 2 / (T - 1)).sum(), 0)), "mixed, half x half": N ** 2 / (N + max((a[o] * b[o]).sum(), 0)), "directions for 90 %": int(np.searchsorted(np.cumsum(e) / e.sum(), .9) + 1), "calmest mix": float(np.linalg.solve(C + 1e-3 * np.eye(N), np.ones(N)).sum())}
O = {}
for n, N, m, s, k in (("24 coins", 24, .8, .2, 4), ("500 stocks", 500, .5, .4, 11)):
    C = true(N, m, s, k); G = np.linalg.cholesky(C)
    for T in (252, 1250):
        for w in ("whole", "average out"):
            K = C if w == "whole" else out(C); V = []; Z = []; S = []
            for _ in range(5):
                X = R.standard_normal((T, N)) @ G.T; Y = X.copy(); Y[:2] -= 9 * np.abs(R.standard_normal((2, 1))) + 9; P = X * .02; i = R.choice(N, max(1, N // 10), replace=False); P[R.integers(0, T, len(i)), i] = -.75; f = lambda q: q if w == "whole" else q - q.mean(1, keepdims=True); V.append(counts(f(X))); Z.append(counts(f(Y))); S.append(counts(f(P)))
            a = lambda V: {q: round(float(np.mean([v[q] for v in V])), 1) for q in V[0]}; O[f"{n}, {T} days, {w}"] = {"TRUE swing, mixed": [round(min(sw(K), 1e9), 1), round(mx(K), 1)], "counted": a(V), "two crisis days added": {q: a(Z)[q] for q in ("swing", "mixed, noise taken off")}, "splits left in, one in ten": {q: a(S)[q] for q in ("swing", "mixed, noise taken off")}}
Path("breadth_madeup.json").write_text(json.dumps(O, indent=1) + "\n"); [print(k, json.dumps(v)) for k, v in O.items()]
