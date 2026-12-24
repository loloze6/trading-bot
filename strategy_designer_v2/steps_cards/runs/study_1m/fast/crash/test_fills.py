"""VENV_PYTHON -m pytest -q crash/test_fills.py : made-up books, costs known by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); import fills as F
def q(bid, ask, mark, size=1e9, po=False, asks=None): return {"bids": [(bid, size)], "asks": asks or [(ask, size)], "mark": mark, "post only": po}
B = lambda *k: {("X", F.LATE + m * F.MIN): v for m, v in k}
near = lambda a, b: abs(a - b) < 1e-6
def test_calm(): r = F.cost(B((0, q(99.9, 100.1, 100.))), "X", 0, 1, 100); assert near(r["cost"], 15) and r["filled"] == 1
def test_one_percent_beyond_the_best_only():
    r = F.cost(B((0, q(99, 100, 100., asks=[(100., .5), (100.9, .1), (101.5, 100)])), (60, q(109, 110, 110.))), "X", 0, 1, 100); f = (50 + 10.09) / 100; assert near(r["filled"], f); p = 60.09 / .6; assert near(r["cost"], f * (p - 100) * 100 + 5 + (1 - f) * 1000)
def test_absurd_best_price_is_taken_under_20_percent(): assert near(F.cost(B((0, q(85, 100, 100.))), "X", 0, -1, 100)["cost"], 1505)
def test_refused_over_20_percent_goes_an_hour_later(): r = F.cost(B((0, q(75, 100, 100.)), (60, q(95, 96, 96.))), "X", 0, -1, 100); assert r["filled"] == 0 and near(r["cost"], 505)
def test_post_only_market_refuses(): assert F.cost(B((0, q(99, 100, 100., po=True)), (60, q(100, 101, 100.))), "X", 0, 1, 100)["filled"] == 0
def test_check_waits_for_the_minute(): r = F.cost(B((0, q(85, 100, 100.)), (1, q(90, 100, 98.)), (2, q(97, 98, 97.5)), (60, q(50, 51, 50.))), "X", 0, -1, 100, 1); assert r["minute"] == 2 and near(r["cost"], 305)
def test_check_never_met_goes_as_today_an_hour_later(): r = F.cost(B(*[(m, q(85, 100, 100.)) for m in range(61)]), "X", 0, -1, 100, 5); assert r["minute"] == 60 and near(r["cost"], 1505)
def test_check_is_blind_to_a_good_price(): assert F.cost(B((0, q(99, 90, 100.))), "X", 0, 1, 100, 1)["minute"] == 0
def test_no_book(): assert F.cost({}, "X", 0, 1, 100) is None
def test_nobody_on_the_other_side():
    e = {"bids": [], "asks": [(100, 1e9)], "mark": 100., "post only": False}; r = F.cost(B((0, e), (1, q(99, 100, 100.)), (60, q(90, 91, 90.))), "X", 0, -1, 100); assert r["filled"] == 0 and near(r["cost"], 1005); assert F.cost(B((0, e), (1, q(99, 100, 100.)), (60, q(90, 91, 90.))), "X", 0, -1, 100, 2)["minute"] == 1
