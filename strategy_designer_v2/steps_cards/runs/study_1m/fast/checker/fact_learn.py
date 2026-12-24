"""C12 of the facts register, rebuilt: the learning model loses with all its sayings (-0.27 % a day, 6.3 accounts traded a day) and earns with those opened in the state (+0.15 +- 0.07, 2.6 accounts a day).
  CACHE=DIR VENV_PYTHON fact_learn.py    -> fact_learn.json      (needs facts_fetch.py hourly, fetch_mark.py; CACHE/final_changes.csv.gz: the model's positions as read once, learning/tables)
STATE: usual daily move (30 days) at least 13 times the coin's cost in and out, and the move expected over 4 hours in the largest fifth of the year before. A saying is in it if it was when the position opened.
ACCOUNT, own code: a fifth of the money a bet, 1/n when n > 5 are open; every change traded, at the coin's own cost of the year; funding; from the next hour. Binance's PERPETUALS (the study: spot), and Kraken's mark.
Asked before the result: the two factors by year; the best months and the best days; the cut of 13 known beforehand (the same share of coin-hours, measured on the 365 days before each month) in place of the one read on 2022-26;
neighbours (10, 16 times; quarter, tenth); one hour late; LUCK: the state slid in time 500 times against the same sayings (a filter that only trades less also loses less). HOLDS if above 0 by 2 errors with the cut known beforehand.
Why this can't leak: the model's positions are dated by the hour they were known; the state is read at closed hours; 2022-01 to 2026-08-31, read before for this fact."""
import json, os, sys, warnings; warnings.filterwarnings("ignore")
from pathlib import Path
import numpy as np, pandas as pd
from fact_hot import binance
from fact_shared import C, theirs
from moving_fetch import OURS, rows
import fetch_all_15m as A
from rebuild_traded import rates
H_ = binance(OURS).rename(columns={"1000PEPE": "PEPE"}); P = H_.ffill(limit=3); NEW, LAST = "2022-01-01", "2026-08-31 23:00"; IX = pd.date_range(NEW, LAST, freq="h"); cols = list(H_)
q = pd.read_csv(C / "final_changes.csv.gz", parse_dates=["known_at"]); L = q.pivot(index="known_at", columns="coin", values="way").reindex(P.index).ffill().fillna(0).reindex(columns=cols, fill_value=0).shift(-1).reindex(P.index).ffill()      # row t: the position known at t's close (t + 1 h)
B = pd.read_csv(C / "by_coin.csv", index_col=0); k = pd.DataFrame({y: pd.to_numeric(B[str(y)].astype(str).str.split("±").str[0], errors="coerce") for y in range(2022, 2027)}).bfill(axis=1).ffill(axis=1) * 1e-4; COST = np.column_stack([k.loc[c].reindex(IX.year).to_numpy() for c in cols]); days = pd.date_range(NEW, "2026-08-31"); FU = np.column_stack([rates(c, days).reindex(IX.normalize()).to_numpy() for c in cols]) / 24
def ret(X): return X.ffill(limit=3).pct_change(fill_method=None).reindex(IX)[cols].fillna(0).clip(-.9, 3).to_numpy()
RB = ret(H_); K = pd.DataFrame({f.stem: pd.read_pickle(f).close for f in (C / "mark").glob("*.pkl")}).asfreq("h").reindex(columns=cols); RK = np.where(K.reindex(IX).notna() & K.shift(1).reindex(IX).notna(), ret(K), RB)
new = (L.ne(L.shift()) & L.ne(0)).to_numpy(); LV = L.to_numpy()
def inside(S): x = np.where(new, S, np.nan); return pd.DataFrame(x).ffill().fillna(0).to_numpy() > 0
def account(p, late=0, R=RB, cost=COST):
    p = pd.DataFrame(p, P.index, cols).where(P.notna(), 0); w = p.div(np.maximum(p.abs().sum(axis=1), 5), axis=0); h = w.shift(1 + late).reindex(IX).fillna(0).to_numpy(); t = np.abs(np.diff(h, axis=0, prepend=np.zeros((1, h.shape[1])))); g = h * R; net = g - t * cost - h * FU; return pd.DataFrame({"net": net.sum(1), "gross": g.sum(1), "t": t.sum(1)}, IX).resample("D").sum()
