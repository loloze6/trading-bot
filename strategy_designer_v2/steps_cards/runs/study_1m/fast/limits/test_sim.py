"""Tests of the fill simulator (sim.py): the brief's rules on hand-made candles, accounts that add up, no reading ahead, and unpredictable prices where nobody can earn.
  VENV_PYTHON -m pytest -q runs/study_1m/fast/limits/test_sim.py"""
import sys
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent)); import sim
def mk(rows, tick=.01):
    k = np.array(rows, float).T; n = len(rows); return {"o": k[0], "h": k[1], "l": k[2], "c": k[3], "v": np.ones(n), "tick": np.full(n, tick), "nxt": np.arange(n), "t0": 0, "coin": "T"}
F = [100, 100, 100, 100]; go = lambda rows, th=0.0, **k: sim.walk(mk(rows), sim.orders([0], **({"side": 1, "size": 1, "lim": 99, "valid": 3, "x": 5} | k)), th).iloc[0]
def test_touch_is_not_a_fill(): assert go([F, [100, 100, 99, 100], *[F] * 6]).em == -1
def test_through_by_a_tick_is_a_fill_at_the_limit(): r = go([F, F, [100, 100, 98.99, 100], *[F] * 6]); assert (r.em, r.ep, r.ek, r.xm, r.xp, r.xk) == (2, 99, 1, 6, 100, 0)
def test_through_by_2_bps(): assert go([F, [100, 100, 98.99, 100], *[F] * 6], 2e-4).em == -1 and go([F, [100, 100, 98.96, 100], *[F] * 6], 2e-4).em == 1
def test_the_fills_drawn_from_kraken():
    n = 20000; x = np.sort(sim.drawn({"coin": "T"}, n)[0]) * 1e4; assert [round(float((x <= q).mean()), 1) for q in (2, 5, 10, 20)] == [.3, .4, .6, .9] and x.max() <= 50
def test_not_in_the_minute_of_the_decision_nor_after_its_time(): low = [100, 100, 90, 100]; assert go([low, *[F] * 7]).em == -1 and go([F, F, F, F, low, F, F, F]).em == -1 and go([F, F, F, low, F, F, F, F]).em == 3
def test_already_beyond_is_a_market_order(): r = go([F, [98, 99, 97, 98], *[F] * 6]); assert (r.em, r.ep, r.ek) == (1, 98, 0) and abs(r.fee - 9.5e-4 * (1 + 100 / 98)) < 1e-12
def test_worst_order_protection_before_target():
    wide = [100, 103, 97, 100]
    r = go([F, wide, *[F] * 6], tgt=102, stop=98); assert (r.xm, r.xp, r.why, r.xk) == (1, 98, 2, 0)                      # both in the entry's minute: stopped
    r = go([F, [100, 103, 98.5, 100], *[F] * 6], tgt=102, stop=98); assert r.why == 4                                    # no target in the entry's minute
    r = go([F, [100, 100, 98.5, 100], wide, *[F] * 6], tgt=102, stop=98); assert (r.xm, r.xp, r.why) == (2, 98, 2)       # both later: stopped first
    r = go([F, [100, 100, 98.5, 100], [100, 103, 99, 100], *[F] * 6], tgt=102, stop=98); assert (r.xm, r.xp, r.why, r.xk) == (2, 102, 1, 1)
    r = go([F, [100, 100, 98.5, 100], [100, 102, 99, 100], *[F] * 6], tgt=102, stop=98); assert r.why == 4                # touch of the target
    r = go([F, [100, 100, 98.5, 100], [95, 96, 94, 95], *[F] * 6], stop=98); assert (r.xp, r.why) == (95, 2)             # opens under the protection
def test_limit_exit_when_due():
    up = [F, [100, 100, 98.5, 100], F, F, F, F]; r = go(up + [[100, 100.5, 100, 100], *[F] * 5], rest=3); assert (r.xm, r.xp, r.xk, r.why) == (6, 100, 1, 3)
    r = go(up + [F, F, F, [99.5, 100, 99, 99], F, F], rest=3); assert (r.xm, r.xp, r.xk, r.why) == (9, 99.5, 0, 4)
def test_a_coin_that_ends_is_closed_at_its_last_price(): r = go([F, [100, 100, 98.5, 100], [90, 90, 40, 50]]); assert (r.em, r.xm, r.xp, r.xk) == (1, 2, 50, 0)
def test_kraken_minutes_a_fill_needs_a_trade():
    import final
    m, t = mk([F, F, [100, 100, 98, 99], [99, 99, 98.8, 99], *[F] * 5]), mk([F, F, [100, 100, 98.5, 100], [100, 100, 98.9, 99], *[F] * 5]); t["v"][2] = 0; m["v"][:] = 0
    r = sim.walk(final.merge(m, t), sim.orders([0], 1, 1, 99., 5, 6)).iloc[0]; assert (r.em, r.ep, r.ek, r.xm, r.xp, r.xk) == (3, 99, 1, 7, 100, 0)      # minute 2: only the mark price fell; minute 3: a trade under the limit
