"""The largest independent set of rule 4's relation graph (no two held strategies related), solved exactly as an
integer program (scipy's milp, HiGHS): maximise the number held; among the largest, the lowest sum of correlations
with the strategies each is related to (the same tie-break as the minimum-degree order, as a tiny second weight).
Why this cannot leak: it reads only the relation graph given (built by the caller on its estimation windows).
"""
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix


def largest_independent_set(R, strength, time_limit=120):
    """R: boolean adjacency (n x n, symmetric, False diagonal). Returns (indices held, optimal?)."""
    n = len(R); edges = [(i, j) for i in range(n) for j in range(i + 1, n) if R[i, j]]
    s = np.asarray(strength, float); eps = 1e-3 / (1 + s.max()) / n
    c = -(1.0 - eps * s)                                    # milp minimises
    A = lil_matrix((len(edges), n))
    for r, (i, j) in enumerate(edges):
        A[r, i] = 1; A[r, j] = 1
    res = milp(c, constraints=[LinearConstraint(A.tocsr(), -np.inf, 1)] if edges else [], integrality=np.ones(n),
               bounds=Bounds(0, 1), options={"time_limit": time_limit})
    x = np.round(res.x).astype(int) if res.x is not None else np.zeros(n, int)
    return [i for i in range(n) if x[i] == 1], bool(res.status == 0)
