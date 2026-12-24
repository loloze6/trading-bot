"""Dig 2, tenth look: what tells, DURING a stretch, that moves will cancel out?   VENV_PYTHON calm/straight.py level|goes|bot   -> calm/tables/straight_*.csv
Written before looking. "Moving and going nowhere" made flat months poor; twelve months are too few, so stretches of 5, 10 and 20 days, one begun every day.
STRAIGHT of a stretch = how far the price went over how much it moved = |sum of the hourly moves| / sum of |hourly moves|. 1 = one way all along, 0 = back where it was. For the AVERAGE coin (mean hourly move of the 25), for each COIN, and for each coin's OWN part (less the average coin).
LUCK here = the same hours with their ways drawn at random (one draw an hour for all coins, so that sizes and what is common stay as they were), 200 times.
LEVEL: mean straightness by year over luck's. Above: moves go on more than chance; about 1: cancelling out IS what chance does, and flat months are bad luck.
LASTS: rank link between a stretch and the next one (no day shared), by year, for the three; errors from blocks of 3 stretch lengths; luck's own link beside (large moves come together, which alone could make straightness look lasting).
GOES WITH IT: what is known at a stretch's end against (a) how straight the NEXT one is, (b) what FOLLOWING the last stretch's way pays in the next, in the coin's usual moves. Known: its straightness; the average coin's straightness; agitation (24 h over 30 days); swing (10 over 90 days); how ALIKE the coins moved (variance of the average coin's hourly
 move over the mean variance, 5 days); dollars traded 5 over 30 days; funding (5 days, signed; its size); open contracts, change in coins over the stretch (from 2022); the coin's 30-day move, signed; its size.
 11 things x 2 answers x 3 lengths x (coins, average coin) = 132 cells a period. A FACT: same sign and 2 errors in BOTH periods, and in at least 4 of the 5 years. Luck for the count: each block's sign drawn at random, 200 times.
BOT, last: its bps a unit held a day in the stretches cut in fifths by the average coin's straightness of the SAME stretch (does the premise hold?), of the stretch BEFORE, and by whatever passed in GOES.
Periods: 2018-07 to 2021 (Kraken hourly, the panel) and 2022 to 2026-08 (Binance perpetuals, hourly). Order book: belongs to dig `book`, not read here.
EXPECTED: level about 1.0 of luck, a little over for the average coin at 20 days; no lasting (link under 0.05); alike and agitation the only ones with something; the bot earns two or three times more in the straight fifth, and nothing tells it before.
Why this can't leak: everything known is read at the stretch's end; the next one starts there; fifths and ranks use all years, so they describe."""
import sys, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
import look1 as L
from look1 import T, YS, HERE
from look4 import save
from pathlib import Path
import fast
ER = {"2018-21": ("2018-07-01", "2021-12-31"), "2022-26": ("2022-01-01", "2026-08-31")}; LS = (5, 10, 20); rng = np.random.default_rng(1); OPEN = len(list((Path.home() / "perp_15m/open").glob("*.pkl"))) >= 25
def data(e):
    if e == "2018-21": P = fast.panel("1h"); H, V = P["close"], P["close"] * P["volume"]
    else: C = L.closes(); H = C[C.index.minute == 45]; H.index = H.index - pd.Timedelta("45min"); V = L.closes("value").resample("h").sum(min_count=1)
    H = H["2018":]; r = np.log(H).diff().where(lambda z: z.abs() < 1.5); return r, V.reindex(H.index)
