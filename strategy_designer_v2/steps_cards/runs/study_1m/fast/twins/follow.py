"""Twins, step back 5: follow the coin that left, instead of betting against it.   TWINS_CACHE=DIR VENV_PYTHON -W ignore twins/follow.py money | table
Asked by the study session (2026-12-24) after reading break_it.py's table: on the bot's 25 coins the bet AGAINST lost 10 to 14 bps a dollar before costs, 21 one hour late.
THE RULE, written before its result, but thought of AFTER seeing that table, on the same coins and years: a t here is too high by construction.
- A coin whose 24-hour gap to its 5 twins is 3 usual gaps or more (fast_gaps.py): one hour later, take ITS side, its 5 twins the other way, a fifth each; until 24 hours after the last case.
- 2 VARIANTS: the bot's 25 coins on Binance's prices; on Kraken's. Count 99 + 2 = 101: THE BAR IS NOW t 3.6 (up to 300). One more hour late above 0, 3 years of 4 above 0, BOTH venues.
- Rule 17 of BRIEFS.md, not a variant: the same on the 25 coins most traded at the time, dead ones in: Sharpe 0.5 asked, and above 0 one more hour late. These 25 were picked as alive in 2026: a coin that
  leaves the others upwards and is known to have survived goes on more often than one picked at the time.
- Not in fast.py, said beside: the small trades that keep the sides equal, |position| x |move| x 9.5 bps a bar.
THE TABLE (`table`, a measure, no choice): the gap's next 24 hours, from one hour late, hedged, in the way of the gap, by rank of traded value at the time (1 to 10, 11 to 25, 26 to 50, 51 to 100),
gaps up and down apart, and inside each rank the bot's coins against the others. Twins are taken inside the 100 most traded. t on day averages.
IF size is the reason, the gain rises with the rank whoever the coin is. IF having survived is the reason, the bot's coins go on and the others of the SAME rank do not.
EXPECTED: about t 1.5 on both venues, under the bar; the list of the time gives less; survival explains more than size.
Why this can't leak: as big_gap.py; the entry is one hour after the case. The split by "the bot's coins" is hindsight on purpose: it measures the hindsight."""
from break_it import *
def lists(kind):
    if kind == "Kraken": C = fast.panel("1h")["close"]; V = pd.DataFrame(1., C.index, C.columns)
    else: C, V = data("wide")
    R = renewals(C, 3, 1); D, Vd = C.resample("D").last(), V.resample("D").sum()
    if kind == "Binance": k = [c for c in C if c in fast.COINS]; return C, twin_lists(D[k], Vd[k], R), Vd
    return C, twin_lists(D, Vd, R, top=25 if kind == "the time" else 50), Vd
def bet(j):
    name, kind, way = j; C, ls, _ = lists(kind); p = -positions(C, ls); p = p.shift(1).fillna(0)
    if way: p = -positions(C, ls, way=-way).shift(1).fillna(0)
    r, (q, px) = money(C, p, name); h, m, g, c, f, _, n = fast.run(q, px, 0); r["keeping sides equal, share of the cost paid"] = round(float((h.abs() * m.abs()).sum().sum() * fast.COST / c.sum().sum()), 2)
    d = (g - c - f).sum(axis=1).div(n).resample("D").sum(); r["distance"] = fast.distance(d["2018":]); print(json.dumps(r), flush=True); return name, r, d, (h.abs().sum(axis=1) > 0).resample("D").max()
def table():
    C, V = data("wide"); R = renewals(C, 3, 1); D, Vd = C.resample("D").last(), V.resample("D").sum(); ls = twin_lists(D, Vd, R, top=100); F = np.log(C.ffill(limit=3)); idx = C.index; out = []
    for T, T1 in zip(R, R[1:] + [idx[-1] + pd.Timedelta("1h")]):
        if T not in ls: continue
        c, tw = ls[T]; s = max(idx.searchsorted(T) - 800, 0); e = min(idx.searchsorted(T1) + 26, len(idx)); x = F[c].to_numpy()[s:e]; i = idx[s:e]; r = np.full_like(x, np.nan); r[24:] = x[24:] - x[:-24]; g = r - r[:, tw].mean(axis=2)
        z = g / pd.DataFrame(g).rolling(720, min_periods=600).std().shift(1).to_numpy(); f = np.full_like(x, np.nan); f[:-25] = np.exp(x[25:] - x[1:-24]) - 1; f = f - f[:, tw].mean(axis=2); a, b = np.nonzero((np.abs(z) >= 3) & np.isfinite(f) & ((i >= T) & (i < T1))[:, None])
        out.append(pd.DataFrame({"day": i[a].normalize(), "rank": b + 1, "ours": [c[k] in fast.COINS for k in b], "up": g[a, b] > 0, "gain": np.sign(g[a, b]) * f[a, b] * 1e4}))
    A = pd.concat(out); A["rank"] = pd.cut(A["rank"], [0, 10, 25, 50, 100], labels=["1 to 10", "11 to 25", "26 to 50", "51 to 100"]); rows = []
    for rk in list(A["rank"].cat.categories) + ["all"]:
        for who, m in (("all", A.ours | True), ("the bot's", A.ours), ("the others", ~A.ours)):
            q = A[m & ((A["rank"] == rk) | (rk == "all"))]; row = {"rank at the time": rk, "coins": who, "hours": len(q)}
            for w, y in (("both ways", q), ("gap up", q[q.up]), ("gap down", q[~q.up])): row |= {f"{w}, bps": round(y.gain.mean(), 0), f"{w}, day by day bps": round(y.gain.groupby(y.day).mean().mean(), 0), f"{w}, t": tt(y.gain, y.day, 24)}
            rows.append(row)
    t = pd.DataFrame(rows); t.to_csv(HERE / "follow_table.csv", index=False); print(t.to_string(index=False))
if __name__ == "__main__":
    if sys.argv[1] == "table": table()
    else:
        from concurrent.futures import ProcessPoolExecutor
        J = [("follow, bot's 25, Binance", "Binance", 0), ("follow, bot's 25, Kraken", "Kraken", 0), ("follow, 25 most traded at the time", "the time", 0)] + [(f"Kraken, only gaps {n}", "Kraken", w) for n, w in (("up", 1), ("down", -1))]
        with ProcessPoolExecutor(3) as ex: O = list(ex.map(bet, J))
        (HERE / "follow.json").write_text(json.dumps([o[1] for o in O], indent=1) + "\n"); pd.DataFrame({o[0]: o[2] for o in O}).to_csv(CACHE / "follow_daily.csv"); pd.DataFrame({o[0]: o[3] for o in O}).to_csv(CACHE / "follow_on.csv")
