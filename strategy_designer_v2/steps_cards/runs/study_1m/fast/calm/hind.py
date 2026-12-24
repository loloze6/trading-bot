"""Dig 2, sixteenth look: does "the rest" (the choice of days the plain trend does not explain) exist without hindsight, and what is it?   VENV_PYTHON calm/hind.py cache|hind|what   -> calm/tables/hind_*.csv
Written before looking.
SPLIT, as in longs.py: E = an idea's net side at midnight (mean over its coins of the position held), M = the average coin's day (our 25). E = a sum of ten plain things of the average coin known at midnight (ranks, fitted on the idea's days before 2022 only) + REST. TIMING of a part = (part less its mean in the period) x M.
CACHE: the 748 ideas ever tried that have bars, failures in (final coins out, accounts at 0 stopped as in falling/pool/sides.py): E by day, ~/fade_cache/ideas_side.pkl.
HIND: books of ideas by bar (1d, 4h, 1h), each idea's E divided by the swing of (E x M) before 2022, so that each weighs the same, averaged over the ideas; read on 2022-24 and 2025-26, never used to choose except where said:
 (all) every idea with 100 days held before 2022, no choice;   (failed) those of them that are not in the bot's replay;   (bot) those that are: hindsight, the comparison;
 (past gain) t of its net gain before 2022 at 2 or more;   (past rest) t of its REST timing before 2022 at 2 or more;   (past gain, failed) the first less the bot's.
 For each: ideas, TIMING of the ten and of the rest as yearly Sharpe (mean over swing x root 365) and t from weeks, 2018-21, 2022-24, 2025-26, 2022-26.
 "The rest" EXISTS WITHOUT HINDSIGHT if (past gain) or (all), daily ideas, has t of 2 or more over 2022-26. Two chances: noted. Ideas were still written by people who knew all years: this removes the choice, not the writing.
WHAT: the bot's own daily strategies (bot_by_strategy files, weighted): timing of the rest by strategy: how many above 0, share of the five best, link of their rests two by two; by weekday of the day earned; by family of name words (weekend and weekday; bounce after falls; volume and breakout; chop; others); after a fall or rise; agitated or not; best 5 % of days.
 Then an eleventh thing if one stands out: its share of the rest.
EXPECTED: (all) and (failed) t about 1, (past gain) about 1.5, bot 3: half of it is hindsight. What: many strategies, little alike; weekdays (their names say Thursday, Saturday)."""
import sys, json, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import look5 as F
from look1 import T, HERE
from look5 import ratio
from look4 import save
CA = Path.home() / "fade_cache/ideas_side.pkl"; PS = {"2018-21": ("2018-09", "2021"), "2022-24": ("2022", "2024"), "2025-26": ("2025", "2026-08"), "2022-26": ("2022", "2026-08")}
def one(a):
    k, f = a; b = pd.read_csv(f, usecols=["coin", "window", "timestamp", "position", "value"]); b = b[~b.coin.isin([c + "USD" for c in ("ICP", "CVX", "QNT", "MANA")])]
    if b.empty: return k, None
    b["t"] = pd.to_datetime(b.timestamp, format="ISO8601", utc=True).dt.tz_localize(None); b = b.sort_values(["coin", "window", "t"]); g = b.groupby(["coin", "window"]); dead = (b.value <= 0).groupby([b.coin, b.window]).cumsum(); b["p"] = g.position.shift(1).fillna(0).where(dead == 0, 0.); b["day"] = b.t.dt.normalize(); z = b.drop_duplicates(["coin", "day"]); return k, z.groupby("day").p.mean()     # first bar of the day: the position held into it = held at midnight
def cache():
    sys.path.insert(0, str(HERE.parent / "fade")); import data; I = pd.read_pickle(Path.home() / "fade_cache/ideas_clean.pkl"); fs = [(f.parent.name, f) for f in sorted(data.STEPS.glob("04_backtest/*/backtests/*/chart_bars.csv.gz")) if f.parent.name in I]
    with ProcessPoolExecutor(4) as ex: D = {k: v for k, v in ex.map(one, dict(fs).items(), chunksize=4) if v is not None}
    pd.to_pickle(D, CA); print(len(fs), len(D))
