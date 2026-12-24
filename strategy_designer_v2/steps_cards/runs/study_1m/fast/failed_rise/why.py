"""Dig 10, failed_rise, second look: why does a rise that HELD turn against its buyers in the hard years?   VENV_PYTHON why.py   -> why.json, why.md
SEEN IN look.py, which was asked about failures: it is the rise that did NOT fail that differs by year. The coin's own part over 5 days after a new 20-day high that held 3 days: 2022 -85, 2025 -67, 2026 -294 bps (together -150, 2.2 errors), the six other years together +97 (2.6). So this look starts from a thing already seen: it can explain, not prove.
1 IS IT THE HIGH, OR SIMPLY STRENGTH? a) the link, each Monday, between the coins' last 20-day gains and their own next 5 days (rank link, average of the weeks, by year). b) each coin that held beside the coin of the same day whose 20-day gain is the closest and that made no 20-day high in the last 5 days: the difference of their next 5 days.
2 IS THE KIND OF PERIOD KNOWN THAT DAY? The own part, 5 days, by six things known at the close: the average coin up or down over 30 days; bitcoin up or down over 90; the average coin over or under its 200-day mean; many or few coins at a 20-day high in the last 5 days (against the middle of its past year); the coin's 20-day gain over or under the middle of the coins of that day;
  the coin first seen under or over a year ago (perpetual or spot archive; from 2019). A state EXPLAINS the flip if its two halves differ the same way by 2 errors in the hard years and in the others, and hard and other years no longer differ by 2 errors inside each half. 6 states: 0 or 1 by luck.
3 WHAT CARRIES IT: without the 10 votes that weigh most; the first 25 and the next 25 coins; one day later.
4 MONEY: such a coin sold against the average coin held (hard years) or the reverse (others), 5 days: net of 4 trades at 9.5 bps, funding of the coin sold and of the average coin; dollars a day; the largest rise after a high that held.
5 THE BOT: its shorts' and its longs' part of the account's gain a day, by year. And the price a minute after the close, on our 25 coins from 2022-11 (book/).
EXPECTED: 1 the link turns with the years as the high does: strength, not the high; 2 none explains, the 200-day mean comes closest; 3 a few coins (SIREN, LAB kind) make 2026; 4 about 100 bps before costs, too few days."""
import json; from look import *
HARD = (2022, 2025, 2026); D = data(); Fd = pd.read_pickle(L0 / "funding.pkl"); hard = lambda i: i.year.isin(HARD); O = {}; R = []; LK = []; born = pd.concat([d["close"].apply(pd.Series.first_valid_index) for d in D], axis=1).min(axis=1); AV = []
ts = times(*D)
for c, m, a, z in ts.values(): AV.append(c.pct_change(fill_method=None).where(m.shift(1, fill_value=False)).mean(axis=1)[a:z])
A = (1 + pd.concat(AV).fillna(0)).cumprod(); btc = D[0]["close"]["BTCUSDT"].ffill(); lo = {}
for c, m, a, z in ts.values():
    W, co = moves(c, m); f = c.ffill(); _, G, N = events(c, m); w5 = W[5].sub(co[5], axis=0); g20 = f / f.shift(20) - 1; hi = c > c.shift(1).rolling(20, min_periods=20).max(); rec = hi.rolling(5, min_periods=1).max().astype(bool); br = rec.where(m).mean(axis=1); W1 = (f.shift(-6) / f.shift(-1) - 1); own1 = W1.sub(W1.where(m).mean(axis=1), axis=0); med = g20.where(m).median(axis=1); FF = Fd.reindex(index=c.index, columns=c.columns).fillna(0); fs = FF.rolling(5).sum().shift(-5); fm = fs.where(m).mean(axis=1); big = W[10].where(G)[a:z].stack().nlargest(3); lo |= {(str(k[0])[:10], k[1]): round(100 * float(v)) for k, v in big.items()}
    for t, p in G[a:z].stack()[lambda s: s].index:
        k = m.columns[m.loc[t].to_numpy() & ~rec.loc[t].to_numpy() & g20.loc[t].notna().to_numpy() & w5.loc[t].notna().to_numpy()]; tw = w5.at[t, (g20.loc[t, k] - g20.at[t, p]).abs().idxmin()] if len(k) else np.nan
        R.append((t, p, w5.at[t, p], tw, g20.at[t, p] - (g20.loc[t, (g20.loc[t, k] - g20.at[t, p]).abs().idxmin()] if len(k) else np.nan), own1.at[t, p], g20.at[t, p] > med[t], br[t], (t - born[p]).days < 365, fs.at[t, p] - fm[t]))
    for t in pd.date_range(a, z, freq="W-MON"):
        q = m.columns[m.loc[t]]; x = pd.concat([g20.loc[t, q], w5.loc[t, q]], axis=1).dropna()
        if len(x) >= 8: LK.append((t, float(x.rank().corr().iloc[0, 1])))