def parts(r): a = r.mean(axis=1).where(r.notna().sum(axis=1) >= 5); return {"average coin": a.to_frame("avg"), "coins": r, "own part": r.sub(a, axis=0)}
def daily(x): d = x.index.normalize(); n = x.notna().groupby(d).sum(); return x.groupby(d).sum().where(n >= 20), x.abs().groupby(d).sum().where(n >= 20)
def roll(s, a, n): S, A = s.rolling(n).sum(), a.rolling(n).sum(); return (S.abs() / A).where(A > 0), S
def by(d, n): return pd.Series(np.arange(len(d)) // (3 * n), d)
def link(x, y, n, sel=None):
    if sel is not None: x, y = x[sel], y[sel]
    ok = x.notna() & y.notna(); x, y = x.where(ok), y.where(ok); g = lambda z: (z.stack().rank(pct=True).unstack().reindex(index=z.index, columns=z.columns) - .5) * 12 ** .5; v = g(x) * g(y); s, c = v.sum(axis=1), v.notna().sum(axis=1); b = by(v.index, n); S, K = s.groupby(b).sum(), c.groupby(b).sum(); u = S.sum() / K.sum(); w = S - u * K; return float(u), float((w ** 2).sum() ** .5 / K.sum()), S, K
def yrs(e): return [str(y) for y in (range(2019, 2022) if e == "2018-21" else YS)]
def shuffled(x): return x.mul(rng.choice([-1., 1.], len(x)), axis=0)
def level_lasts():
    R, Q = [], []
    for e, (a, b) in ER.items():
        r, _ = data(e); D = {k: daily(x) for k, x in parts(r).items()}; lv, lk = {}, {}
        for i in range(-1, 200 if len(sys.argv) < 3 else int(sys.argv[2])):
            P = parts(r) if i < 0 else parts(shuffled(r))
            for k, x in P.items():
                s, m = daily(x)
                for n in LS:
                    E = roll(s, m, n)[0][a:b]; lv.setdefault((k, n), []).append([float(E.stack().mean())] + [float(E.loc[y].stack().mean()) for y in yrs(e)]); 
                    if i < 0: z = {y: link(E, E.shift(-n), n, slice(y, y)) for y in yrs(e)}; t = link(E, E.shift(-n), n); lk[k, n] = [t[0]]; Q.append({"years": e, "of": k, "days": n, "link with the next (errors)": f"{t[0]:+.3f} ({t[0] / t[1]:+.1f})", **{y: f"{v[0]:+.2f} ({v[0] / v[1]:+.1f})" for y, v in z.items()}})
                    else: lk[k, n].append(link(E, E.shift(-n), n)[0])
        for (k, n), v in lv.items(): v = np.array(v); lu = v[1:]; R.append({"years": e, "of": k, "days": n, "straight": round(v[0, 0], 3), "luck": round(lu[:, 0].mean(), 3), "over luck": round(v[0, 0] / lu[:, 0].mean(), 2), "place among luck %": round(100 * float((lu[:, 0] < v[0, 0]).mean())), **{y: f"{v[0, 1 + j] / lu[:, 1 + j].mean():.2f} ({100 * (lu[:, 1 + j] < v[0, 1 + j]).mean():.0f})" for j, y in enumerate(yrs(e))}})
        for q in Q:
            if q["years"] == e: l = np.array(lk[q["of"], q["days"]][1:]); q["luck: middle, 5 to 95 %"] = f"{np.median(l):+.3f}, {np.quantile(l, .05):+.3f} to {np.quantile(l, .95):+.3f}"
    save(R, "straight_level"); save(Q, "straight_lasts")
def known(e):
    r, V = data(e); s, m = daily(r); av = parts(r)["average coin"]; sa, ma = daily(av); d = s.index; h1 = r.abs(); ag = (h1.rolling(24, min_periods=20).mean() / h1.rolling(720, min_periods=600).mean()); ag = ag[ag.index.hour == 23]; ag.index = ag.index.normalize(); ag = ag.reindex(d); v2 = (r ** 2).groupby(r.index.normalize()).mean(); va = (av ** 2).groupby(av.index.normalize()).mean()["avg"]; one = lambda z: pd.DataFrame({c: z for c in r}); V = V.groupby(V.index.normalize()).sum(min_count=20).reindex(d)
    fu = fast.cs.funding(pd.date_range(d[0], d[-1]), list(r.columns)); fu.index.name = None; fu = fu.reindex(d); usual = m.rolling(30, min_periods=25).mean() / 24 ** .5; O = None
    if e != "2018-21" and OPEN: O = pd.DataFrame({c: pd.read_pickle(Path.home() / f"perp_15m/open/{c}.pkl").coins for c in r}).reindex(d)
    def F(n): E, S = roll(s, m, n); Ea, Sa = roll(sa, ma, n); f = {"its straightness": E, "the average coin's straightness": one(Ea.avg), "agitation": ag, "swing 10 / 90 days": m.rolling(10).mean() / m.rolling(90, min_periods=70).mean(), "how alike": one(va.rolling(5).mean() / v2.mean(axis=1).rolling(5).mean()), "dollars traded 5 / 30 days": V.rolling(5).mean() / V.rolling(30, min_periods=25).mean(), "funding, signed": fu.rolling(5).mean(), "size of funding": fu.rolling(5).mean().abs(), "30-day move, signed": s.rolling(30).sum() / usual, "size of the 30-day move": (s.rolling(30).sum() / usual).abs()}; f |= {"change of open contracts": np.log(O.where(O > 0)).diff(n)} if O is not None else {}; return f, E, S, Ea, Sa
    return F, usual, sa, ma, s, m
def goes():
    R = []; keep = {}
    for e, (a, b) in ER.items():
        F, us, sa, ma, *_ = known(e)
        for n in LS:
            f, E, S, Ea, Sa = F(n); nx = S.shift(-n); ua = ma.rolling(30, min_periods=25).mean() / 24 ** .5
            for of, tg in (("coins", {"next straightness": E.shift(-n), "following pays": np.sign(S) * nx / us}), ("average coin", {"next straightness": Ea.shift(-n), "following pays": np.sign(Sa) * Sa.shift(-n) / ua})):
                for k, x in f.items():
                    x = x if of == "coins" else (Ea if k == "its straightness" else x.mean(axis=1).to_frame("avg"))
                    if of == "average coin" and k == "the average coin's straightness": continue
                    for w, y in tg.items():
                        t = link(x[a:b], y[a:b], n); z = [link(x[a:b], y[a:b], n, slice(q, q)) for q in yrs(e)]; keep[e, of, n, k, w] = t; R.append({"known at the end": k, "against": w, "of": of, "days": n, "years": e, "link": t[0], "errors": t[0] / t[1], "by year": " ".join(f"{q[0]:+.2f}" for q in z), "same sign": sum(np.sign(q[0]) == np.sign(t[0]) for q in z)})
    O = pd.DataFrame(R); p = O.pivot_table(index=["known at the end", "against", "of", "days"], columns="years", values=["link", "errors", "same sign"]); p.columns = [f"{x} {y}" for x, y in p.columns]; yb = O.pivot(index=["known at the end", "against", "of", "days"], columns="years", values="by year"); p["2019-21 by year"], p["2022-26 by year"] = yb["2018-21"], yb["2022-26"]
    p["FACT"] = (p["errors 2018-21"].abs() >= 2) & (p["errors 2022-26"].abs() >= 2) & (np.sign(p["link 2018-21"]) == np.sign(p["link 2022-26"])) & (p["same sign 2022-26"] >= 4)
    for e in ER:
        q = [(S, K) for (x, *_), (_, _, S, K) in keep.items() if x == e]; lu = []
        for _ in range(200): lu.append(sum(abs((lambda s, k: (s.sum() / k.sum()) / (((s - s.sum() / k.sum() * k) ** 2).sum() ** .5 / k.sum()))(S * rng.choice([-1, 1], len(S)), K)) >= 2 for S, K in q))
        print(e, "cells", len(q), "at 2 errors", int((O[O.years == e].errors.abs() >= 2).sum()), "| luck middle, 95th", int(np.median(lu)), int(np.quantile(lu, .95)))
    p = p.round(3).reset_index(); p.to_csv(T / "straight_goes.csv", index=False); pd.set_option("display.width", 250); print(p[(p["errors 2018-21"].abs() >= 2) | (p["errors 2022-26"].abs() >= 2)].drop(columns=["same sign 2018-21"]).to_string())
def bot():
    X = pd.concat([pd.read_csv(HERE.parent / f, parse_dates=["day"]) for f in ("bot_positions_to_2021.csv.gz", "bot_positions_from_2022.csv.gz")]); X["a"] = X.held.abs(); X["net"] = X.gross - X.traded * 9.5e-4 * .82; X["n"] = X.groupby("day").coin.transform("nunique"); g = X.groupby("day").agg(gross=("gross", "sum"), net=("net", "sum"), a=("a", "sum")); g["acc"] = X.assign(z=X.net / X.n).groupby("day").z.sum(); R = []
    for e, (a, b) in ER.items():
        F, us, sa, ma, *_ = known(e); q = g.reindex(sa.index)
        for n in LS:
            f, E, S, Ea, Sa = F(n); G = q.rolling(n, min_periods=n).sum(); one = {"straightness of the SAME stretch": Ea.avg, "straightness of the stretch BEFORE": Ea.avg.shift(n), "same: straight and UP less straight and DOWN (signed)": (Ea.avg * np.sign(Sa.avg)), "how alike, before": f["how alike"].iloc[:, 0].shift(n), "agitation, before (mean of coins)": f["agitation"].mean(axis=1).shift(n)}
            for k, x in one.items():
                z = pd.concat([x.rename("x"), G], axis=1)[a:b].dropna(); c = pd.qcut(z.x.rank(method="first"), 5, labels=False); t = link(z[["x"]], z[["acc"]].set_axis(["x"], axis=1), n); R.append({"years": e, "days": n, "cut by": k, **{f"fifth {i + 1}": round(1e4 * float(z.gross[c == i].sum() / z.a[c == i].sum())) for i in range(5)}, "link with the bot's net gain": f"{t[0]:+.2f} ({t[0] / t[1]:+.1f})"})
    save(R, "straight_bot")
if __name__ == "__main__": pd.set_option("display.width", 250); {"level": level_lasts, "goes": goes, "bot": bot}[sys.argv[1]]()