def market():
    X, D, m, rel, at = F.pos(); M = m.mean(axis=1); l = np.log1p(M).cumsum(); m1 = m.abs().mean(axis=1); K = pd.DataFrame({**{f"m{k}": l - l.shift(k) for k in (1, 3, 7, 30, 90)}, "high": l - l.rolling(30).max(), "up": (D > D.shift(30)).where(D.shift(30).notna()).mean(axis=1), "ag": (m.abs().rolling(3).mean() / m.abs().rolling(30, min_periods=20).mean()).mean(axis=1), "sw": m1.rolling(10).mean() / m1.rolling(90, min_periods=70).mean(), "alike": (M ** 2).rolling(5).mean() / (m ** 2).mean(axis=1).rolling(5).mean()}).shift(1)["2016":"2026-08"].dropna(); tr = np.asarray(K.index < "2022"); Q = K.apply(lambda c: np.searchsorted(np.sort(c[tr].to_numpy()), c.to_numpy()) / tr.sum() - .5); return K, Q, M.reindex(K.index)
def split(E, Q):
    e = E.reindex(Q.index); ok = e.notna().to_numpy(); tr = ok & np.asarray(Q.index < "2022"); X = np.c_[np.ones(len(Q)), Q]; B = np.linalg.lstsq(X[tr], e[tr], rcond=None)[0]; f = pd.Series(X @ B, Q.index).where(ok); return f, e - f
def tim(e, M, a, b): z = e[a:b].dropna(); return (z - z.mean()) * M.reindex(z.index)
def tw(x): u, e = ratio(x, pd.Series(1., x.index), x.index.to_period("W")); return u / e if e > 0 else 0.
def hind():
    K, Q, M = market(); S = pd.read_pickle(CA); I = pd.read_pickle(Path.home() / "fade_cache/ideas_clean.pkl"); inbot = set(json.loads((HERE.parent / "bot_held_by_window.json").read_text())["names"].values()); inbot = {n.split("_run__")[-1] for n in inbot}; q = {}; P = {}
    for k, e in S.items():
        old = e[:"2021"].reindex(Q[:"2021"].index).dropna()
        if (old != 0).sum() < 100 or (e["2022":] != 0).sum() < 20: continue
        f, r = split(e, Q); sd = (old * M.reindex(old.index)).std()
        if not sd > 0: continue
        n = I[k].net[:"2021"].dropna(); P[k] = (f / sd, r / sd); q[k] = {"bar": k.rsplit("_", 1)[1], "bot": k in inbot, "tg": n.mean() / n.std() * len(n) ** .5, "tr": tw(tim(r, M, None, "2021")), "depth": k.split("_")[1:] and k.count(".")}
    q = pd.DataFrame(q).T; print("ideas kept", len(q), q.bar.value_counts().to_dict(), "in the bot", int(q.bot.sum()), "of", len(inbot)); bt = q.bot.astype(bool); R = []; sh = lambda x: float(x.mean() / x.std() * 365 ** .5)
    for bar in ("1d", "4h", "1h"):
        o = q.bar == bar
        for lab, s in {"all": o, "failed": o & ~bt, "bot (hindsight)": o & bt, "past gain": o & (q.tg >= 2), "past gain, failed": o & (q.tg >= 2) & ~bt, "past rest": o & (q.tr >= 2), "first ideas (no parent)": o & (q.depth == 0), "children, 1 or 2 deep": o & q.depth.isin([1, 2]), "children, 3 or deeper": o & (q.depth >= 3)}.items():
            ks = list(q.index[s])
            if len(ks) < 3: continue
            r = {"bar": bar, "ideas": lab, "number": len(ks)}
            for w, j in (("ten", 0), ("rest", 1)):
                B = pd.DataFrame({k: P[k][j] for k in ks}).mean(axis=1)
                for p, (a, b) in PS.items(): x = tim(B, M, a, b); r[f"{w} {p}"] = f"{sh(x):.2f} ({tw(x):+.1f})"
            one_ = [tw(tim(P[k][1], M, "2022", "2026-08")) for k in ks]; r["single ideas, rest 2022-26: share above 0 %, middle t"] = f"{100 * np.mean(np.array(one_) > 0):.0f}, {np.median(one_):+.2f}"; R.append(r)
    save(R, "hind"); q.to_csv(T / "hind_ideas.csv")