T = pd.DataFrame(R, columns="t p own twin gap later strong breadth young fund".split()).dropna(subset=["own"]).set_index("t"); LK = pd.Series(dict(LK)); say = lambda s: f"{1e4 * s.mean():+.0f} ({s.mean() / err(s):+.1f}; {len(s)})"; vote = lambda x: x.groupby(level=0).mean(); by = lambda s: {**{str(y): say(s[s.index.year == y]) for y in (2022, 2025, 2026, 2023, 2024, 2018, 2019, 2020, 2021) if (s.index.year == y).sum() > 2}, "hard": say(s[hard(s.index)]), "others": say(s[~hard(s.index)])}
O["1a link of 20-day strength with the own next 5 days"] = {**{str(y): f"{g.mean():+.3f} ({g.mean() / g.std() * len(g) ** .5:+.1f})" for y, g in LK.groupby(LK.index.year)}, "hard": f"{LK[hard(LK.index)].mean():+.3f}", "others": f"{LK[~hard(LK.index)].mean():+.3f}"}
x = T.dropna(subset=["twin"]); O["held, own 5 days"] = by(vote(T.own)); O["1b held less its twin of the same strength"] = by(vote(x.own - x.twin)); O["1b the twin's own"] = by(vote(x.twin)); O["1b the twin's 20-day gain is lower by, middle, %"] = round(100 * float(x.gap.median()), 1)
i = T.index; k30, b90, a200 = (A / A.shift(30) - 1), (btc / btc.shift(90) - 1), A / A.rolling(200, min_periods=150).mean() - 1; bs = pd.Series(T.breadth.to_numpy(), i); allb = []
for c, m, a, z in ts.values(): allb.append((c > c.shift(1).rolling(20, min_periods=20).max()).rolling(5, min_periods=1).max().astype(bool).where(m).mean(axis=1)[a:z])
B = pd.concat(allb).astype(float); bm = B.rolling(365, min_periods=180).median().shift(1); S = {"average coin up over 30 days": k30.reindex(i) > 0, "bitcoin up over 90 days": b90.reindex(i) > 0, "average coin over its 200-day mean": a200.reindex(i) > 0, "many coins at a high": pd.Series(T.breadth.to_numpy() > bm.reindex(i).to_numpy(), i), "stronger than the middle coin": pd.Series(T.strong.to_numpy(bool), i), "under a year old": pd.Series(T.young.to_numpy(bool), i)}
O["2"] = {}
for n, w in S.items():
    w = w.to_numpy(bool); P = {(h, y): vote(T.own[(hard(i) == h) & (w == y)]) for h in (True, False) for y in (True, False)}; e = {k: (v.mean(), err(v)) if len(v) > 10 else (np.nan, np.nan) for k, v in P.items()}; dd = lambda a, b: (e[a][0] - e[b][0]) / np.hypot(e[a][1], e[b][1]); q = [dd((h, True), (h, False)) for h in (True, False)]; r = [dd((True, y), (False, y)) for y in (True, False)]
    O["2"][n] = {"hard: yes, no": [say(P[True, True]), say(P[True, False])], "others: yes, no": [say(P[False, True]), say(P[False, False])], "yes less no, errors: hard, others": [round(float(v), 1) for v in q], "hard less others, errors: yes, no": [round(float(v), 1) for v in r], "EXPLAINS": bool(q[0] * q[1] > 0 and min(abs(v) for v in q) >= 2 and max(abs(v) for v in r) < 2)}
def trim(s): j = (s - s.mean()).abs().nlargest(10).index; return s.drop(j)
v = vote(T.own); O["3 without the 10 heaviest votes"] = {"hard": say(trim(v[hard(v.index)])), "others": say(trim(v[~hard(v.index)]))}; O["3 one day later"] = by(vote(T.later.dropna())); O["3 coins that weigh most, hard years"] = {k: [round(1e4 * float(g.mean())), len(g)] for k, g in sorted(T[hard(i)].groupby("p").own, key=lambda q: -abs(q[1].sum()))[:8]}
O["4 sold against the average coin, hard years, bps"] = {"before": say(-v[hard(v.index)]), "funding received less paid": round(1e4 * float(vote(T.fund[hard(i)])[lambda s: s.index.year > 2020].mean()), 1), "costs, 4 trades": 38, "votes a year": round(float(hard(v.index).sum() / (2 + 8 / 12)), 0)}; O["4 largest rises in 10 days after a high that held, %"] = {" ".join(k): q for k, q in sorted(lo.items(), key=lambda q: -q[1])[:4]}
b = pd.concat([pd.read_csv(HERE.parent / f"bot_by_strategy_{x}.csv.gz", parse_dates=["day"]) for x in ("to_2021", "from_2022")]); b["net"] = b.gross - b.traded.fillna(0) * 9.5e-4; n = b.groupby("day").coin.nunique(); O["5 the bot, bps of the account a day before funding: shorts, longs"] = {}
for y in range(2018, 2027): w = b[b.day.dt.year == y]; dn = w.day.nunique() * 25; O["5 the bot, bps of the account a day before funding: shorts, longs"][str(y)] = [round(1e4 * float(w.net[w.held < 0].sum() / dn), 2), round(1e4 * float(w.net[w.held > 0].sum() / dn), 2)]
u = []
for p in {q for q in T.p}:
    f = Path(f"/root/book/price_{base(p)}.pkl")
    if f.exists(): q = pd.read_pickle(f); q = (q.after / q["at"] - 1); u += [float(q.get(t + pd.Timedelta("1D"), np.nan)) for t in T.index[T.p == p]]
u = pd.Series(u).dropna(); O["5 price a minute after the close, bps"] = [round(1e4 * float(u.mean()), 1), round(1e4 * float(u.std() / len(u) ** .5), 1), len(u)]
s = json.dumps(O, indent=0, default=str, ensure_ascii=False); (HERE / "why.json").write_text(s + "\n"); print(s)
