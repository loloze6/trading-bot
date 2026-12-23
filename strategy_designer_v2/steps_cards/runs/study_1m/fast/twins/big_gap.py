"""Twins, step back 2: the one kind of case of fast_gaps.py that passed (24-hour gap of 3 usual gaps, held 24 hours), as money.   VENV_PYTHON -W ignore twins/big_gap.py
Doubts written before: its t gave each DAY the same weight, which cannot be traded (at the first case of a day nobody knows how many follow); five coins at random did as
well as twins, so what is left may be "a coin against the others", not twins.
THE RULE, written before its result (2026-12-24): coins, twins, gap and usual gap of fast_gaps.py (L 24 hours, Z 3), decided at each hour's close. A case opens a bet
against the coin's gap; it lasts 24 hours after the LAST case the same way; a case the other way turns it. Every bet has the same size, whatever the number open.
3 VARIANTS: a) with its 5 twins the other way, a fifth each; b) with all the other coins of the list the other way, equal shares; c) the coin alone.
Count: 70 + 3 = 73. BAR: t 3.3 after costs in fast.py, earns one hour late, Sharpe above 0 in 3 of the years 2018 to 2021. Read only to 2021.
Shown beside, not variants, and none may replace the rule: lengths and thresholds a third shorter and longer, longs and shorts apart, the 5 best coins and 10 best days taken out.
Not counted against it but true: many of these coins had no perpetual to 2021, so the shorts could not all be had.
Why this can't leak: as fast_gaps.py; the position earns from the next hour."""
from fast_gaps import *
def positions(C, lists, L=24, Z=3., H=24, hedge="twins", way=0, raw=False):
    F = np.log(C.ffill(limit=3)); idx, cols = C.index, list(C); pos = np.zeros(C.shape); at = {c: k for k, c in enumerate(cols)}; R = list(lists)
    for T, T1 in zip(R, R[1:] + [idx[-1] + pd.Timedelta("1h")]):
        c, tw = lists[T]; s = max(idx.searchsorted(T) - 24 * 32, 0); e = idx.searchsorted(T1); x = F[c].to_numpy()[s:e]; n = len(c); o = idx.searchsorted(T) - s
        r = np.full_like(x, np.nan); r[L:] = x[L:] - x[:-L]; g = r if raw else r - r[:, tw].mean(axis=2); z = g / pd.DataFrame(g).rolling(720, min_periods=600).std().shift(1).to_numpy()
        ev = np.where(np.abs(z) >= Z, -np.sign(z), np.nan); ev[:o] = np.nan; b = pd.DataFrame(ev).ffill(limit=H - 1).fillna(0).to_numpy()[o:]
        if way: b = np.where(b == way, b, 0)
        M = np.eye(n)
        if hedge == "twins": M[np.arange(n)[:, None], tw] -= 1 / tw.shape[1]
        if hedge == "all": M -= (1 - np.eye(n)) / (n - 1)
        pos[s + o:e, [at[k] for k in c]] = b @ M
    return pd.DataFrame(pos, idx, cols)
def money(C, pos, name, unit=.2, start="2017-12-01"):
    used = [c for c in pos if pos[c].abs().sum() > 0]; X = C[used][start:]; live = X.ffill().notna() & X[::-1].ffill()[::-1].notna(); n = live.sum(axis=1); p = pos[used][start:] * unit; clip = float((p.abs() > 1).to_numpy().mean())
    px = fast.panel_from(X, "1h"); p = p.mul(n / len(used), axis=0); j = fast.judge(p, px, name, save=False, verbose=False); d, l = j["as decided"], j["1 bar late"]
    return {"name": name, "sharpe": d["sharpe"], "t": d["t"], "late": l["sharpe"], "gross": d["sharpe before costs"], "x2 cost": d["at double cost, sharpe"], "bps a dollar": d["earned per dollar traded, bps (cost 9.5)"], "bps a dollar late": l["earned per dollar traded, bps (cost 9.5)"], "won": d["won after costs, of 100"], "win/loss": d["average win / average loss, after costs"], "by year": d["sharpe by year"], "worst fall": d["worst fall %"], "bot": d.get("beside the bot"), "over size": clip}, (p, px)
def job(a):
    name, k = a; C, V = data("wide"); D, Vd = C.resample("D").last(), V.resample("D").sum(); ls = twin_lists(D, Vd, renewals(C, 3, 1)); r, (p, px) = money(C, positions(C, ls, **k), name); 
    if name[1:2] == ")":
        h, _, g, c, f, _, n = fast.run(p, px, 0); w = (g - c - f); by = w.sum().sort_values(ascending=False); day = lambda x: x.sum(axis=1).div(n).resample("D").sum()
        r["without its 5 best coins"] = {"coins": list(by.index[:5]), "sharpe": fast.sh(day(w.drop(columns=by.index[:5])))}; q = day(w); r["without its 10 best days"] = fast.sh(q.drop(q.nlargest(10).index))
    print(json.dumps(r), flush=True); return r
if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    J = [("a) twins", {}), ("b) all others", {"hedge": "all"}), ("c) alone", {"hedge": None})] + [(f"near: {k} {v}", {k: v}) for k, v in (("L", 16), ("L", 32), ("Z", 2.), ("Z", 4.), ("H", 16), ("H", 32))] + [("only buying the fallen", {"way": 1}), ("only selling the risen", {"way": -1})]
    with ProcessPoolExecutor(3) as ex: (HERE / "big_gap.json").write_text(json.dumps(list(ex.map(job, J)), indent=1) + "\n")
