"""Dig 9, part 1: what the learning model kept to agitated markets, and the whole bot, leave when a trade costs less. FIXED positions: nothing re-chosen, nothing re-taught, no date moved.
  CACHE=DIR STUDY_CACHE=DIR VENV_PYTHON -W ignore price/tonight.py    -> tables/tonight.json      (first: price/fetch.py)
LINES (rules written before any figure here, 2026-12-24):
  learning, all | learning IN THE STATE (the checker's count, C12: usual daily move 13 times the coin's cost, largest fifth of expected moves) | its purchases | its state with the line known beforehand | the whole bot (replay without hindsight, 82 % of trades sent).
  The learning lines use the checker's own code (checker/fact_learn.py), unchanged: Binance's perpetuals, a fifth of the account a bet, no borrowing. The bot: ../cost_by_year.py's book at the 20 % worst-fall size it has at Kraken's own cost (9.47), kept at every cost.
  The STATE was drawn with Kraken's cost; it stays the same at every cost (a cheaper place would let more in: not looked at).
COSTS: every dollar traded pays 9.5, 8, 6.5, 5, 3.5, 2 bps, the same for all coins and years; beside, each coin's and year's own at Kraken. Funding always paid.
SHOWN: % of the account a day with its error (days), by year at 8 and at 5; bps a dollar traded before trading costs (funding paid) with its error; the cost at which nothing is left; accounts traded a day; worst fall; without the 10 best days; learning also one hour late and at Kraken's mark.
WORDS: KILLED BY COST = before trading costs more than 2 errors above 0, and at Kraken's own cost not. ALIVE = more than 2 errors at Kraken's own cost too. EMPTY = not 2 errors above 0 even before costs. 5 lines, none picked.
PROOF asked first: learning in the state at Kraken's own cost must be the checker's +4.1 bps x 2.60 = 0.108 % a day; the bot 19.8 bps x 58 % = 0.115 %.
EXPECTED: learning in the state about 14 bps before costs, so killed by cost, 0.2 to 0.3 % a day at 5 bps, most of it 2024; learning in all states 2 to 4 bps before costs: empty or nearly; the bot moves little (it trades 0.6 account a day: 3 bps less is 0.02 % a day).
KRAKEN'S FEE STEPS: its public list (futures.kraken.com/derivatives/api/v3/feeschedules, read 2026-12-24 15:08 UTC, "Linear Multi-Collateral Rebate Fees"), 30-day futures volume; the account that reaches each step = volume / 30 / accounts traded a day, all size effects ignored.
ADDED after the first figures (for comparing lines, no line or cost changed): each line's gain a day at the size that gives a 20 % worst fall at that cost; the days of 2025-26 together.
Why this can't leak: costs changed after the fact on fixed positions; days to 2026-08-31. TODAY'S prices elsewhere are laid on 2022-26: this is what a trade at that price would leave, not a past result."""
import contextlib, io, json, os, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; FAST = HERE.parent; sys.path[:0] = [str(FAST.parent), str(FAST), str(FAST / "checker")]
import numpy as np, pandas as pd
BPS = (9.5, 8, 6.5, 5, 3.5, 2); STEPS = [(5e6, 4.5), (1e7, 4), (1.5e7, 3.5), (2.5e7, 3), (5e7, 2.5), (1e8, 2)]; out = {}
def pct(z): return [round(100 * float(z.mean()), 3), round(100 * float(z.std() / len(z) ** .5), 3)]
def fall(d): e = np.r_[1, (1 + d).cumprod()]; return round(100 * float(1 - (e / np.maximum.accumulate(e)).min()))
def at20(d):
    lo, hi = 0., 20.
    for _ in range(40): k = (lo + hi) / 2; lo, hi = (k, hi) if (lambda e: 1 - (e / np.maximum.accumulate(e)).min())(np.r_[1, (1 + (d * k).clip(-.99)).cumprod()]) < .2 else (lo, k)
    return [round(100 * float(d.mean()) * lo, 3), round(lo, 2)]
