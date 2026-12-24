"""Direction 16, `filter`: which of the bot's own bets to take, and how large.
  VENV_PYTHON filter/filter.py run VARIANT [SEED]    one variant (SEED: the gains taught are shuffled among the bets first: the chain must then add nothing)     VENV_PYTHON filter/filter.py table
RULES, written 2026-12-24 before any result (BRIEFS.md rule 18 and Direction 16)
- Rows: the bot's 68,937 bets (bets.py), 2018-09 to 2024-12-31. Nothing from 2025 on is loaded.
- The size of a bet is decided once, when it opens, and kept to its end, so no trade is added. Daily strategies: with what is known at the close at which they trade. Hourly and 4-hour ones: with what is known at the midnight BEFORE the day they open; the way of those that
  go both ways is then not known (way 0).
- What is taught: a bet's gain after costs and funding to its end, divided by the usual spread of its strategy's bets ended before (20 needed, else that of its bar), cut at +-5.
- Teaching: past only, a new model every 3 months, on bets opened at least 123 days before the quarter (the longest bet is 122 days: all are over). Under 2,000 bets: every bet keeps its size.
- THE SIZE, one rule, no number: 2 x the rank of what the model says of the bet among what the same model says of the bets of the 365 days before. So 0 for the worst, 2 for the best, 1 on average: the total size is the same, the gain can come only from choosing.
VARIANTS (6 of the 8 allowed)
 table      averages by 3 things known, 3 x 3 x 3: is the coin calm, usual or agitated (its last 5 days' moves against its last 30's); does the bet go with or against the coin's last day, or is its way unknown; is the bot's money already the same way, mixed or the other way. Each average
            pulled towards that of all bets by 200 bets. Limits of the thirds: from the teaching bets
 linear     ridge (penalty 0.01 x rows) on the 24 things of `known_things`
 trees      LightGBM on the same: 200 trees, step 0.03, 15 leaves, 300 bets a leaf, half the things and 70 % of the bets a tree, seed 1
 trees cut  the same model; size 0 for the worst third, 1.5 for the others
 table 22, trees 22   taught only on bets opened from 2022 on: the strategies were chosen on 2016 to 2021, where their gains are flattered
THE MARK (fixed in BRIEFS.md): days 2022-01-02 to 2024-12-31, beside the bot as it is, at equal worst fall (Sharpe does not depend on the size): Sharpe +0.2 or more; not worse in each of 2022, 2023, 2024; still +0.1 with trades one bar late. If several pass: the largest gain one bar late.
- One bar late: both sides late. Daily strategies: each position one day later, earning the coin's day; hourly and 4-hour ones cannot be delayed from day records: they stay on time on BOTH sides (38 % of the money). Said with the result.
- Beside: the years to 2021 (flattered); 10 shuffles; how likely a truly useful filter is to pass.
EXPECTED: no pass. Direction 1's and 8's forecasts gave nothing as conditions; a bet's gain is mostly noise. Differences between -0.1 and +0.1; the shuffles spread by about 0.1.
NOT DONE: rule 17's list of the day: the bot's bets exist on our 25 coins only.
Why this can't leak: every thing is read at or before `known`; records of a strategy or a coin count only bets ENDED before that day; models see only bets over before their quarter; `test_filter.py` changes the later days and finds the same sizes before."""
import json, sys
import numpy as np, pandas as pd
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); import bets as B, fast
OUT = B.HERE / "tables"; Q = pd.date_range("2019-04-01", "2025-01-01", freq="QS"); VAR = ("table", "linear", "trees", "trees cut", "table 22", "trees 22"); A, Z = "2022-01-02", B.STOP
def prices(): return fast.panel("1d", late=True)["close"][:B.STOP]
def record(b, by, val, days=365):
    """For each bet: number, sum and sum of squares of `val` over the bets of the same `by` ended in the `days` before the day `known`."""
    e = b[[by, "end", val]].dropna().sort_values("end", kind="stable"); g = e.groupby(by)[val]; e = e.assign(n=g.cumcount() + 1, s=g.cumsum(), q=(e[val] ** 2).groupby(e[by]).cumsum()).drop(columns=val).rename(columns={"end": "at"})
    def look(d): k = b[[by]].assign(at=d).sort_values("at", kind="stable"); return pd.merge_asof(k.reset_index(), e, on="at", by=by, allow_exact_matches=False).set_index("bet")[["n", "s", "q"]].reindex(b.index).fillna(0)
    return look(b.known) - (look(b.known - pd.Timedelta(days=days)) if days else 0)