def control():
    """Added after hind's table was seen (every daily idea together: t 5.6 in 2022-26, failures in: too good to be believed as it is), before this one's result.
    1. SLID: the same book's rest slid in time by 60 days or more, 500 times: is a t of 5.6 rare?   2. MECH, written by nobody: the day's move of the average coin over its usual one, as a straight sum of the ten things, the weekday, and the last day's fall and rise times agitation, least squares on days before 2022 only;
    its TIMING on later days. If it has the same gain, the days could be told from the past alone; if not, the ideas' writers, who had read these years, are the likelier source.   3. link of the ideas' rest with MECH, and with each of its new things: what the rest is made of."""
    K, Q, M = market(); S = pd.read_pickle(CA); P = []
    for k, e in S.items():
        o = e[:"2021"].reindex(Q[:"2021"].index).dropna()
        if k.endswith("_1d") and (o != 0).sum() >= 100 and (e["2022":] != 0).sum() >= 20 and (sd := (o * M.reindex(o.index)).std()) > 0: P.append(split(e, Q)[1] / sd)
    B = pd.concat(P, axis=1).mean(axis=1); rng = np.random.default_rng(2); z = B["2022":"2026-08"].dropna(); t0 = tw(tim(z, M, "2022", "2026-08")); sl = [tw(tim(pd.Series(np.roll(z, int(rng.integers(60, len(z) - 60))), z.index), M, "2022", "2026-08")) for _ in range(500)]; print("t seen", round(t0, 2), "| slid: 5, 50, 95, 99.8 of 100", np.round(np.quantile(sl, [.05, .5, .95, .998]), 2))
    vol = M.abs().rolling(30).mean().shift(1); m1 = K.m1 / vol; ag = Q.ag + .5; W = pd.get_dummies(pd.Series(Q.index.dayofweek, Q.index)).astype(float).iloc[:, 1:]; W.columns = [f"weekday {c}" for c in W]; new = pd.concat([W, pd.DataFrame({"fall": m1.clip(upper=0).clip(lower=-4), "fall x agitation": m1.clip(-4, 0) * ag, "rise x agitation": m1.clip(0, 4) * ag})], axis=1); A = pd.concat([Q, new], axis=1).dropna(); y = (M / vol).clip(-4, 4).reindex(A.index); ok = y.notna(); A, y = A[ok], y[ok]; print('days without a move dropped', int((~ok).sum())); R = []
    for lab, X, tr in (("ten things", A[list(Q)], A.index < "2022"), ("ten + weekday + falls in agitation", A, A.index < "2022"), ("weekday + falls in agitation only", A[list(new)], A.index < "2022")):
        U = np.c_[np.ones(len(X)), X]; b = np.linalg.lstsq(U[tr], y[tr], rcond=None)[0]; f = pd.Series(U @ b, X.index) / vol.reindex(X.index); r = {"written by nobody": lab}
        for p, (a, c) in PS.items(): x = tim(f, M, a, c); r[p] = f"{float(x.mean() / x.std() * 365 ** .5):.2f} ({tw(x):+.1f})"
        r["link with the ideas' rest, 2022-26"] = round(float(f["2022":].corr(B["2022":])), 2); R.append(r)
    save(R, "hind_control"); C = pd.concat([new, Q], axis=1); B_ = B.dropna(); X = np.c_[np.ones(len(B_)), C.reindex(B_.index).fillna(0)]; tr = np.asarray(B_.index < "2022"); g = pd.Series(X @ np.linalg.lstsq(X[tr], B_[tr], rcond=None)[0], B_.index); R = []
    for lab, e in (("ideas' rest", B_), ("of it, weekday and falls in agitation", g), ("what is left", B_ - g)): R.append({"part": lab, "swing": round(float(e["2022":].std() / B_["2022":].std()), 2)} | {p: f"{100 * float(tim(e, M, a, c).mean() / tim(B_, M, '2022', '2026-08').mean()):.0f} ({tw(tim(e, M, a, c)):+.1f})" for p, (a, c) in PS.items()})
    print("gain, in % of the rest's own mean of 2022-26"); save(R, "hind_made_of")
