"""Is it the error, or only being long while prices rose? The rule's own positions, turned by a random number of bars inside each calendar year (same trades, same time in the market, same coins).
  STUDY_CACHE=/root/crowd_data VENV_PYTHON -W ignore runs/study_1m/fast/crowd/timing.py NAME ...
Written before the result (2026-12-24): a check of rules already counted, no new variant; it can only take a rule away. 1,000 turns, before costs (they are the same). The TIMING IS REAL when
fewer than 5 turns in 100 earn as much as the rule. It is also read on Binance's own closes (fast.panel_from), asked: still t above 2.5 there for a rule that passed; and by event: the number of separate
stretches of the whole market (days with a position, joined when under 48 h apart), and the result without its 3 best ones.
Why this can't leak: a check on days to 2021 of positions already fixed; the turned positions are never traded."""
import json, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd
import crowd as K; fast = K.fast
def one(n):
    h_ = n in K.HOURLY; px = fast.panel("1h" if h_ else "1d"); X = K.extra() if h_ else None; pos = K.signal(n, px, X); h, r, g, c, f, t, live = fast.run(pos, px)
    R = r.div(live, axis=0).fillna(0).to_numpy(); P = h.to_numpy(); mine = (P * R).sum(); rng = np.random.default_rng(1); y = h.index.year.to_numpy(); draws = np.zeros(1000)
    for a in np.unique(y):
        m = y == a; p, q = P[m], R[m]; N = len(p)
        if not p.any(): continue
        # total of every turn at once, by the Fourier transform, coin by coin
        L = np.fft.irfft((np.conj(np.fft.rfft(p, axis=0)) * np.fft.rfft(q, axis=0)).sum(axis=1), N); draws += L[rng.integers(0, N, 1000)]
    out = {"earned before costs, % of the account": round(100 * float(mine), 1), "the same trades at random times, middle": round(100 * float(np.median(draws)), 1), "random as good, of 100": round(100 * float((draws >= mine).mean()), 1)}
    d = (g - c - f).sum(axis=1).div(live).fillna(0); on = h.abs().sum(axis=1) > 0; w = on[on].index; e = pd.Series((pd.Series(w).diff() > pd.Timedelta("48h")).cumsum().to_numpy(), index=w); ev = d[w].groupby(e).sum().sort_values()
    out |= {"events": len(ev), "events won": int((ev > 0).sum()), "after costs, %": round(100 * float(ev.sum()), 1), "without its 3 best events, %": round(100 * float(ev[:-3].sum()), 1)}
    if h_:
        b = X["close"].reindex(columns=px["close"].columns); q = fast.panel_from(b, "1h"); j = fast.judge(K.signal(n, q, X), q, n, save=False, verbose=False); out["on Binance's closes"] = {k: [j[k]["sharpe"], j[k]["t"]] for k in ("as decided", "1 bar late") if k in j}
        on2 = b.notna() & px["close"].notna(); b2 = b.where(on2); k2 = px["close"].where(on2); a0 = b2.dropna(how="all").index[0]     # the same coins and hours on both: is it the venue or the years?
        for nm, z in (("Kraken's closes, the same coins and hours", k2), ("Binance's closes, the same coins and hours", b2)):
            q = fast.panel_from(z[a0:], "1h"); j = fast.judge(pos.reindex_like(q["close"]).where(q["close"].notna()), q, n, save=False, verbose=False); out[nm + ", Kraken's signal"] = {k: [j[k]["sharpe"], j[k]["t"]] for k in ("as decided", "1 bar late") if k in j}
    return n, out
if __name__ == "__main__":
    with ProcessPoolExecutor(4) as ex: O = dict(ex.map(one, sys.argv[1:]))
    for n, o in O.items(): print(n, o)
    (K.HERE / "timing.json").write_text(json.dumps(O, indent=1) + "\n")