def known_things(x, b, C):
    """One row a bet. A move is in usual moves of the coin over that length, and in the bet's way when it is known."""
    r = np.log(C.ffill(limit=3)).diff(); s = r.rolling(30, min_periods=20).std().clip(lower=1e-3); L = np.log(C.ffill(limit=3)); mv = {n: ((L - L.shift(n)) / (s * n ** .5)).clip(-5, 5) for n in (1, 5, 20)}; sw = np.log((r.abs().rolling(5, min_periods=3).mean() / r.abs().rolling(30, min_periods=20).mean()).clip(.05, 20))
    at = lambda F: F.stack().reindex(pd.MultiIndex.from_arrays([b.known, b.coin])).to_numpy(); day = lambda v, d=b.known: v.reindex(d).to_numpy(); side = b.strategy.map({h: B.jr.ROWS[h].get("side") for h in b.strategy.unique()}); way = np.where(side == "long", 1., np.where(side == "short", -1., np.where(b.bar == "1d", np.sign(b.first_held), 0.))); way = np.nan_to_num(way)
    x = x.assign(m=x.w * x.held); coins = x.groupby("day").coin.nunique(); net, tot = x.groupby("day").m.sum() / coins, x.m.abs().groupby(x.day).sum() / coins; mine = x.groupby(["day", "coin"]).m.sum(); opened = (x.held.abs() > 1e-9).groupby(x.day).sum(); F = x.groupby(["day", "coin"]).fund.first(); T = {}      # held on the day `start` = positions at the close before it
    T["bar"] = b.bar.map({"1d": 0, "4h": 1, "1h": 2}).to_numpy(float); T["way"] = way
    for n in mv: T[f"coin's move {n}, in the way"] = at(mv[n]) * way; T[f"market's move {n}, in the way"] = day(mv[n].mean(axis=1)) * way
    T["coin's move 5"], T["market's move 5"], T["size of the coin's move 1"], T["BTC's move 1, in the way"] = at(mv[5]), day(mv[5].mean(axis=1)), np.abs(at(mv[1])), day(mv[1]["BTC"]) * way
    T["coin's agitation"], T["market's agitation"], T["coin's usual move"] = at(sw), day(sw.mean(axis=1)), np.log(at(s)); si = pd.MultiIndex.from_arrays([b.start, b.coin])
    T["bot's net money, in the way"], T["bot's money"], T["bot's money on the coin, in the way"], T["bets open"] = day(net, b.start) * way, day(tot, b.start), mine.reindex(si).to_numpy() * way, day(opened, b.start).astype(float)
    T["funding, in the way"] = F.reindex(pd.MultiIndex.from_arrays([b.known - pd.Timedelta("1D"), b.coin])).to_numpy() * way * 1e4
    for k in ("strategy", "coin"): q = record(b, k, "y"); T[f"{k}'s year"] = (q.s / (q.n + 30)).to_numpy()
    T["strategy's age"] = (b.known - b.groupby("strategy").start.transform("min")).dt.days.to_numpy(float); return pd.DataFrame(T, index=b.index)
def target(b):
    q = record(b, "strategy", "net", None); p = record(b, "bar", "net", None); sd = lambda z, n: np.sqrt((z.q / z.n - (z.s / z.n) ** 2).clip(lower=0)).where(z.n >= n); u = sd(q, 20).fillna(sd(p, 20)); return (b.net / u.replace(0, np.nan)).clip(-5, 5)
class Table:
    def cells(s, T): a, c = T["coin's agitation"], T["bot's net money, in the way"]; return np.digitize(a.fillna(0), s.a) * 9 + (np.sign(T["coin's move 1, in the way"].fillna(0)) + 1).astype(int) * 3 + np.digitize(c.fillna(0), s.c)
    def fit(s, T, y): s.a, s.c = (np.nanquantile(T[k], [1 / 3, 2 / 3]) for k in ("coin's agitation", "bot's net money, in the way")); g = y.groupby(s.cells(T)); m = y.mean(); s.v = ((g.sum() + 200 * m) / (g.size() + 200)).reindex(range(27)).fillna(m).to_numpy(); return s
    def predict(s, T): return s.v[s.cells(T)]
class Linear:
    def z(s, T): return np.nan_to_num(((T - s.m) / s.d).to_numpy(float).clip(-5, 5))
    def fit(s, T, y): s.m, s.d, s.y = T.mean(), T.std() + 1e-9, y.mean(); X = s.z(T); s.b = np.linalg.solve(X.T @ X + .01 * len(y) * np.eye(X.shape[1]), X.T @ (y - s.y)); return s
    def predict(s, T): return s.z(T) @ s.b + s.y
