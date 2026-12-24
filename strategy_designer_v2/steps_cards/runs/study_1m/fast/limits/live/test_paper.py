"""  VENV_PYTHON -m pytest -q limits/live/test_paper.py"""
import sys
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent)); import paper, record
M = 60000; TOP = [100., 5., 101., 3.]; go = lambda s=1, tr=(), q=(), lv=(): paper.walk(0, s, TOP, [(t * M, *r) for t, *r in tr], [(t * M, *r) for t, *r in q], [(t * M, *r) for t, *r in lv])
def test_the_size_in_front_goes_first(): assert np.isnan(go(tr=[(1, 100, 5, -1)])[1]) and go(tr=[(1, 100, 5, -1), (2, 100, .25, -1)])[1] == 2 and np.isnan(go(tr=[(1, 100, 5, -1), (2, 100, .24, -1)])[1])
def test_only_those_who_trade_against_it(): assert np.isnan(go(tr=[(1, 100, 50, 1)])[1]) and np.isnan(go(tr=[(1, 101, 50, 1)])[1]) and go(-1, tr=[(1, 101, 3.3, 1)])[1] == 1
def test_through(): assert go(tr=[(3, 99.9, .001, -1)])[1] == 3 and go(-1, tr=[(3, 101.1, .001, 1)])[1] == 3 and go(q=[(4, 99, 100)])[1] == 4 and np.isnan(go(q=[(4, 99, 100.5)])[1])
def test_withdrawals_count_only_in_the_kinder_reading(): r = go(tr=[(2, 100, 1, -1)], lv=[(1, .5)]); assert np.isnan(r[1]) and r[2] == 2
def rows(*r): return pd.DataFrame(r, columns=["t", "coin", "k", "a", "b", "c", "d"])
def test_costs_and_holes():
    X = rows((0, "BTC", "H", 100, 5, 101, 3), (M // 2, "BTC", "T", 99, 1, -1, np.nan), (4 * M, "BTC", "Q", 102, 1, 103, 1)); R = {r["side"]: r for r in paper.hour(0, X)}; O = pd.DataFrame(R.values()); h = 1e4 * .5 / 100.5
    assert R[1]["min"] == .5 and np.isclose(paper.costs(O[O.side == 1], 1)[1][0], 2 - h) and np.isclose(paper.costs(O[O.side == -1], 1)[1][0], 5 + h) and R[-1]["min"] == 4 and R[1]["hole"] == 0         # the buyers' price reached the sale at minute 4
    assert np.isclose(R[-1]["out5"], -1e4 * (102 / 100.5 - 1), atol=1e-2) and paper.hour(0, pd.concat([X, rows((9 * M, "BTC", "G", 0, 0, 0, 0))]))[0]["hole"] == 1 and sum(r["drawn"] for r in R.values()) == 1
def test_the_recorder_keeps_the_book():
    class O:
        r = []
        def row(s, *x): s.r.append(x)
    o = O(); c = record.Coin("BTC", o); f = lambda p, q: {"price": p, "qty": q}; c.snapshot({"timestamp": 3599000, "seq": 1, "bids": [f(100, 5), f(99, 1)], "asks": [f(101, 3), f(102, 2)]}); b = lambda n, t, s, p, q: c.book({"seq": n, "timestamp": t, "side": s, "price": p, "qty": q})
    b(2, 3599500, "buy", 98, 4); assert len(o.r) == 1; b(3, 3600100, "buy", 100, 0); assert o.r[1] == (3600000, "BTC", "H", 100, 5, 101, 3) and o.r[2] == (3600100, "BTC", "L", 100, 0, 1, "") and o.r[3] == (3600100, "BTC", "Q", 99, 1, 101, 3)
    b(4, 3600200, "sell", 100.5, 2); assert o.r[-1] == (3600200, "BTC", "Q", 99, 1, 100.5, 2); b(6, 3600300, "sell", 105, 2); assert o.r[-1][2] == "G"
def test_a_cut_file_keeps_what_was_written(tmp_path):
    import gzip
    f = tmp_path / "x.csv.gz"
    with gzip.open(f, "wt") as g:
        for i in range(5000): g.write(f"{i},BTC,T,{i * 7919 % 1000},1,1,\n"); (g.flush() if i % 500 == 0 else None)
    whole = paper.salvage(f); f.write_bytes(f.read_bytes()[:-3000]); cut = paper.salvage(f); assert whole.count("\n") == 5000 and 500 < cut.count("\n") < 5000 and whole.startswith(cut)
import patient
def P(rows, s=1, follow=False, T0=0): x = np.array([(0, 1, 100, 5, 101, 3)] + rows, float); return patient.walk(x[:, 0], x[:, 1].astype(np.int64), x[:, 2], x[:, 3], x[:, 4], x[:, 5], 0, float(T0), s, follow, 25., 60. * M)
def test_patient_stays_or_follows():
    n = np.nan; assert P([(M, 0, 100, 5.25, -1, n)]) == (1, 100) and np.isnan(P([(M, 0, 100, 5.24, -1, n)])[0]) and np.isnan(P([(M, 0, 100, 9, 1, n)])[0]) and P([(M, 0, 101, 3.25, 1, n)], -1) == (1, 101)
    up = [(M, 1, 102, 4, 103, 1), (2 * M, 0, 102, 4.3, -1, n)]; assert np.isnan(P(up)[0]) and P(up, follow=True) == (2, 102)          # left behind; placed again at 102 behind 4
    assert np.isnan(P([(M, 1, 102, 4, 103, 1), (M + 500, 0, 102, 50, -1, n)], follow=True)[0])                                         # not yet moved half a second later
    assert P([(M, 1, 98, 4, 100, 1)]) == (1, 100) and np.isnan(P([(61 * M, 0, 99, 1, -1, n)])[0])
def test_patient_costs():
    g = pd.DataFrame([(0, "Q", 100, 5, 101, 3)] * 9 + [(10 * M, "T", 99, 1, -1, np.nan), (20 * M, "Q", 97, 1, 98, 1), (90 * M, "Q", 97, 1, 98, 1)], columns=["t", "k", "a", "b", "c", "d"]); O = pd.DataFrame(patient.coin("BTC", g, [5 * M])); buy, sell = O[O.side == 1], O[O.side == -1]; h = 1e4 * .5 / 100.5
    assert np.isclose(patient.cost(buy, "stay", 5)[1][0], 2 - h) and np.isclose(patient.cost(sell, "stay", 5)[1][0], 5 + h) and np.isclose(patient.cost(sell, "stay", 15)[1][0], 5 + 1e4 * (1 - 97 / 100.5)) and not patient.cost(sell, "stay", 60)[0][0]
import stitch
def S(*r): return pd.DataFrame(r, columns=stitch.NAMES)
def test_one_recording_covers_the_others_cut():
    n = np.nan; tr = lambda t: (t, "X", "T", 100, 1, 1, n); q = lambda t, p: (t, "X", "Q", p, 1, p + 1, 1); G = lambda t: (t, "X", "G", 0, n, n, n)
    A = S(q(0, 100), tr(10), tr(20), G(50), q(60, 103), tr(70)); B = S(q(5, 100), tr(10), tr(20), q(25, 101), tr(30), tr(55), q(58, 103), G(65)); a, b = stitch.stretches(A, A.t[A.k != "G"].to_numpy()), stitch.stretches(B, B.t[B.k != "G"].to_numpy())
    assert a == [(0, 20), (60, 70)] and b == [(5, 58)]; r = stitch.stitch([(A, a), (B, b)]); assert r[r.k == "T"].t.tolist() == [10, 20, 30, 55, 70] and r[r.k == "G"].t.tolist() == [58, 60]       # each trade once; the one stretch neither has is a hole
    b2 = stitch.stitch([(A, a), (B, [(5, 66)])]); assert not (b2.k == "G").any()
def test_proven_by_trades_only():
    x = np.array([(0, 1, 100, 5, 101, 3), (M, 1, 98, 4, 100, 1), (2 * M, 0, 99, 1, -1, np.nan)], float); w = lambda touch: patient.walk(x[:, 0], x[:, 1].astype(np.int64), x[:, 2], x[:, 3], x[:, 4], x[:, 5], 0, 0., 1, False, 25., 60. * M, touch)
    assert w(True) == (1, 100) and w(False) == (2, 100)                     # the seller at our price does not fill; the trade beyond does
