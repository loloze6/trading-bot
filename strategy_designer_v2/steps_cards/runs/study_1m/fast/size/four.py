"""The STATE as a condition on four signals named beforehand, on the 25 coins most traded AT THE TIME (asked by the study session).   VENV_PYTHON size/four.py   -> size/four.json
RULES AND BAR, written and committed before any result (the time is the commit's). To 2021-12-31, Binance, scales/at_the_time.py's list and accounting, 9.5 bps, funding.
- ONE rule for the four: the signal's own position, set to 0 in a coin while it is agitated (last day's swing beside its own month in the highest fifth of the list's year before), back when it no longer is. Entering and leaving pay.
- The four, and why each should do better in calm (a move goes on after a calm, comes back in agitation):
  1. heavy_breakout (scales, 4h: a close above the last day's highest with volume, long 12 hours): a break is a bet that the move goes on.          2. golden (patterns, 4h: the 50-bar average over the 200-bar one, long, else short): follows a slow move.
  3. breakout_vol (patterns, 4h: beyond the 20-bar extreme with twice the volume, either way, 20 bars): as 1, both ways, held longer.
  4. OWN16 (scales, 1h: coins that beat the others go on): the same, coin against coin. Here I expect NO help: parts.py found that a coin's OWN move goes on even in agitation.
  Twins is left out: it bets on a return, between two coins that each have a state. breakout_vol takes its place.
- Known against it: the bot, which follows too, earned MOST in agitation (bot_by_state.py). On Kraken's 25 the follow rules of patterns did better out of it (crossing.py).
- 4 variants; counted with those of their parts (scales 174, patterns 165, size 112): 455, bar t 3.9, one bar late, 3 of the 4 years. It HELPS a signal only if Sharpe rises by 0.2 or more, the daily difference at equal swing has t of 2 or more, AND it does
  better than 95 of 100 draws where the same state is moved in time by a random number of days (30 or more; so as many hours are left out, but the wrong ones).
- The finding is confirmed as a condition if it helps at least 2 of the first 3.          Expected: helps golden and breakout_vol, not enough for the bar; heavy_breakout no change (its volume asks for an agitated moment).
- Proof first: heavy_breakout and OWN16 without the condition give back scales' figures (t 4.17 and 3.96, +/- 0.05).
Why this can't leak: the list from the 30 days before; the state from closed hours, its limit from the year before the month; positions earn from the next bar."""
import importlib.util, json, sys
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; F = HERE.parent; sys.path[:0] = [str(HERE), str(F / "scales")]
def named(name, path): s = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(s); sys.modules[name] = m; s.loader.exec_module(m); return m
import minutes, fast; from breaks import limits; from attack import t_
named("patterns", F / "scales/patterns.py"); named("together", F / "scales/together.py"); L = named("at_the_time", F / "scales/at_the_time.py"); be = named("beliefs", F / "patterns/beliefs.py"); U, P = L.U, L.P
def state(C, M):
    a = C.pct_change(fill_method=None).abs(); q = a.rolling(24, min_periods=20).mean() / a.rolling(720, min_periods=600).mean(); return q.gt(limits(q.where(M), .8), axis=0)
def daily(p, C, M, bar, late=0, cost=fast.COST): h, r, g, c, f, t, _ = fast.run(p, {"close": C, "bar": bar, "from": None}, late, cost); n = M.sum(axis=1).replace(0, np.nan); return (g - c - f).sum(axis=1).div(n).fillna(0).resample("D").sum()[L.A:], g[L.A:], t[L.A:]
if __name__ == "__main__":
    R, rng = {}, np.random.default_rng(0); p1 = L.merged("1h"); M1 = L.members(p1, "1h"); keep = M1.columns[M1.any()]; A1 = state(p1["close"], M1); p4 = L.merged("4h"); M4 = L.members(p4, "4h"); C4 = p4["close"]; k4 = M4.columns[M4.any()]
    A4 = A1[A1.index.hour % 4 == 3].pipe(lambda x: x.set_axis(x.index - pd.Timedelta("3h"))).reindex(index=C4.index, columns=C4.columns).fillna(False).astype(bool); sub = {k: (v[k4] if isinstance(v, pd.DataFrame) else v) for k, v in p4.items()}; sub["bar"] = "4h"
    s, k, w = P.positions(p4)["heavy_breakout"]; J = {"heavy_breakout": (L.hold(s & M4, k, w), C4, M4, A4, "4h")}
    for n in ("golden", "breakout_vol"): J[n] = (be.signals(n, sub)[0].reindex(columns=C4.columns).where(M4, 0).fillna(0), C4, M4, A4, "4h")
    J["OWN16"] = (U.own16(p1["close"], M1), p1["close"], M1, A1.reindex(columns=p1["close"].columns), "1h")
    for n, (p, C, M, A, bar) in J.items():
        b, g, t = daily(p, C, M, bar)
        if n in ("heavy_breakout", "OWN16"): want = {"heavy_breakout": 4.17, "OWN16": 3.96}[n]; print(n, "alone: t", t_(b), "scales has", want, flush=True); assert abs(t_(b) - want) <= .05
        x = p.where(~A, 0); d, gx, tx = daily(x, C, M, bar); e = d / d.std() - b / b.std(); per = lambda g, t: round(1e4 * float(g.sum().sum() / t.sum().sum()), 1); on = p.abs()[L.A:]; r = C.ffill().pct_change(fill_method=None).shift(-1)[L.A:]; hrs = 24 / fast.H[bar]; G = lambda m: round(1e4 * hrs * float((p[L.A:] * r).where(m).sum().sum() / on.where(m).sum().sum()), 1)
        cols = p.columns[(p != 0).any()]; pc, Cc, Ac = p[cols], C[cols], A[cols].to_numpy(); day = int(24 / fast.H[bar]); N = len(Ac); Z = []
        for _ in range(100 if bar == "4h" else 40): j = day * int(rng.integers(30, N // day - 30)); Z.append(fast.sh(daily(pc.where(~np.roll(Ac, j, axis=0), 0), Cc, M, bar)[0]))
        o = R[n] = {"alone: sharpe, t": [fast.sh(b), t_(b)], "out of agitation: sharpe, t": [fast.sh(d), t_(d)], "one bar late": fast.sh(daily(x, C, M, bar, 1)[0]), "double cost": fast.sh(daily(x, C, M, bar, 0, 2 * fast.COST)[0]), "years": {int(y): fast.sh(v) for y, v in d.groupby(d.index.year)}, "years alone": {int(y): fast.sh(v) for y, v in b.groupby(b.index.year)}, "bps a dollar: alone, out": [per(g, t), per(gx, tx)],
            "gain before costs, bps a day held: out of agitation, in it": [G(~A[L.A:]), G(A[L.A:])], "held in agitation %": round(100 * float(on.where(A[L.A:]).sum().sum() / on.sum().sum())), "t of the difference": t_(e), "sharpe with the state moved in time: middle, 95th of 100, draws at or above": [round(float(np.median(Z)), 2), round(float(np.quantile(Z, .95)), 2), f"{sum(z >= fast.sh(d) for z in Z)} of {len(Z)}"]}
        o["HELPS"] = bool(o["out of agitation: sharpe, t"][0] - o["alone: sharpe, t"][0] >= .2 and o["t of the difference"] >= 2 and fast.sh(d) > np.quantile(Z, .95)); print(n, json.dumps(o, default=float), flush=True)
    (HERE / "four.json").write_text(json.dumps(R, indent=1, default=float) + "\n")
