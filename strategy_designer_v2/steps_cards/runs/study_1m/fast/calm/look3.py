"""Dig 2, calm, third look: the two signals that met look2's mark, attacked; and why the bot catches nothing in calm.   VENV_PYTHON calm/look3.py two|falls|bot   -> calm/tables/
Written before looking. The scan of look2 gave 17 cells of 240 at 2 errors where luck gives 14: so the two are suspects first.
TWO: (R) in calm, a coin that did better than the average coin over the last day does worse the next (rank link -0.037, 3.3 errors); (V) dollars traded over 24 h above their 30 days: the coin rises the next day (+0.042 in calm, +0.072 in agitation).
 1. YEARS AND COINS NEVER USED FOR IT: 2018-09 to 2021, the 25 most traded at the time on Binance spot (scales/at_the_time.py), hours; same definitions, the state's limits from that list's year before. TRUE if the sign is the same and 2 errors or more pooled over 2018-21.
 2. IN MONEY, 2022-26 perpetuals: next 1 day, by fifth of the signal within the state, less the average coin for R, bps; the outer fifths apart; one hour later instead of 15 minutes; next 4 h, 1 d, 2 d, 3 d.
 3. The two factors: R as pairs (sell the best fifth, buy the worst, coins calm at midnight UTC, held a day, renewed each midnight, equal parts): bps a dollar traded before costs, dollars traded a day for a dollar held, by year; the cost it would need. V: buy the top fifth.
FALLS: size/'s fact (after a FALL calm goes on, agitation comes back) on 2022-26 perpetuals: next day after a day's rise, after a fall, by state and year, less the average day; the whole move and the own part.
BOT: in calm, 2022-26: with or against the coin's last day and last 30 days; each strategy's caught % in calm against agitation is not in the positions file (bars only): by bar 1d, 4h, 1h; and how much of the bot's bets of the day are TAKEN in calm against carried into it (held the same way the day before).
EXPECTED: R true, about 10 bps on the outer fifths, under its cost; V weak; falls in calm no longer go on every year; the bot carries bets into calm rather than taking them there."""
import json, sys, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
import look1 as L, look2 as M
from look1 import T, YS, N, HERE
def wkm(v, ix):
    W = pd.factorize(ix.to_period("W"))[0]; ok = np.isfinite(v); s, c = np.bincount(W, np.where(ok, v, 0).sum(1)), np.bincount(W, ok.sum(1)); a = s.sum() / c.sum(); return float(a), float(a / (((s - a * c) ** 2).sum() ** .5 / c.sum()))
