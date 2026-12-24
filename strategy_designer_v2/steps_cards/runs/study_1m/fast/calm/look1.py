"""Dig 2, calm, first table: what prices DO in calm, how large the moves are for their cost, what the bot holds then.   VENV_PYTHON calm/look1.py prices|bot   -> calm/tables/
Facts, not verdicts (BRIEFS.md rules 19 to 21): 2022 to 2026-08 observed, each year apart; these years prove nothing alone. Definitions written before looking.
- STATE of a coin at an hour's close: its average hourly |move| of the last 24 hours, divided by its own of the last 30 days. CALM = the lowest fifth, AGITATED = the highest fifth of all coins' ratios in the year before the month; BETWEEN = the rest (as in size/).
- FOLLOW at a scale L (15 min, 1 h, 4 h, 16 h, 1 d, 3 d, 5 d): the next move of length L, starting one 15-minute bar later, counted + when it goes the way of the last move of length L, - when it comes back; average in bps, all coins equal. Above 0 = goes on, under 0 = comes back.
  Also for the OWN part: the coin's move less the average coin's. Read every L/4. Error from weeks.
- LUCK: 7 scales x 3 states x 5 years x 2 = 210 cells. The same with each week's sign drawn at random (200 times): how many cells reach 2 errors.
- SIZE FOR THE COST: the average |move| of length L in calm over the cost in and out (fast/spread/by_coin.csv, that coin and year). And the share of moves larger than twice that cost.
- THE BOT (its true positions, by day; state at the midnight before; Kraken's hours): in each state and year: money held; the coin's average |move| that day; CAUGHT = gain before costs / sum of held x |move|; before costs, costs and funding, net, bps a unit held a day; dollars traded a day per unit held.
  Net = caught x move - costs: which of the three makes calm empty?
EXPECTED: calm: small scales come back a little, days go on after falls only; moves half the size of agitated ones, 2 to 4 times the cost at 1 day; the bot: caught near 0 in calm, not only smaller moves."""
import json, sys, warnings; warnings.filterwarnings("ignore")
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE), str(HERE.parent), str(HERE.parent / "size")]; T = HERE / "tables"
SC = {"15 min": 1, "1 h": 4, "4 h": 16, "16 h": 64, "1 d": 96, "3 d": 288, "5 d": 480}; YS = range(2022, 2027); N = ("calm", "between", "agitated")
def closes(col="close"): import bars; return pd.DataFrame({c: bars.load(c)[col] for c in bars.coins()})
def limits(q, x):
    v = {}
    for m in q.index.to_period("M").unique(): z = q[m.start_time - pd.Timedelta("365D"):m.start_time - pd.Timedelta("1h")].stack(); v[m] = z.quantile(x) if len(z) > 2000 else np.nan
    return pd.Series(q.index.to_period("M").map(v), q.index).astype(float)
def states(H):
    a = H.pct_change(fill_method=None).abs(); q = a.rolling(24, min_periods=20).mean() / a.rolling(720, min_periods=600).mean(); lo, hi = limits(q, .2), limits(q, .8); s = pd.DataFrame(np.where(q.lt(lo, axis=0), 0, np.where(q.gt(hi, axis=0), 2, 1)), q.index, q.columns).where(q.notna() & lo.notna().to_numpy()[:, None]); return s, q
def cost():
    d = pd.read_csv(HERE.parent / "spread/by_coin.csv", index_col=0); return pd.DataFrame({y: pd.to_numeric(d[str(y)].astype(str).str.split("±").str[0], errors="coerce") for y in YS}).apply(lambda r: r.bfill().ffill(), axis=1)
