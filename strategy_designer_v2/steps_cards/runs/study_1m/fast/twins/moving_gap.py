"""Twins, step back 3: the gap measured against its own recent average, not from a fixed date.   VENV_PYTHON -W ignore twins/moving_gap.py
Why: from a fixed date a slow drift between two coins counts as a gap, and 52 to 83 of 100 never close (RUN.md). Against its recent average only the FAST part of a gap counts.
THE RULE, written before its result (2026-12-24): pairs of twins.py (3 months of learning, renewed on the 1st of the month, closest tenth, 5 to 20), decided every hour.
Gap = log(A / B); z = (gap - its average over the last W days) / its standard deviation over the same W days, both to that hour. In at |z| of 2 or more against it;
out when z is back to 0 or past, or at the renewal. Equal money, 1/20 a pair, never changed.
VARIANTS: W 5, 10, 30 days x (wide list with price steps of 5 bps or less: break_it.py; the 25 coins the bot trades, Kraken) = 6. Count 77 + 6 = 83, plus the 6 delays of
first_hour.py = 89. BAR t 3.3 (up to 100), one bar late above 0, 3 years of 4; both lists must be above 0.
EXPECTED: more trades, right more often, before costs a little, after costs nothing. WRONG if the gain a dollar traded is under 9.5 bps.
Why this can't leak: average and swing use closes to the bar decided on; pairs from days before the renewal; the position earns from the next hour."""
from break_it import *
def pos_moving(C, V, W, ok=None):
    D, Vd = C.resample("D").last(), V.resample("D").sum() if V is not None else None; F = np.log(C.ffill()); idx = C.index; cols = {c: k for k, c in enumerate(C)}; pos = np.zeros(C.shape); R = renewals(C, 3, 1); w = W * 24
    dead = {c: C[c].last_valid_index() for c in C}
    for T, T1 in zip(R, R[1:] + [idx[-1] + pd.Timedelta("1h")]):
        k = [c for c in C if ok is None or c.split("_")[0] in ok[T]]
        if len(k) < 6: continue
        ps, _ = pairs_at(D[k], Vd[k] if V is not None else None, T, 3); s, e = idx.searchsorted(T), idx.searchsorted(T1); a = max(s - w, 0)
        for p, q, _ in ps:
            g = (F[p] - F[q]).iloc[a:e]; z = ((g - g.rolling(w, min_periods=int(.9 * w)).mean()) / g.rolling(w, min_periods=int(.9 * w)).std()).to_numpy()[s - a:]; last = idx.searchsorted(min(dead[p], dead[q])) - s; h = 0; out = np.zeros(e - s)
            for i, x in enumerate(z):
                if i > last: break
                if h and x * h >= 0: h = 0
                if not h and abs(x) >= 2: h = -np.sign(x)
                out[i] = h
            pos[s:e, cols[p]] += out / SLOTS; pos[s:e, cols[q]] -= out / SLOTS
    return pd.DataFrame(pos, idx, C.columns)
def mv(j):
    l, W = j; C, V = data(l); ok = None
    if l == "wide": ok = {T: {c for c, s in d.items() if s <= 5e-4} for T, d in steps(renewals(C, 3, 1)).items()}
    r, _ = money(C, pos_moving(C, V, W, ok), f"{l} moving {W} days", unit=1., start="2017-12-01" if l == "wide" else "2016"); print(json.dumps(r), flush=True); return r
if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(3) as ex: (HERE / "moving_gap.json").write_text(json.dumps(list(ex.map(mv, [(l, W) for l in ("wide", "ours") for W in (5, 10, 30)])), indent=1) + "\n")