def say(d, more=True):
    f = lambda z: {"net bps a dollar": round(1e4 * z.net.sum() / z.t.sum(), 1), "accounts a day": round(float(z.t.mean()), 2), "% a day, error": [round(100 * float(z.net.mean()), 3), round(100 * float(z.net.std() / len(z) ** .5), 3)]}; o = {"all": f(d)}
    if more:
        o["by year, % a day"] = {int(y): round(100 * float(z.net.mean()), 3) for y, z in d.groupby(d.index.year)}; m = d.net.groupby(d.index.to_period("M")).sum().sort_values(ascending=False); o["best months, points"] = {str(a): round(100 * float(b), 1) for a, b in m.head(3).items()}; o["sum, points"] = round(100 * float(m.sum()), 1); o["months up, of"] = [int((m > 0).sum()), len(m)]
        o["% a day without the best 1, 3 months; without 10 best days; without 10 best and 10 worst"] = [round(100 * float(d.net[~d.index.to_period("M").isin(m.index[:n])].mean()), 3) for n in (1, 3)] + [round(100 * float(d.net.sort_values()[a:b].mean()), 3) for a, b in ((0, -10), (10, -10))]; e = (1 + d.net).cumprod(); o["worst fall %"] = round(100 * float(1 - (e / e.cummax()).min()))
    return o
if __name__ == "__main__":
    out = {}; m, big, live, _ = theirs(H_); m, big = m.reindex(P.index), big.reindex(P.index); S0 = ((m >= 13) & big).to_numpy(); share = float((m[NEW:] >= 13).to_numpy()[m[NEW:].notna().to_numpy()].mean()); out["coin-hours of 2022-26 with a daily move of 13 times the cost, of 100"] = round(100 * share)
    out["everything"] = say(account(LV)); p = np.where(inside(S0), LV, 0); d0 = account(p); out["IN THE STATE"] = say(d0); out["in the state, purchases"] = say(account(np.where(p > 0, p, 0))); out["not in the state"] = say(account(np.where(inside(S0), 0, LV)), False); out["in the state, at Kraken's mark"] = say(account(p, 0, RK)); out["in the state, one hour late"] = say(account(p, 1), False); out["in the state, 9.5 bps everywhere"] = say(account(p, 0, RB, np.full_like(COST, 9.5e-4)), False)
    per = m.index.to_period("M"); cut = {x: np.nanquantile(a, 1 - share) if np.isfinite(a).sum() > 2000 else np.nan for x in per.unique() for a in [m[(m.index >= x.start_time - pd.Timedelta("365D")) & (m.index < x.start_time)].to_numpy()]}; kn = m.gt(pd.Series(per.map(cut), m.index).astype(float), axis=0); out["CUT KNOWN BEFOREHAND"] = say(account(np.where(inside((kn & big).to_numpy()), LV, 0)))
    out["neighbours, all"] = {str(x): say(account(np.where(inside(((m >= x) & big).to_numpy()), LV, 0)), False)["all"] for x in (0, 7, 10, 16, 20)}; sys.path[:0] = [str(Path(__file__).resolve().parents[1] / "scales/share")]; import large_moves as lm; E = lm.expected({"close": H_, "bar": "1h"}, 4); out["neighbours, the largest quarter, tenth"] = [say(account(np.where(inside(((m >= 13) & lm.largest(E, x).reindex(P.index)).to_numpy()), LV, 0)), False)["all"] for x in (.25, .1)]
    rng = np.random.default_rng(4); a = P.index.get_indexer([pd.Timestamp(NEW)])[0]; o = []
    for _ in range(500): s = S0.copy(); s[a:] = np.roll(S0[a:], int(rng.integers(24 * 30, len(IX) - 24 * 30)), axis=0); z = account(np.where(inside(s), LV, 0)); o.append((100 * z.net.mean(), 1e4 * z.net.sum() / z.t.sum(), z.t.mean()))
    o = np.array(o); out["the state slid in time, 500 times: % a day middle, 95th of 100; bps a dollar middle, 95th; accounts a day; as good, of 100"] = [*[round(float(np.quantile(o[:, 0], x)), 3) for x in (.5, .95)], *[round(float(np.quantile(o[:, 1], x)), 1) for x in (.5, .95)], round(float(o[:, 2].mean()), 2), round(100 * float((o[:, 0] >= 100 * d0.net.mean()).mean()), 1)]
    print(json.dumps(out, indent=1)); Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=1) + "\n")