def link(sig, x, on, ix): g = sig.where(on & x.notna()); rk = (g.rank(pct=True) - .5) * 12 ** .5; xr = x.where(on); return ((rk * xr / xr.stack().std()).to_numpy())
def two():
    R = {}; sys.path.insert(0, str(HERE.parent / "scales")); import at_the_time as AT
    px = AT.merged("1h"); Mb = AT.members(px, "1h"); H, V = px["close"], px["value"]; a = H.pct_change(fill_method=None).abs(); q = a.rolling(24, min_periods=20).mean() / a.rolling(720, min_periods=600).mean(); lo, hi = L.limits(q.where(Mb), .2), L.limits(q.where(Mb), .8); S = pd.DataFrame(np.where(q.lt(lo, axis=0), 0, np.where(q.gt(hi, axis=0), 2, 1)), q.index, q.columns).where(q.notna() & Mb & lo.notna().to_numpy()[:, None])
    m1 = (H / H.shift(24) - 1).where(Mb); F = {"R: last day less the average coin": m1.sub(m1.mean(axis=1), axis=0), "V: dollars 24 h / 30 d": V.rolling(24, min_periods=20).mean() / V.rolling(720, min_periods=600).mean()}; u = a.rolling(720, min_periods=600).mean(); ev = (H.index.hour % 4 == 3) & (H.index >= "2018-09"); nx = {"4 h": 4, "1 d": 24}
    for h, k in nx.items():
        x = ((H.shift(-(k + 1)) / H.shift(-1) - 1) / u).clip(-15 * k ** .5, 15 * k ** .5)[ev]
        for n, f in F.items():
            for j in (0, 2): v = link(f[ev], x, S[ev] == j, x.index); R[f"1. {n}, next {h}, {N[j]}: 2018 to 2021, then pooled (errors)"] = [tuple(round(z, 3) for z in wkm(v[x.index.year == y], x.index[x.index.year == y])) for y in range(2018, 2022)] + [tuple(round(z, 3) for z in wkm(v, x.index))]
    C, H, S, q, V, K = M.hourly(); pos = C.index.get_indexer(H.index + pd.Timedelta("45min")); m1 = H / H.shift(24) - 1; F = {"R": m1.sub(m1.mean(axis=1), axis=0), "V": V.rolling(24).mean() / V.rolling(720, min_periods=600).mean()}; ev = (H.index.hour % 4 == 3) & (H.index >= "2022"); E = H.index[ev]
    for n, f in F.items():
        for j in (0, 2):
            on = S[ev] == j
            for h, k, d in (("4 h", 16, 1), ("1 d", 96, 1), ("1 d, one hour late", 96, 5), ("2 d", 192, 1), ("3 d", 288, 1)):
                x = pd.DataFrame((C.shift(-(k + d)) / C.shift(-d) - 1).to_numpy()[pos], H.index, H.columns)[ev]; x = 1e4 * (x.sub(x.mean(axis=1), axis=0)); g = f[ev].where(on & x.notna()); b = np.ceil(g.rank(pct=True) * 5); out = [f"{(lambda t: f'{t[0]:.0f} ({t[1]:+.1f})')(wkm(x.where(b == i).to_numpy(), E))}" for i in range(1, 6)]; R[f"2. {n}, {N[j]}, next {h}: bps less the average coin, by fifth, lowest first (errors)"] = out
                if h == "1 d": R[f"2. {n}, {N[j]}: highest less lowest fifth, by year, bps"] = [round(float(np.nanmean(x[b == 5][E.year == y])) - float(np.nanmean(x[b == 1][E.year == y]))) for y in YS]
    mid = H.index.hour == 23; Q = F["R"][mid].where(S[mid] == 0)["2022":]; r = pd.DataFrame((C.shift(-97) / C.shift(-1) - 1).to_numpy()[pos], H.index, H.columns)[mid].reindex(Q.index); n = Q.notna().sum(axis=1); rk = Q.rank(axis=1, pct=True); w = pd.DataFrame(0., Q.index, Q.columns); lo5, hi5 = rk.le(.2), rk.gt(.8); ok = n >= 5; w = (lo5.div(lo5.sum(axis=1).replace(0, np.nan), axis=0) - hi5.div(hi5.sum(axis=1).replace(0, np.nan), axis=0)).where(ok, 0).fillna(0) / 2; g = (w * r).sum(axis=1); tr = w.diff().abs().sum(axis=1); K1 = L.cost()
    for y in (*YS, "all"): z = slice(str(y), str(y)) if y != "all" else slice(None); c = sum((w.loc[z].diff().abs()[q_] * float(K1.loc[q_, y if y != "all" else 2025])).sum() for q_ in w) / tr.loc[z].sum(); R[f"3. R as pairs in calm, {y}: bps a dollar traded before costs, true cost, dollars traded a day per dollar held, days with 5 calm coins of 100, t"] = [round(1e4 * float(g.loc[z].sum() / tr.loc[z].sum()), 1), round(float(c), 1), round(float(tr.loc[z][ok.loc[z]].mean()), 2), round(100 * float(ok.loc[z].mean())), round(float(g.loc[z].mean() / g.loc[z].std() * len(g.loc[z]) ** .5), 1)]
    for a, v in R.items(): print(a, "|", v)
    (T / "two.json").write_text(json.dumps(R, indent=1, default=str) + "\n")