def on15(s, idx): z = s.copy(); z.index = z.index + pd.Timedelta("1h") - pd.Timedelta("15min"); return z.reindex(idx).ffill(limit=3)     # an hour's state is known at its close = the close of its last quarter
def prices():
    C = closes(); H = C[C.index.minute == 45]; H.index = H.index - pd.Timedelta("45min"); S, q = states(H); S = on15(S, C.index); S.to_pickle(Path.home() / "perp_15m/state15.pkl"); q.to_pickle(Path.home() / "perp_15m/ratio.pkl"); rng = np.random.default_rng(0); K = cost(); yr, wk = C.index.year.to_numpy(), pd.factorize(C.index.to_period("W"))[0]; F, Z, flips = {}, {}, {}; R = {"share of hours calm, %": {y: round(100 * float((S.loc[str(y)] == 0).sum().sum() / S.loc[str(y)].notna().sum().sum())) for y in YS}}
    for n, L in SC.items():
        p, x = C / C.shift(L) - 1, C.shift(-(L + 1)) / C.shift(-1) - 1; mp, mx = p.mean(axis=1), x.mean(axis=1); every = np.arange(len(C)) % max(1, L // 4) == 0
        for part, a, b in (("whole", p, x), ("own", p.sub(mp, axis=0), x.sub(mx, axis=0))):
            v = (np.sign(a) * b).to_numpy()
            for j, st in enumerate(N):
                k = (S.to_numpy() == j) & np.isfinite(v) & every[:, None]
                for y in YS:
                    m = yr == y; s = np.where(k[m], v[m], 0).sum(1); c = k[m].sum(1); w = wk[m] - wk[m].min(); sw, cw = np.bincount(w, s), np.bincount(w, c); u = sw.sum() / cw.sum(); e = (((sw - u * cw) ** 2).sum()) ** .5 / cw.sum(); F[n, part, st, y] = (1e4 * u, 1e4 * e); flips[n, part, st, y] = (sw, cw)
                    if part == "whole": ax = np.abs(b.to_numpy()[m])[k[m]]; Z[n, st, y] = (1e4 * ax.mean(), float((ax / (2e-4 * np.broadcast_to(K.reindex(C.columns)[y].to_numpy(), k[m].shape)[k[m]]) if False else (np.abs(b.to_numpy()[m]) / (2e-4 * K.reindex(C.columns)[y].to_numpy()))[k[m]]).mean()), 100 * float(((np.abs(b.to_numpy()[m]) / (2e-4 * K.reindex(C.columns)[y].to_numpy()))[k[m]] > 2).mean()))
    f = pd.Series({k: v[0] for k, v in F.items()}); t = pd.Series({k: v[0] / v[1] for k, v in F.items()}); lk = []
    for _ in range(200): lk.append(sum(abs((lambda s, c: (s.sum() / c.sum()) / (((s - s.sum() / c.sum() * c) ** 2).sum() ** .5 / c.sum()))(sw * rng.choice([-1, 1], len(sw)), cw)) >= 2 for sw, cw in flips.values()))
    R["cells at 2 errors: seen, by luck (middle, 95th of 100), of"] = [int((t.abs() >= 2).sum()), int(np.median(lk)), int(np.quantile(lk, .95)), len(t)]; md = []
    for part in ("whole", "own"):
        md += [f"\n**{'The coin' if part == 'whole' else 'Its own part (less the average coin)'}: does the next move go on (+) or come back (-)? bps (errors)**\n| Scale | State | " + " | ".join(map(str, YS)) + " |\n" + "|---" * 7 + "|"]
        for n in SC:
            for st in ("calm", "agitated"): md.append(f"| {n} | {st} | " + " | ".join(f"{f[n, part, st, y]:.1f} ({t[n, part, st, y]:+.1f})" for y in YS) + " |")
    md += ["\n**How large is a move for its cost? average |move| bps; times the cost in and out; share over twice that cost, %**\n| Scale | State | " + " | ".join(map(str, YS)) + " |\n" + "|---" * 7 + "|"]
    for n in SC:
        for st in ("calm", "agitated"): md.append(f"| {n} | {st} | " + " | ".join(f"{Z[n, st, y][0]:.0f}; {Z[n, st, y][1]:.1f}x; {Z[n, st, y][2]:.0f}" for y in YS) + " |")
    (T / "prices.md").write_text("\n".join(md) + "\n"); pd.DataFrame({"bps": f, "errors": t}).to_csv(T / "follow.csv", float_format="%.3f"); (T / "prices.json").write_text(json.dumps(R, indent=1) + "\n"); print(R); print("\n".join(md))
def bot():
    import fast; X = pd.concat([pd.read_csv(HERE.parent / f, parse_dates=["day"]) for f in ("bot_positions_to_2021.csv.gz", "bot_positions_from_2022.csv.gz")]); H = pd.concat([fast.panel("1h")["close"], fast.panel("1h", observe=True)["close"]["2022":]]); H = H[~H.index.duplicated()]; S, _ = states(H); mid = lambda z: z[z.index.hour == 23].pipe(lambda u: u.set_axis(u.index.normalize() + pd.Timedelta("1D"))).stack(); i = pd.MultiIndex.from_arrays([X.day, X.coin]); D = H[H.index.hour == 23].pipe(lambda u: u.set_axis(u.index.normalize())).pct_change(fill_method=None).stack()
    X["st"], X["mv"] = mid(S).reindex(i).to_numpy(), D.reindex(i).to_numpy(); fu = fast.cs.funding(pd.date_range(X.day.min(), X.day.max()), sorted(X.coin.unique())); fu.index.name = None; X["fu"] = X.held * pd.Series(fu.stack().reindex(i).to_numpy()).fillna(pd.Series(np.where(X.held > 0, .000237, 0))).to_numpy(); X["c"] = X.traded * 9.5e-4 * .82; X["n"] = X.groupby("day").coin.transform("nunique"); X["y"] = X.day.dt.year; X["a"] = X.held.abs(); out = []
    for y, z0 in [("2018-21", X[X.y <= 2021]), *[(str(y), X[X.y == y]) for y in YS], ("2022-26", X[X.y >= 2022])]:
        for j, st in enumerate(N): z = z0[(z0.st == j) & (z0.a > 0) & z0.mv.notna()]; h = z.a.sum(); d = z.groupby("day")[["gross", "c", "fu", "a"]].sum(); net = d.gross - d.c - d.fu; e = 1e4 * float(((net - net.sum() / h * d.a) ** 2).sum() ** .5 / h); out.append({"years": y, "state": st, "money held, of 100": 100 * h / z0.a.sum(), "coin's |move| that day, bps": 1e4 * (z.a * z.mv.abs()).sum() / h, "caught %": 100 * z.gross.sum() / (z.a * z.mv.abs()).sum(), "before costs": 1e4 * z.gross.sum() / h, "costs": 1e4 * z.c.sum() / h, "funding": 1e4 * z.fu.sum() / h, "net": 1e4 * float(net.sum()) / h, "error": e, "traded a day / held": z.traded.sum() / h, "long, of 100": 100 * z.a[z.held > 0].sum() / h})
    O = pd.DataFrame(out).round(2); O.to_csv(T / "bot.csv", index=False); print(O.to_string())
if __name__ == "__main__": globals()[sys.argv[1]]()
