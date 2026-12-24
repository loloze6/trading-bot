"""VENV_PYTHON -m pytest -q queue/test_replay.py : a made-up book whose fills are known by hand."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent)); import replay as R
def ev(t, k, u, s, ty, p, q, op=None, oq=None, last=None, why="new_user_order", err=None): return (t, f"{t}{u}{k}", k, u, s, ty, p, q, op, oq, last, why, err)
BASE = [ev(10, "OrderPlaced", "b1", 1, "Post", 99., 5.), ev(11, "OrderPlaced", "a1", -1, "Post", 101., 5.)]
X = lambda more, trades=(): {"start": 0, "end": 1000, "orders": sorted(BASE + more, key=lambda r: r[0]), "trades": list(trades)}
def go(x, s=1, P=99., T=20): A = R.arrivals(x); return R.fill(A, np.array([r[0] for r in A], float), T, s, P, 1000)
def test_book():
    x = X([ev(30, "OrderPlaced", "b2", 1, "Post", 100., 1.), ev(40, "OrderCancelled", "b2", 1, "Post", 100., 1., 100., 1., 30, "cancelled_by_user"), ev(50, "OrderUpdated", "old", -1, "Post", 100.7, 2., 100.5, 2., -5, "edited_by user")]); B, g = R.book(x)
    assert g == 0 and [tuple(r) for r in B] == [(10, 99, 5, 100.5, 2), (30, 100, 1, 100.5, 2), (40, 99, 5, 100.5, 2), (50, 99, 5, 100.7, 2)]
def test_ghost(): B, g = R.book(X([ev(30, "OrderPlaced", "a2", -1, "Post", 99., 1.)])); assert g == 1 and B[-1][3] == 101
def test_ahead_eaten_is_not_a_fill(): assert np.isnan(go(X([], [(60, 99., 5., 1, "b1", "x")]))[0])
def test_behind_eaten_is_a_fill(): assert go(X([ev(30, "OrderPlaced", "b2", 1, "Post", 99., 1.)], [(60, 99., 5., 1, "b1", "x"), (61, 99., 1., 1, "b2", "x")]))[:2] == (61, "b")
def test_came_before_us_is_not_behind(): assert np.isnan(go(X([ev(15, "OrderPlaced", "b2", 1, "Post", 99., 1.)], [(61, 99., 1., 1, "b2", "x")]))[0])
def test_worse_price(): assert go(X([], [(70, 98.5, 1., 1, "z", "x")]))[:2] == (70, "a")
def test_other_sides_trades_do_not_count(): assert np.isnan(go(X([], [(70, 98.5, 1., -1, "z", "x")]))[0])
def test_limit_meets_us_post_is_refused():
    t, w, n = go(X([ev(40, "OrderPlaced", "p", -1, "Post", 99., 1.), ev(50, "OrderPlaced", "l", -1, "Limit", 99., 1.)])); assert (t, w, n) == (50, "c", 1)
    t, w, n = go(X([ev(40, "OrderUpdated", "p", -1, "Post", 98.9, 1., 101.5, 1., 5, "edited_by user")])); assert np.isnan(t) and n == 1
def test_limit_taken_whole_by_those_ahead_does_not_reach_us():
    o = [ev(50, "OrderPlaced", "l", -1, "Limit", 99., 3.)]; assert np.isnan(go(X(o, [(50, 99., 3., 1, "b1", "l")]))[0]); assert go(X([ev(50, "OrderPlaced", "l", -1, "Limit", 99., 6.)], [(50, 99., 5., 1, "b1", "l")]))[:2] == (50, "c")
def test_ioc_left_over():
    o = [ev(40, "OrderPlaced", "i", -1, "IoC", 98., 5.)]; assert np.isnan(go(X(o, [(40, 99., 5., 1, "b1", "i")]))[0]); assert go(X(o, [(40, 99., 4., 1, "b1", "i")]))[:2] == (40, "c")
def test_sale_is_the_mirror():
    assert go(X([ev(30, "OrderPlaced", "a2", -1, "Post", 101., 1.)], [(61, 101., 1., -1, "a2", "x")]), s=-1, P=101.)[:2] == (61, "b"); assert go(X([], [(70, 101.5, 1., -1, "z", "x")]), s=-1, P=101.)[:2] == (70, "a")
def test_later_events_change_nothing_before(): x = X([], [(70, 98.5, 1., 1, "z", "x")]); y = X([ev(80, "OrderPlaced", "l", -1, "Limit", 90., 1.)], [(70, 98.5, 1., 1, "z", "x")]); assert go(x) == go(y)
def test_a_trade_without_an_order_is_left_out(): x = X([], [(70, 60., 1., 1, "nobody", "x"), (71, 99., 1., 1, "b1", "x")]); assert R.market(x) == 1 and [t[4] for t in x["trades"]] == ["b1"]
