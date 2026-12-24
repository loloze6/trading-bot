"""Does leaving sooner by the SIZE expected, or by the STATE, beat the fixed exit of learning_trees_4h (direction 2)?   VENV_PYTHON size/hold.py   -> size/hold.json      (asked by the study session)
RULES AND BAR, written and committed before any result (the time is the commit's). To 2021, Binance's closes, 25 coins, raw forecasts of learning/share/raw. Known: the model's gain lies in the first two hours; its bets are mostly returns of a move.
- Base: its own rule rebuilt from the raw forecast (enter past 19 bps expected, leave when the expected way changes). It must give its Sharpe back (3.80, +/- 0.1), else nothing below is read.
- Same trades, same entries; a trade chosen AT ITS ENTRY leaves after 2 hours instead, and does not come back before the base's own trade ends:
  1. mismatch: trades my finding calls wrong: WITH the coin's last 24 h move in agitation, or AGAINST it in calm.     2. large: trades whose expected size is in the largest fifth of the year before.     3. not large: the others.
- 3 variants, 20 with direction 2's 17: bar t 2.9, one hour late, 3 of 4 years: easily met by a cut of a rule at t 7, so the real question is the GAIN: it is BETTER only if Sharpe rises by 0.2 or more AND the daily difference (each at the same swing) has t of 2 or more,
  on Binance and with the same sign on Kraken. The best of 3 by luck alone reaches t 2 about 1 time in 15.
- Shown first: gain before costs by hours since the entry (1, 2, 3 to 4, 5 to 8, 9 and more), for each group.
- Expected: mismatch loses after hour 2 and leaving helps a little (+0.1 to 0.3); large and not large: no difference.
Why this can't leak: forecasts known at the hour's close from models taught before; state and fifths from closed hours and the year before; the group is fixed at the entry."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); import minutes, fast, candles, sign2; from breaks import limits; from attack import t_
A = "2018-04-01"
def raw(k):
    z = pd.read_csv(HERE.parent / f"learning/share/raw/learning_trees_4h_{k}.csv.gz", index_col=0, parse_dates=True); assert z.index[-1] <= pd.Timestamp("2022-01-01"); return z
def base_rule(g):
    x = np.nan_to_num(g.to_numpy()); out = np.zeros_like(x); now = np.zeros(x.shape[1])
    for i in range(len(x)): now = np.where(now * x[i] > 0, now, 0); now = np.where((now == 0) & (np.abs(x[i]) > 19), np.sign(x[i]), now); out[i] = now
    return pd.DataFrame(out, g.index, g.columns)
if __name__ == "__main__":
    B = candles.panel("1h"); K = fast.panel("1h"); C = B["close"]; m, s = raw("move"), raw("size")
    if m.index[0] not in C.index or (m.index[-1] - C.index[-1]) >= pd.Timedelta("1h"): m.index = m.index - pd.Timedelta("1h"); s.index = s.index - pd.Timedelta("1h")      # stamped at the close: back to the bar's start
    m, s = (z.reindex(index=C.index, columns=C.columns)[A:] for z in (m, s)); p = base_rule(m); new = (p != p.shift()) & (p != 0); n = (p != p.shift()).cumsum(); age = pd.DataFrame({c: p[c].groupby(n[c]).cumcount() for c in p})
    q, _ = sign2.ratio(C); st = q.lt(limits(q, .2), axis=0) * 1 - q.gt(limits(q, .8), axis=0) * 1; w24 = np.sign(C / C.shift(24) - 1); st, w24 = st[A:], w24[A:]; big = s.gt(limits(s, .8), axis=0) if False else s.gt(limits(s.reindex(C.index), .8).reindex(s.index), axis=0); seen = limits(s.reindex(C.index), .8).reindex(s.index).notna().to_numpy()[:, None]
    at = lambda x: x.where(new).ffill().where(p != 0)      # as it was at the trade's entry
    grp = {"mismatch": at((((p * w24 > 0) & (st == -1)) | ((p * w24 < 0) & (st == 1))) * 1.) == 1, "match": at((((p * w24 > 0) & (st == 1)) | ((p * w24 < 0) & (st == -1))) * 1.) == 1, "large": at((big & seen) * 1.) == 1, "not large": at((~big & seen) * 1.) == 1}; R = {}
    r = C.ffill().pct_change(fill_method=None).shift(-1)[A:]; print("gain before costs, bps an hour held, at hour 1 | 2 | 3-4 | 5-8 | 9+ | trades")
    for g, k in {"all": p != 0, **grp}.items(): v = [round(1e4 * float((p * r).where(k & (age >= a) & (age <= b)).stack().mean()), 1) for a, b in ((0, 0), (1, 1), (2, 3), (4, 7), (8, 1e9))]; R[f"by hour: {g}"] = v + [int((k & new).sum().sum())]; print(f"{g:10}", *R[f"by hour: {g}"])
    V = {"base": p, **{f"{g} leaves after 2 h": p.where(~(grp[g] & (age >= 2)), 0) for g in ("mismatch", "large", "not large")}}; D = {}
    for ven, px in (("Binance", fast.panel_from(C[A:], "1h")), ("Kraken", {**K, "close": K["close"][A:]})):
        for g, x in V.items():
            j = fast.judge(x, px, g, save=False, verbose=False); a = j["as decided"]; h, rr, G, c, f, t, nn = fast.run(x, px); d = D[ven, g] = (G - c - f).sum(axis=1).div(nn).fillna(0).resample("D").sum(); b0 = D[ven, "base"]; e = d / d.std() - b0 / b0.std()
            R[f"{ven}: {g}"] = o = {"sharpe": a["sharpe"], "t": a["t"], "late": j["1 bar late"]["sharpe"], "x2 cost": a["at double cost, sharpe"], "bps a dollar": a["earned per dollar traded, bps (cost 9.5)"], "money at work %": a["money at work %"], "years": list(a["sharpe by year"].values()), "gain on the base, sharpe": round(a["sharpe"] - R.get(f"{ven}: base", {"sharpe": a["sharpe"]})["sharpe"], 2), "t of the difference": t_(e) if e.std() > 1e-9 else None}; print(ven, g, o, flush=True)
            if ven == "Binance" and g == "base": assert abs(a["sharpe"] - 3.80) <= .1, "the base is not direction 2's rule: nothing read"
    (HERE / "hold.json").write_text(json.dumps(R, indent=1, default=float) + "\n")