def model(v):
    if v.startswith("table"): return Table()
    if v == "linear": return Linear()
    import lightgbm as lgb
    class Trees(lgb.LGBMRegressor):
        def fit(s, T, y): return super().fit(T.to_numpy(), y.to_numpy())
        def predict(s, T, **k): return super().predict(T.to_numpy(), **k)
    return Trees(n_estimators=200, learning_rate=.03, num_leaves=15, min_child_samples=300, colsample_bytree=.5, subsample=.7, subsample_freq=1, random_state=1, n_jobs=1, verbose=-1, deterministic=True, force_col_wise=True)
def sizes(v, b, T, y):
    """The size of each bet (1 where nothing can be taught yet)."""
    m = pd.Series(1., b.index); first = pd.Timestamp("2022-01-01" if v.endswith("22") else "2018-01-01"); said = pd.Series(np.nan, b.index); last = None
    for a, z in zip(Q[:-1], Q[1:]):
        tr = (b.start >= first) & (b.start < a - pd.Timedelta("123D")) & y.notna(); te = (b.known >= a) & (b.known < z)
        if tr.sum() < 2000 or not te.any(): continue
        last = model(v).fit(T[tr], y[tr]); p = pd.Series(np.asarray(last.predict(T[(b.known >= a - pd.Timedelta("365D")) & (b.known < z)])), b.index[(b.known >= a - pd.Timedelta("365D")) & (b.known < z)]); said[te] = p[te[te].index]; d = b.known.reindex(p.index)
        for t in np.unique(b.known[te]):      # the 365 days before the day itself
            now = p[(d == t).to_numpy()]; past = np.sort(p[((d < t) & (d >= t - pd.Timedelta("365D"))).to_numpy()].to_numpy()); k = (np.searchsorted(past, now, "left") + np.searchsorted(past, now, "right")) / 2 / len(past); m[now.index] = np.where(k < 1 / 3, 0, 1.5) if v == "trees cut" else 2 * k
    return m, said, last
def late(x, C):
    """The same lines one bar late: daily strategies' positions and trades one day later, earning the coin's day; the others unchanged."""
    d = x.bar == "1d"; g = x.groupby(["strategy", "coin", "window"], sort=False); r = C.ffill(limit=3).pct_change(fill_method=None).stack().reindex(pd.MultiIndex.from_arrays([x.day, x.coin])).fillna(0).to_numpy(); h, t, bet = g.held.shift(1).fillna(0), g.turn.shift(1).fillna(0), g.bet.shift(1).fillna(-1).astype(int)
    y = x.copy(); y["held"], y["turn"], y["bet"] = x.held.where(~d, h), x.turn.where(~d, t), x.bet.where(~d, bet); y["gross"] = x.gross.where(~d, h * r); return y
def daily(x, m): return B.daily(x, x.bet.map(m).fillna(1.).to_numpy() if m is not None else 1.)
def at20(d):
    f = lambda k: float(1 - ((1 + d * k).cumprod() / np.maximum((1 + d * k).cumprod().cummax(), 1)).min()); lo, hi = 0., 100.
    for _ in range(50): k = (lo + hi) / 2; lo, hi = (k, hi) if d.min() * k > -1 and f(k) < .2 else (lo, k)
    return round(100 * float(np.expm1(np.log1p(d * lo).mean())), 3)