def mirror(rows): return [[200 - o, 200 - l, 200 - h, 200 - c] for o, h, l, c in rows]
def test_a_sale_mirrors_a_buy():
    R = np.random.default_rng(1); 
    for _ in range(300):
        p = 100 + np.cumsum(R.normal(0, .6, (12, 4)).round(2).ravel()).reshape(12, 4) / 2; rows = [[x[0], x.max(), x.min(), x[-1]] for x in p.round(2)]
        a = go(rows, lim=99.5, tgt=101., stop=98., rest=2); b = go(mirror(rows), side=-1, lim=100.5, tgt=99., stop=102., rest=2); assert (a.em, a.xm, a.why, a.ek, a.xk) == (b.em, b.xm, b.why, b.ek, b.xk) and (a.em < 0 or abs(a.xp - a.ep - (b.ep - b.xp)) < 1e-9)
def made_up(n=600000, seed=0, spread=4e-4, sub=12):
    """Prices nobody can predict: the middle walks at random, each trade is at the buyers' or the sellers' price."""
    R = np.random.default_rng(seed); s = R.standard_t(4, n * sub) * 6e-4 / sub ** .5 / 2 ** .5; mid = 100 * np.exp(np.cumsum(s) - np.cumsum(np.full(n * sub, s.var() / 2))); p = np.round(mid * (1 + spread / 2 * R.choice([-1, 1], n * sub)), 4).reshape(n, sub)
    return {"o": p[:, 0], "h": p.max(1), "l": p.min(1), "c": p[:, -1], "v": np.ones(n), "tick": np.full(n, 1e-4), "nxt": np.arange(n), "t0": 0, "coin": "T"}, R
def random_orders(a, R, k, sg, tgt=None, stop=None, rest=0, hold=240):
    i = np.arange(1440, len(a["c"]) - 600, 60) + 59; s = R.choice([-1., 1.], len(i)); lim = sim.near(a, i, s) if k == 0 else a["c"][i] * (1 - s * k * sg); return sim.orders(i, s, .25, lim, 60, i + hold, None if tgt is None else a["c"][i] * (1 + s * tgt * sg), None if stop is None else a["c"][i] * (1 - s * stop * sg), rest)
def test_nobody_earns_on_unpredictable_prices():
    A = [made_up(seed=q) for q in range(4)]
    for kw in (dict(k=0), dict(k=0, rest=60), dict(k=.5), dict(k=1, tgt=0), dict(k=1, tgt=1, stop=3), dict(k=2, rest=60)):
        O = pd.concat([sim.walk(a, random_orders(a, R, sg=6e-4 * 60 ** .5, **kw)) for a, R in A]); O = O[O.em >= 0]; m, e = O.g.mean(), O.g.std() / len(O) ** .5 * 2   # 4 orders overlap: error doubled
        print(kw, "filled", len(O), "gain before costs, bps", round(1e4 * m, 2), "+-", round(1e4 * e, 2), "after", round(1e4 * (m - O.fee.mean()), 2))
        assert len(O) > 1000 and m < 2.5 * e and m > -2.5 * e - 8e-4, (kw, 1e4 * m, 1e4 * e)       # before costs: nothing, or a few bps lost (the through rule, the market exit's half spread)
def test_the_days_add_up_and_later_minutes_change_nothing():
    a, R = made_up(60000); O = sim.walk(a, random_orders(a, R, k=.5, sg=5e-3, rest=60)); D = sim.days(a, O); k = O[O.em >= 0]
    assert abs(D.gross.sum() - (k.g * k["size"]).sum()) < 1e-9 and abs(D.fee.sum() - (k.fee * k["size"]).sum()) < 1e-9 and abs(D.work.sum() - ((k.xm - k.em) * k["size"]).sum() / 1440) < 1e-9
    b = {q: v.copy() if hasattr(v, "copy") else v for q, v in a.items()}; cut = 30000
    for q in "ohlc": b[q][cut:] *= 1.3
    P = sim.walk(b, O[list(O.columns[:9])]); past = O.xm.between(0, cut - 1); assert past.sum() > 100 and (P[past][["em", "ep", "xm", "xp"]].to_numpy() == O[past][["em", "ep", "xm", "xp"]].to_numpy()).all()
