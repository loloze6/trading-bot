"""Wave 4: what waves 1 to 3 left open: US buyers coin by coin, funding over weeks, the funding's payment hours.  VENV_PYTHON wave4.py -> wave4.json
THE RULES, written and committed before the run (2026-12-24). 10 variants, 87 in all: THE BAR is t 3.3, earning one hour late, 3 of the 4 years 2018 to 2021 above 0.
    us ranked      a coin's Coinbase gap to Kraken (4 hours, z of 30 days, averaged over 24 hours) RANKED between coins, 5 at least, kept 24 and 72 h.
                   Expected: with (long where US buyers pay up most). If US buying is real coin by coin, this earns without betting on the whole market.
    carry ranked   the last 7 days of Binance funding, ranked between coins, kept 168 h. Expected: against (long the cheap to hold, short the dear, and paid for it)
    crowd week     the average coin's funding of 7 days, |z| of 90 days over 1.5, every coin, kept 72 h. Expected: against
    payment        where the running payment's rate has |z| over 2: a position in the last hour before the payment and the first after it (two hours held).
                   Expected: with the payers' exit before it, i.e. against the crowd
- Each both ways. carry, crowd and payment start in 2020: the question of wave1.py applies.
- WRONG if none passes: then the direction has one candidate and no second.
Why this can't leak: as wave1.py. `payment` reads the coin's premium index average since the last payment (what the rate is made of), known at the deciding hour, not the rate paid later."""
import json, numpy as np, pandas as pd, wave1 as w, wave2 as w2
fast, px, C, ix, co, K = w2.fast, w2.px, w2.C, w2.ix, w2.co, w2.K; cb, b = w.load("coinbase")["close"].reindex(ix), w.load("binance"); every = lambda s: pd.DataFrame(np.repeat(s.reindex(ix).to_numpy()[:, None], len(co), 1), ix, co).where(C.notna())
G = pd.DataFrame({c: w.z((cb[c] / K[c] - 1).rolling(4).mean()) for c in co if c in cb}).reindex(columns=co).rolling(24, min_periods=20).mean(); fund = w.signals(px)["fund"][1]; F7 = fund.rolling(168, min_periods=140).mean()
P = (sum(b["premium", k] for k in ("open", "high", "low", "close")) / 4).reindex(index=ix, columns=co); run = P.groupby(ix.floor("8h")).expanding().mean().droplevel(0).reindex(ix); q = w.z(run); dec = pd.Series(ix.hour % 8 == 6, ix)     # row of hour 6 ends at 7:00: decided there, held 7:00 to 9:00, the payment at 8:00
pay = np.sign(q).where(q.abs() > 2).where(dec, np.nan); pay = pay.where(~(dec & pay.isna().all(axis=1)), 0).ffill(limit=1).fillna(0); mk = F7.mean(axis=1).where(F7.notna().sum(axis=1) >= 3)
pos = {"us ranked 24h": (w.ranked(G, 24), 1), "us ranked 72h": (w.ranked(G, 72), 1), "carry ranked 168h": (w.ranked(F7, 168), -1), "crowd week 72h": (every(w.extreme(w.z(mk, 2160, 1440), 72, 1.5)), -1), "payment 2h": (pay, -1)}
V = {f"{k} {'with' if s > 0 else 'against'}{' *' if s == e else ''}": s * p for k, (p, e) in pos.items() for s in (1, -1)}
def one(j): n, p = j; return n, w.line(fast.judge(p, px, n, save=False, verbose=False))
if __name__ == "__main__":
    assert len(V) == 10
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(4) as ex: R = dict(ex.map(one, V.items()))
    w.table(R); (w.HERE / "wave4.json").write_text(json.dumps(R, indent=0) + "\n")