def data(): x, b = pd.read_pickle(B.CACHE / "lines_bets.pkl"), pd.read_pickle(B.CACHE / "bets.pkl"); C = prices(); assert max(x.day.max(), b.end.max(), C.index.max()) <= pd.Timestamp(B.STOP); b["y"] = target(b); return x, b, C
def run(v, seed=None):
    x, b, C = data(); T = known_things(x, b, C); y = b.y
    if seed is not None: ok = y.notna(); y = y.copy(); y[ok] = np.random.default_rng(seed).permutation(y[ok].to_numpy())
    m, said, last = sizes(v, b, T, y); xl = late(x, C); sh = fast.sh; o = {"variant": v, "seed": seed}
    for n, L in (("on time", x), ("one bar late", xl)):
        a, f = daily(L, None), daily(L, m); w = lambda s, e: {"bot": sh(a[s:e]), "filtered": sh(f[s:e]), "more": round(sh(f[s:e]) - sh(a[s:e]), 2)}; o[n] = {"2022-24": w(A, Z), **{str(k): w(str(k), str(k)) for k in (2022, 2023, 2024)}, "to 2021, flattered": w("2019-07-01", "2021-12-31")}
        if n == "on time": o["a day % at a 20 % worst fall, 2022-24"] = {"bot": at20(a[A:Z]), "filtered": at20(f[A:Z])}; o["link of the two"] = round(float(a[A:Z].corr(f[A:Z])), 3)
    u = b[(b.known >= A) & (b.known <= Z)].index; money = lambda k: float((x.w * x.held.abs() * k)[x.day.between(A, Z)].sum()); o["money held, filtered over bot"] = round(money(x.bet.map(m).fillna(1.)) / money(1.), 3); o["dollars traded, the same"] = round(float((x.w * x.turn * x.bet.map(m).fillna(1.))[x.day.between(A, Z)].sum() / (x.w * x.turn)[x.day.between(A, Z)].sum()), 3)
    k = said[u].notna() & y[u].notna(); o["link of what is said with the gain"] = round(float(said[u][k].corr(b.y[u][k])), 4); o["bets sized, of 100"] = round(100 * float(said[u].notna().mean())); g = b.loc[u].assign(m=m[u]); g["third"] = pd.qcut(g.m.rank(method="first"), 3, labels=["small", "middle", "large"]); o["average gain of a bet, in usual spreads x100, by third of the size given"] = {str(i): round(100 * float(q), 1) for i, q in g.groupby("third", observed=True).y.mean().items()}
    t = o["on time"]; o["PASSES"] = t["2022-24"]["more"] >= .2 and all(t[str(k)]["more"] >= 0 for k in (2022, 2023, 2024)) and o["one bar late"]["2022-24"]["more"] >= .1
    if hasattr(last, "booster_"): i = pd.Series(last.booster_.feature_importance("gain"), T.columns); o["weighs most in the last model"] = {a: round(float(q), 3) for a, q in (i / i.sum()).nlargest(8).items()}
    if isinstance(last, Linear): i = pd.Series(last.b, T.columns); o["weighs most in the last model"] = {a: round(float(i[a]), 3) for a in i.abs().nlargest(8).index}
    OUT.mkdir(exist_ok=True); n = v.replace(" ", "_") + ("" if seed is None else f"_shuffled{seed}"); (OUT / f"{n}.json").write_text(json.dumps(o, indent=1) + "\n"); m.to_pickle(B.CACHE / f"sizes_{n}.pkl"); print(n, t["2022-24"], o["one bar late"]["2022-24"], flush=True)
def table():
    R = [json.loads((OUT / f"{v.replace(' ', '_')}.json").read_text()) for v in VAR if (OUT / f"{v.replace(' ', '_')}.json").exists()]; s = [json.loads(p.read_text()) for p in sorted(OUT.glob("*_shuffled*.json"))]; c = lambda z: f"{z['more']:+.2f}"
    head = ["Variant", "Sharpe 2022-24: bot -> filtered", "more", "2022", "2023", "2024", "one bar late", "to 2021 (flattered)", "a day at a 20 % fall, bot -> filtered", "money held", "said and gained, link", "gain by third of size: small, middle, large", "passes"]
    rows = [[r["variant"], f"{r['on time']['2022-24']['bot']} -> {r['on time']['2022-24']['filtered']}", *[c(r["on time"][k]) for k in ("2022-24", "2022", "2023", "2024")], c(r["one bar late"]["2022-24"]), c(r["on time"]["to 2021, flattered"]), " -> ".join(str(q) for q in r["a day % at a 20 % worst fall, 2022-24"].values()), r["money held, filtered over bot"], r["link of what is said with the gain"], ", ".join(str(q) for q in r["average gain of a bet, in usual spreads x100, by third of the size given"].values()), "YES" if r["PASSES"] else "no"] for r in R]
    t = "| " + " | ".join(head) + " |\n|" + "---|" * len(head) + "\n" + "\n".join("| " + " | ".join(map(str, r)) + " |" for r in rows) + "\n"
    for v in VAR:
        q = [z["on time"]["2022-24"]["more"] for z in s if z["variant"] == v]
        if q: t += f"\nShuffled gains, {v}: {len(q)} draws, more: {', '.join(f'{z:+.2f}' for z in sorted(q))}\n"
    (OUT / "table.md").write_text(t); print(t)
if __name__ == "__main__": table() if sys.argv[1] == "table" else run(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else None)
