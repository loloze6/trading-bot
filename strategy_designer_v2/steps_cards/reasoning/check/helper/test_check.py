"""Tests of the judge (check.py): the sign of the idea's own side points on the worst-fall days is the sign of its
marginal effect on the need's metric, whatever its weight."""
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check as CK  # noqa: E402

DAYS = pd.date_range("2017-01-01", periods=6, freq="D")
MKT = pd.Series([-0.05, -0.04, 0.03, -0.06, 0.02, -0.03], index=DAYS)
FALLS = list(DAYS[:4])


def frame(pos):
    return pd.DataFrame([{"day": d, "coin": c, "pos": p} for d, p in zip(DAYS, pos) for c in ("AAA", "BBB")])


def test_a_short_in_the_falls_reduces_the_cause_and_a_long_adds_to_it():
    short, _ = CK.side_points(frame([-1, -1, 0, -1, 0, 0]), MKT, FALLS)
    long_, _ = CK.side_points(frame([1, 1, 1, 1, 1, 1]), MKT, FALLS)
    assert short > 0 > long_


def test_being_out_in_the_falls_does_not_reduce_it():
    out, held = CK.side_points(frame([0, 0, 0, 0, 1, 1]), MKT, FALLS)
    assert out == 0 and held == 0


def test_the_sign_does_not_depend_on_the_weight():
    a, _ = CK.side_points(frame([-0.3, -0.3, 0, -0.3, 0, 0]), MKT, FALLS)
    b, _ = CK.side_points(frame([-0.9, -0.9, 0, -0.9, 0, 0]), MKT, FALLS)
    assert a > 0 and b > 0 and abs(b - 3 * a) < 1e-6


def test_a_need_s_portfolio_file_is_found_or_refused(tmp_path):
    """A relative path is read from the cards' folder; a file that is nowhere is refused, never replaced."""
    import pytest
    rel = "orchestration/combine/portfolios/INDEX.md"
    assert CK.portfolio_file(rel) == str((CK.STEPS / rel).resolve())
    with pytest.raises(FileNotFoundError):
        CK.portfolio_file("runs/nowhere/portfolio.json")
