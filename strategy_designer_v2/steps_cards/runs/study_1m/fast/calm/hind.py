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
    K, Q, M = market(); S = pd.read_pickle(CA); I = pd.read_pickle(Path.home() / "fade_cache/ideas_clean.pkl"); inbot = set(json.loads((HERE.parent / "bot_held_by_window.json").read_text())["names"].values()); q = {}; P = {}
    for k, e in S.items():
        old = e[:"2021"].reindex(Q[:"2021"].index).dropna()
        if (old != 0).sum() < 100 or (e["2022":] != 0).sum() < 20: continue
        f, r = split(e, Q); sd = (old * M.reindex(old.index)).std()
        if not sd > 0: continue
        n = I[k].net[:"2021"].dropna(); P[k] = (f / sd, r / sd); q[k] = {"bar": k.rsplit("_", 1)[1], "bot": k in inbot, "tg": n.mean() / n.std() * len(n) ** .5, "tr": tw(tim(r, M, None, "2021"))}
    q = pd.DataFrame(q).T; print("ideas kept", len(q), q.bar.value_counts().to_dict(), "in the bot", int(q.bot.sum()), "of", len(inbot)); bt = q.bot.astype(bool); R = []; sh = lambda x: float(x.mean() / x.std() * 365 ** .5)
    for bar in ("1d", "4h", "1h"):
        o = q.bar == bar
        for lab, s in {"all": o, "failed": o & ~bt, "bot (hindsight)": o & bt, "past gain": o & (q.tg >= 2), "past gain, failed": o & (q.tg >= 2) & ~bt, "past rest": o & (q.tr >= 2)}.items():
            ks = list(q.index[s])
            if len(ks) < 3: continue
            r = {"bar": bar, "ideas": lab, "number": len(ks)}
            for w, j in (("ten", 0), ("rest", 1)):
                B = pd.DataFrame({k: P[k][j] for k in ks}).mean(axis=1)
                for p, (a, b) in PS.items(): x = tim(B, M, a, b); r[f"{w} {p}"] = f"{sh(x):.2f} ({tw(x):+.1f})"
            one_ = [tw(tim(P[k][1], M, "2022", "2026-08")) for k in ks]; r["single ideas, rest 2022-26: share above 0 %, middle t"] = f"{100 * np.mean(np.array(one_) > 0):.0f}, {np.median(one_):+.2f}"; R.append(r)
    save(R, "hind"); q.to_csv(T / "hind_ideas.csv")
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