def line(name, day, extra=None):
    """day(cost in bps, or None = Kraken's own) -> frame of days: net, t"""
    A = {str(b): day(b) for b in (*BPS, 0, None)}; o, z = A["None"], A["0"]; T = float(z.t.sum()); m, e = pct(z.net); mo, eo = pct(o.net)
    x = {"before trading costs, bps a dollar, error": [round(1e4 * float(z.net.sum()) / T, 1), round(1e4 * float(z.net.std() * len(z) ** .5) / T, 1)], "accounts traded a day": round(T / len(z), 2), "nothing left at, bps a side": round(1e4 * float(z.net.sum()) / T, 1),
         "% a day, error, by cost": {("Kraken's own" if k == "None" else k): pct(v.net) for k, v in A.items()}, "by year at 8 and at 5, % a day": {b: {int(y): pct(v) for y, v in A[b].net.groupby(A[b].index.year)} for b in ("8", "5")}, "before costs by year, bps a dollar": {int(y): round(1e4 * float(v.net.sum() / v.t.sum()), 1) for y, v in z.groupby(z.index.year)},
         "worst fall % at Kraken's own, 8, 5": [fall(A[b].net) for b in ("None", "8", "5")], "without its 10 best days, % a day, at 8 and 5": [round(100 * float(A[b].net.sort_values()[:-10].mean()), 3) for b in ("8", "5")], "at the size of a 20 % worst fall (known afterwards), % a day, at Kraken's own, 8, 5": [at20(A[b].net) for b in ("None", "8", "5")], "2025-26 together, % a day, error, at Kraken's own, 8, 5": [pct(A[b].net["2025":]) for b in ("None", "8", "5")], "word": "ALIVE" if mo > 2 * eo else "KILLED BY COST" if m > 2 * e else "EMPTY"}
    out[name] = x | (extra or {}); print(name, json.dumps(out[name]), flush=True)
with contextlib.redirect_stdout(io.StringIO()): import fact_learn as L
H, P, IX = L.H_, L.P, L.IX; m, big, _, _ = L.theirs(H); m, big = m.reindex(P.index), big.reindex(P.index); S = ((m >= 13) & big).to_numpy(); share = float((m[L.NEW:] >= 13).to_numpy()[m[L.NEW:].notna().to_numpy()].mean()); per = m.index.to_period("M")
cut = {x: np.nanquantile(a, 1 - share) if np.isfinite(a).sum() > 2000 else np.nan for x in per.unique() for a in [m[(m.index >= x.start_time - pd.Timedelta("365D")) & (m.index < x.start_time)].to_numpy()]}; kn = (m.gt(pd.Series(per.map(cut), m.index).astype(float), axis=0) & big).to_numpy()
p = np.where(L.inside(S), L.LV, 0); flat = lambda b: L.COST if b is None else np.full_like(L.COST, b * 1e-4)
late = lambda q: {"one hour late; at Kraken's mark: % a day, error": {str(b): [pct(L.account(q, 1, L.RB, flat(b)).net), pct(L.account(q, 0, L.RK, flat(b)).net)] for b in (None, 8, 5)}}
for n, q in (("learning, in the state", p), ("learning, all", L.LV), ("learning, purchases in the state", np.where(p > 0, p, 0)), ("learning, in the state, line known beforehand", np.where(L.inside(kn), L.LV, 0))): line(n, lambda b, q=q: L.account(q, 0, L.RB, flat(b)), late(q))
g = out["learning, in the state"]; assert g["% a day, error, by cost"]["Kraken's own"] == [.108, .067] and g["accounts traded a day"] == 2.6, "not the checker's figure"
with contextlib.redirect_stdout(io.StringIO()):
    import cost_by_year as K
K_t = (K.x.traded * K.T.SENT).groupby([K.x.day, K.x.coin]).sum().groupby(level=0).mean(); size = K.T.line(K.book(K.own(K.small)))["size"]; line("the whole bot", lambda b: pd.DataFrame({"net": K.book(K.own(K.small) if b is None else b) * size, "t": K_t * size}), {"size": size})
g = out["the whole bot"]; assert abs(g["% a day, error, by cost"]["Kraken's own"][0] - .115) < .002, "not two_factors.json"
turn = {"the whole bot": g["accounts traded a day"], "learning, in the state": out["learning, in the state"]["accounts traded a day"]}; out["Kraken's fee steps: 30-day volume USD, fee bps, bps saved, {line: account that reaches it USD, saved % a year of the account}"] = [[v, f, 5 - f, {k: [round(v / 30 / t, -3), round((5 - f) * 1e-2 * t * 365, 2)] for k, t in turn.items()}] for v, f in STEPS]
print(json.dumps(out["Kraken's fee steps: 30-day volume USD, fee bps, bps saved, {line: account that reaches it USD, saved % a year of the account}"]))
if __name__ == "__main__": (HERE / "tables/tonight.json").write_text(json.dumps(out, indent=1) + "\n")