def what():
    K, Q, M = market(); K = K["2018-09":]; Q = Q["2018-09":]; X = pd.concat([pd.read_csv(HERE.parent / f"bot_by_strategy_{f}.csv.gz", parse_dates=["day"]) for f in ("to_2021", "from_2022")]); n = X.groupby("day").coin.nunique(); nm = json.loads((HERE.parent / "bot_held_by_window.json").read_text())["names"]; X = X[X.bar == "1d"]; E = (100 * X.pivot_table(index="day", columns="strategy", values="held", aggfunc="sum").div(n, axis=0)).reindex(K.index).fillna(0)
    Q.index.name = None; tr = np.asarray(Q.index < "2022"); A = np.c_[np.ones(len(Q)), Q]; B = np.linalg.lstsq(A[tr], E.sum(axis=1)[tr], rcond=None)[0]; tot = E.sum(axis=1); rest = tot - A @ B; R = []; mean = {p: rest[a:b].mean() for p, (a, b) in PS.items()}
    def row(lab, g, f): r = {"cut": lab, "part": g}; [r.update({p: f(p, *PS[p])}) for p in ("2018-21", "2022-24", "2025-26")]; R.append(r)
    fm = lambda x, N: (lambda u: f"{100 * u[0]:.2f} ({u[0] / u[1]:+.1f})" if u[1] > 0 else "0")((float(x.sum() / N), float((x.groupby(x.index.to_period("W")).sum() ** 2).sum() ** .5 / N))); x_ = {p: tim(rest, M, a, b) for p, (a, b) in PS.items()}
    row("all", "rest", lambda p, a, b: fm(x_[p], len(x_[p])))
    for d, w in enumerate(["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]): row("weekday of the gain, bps on those days", w, lambda p, a, b: fm(x_[p][x_[p].index.dayofweek == d], int((x_[p].index.dayofweek == d).sum())))
    for lab, c in (("after a fall", K.m1 < 0), ("after a rise", K.m1 >= 0), ("agitation in its highest third", K.ag > K.ag.quantile(2 / 3)), ("lowest third", K.ag < K.ag.quantile(1 / 3))): row("day before, bps on those days", lab, lambda p, a, b: fm(x_[p][c.reindex(x_[p].index)], int(c.reindex(x_[p].index).sum())))
    row("few days?", "best 5 % of days, share %", lambda p, a, b: round(100 * x_[p].nlargest(len(x_[p]) // 20).sum() / x_[p].sum()))
    fam = {}
    for s in E: k = nm[s].rsplit("_", 1)[0].split("_")[-1] + " " + nm[s]; last = nm[s].split("_")[-2]; fam[s] = "weekday, weekend" if any(w in last for w in ("weekend", "saturday", "sunday", "thursday", "midweek", "friday", "monday", "week-")) else "bounce after a fall" if any(w in last for w in ("rebound", "bounce", "fall", "drop", "low-close", "reversal", "fade", "steep")) else "volume, breakout, burst" if any(w in last for w in ("heavy", "volume", "break", "surge", "burst", "squeeze", "range", "wide", "lift")) else "chop, calm" if any(w in last for w in ("chop", "calm")) else "others"
    Rs = pd.DataFrame({s: split(E[s], Q)[1] for s in E}); names = pd.Series(fam)
    for g in names.value_counts().index: v = Rs[names.index[names == g]].sum(axis=1); row(f"family by name ({(names == g).sum()} strategies)", g, lambda p, a, b: fm(tim(v, M, a, b), len(v[a:b])))
    G = pd.DataFrame({p: {s: 100 * float(tim(Rs[s][E[s] != 0] if False else Rs[s], M, a, b).mean()) for s in Rs if (E[s][a:b] != 0).sum() > 20} for p, (a, b) in PS.items()}); row("strategies", "held, above 0", lambda p, a, b: f"{G[p].count()}, {int((G[p] > 0).sum())}"); row("strategies", "five best, share %", lambda p, a, b: round(100 * G[p].nlargest(5).sum() / G[p].sum())); row("strategies", "middle link of two rests", lambda p, a, b: round(float((lambda c: np.nanmedian(c.to_numpy()[np.triu_indices(len(c), 1)]))(Rs.loc[a:b, G[p].dropna().index].corr())), 2))
    pd.set_option("display.max_colwidth", 60); save(R, "hind_what"); G["family"] = names; G["name"] = [nm[s].split("_")[-2] for s in G.index]; print("link of a strategy's rest 2022-24 with 2025-26:", round(G["2022-24"].corr(G["2025-26"], method="spearman"), 2)); G.sort_values("2022-26", ascending=False).round(3).to_csv(T / "hind_strategies.csv"); print(G.sort_values("2022-26", ascending=False).round(3).head(14).to_string())
if __name__ == "__main__": pd.set_option("display.width", 280); globals()[sys.argv[1]]()
