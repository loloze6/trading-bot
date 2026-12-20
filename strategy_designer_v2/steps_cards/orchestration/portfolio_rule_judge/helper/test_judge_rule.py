"""Tests of the portfolio rule judge's own mechanisms (card: ../card.md): the largest set and its tie-breaks on a small
graph, equal risk contribution, brief order."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import judge_rule as J  # noqa: E402


class FakeSame:
    """A fixed graph: C the correlations, compared where C > 0, the same bet at or above 0.6."""
    def __init__(self, keys, C):
        self.keys, self.C = keys, np.asarray(C, float)

    def graph(self, adm, boxes):
        idx = [self.keys.index(k) for k in adm]
        C = self.C[np.ix_(idx, idx)]; cmp_ = C > 0; R = C >= 0.6 - 1e-12
        return C, R, cmp_

    def related(self, a, b, boxes):
        return self.C[self.keys.index(a), self.keys.index(b)] >= 0.6


# a path a-b-c (a~b, b~c the same bet), d apart: the largest set is {a, c, d} (3), not {b, d}
K = ["a", "b", "c", "d"]
C = [[0, .8, .1, .2], [.8, 0, .7, 0], [.1, .7, 0, .3], [.2, 0, .3, 0]]


def test_largest_beats_brief_order():
    same = FakeSame(K, C)
    assert J.brief(["b", "a", "c", "d"], {}, same) == ["b", "d"]          # found first, b blocks a and c
    held, opt = J.largest(K, {}, same)
    assert sorted(held) == ["a", "c", "d"] and opt


def test_least_together_tie_break():
    # two largest sets of size 2: {a, c} (0.1 together) and {b, d} (0 together, never compared) and {a, d} (0.2),
    # {c, d} (0.3); a~b, c~d, a~d? no. Graph: a~b, c~d the same bet. Sets of 2: ac .1, ad .2, bc 0 (not compared), bd 0.
    K2 = ["a", "b", "c", "d"]; C2 = [[0, .9, .1, .2], [.9, 0, 0, 0], [.1, 0, 0, .9], [.2, 0, .9, 0]]
    held, _ = J.largest(K2, {}, FakeSame(K2, C2))
    assert sorted(held) == ["b", "c"]                                      # 0 together; then the first by key: b, c
    held, _ = J.largest(["d", "c", "b", "a"], {}, FakeSame(K2, C2))       # the order given does not matter
    assert sorted(held) == ["b", "c"]


def test_random_tie_breaks_keep_the_size():
    same = FakeSame(K, C)
    for s in range(5):
        held, _ = J.largest(K, {}, same, seed=s)
        assert len(held) == 3


def test_erc_equal_shares():
    rng = np.random.default_rng(0)
    X = rng.normal(size=(500, 4)) @ np.diag([1, 2, 3, 0.5]); X[:, 1] += 0.5 * X[:, 0]
    S = np.cov(X.T); w = J.cb.erc(S); m = w * (S @ w); m = m / m.sum()
    assert np.allclose(m, 0.25, atol=1e-4) and abs(w.sum() - 1) < 1e-9
