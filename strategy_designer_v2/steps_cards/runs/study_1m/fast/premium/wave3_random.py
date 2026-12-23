"""Wave 3 beside chance: did leaving out the crowd's bets cost the bot MORE or LESS than leaving out as many at random?  STUDY_CACHE=/root/premium_cache VENV_PYTHON wave3_random.py
Asked by the study session; written before the run (2026-12-24). No new variant: wave3.py's 8 conditions, each beside 1,000 draws of the SAME condition moved in time (all coins
together, 30 days at least, going round from its first day): as long, as grouped, on as many coins; the days it falls on are chance.
The condition SORTS the bot's bets if under 5 of 100 draws give a Sharpe as good (its reverse: over 95). With 8 looks, 1 in 100 is asked to say it is more than luck.
Why this can't leak: as wave3.py; the moved conditions use the future on purpose, as noise."""
import json, numpy as np, pandas as pd, wave3 as v; fast = v.fast; C = v.C; one = v.pos * 0 + 1
h, r, g, c, f, t, n = fast.run(one, v.px); up = (r.where(h > 0, 0)).to_numpy(); live = (h > 0).to_numpy(); F = f.to_numpy(); Fs = fast.run(-one, v.px)[5].to_numpy(); N = n.to_numpy(); p = v.pos.where(C.notna()).ffill().fillna(0).to_numpy(); on = v.crowd.index.get_loc
def sharpe(m, a): q = np.where(live, np.roll(p * m, 1, 0), 0); q[0] = 0; d = (q * up - np.abs(np.diff(q, axis=0, prepend=0)) * fast.COST - np.where(q > 0, q * F, -q * Fs)).sum(1) / N; d = np.nan_to_num(d[a:]); return d.mean() / d.std() * 365 ** .5
def mult(q, s): return np.where(((p > 0) & (s * q > 1)) | ((p < 0) & (s * q < -1)), 0.0, 1.0)
us = lambda q, x: np.where((q > 0) & (p < 0), 0, np.where((q > 0) & (p > 0), x, 1.0)); T = {}
for k, q in (("crowd", v.crowd), ("paid", v.paid), ("market", v.market)):
    for s in (1, -1): T[k + (" left out" if s > 0 else " left out, reversed")] = (q, lambda z, s=s: mult(z, s))
T["us shorts"] = (v.us.astype(float), lambda z: us(z, 1)); T["us longs"] = (v.us.astype(float), lambda z: us(z, 1.5)); R = {}; rng = np.random.default_rng(3)
start = v.C.index.get_loc(pd.Timestamp("2018-09-03"))
for k, (q, m) in T.items():
    z = q.to_numpy(float); a = max(int(np.argmax(np.isfinite(z).any(1))), start); tail = z[a:]; full = np.full_like(z, np.nan)
    def play(x): y = full.copy(); y[a:] = x; u = m(np.nan_to_num(y)); return sharpe(u, a), float((np.abs(p * u)[a:]).sum() / np.abs(p[a:]).sum())
    s0, k0 = play(tail); D = np.array([play(np.roll(tail, j, 0)) for j in rng.integers(30, len(tail) - 30, 1000)]); plain = sharpe(np.ones_like(p), a)
    R[k] = {"from": str(C.index[a].date()), "plain": round(plain, 2), "with it": round(s0, 2), "at random: middle": round(float(np.median(D[:, 0])), 2), "5 and 95 of 100": [round(float(x), 2) for x in np.quantile(D[:, 0], [.05, .95])], "of 100 draws, as good": round(100 * float((D[:, 0] >= s0).mean()), 1), "money kept: with it, at random": [round(100 * k0), round(100 * float(np.median(D[:, 1])))]}; print(k, R[k], flush=True)
(v.w.HERE / "wave3_random.json").write_text(json.dumps(R, indent=0) + "\n")
