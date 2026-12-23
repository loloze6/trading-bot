"""Trying to break the 4-hour trees (first table: Sharpe 3.8 after costs, t 7.4, against about 0 expected). Checks, not variants: nothing is chosen on them. Written before they are read.
  VENV_PYTHON doubt.py          -> results/doubt.json
What would make it false, and what would show it:
 1 the judge or my alignment is wrong      -> gain recomputed here from the closes only, in another way, must equal fast.py's
 2 it only holds coins that we know survived -> the longs earn, the shorts do not; it is no better than holding; it dies against the coins' mean
 3 a few days or one coin make it          -> without the best 20 days; coins that earn, of all; each half-year
 4 it is the bounce of thin trades         -> 2, 3, 4 hours late; the coins with the largest and the smallest traded value apart
 5 the cost is too kind                    -> at 15 and 20 bps
 6 the sign it says is the hour's calendar only, or BTC's bet repeated -> gain by coin; share explained by one bet on the mean of the coins
Why this can't leak: reads what walk.py said, and the same closes, to 2021-12-31."""
import json, sys
import numpy as np, pandas as pd
import walk as W, signals as S, fast
X, base = S.build(fast.COINS); C = base["close"].where(base["age"] >= 2160)["2018-04-01":]; C = C.loc[:, C.notna().any()]; said = pd.read_pickle(S.CACHE / "said_trees_4h_real.pkl"); px = fast.panel_from(C, "1h"); out = {}
gain = (said["size"] * said["way"] * base["s"] * 2).where(base["age"] >= 2160).reindex(index=C.index, columns=C.columns); pos = W.rule(gain)
def sharpe(p, late=0, cost=9.5e-4, cols=None):
    h, r, g, c, f, t, n = fast.run(p, px, late, cost); net = g - c - f; k = cols if cols is not None else list(net); n = h[k].notna().sum(axis=1) if cols is not None else n; return net[k].sum(axis=1).div(n).resample("D").sum()
d = sharpe(pos); ok = lambda x: {"sharpe": fast.sh(x), "a day %": round(100 * float(x.mean()), 3)}
# 1: from closes, a loop over bars and coins, no pandas shift
c = C.ffill().to_numpy(); P = pos.to_numpy(); tot = np.zeros(len(c)); prev = np.zeros(c.shape[1]); 
for i in range(1, len(c)):
    live = np.isfinite(c[i]) & np.isfinite(c[i - 1]); hold = P[i - 1]; m = np.where(live, c[i] / np.where(live, c[i - 1], 1) - 1, 0); tot[i] = (hold * m - 9.5e-4 * np.abs(hold - prev)).sum() / max(np.isfinite(c[i]).sum(), 1); prev = hold
mine = pd.Series(tot, C.index).resample("D").sum(); out["1 recomputed, no funding"] = ok(mine); out["1 fast.py, funding in"] = ok(d); out["1 correlation of the two"] = round(float(mine.corr(d)), 4)
out["2 longs only"], out["2 shorts only"], out["2 holding all"] = ok(sharpe(pos.clip(lower=0))), ok(sharpe(pos.clip(upper=0))), ok(sharpe(C.notna() * 1.0)); q = pos.sub(pos.where(C.notna()).mean(axis=1), axis=0); out["2 each coin against the mean bet"] = ok(sharpe(q)); out["2 the mean bet on every coin"] = ok(sharpe((C.notna() * 1.0).mul(pos.where(C.notna()).mean(axis=1), axis=0)))
out["2 hours long, short, out, of 100"] = [round(100 * float((pos.where(C.notna()).stack() == v).mean()), 1) for v in (1, -1, 0)]
out["3 without the best 20 days"] = ok(d.drop(d.nlargest(20).index)); out["3 by half-year"] = {str(k.date()): fast.sh(v) for k, v in d.resample("6MS")}; one = {x: fast.sh((lambda z: z[z.ne(0).idxmax():])(sharpe(pos, cols=[x]))) for x in C}; out["3, 6 each coin alone"] = one
out["4 hours late"] = {k: ok(sharpe(pos, k)) for k in (1, 2, 3, 4, 8)}; v = S.load(fast.COINS)["value"].reindex(C.index)[list(C)].rolling(720, min_periods=100).mean().where(C.notna()); rk = v.rank(axis=1, pct=True)
for nm, m in (("largest half by traded value", rk > .5), ("smallest half", rk <= .5)): out[f"4 {nm}"] = {k: ok(sharpe(pos.where(m, 0), k)) for k in (0, 1)}
out["5 at 15 and 20 bps"] = {k: ok(sharpe(pos, 0, k * 1e-4)) for k in (15, 20)}
R = json.dumps(out, indent=1, default=str); (W.RES / "doubt.json").write_text(R + "\n"); print(R)