def falls():
    C, H, S, q, V, K = M.hourly(); pos = C.index.get_indexer(H.index + pd.Timedelta("45min")); ev = (H.index.hour % 4 == 3) & (H.index >= "2022"); E = H.index[ev]; m = (H / H.shift(24) - 1)[ev]; x = 1e4 * pd.DataFrame((C.shift(-97) / C.shift(-1) - 1).to_numpy()[pos], H.index, H.columns)[ev]; own = x.sub(x.mean(axis=1), axis=0); md = ["| Next day, bps | State | After | " + " | ".join(map(str, YS)) + " | All (errors) |", "|---" * 9 + "|"]
    for nm, v in (("less the year's average day", x - x.groupby(E.year).transform(lambda z: z).stack().groupby(level=0).mean().groupby(lambda t: t.year).transform("mean").reindex(E).to_numpy()[:, None]), ("less the average coin", own)):
        for j in range(3):
            for w, c in (("a rise", m > 0), ("a fall", m < 0)): z = v.where(c & (S[ev] == j)); md.append(f"| {nm} | {N[j]} | {w} | " + " | ".join((lambda t: f"{t[0]:.0f} ({t[1]:+.1f})")(wkm(z[E.year == y].to_numpy(), E[E.year == y])) for y in YS) + " | " + (lambda t: f"{t[0]:.0f} ({t[1]:+.1f})")(wkm(z.to_numpy(), E)) + " |")
    print("\n".join(md)); (T / "falls.md").write_text("\n".join(md) + "\n")
def bot():
    import fast; X = pd.concat([pd.read_csv(HERE.parent / f, parse_dates=["day"]) for f in ("bot_positions_to_2021.csv.gz", "bot_positions_from_2022.csv.gz")]); H = pd.concat([fast.panel("1h")["close"], fast.panel("1h", observe=True)["close"]["2022":]]); H = H[~H.index.duplicated()]; S, _ = L.states(H); at = lambda z: z[z.index.hour == 23].pipe(lambda u: u.set_axis(u.index.normalize() + pd.Timedelta("1D"))).stack(); D = H[H.index.hour == 23].pipe(lambda u: u.set_axis(u.index.normalize())); mv = D.pct_change(fill_method=None).stack(); X = X.sort_values(["bar", "coin", "day"]); X["was"] = X.groupby(["bar", "coin"]).held.shift(); i = pd.MultiIndex.from_arrays([X.day, X.coin])
    X["st"], X["mv"], X["d1"], X["d30"] = at(S).reindex(i).to_numpy(), mv.reindex(i).to_numpy(), at(H / H.shift(24) - 1).reindex(i).to_numpy(), at(H / H.shift(720) - 1).reindex(i).to_numpy(); X["a"] = X.held.abs(); s = np.sign(X.held); X["carried"] = np.sign(X.was) == s; X = X[(X.day >= "2022") & (X.a > 0) & X.mv.notna() & X.st.notna()]; s = np.sign(X.held); rows = []
    for lab, m in {"all": X.a > 0, "with the last day": s * X.d1 > 0, "against it": s * X.d1 < 0, "with the last 30 days": s * X.d30 > 0, "against them": s * X.d30 < 0, "long": s > 0, "short": s < 0, "carried in from the day before": X.carried, "new that day": ~X.carried, "daily strategies": X.bar == "1d", "4-hour": X.bar == "4h", "hourly": X.bar == "1h"}.items():
        r = {"bets": lab}
        for j in (0, 2): z = X[m & (X.st == j)]; h = z.a.sum(); d = z.groupby("day")[["gross", "a"]].sum(); g = d.gross.sum() / h; r |= {f"{N[j]}: share of the money, %": round(100 * h / X.a[X.st == j].sum()), f"{N[j]}: caught %": round(100 * z.gross.sum() / (z.a * z.mv.abs()).sum(), 1), f"{N[j]}: before costs bps": round(1e4 * g, 1), f"{N[j]}: error": round(1e4 * float(((d.gross - g * d.a) ** 2).sum() ** .5 / h), 1)}
        rows.append(r)
    O = pd.DataFrame(rows); O.to_csv(T / "bot_why.csv", index=False); print(O.to_string())
if __name__ == "__main__": globals()[sys.argv[1]]()
