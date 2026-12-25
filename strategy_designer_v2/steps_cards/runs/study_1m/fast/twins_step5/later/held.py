"""THE LAST LOOKS AT THE GROWN IDEAS (asked by the study session, 2026-12-25 19:35 Paris). INFORMATION, NO MARK, counted.   VENV_PYTHON later/held.py book|kind|parents   -> held_<which>.json
Books: the drawn ones of both draws, refused ones in (grown.csv: 85 grown, 92 from a brief; "saw the least": root since 2026-11-24 and parent not confirmed, 24). READ BEFORE: everything in RUN.md to "How clean", the mean net Sharpe by year of each group included.
1. BOOK. The grown held together as ONE book: each book at equal swing within its family, each family at equal swing, equal parts; every swing measured on days to 2021-12-31 ONLY (250 days at least, else left out, counted); no net of orders: every book pays its own trades at our cost. The whole is then brought to the swing to 2021 of the bot's replay at size 6.487 (its 20 % worst fall), so that bps a day compare; the money held for that is told. Read from 2022-01-01 to 2026-08-31: Sharpe (error: months drawn again 1,000 times), bps a day by year, worst fall, link day by day with the replay (pull/tables/bot_days.csv.gz, gain_our_cost), and the Sharpe of what is left once the replay is taken out at the weight fitted to 2021. The same for the least-hindsight ones and for the briefs.
   EXPECTED: all grown 0.5, least 0.6, briefs -0.9; link with the replay +0.5; left without it 0.1 to 0.2; worst fall 25 %; 2025 and 2026 near 0.
2. KIND. What separates grown from brief, before cost, each book measured on its days from 2022: share held long; FOLLOWS = positions times the sign of the coin's last 30 days' move, over positions (+1 follows, -1 fades); share held when the coin is agitated, and when it is rising (common/regime.py, state of the day before); hold in days (the plan's horizon). Means by kind, error by families. Then the gap grown less brief in A after 2021 (a root of a year), alone, and with these five held equal (plain regression, families drawn again).
   THE PLAIN BET: long a coin when it is rising, agitated and up over 30 days, equal size, gain beyond each coin's drift. The grown held as one book BEFORE COST AND BEYOND DRIFT (A's days, sized to 2021 as in 1): link with the plain bet's days, and Sharpe before and after taking it out at the weight fitted to 2021.
   EXPECTED: grown more long (0.65 against 0.55), follow more (+0.3 against +0.1), more agitated (0.6 against 0.45), rising a little more, same hold. The gap goes from 0.35 to 0.22: a third is the kind of bet. Link with the plain bet +0.4; Sharpe beyond drift 1.6, 1.3 without it.
   A limit fixed now: five words cannot name every bet; a gap that stays is "not these five", not "a better way of searching".
3. PARENTS. The parent's own A after 2021, on the parent's own coins (those among our 25) and the windows from 2022 to the end of 2025: what its verdict saw. From its committed chart file (39 of 82), else made again (made3/, 43; own.py, on three machines). Children's A after 2021 by parents under 0 and above 0, and by thirds; the rank link; and the line child = a + b x parent.
   HOW TO READ IT, corrected before the look: I wrote to the study session that children of bad parents near 0 would mean the level is only the verdict passed on. That is too strong: a child is like its parent, so it falls with it without any hindsight. What tells of hindsight is whether the PARENTS WERE PICKED for a good after: their mean A after against the children's. If the parents' mean is no higher than the children's, picking on the parent's later years cannot be what lifts the children; if it is much higher, up to b x (parents' mean less what an unpicked idea has) is hindsight. An unpicked idea is not known: told for 0 (the briefs) and for the least-hindsight children's mean. And children of parents at or under 0 that still have A above 0 owe it to nothing the verdict said in favour.
   EXPECTED: parents' mean 0.45; link +0.45; children of parents under 0: 0.15 (0.08), above 0: 0.45; a = 0.2.
Why this can't leak: sizes, weights and fits use days to 2021-12-31; the later days are only read; prices and records are cut at 2026-08-31 before anything is computed; the 25 coins by name."""
import sys; from grown import *; sys.path.insert(0, str(S / "common")); from regime import coin_regime
G = pd.read_csv(L / "grown.csv"); LAST = pd.Timestamp("2026-08-31"); Y0 = pd.Timestamp("2022-01-01"); rt = 365 ** .5
G["least"] = (G["root is"] == "after") & (G.verdict != "confirmed") & (G.kind != "brief"); WHERE = {}
for _s in ("", "2"):
    for q in pd.read_csv(L / f"draw{_s}.csv").to_dict("records"): WHERE.setdefault(f"{q['run']}__{q['id']}", L / f"made{_s}" / f"{int(q['n']):03d}")
f_ = lambda k, w, **a: pd.read_csv(f"{WHERE[k]}.{w}.csv.gz", **a)
def shp(v): return float(v.mean() / v.std() * rt)
def esh(v, n=1000, seed=0):      # months drawn again
    r = np.random.default_rng(seed); m = (v.index.year * 12 + v.index.month).to_numpy(); u = [v.to_numpy()[m == q] for q in np.unique(m)]; B = [(lambda x: x.mean() / x.std() * rt)(np.concatenate([u[i] for i in r.integers(0, len(u), len(u))])) for _ in range(n)]; return [round(shp(v), 2), round(float(np.std(B)), 2)]
def together(D, fams, idx):      # {key: daily series} -> one book, equal swing by family, sized to 2021
    F, out = {}, []
    for k, s in D.items():
        p = s[:END]
        if len(p) < 250 or not p.std() > 0: out.append(k); continue
        F.setdefault(fams[k], {})[k] = 1 / p.std()
    B, W = pd.Series(0., index=idx), {}
    for f, w in F.items():
        b = sum(D[k].reindex(idx).fillna(0) * x / len(w) for k, x in w.items()); z = b[:END].std(); B += b / z / len(F)
        for k, x in w.items(): W[k] = x / len(w) / z / len(F)
    return B, W, out
def take_out(b, x): p, q = b[:END], x[:END]; w = float(np.cov(p, q)[0, 1] / q.var()); return b - w * x, w
def fall(v): c = (1 + v).cumprod(); return round(float((1 - c / c.cummax()).max()), 3)
def book():
    r = pd.read_csv(FA / "pull/tables/bot_days.csv.gz", parse_dates=["day"]); r = r[(r.book == "replay") & (r.day <= LAST)].set_index("day").gain_our_cost * 6.487; idx = pd.date_range("2018-01-01", LAST); R = r.reindex(idx).fillna(0.); on = R.index >= r.index[0]; swing = R[on][:END].std(); O = {}
    N, H = {}, {}
    for k in G.key: d = f_(k, "days", parse_dates=["day"]); d = d[d.day <= LAST]; N[k] = later_net(d)[0].n; N[k] = N[k][N[k].index >= idx[0]]; H[k] = d.assign(a=d.prev_pos.abs()).groupby("day").a.mean()
    fams = G.set_index("key").family
    for nm, q in (("grown, all", G.kind != "brief"), ("saw the least", G.least), ("from a brief", G.kind == "brief")):
        B, W, out = together({k: N[k] for k in G.key[q]}, fams, idx); c = swing / B[:END].std(); B = B * c; a = B[Y0:]; ra = R[Y0:]; left, w = take_out(B[on], R[on]); held = sum(H[k].reindex(idx).fillna(0) * x * c for k, x in W.items())
        O[nm] = {"books": len(W), "families": int(fams[list(W)].nunique()), "left out": len(out), "Sharpe to 2021 (sized there)": round(shp(B[:END]), 2), "Sharpe from 2022": esh(a), "bps a day": round(a.mean() * 1e4, 2), "bps a day by year": {int(y): round(v.mean() * 1e4, 2) for y, v in a.groupby(a.index.year)}, "Sharpe by year": {int(y): round(shp(v), 2) for y, v in a.groupby(a.index.year)}, "worst fall": fall(a), "link with the replay": round(float(a.corr(ra)), 2), "weight on the replay": round(w, 2), "left without the replay, Sharpe": esh(left[Y0:]), "held, all books added, times the account": round(float(held[Y0:].mean()), 1)}
    a = R[Y0:]; O["the replay, beside"] = {"Sharpe from 2022": esh(a), "bps a day": round(a.mean() * 1e4, 2), "bps a day by year": {int(y): round(v.mean() * 1e4, 2) for y, v in a.groupby(a.index.year)}, "worst fall": fall(a)}; return O
def market():
    P = {}
    for c in CO:
        x = pd.read_csv(LB.DATA / f"kraken_{c}_1d.csv", usecols=["timestamp", "close"]); x["timestamp"] = pd.to_datetime(x.timestamp); x = x[x.timestamp <= LAST].drop_duplicates("timestamp").set_index("timestamp").close.astype(float); s = coin_regime(x); P[c] = pd.DataFrame({"r": x.pct_change(), "up": np.sign(x / x.shift(30) - 1).shift(1), "rising": (s.trend == "rising").shift(1), "agit": (s.agitation == "agitated").shift(1), "known": (s.agitation != "unknown").shift(1)})
    return pd.concat(P, names=["coin", "day"]).reset_index()
FE = ["long", "follows", "agitated", "rising", "log hold"]
def kind():
    M = market(); rows = []; bh = {"1d": 1, "4h": 1 / 6, "1h": 1 / 24}
    for k, kd in zip(G.key, G.kind):
        d = f_(k, "days", parse_dates=["day"]); d = d[(d.day >= Y0) & (d.day <= LAST)]; d = d.merge(M, on=["coin", "day"], how="left"); p = d.prev_pos; a = p.abs(); kn = d.known.eq(True); h = js(Path(f"{WHERE[k]}.json"))["h"] * bh[k.rsplit("_", 1)[1]]
        rows.append({"key": k, "long": p.clip(lower=0).sum() / a.sum(), "follows": (p * d.up).sum() / a[d.up.notna()].sum(), "agitated": a[kn & d.agit.eq(True)].sum() / a[kn].sum(), "rising": a[kn & d.rising.eq(True)].sum() / a[kn].sum(), "hold": h, "log hold": np.log(h)} if a.sum() > 0 else {"key": k})
    d = G.merge(pd.DataFrame(rows), on="key"); d["g"] = (d.kind != "brief").astype(float); n0 = len(d); d = d.dropna(subset=FE + ["a year after"]).reset_index(drop=True); fs = [np.flatnonzero(d.family == z) for z in d.family.unique()]; rg = np.random.default_rng(0)
    def fit(q, c): X = np.column_stack([np.ones(len(q)), q[["g"] + c].to_numpy(float)]); return np.linalg.lstsq(X, q["a year after"].to_numpy(float), rcond=None)[0]
    def me(q): return [float(q[q.g == g][c].mean()) for c in FE for g in (1, 0)]
    B0, B1, BM = [], [], []
    for _ in range(1000): q = d.iloc[np.concatenate([fs[i] for i in rg.integers(0, len(fs), len(fs))])]; B0.append(fit(q, [])[1]); B1.append(fit(q, FE)); BM.append(me(q))
    m, e = me(d), np.std(BM, 0); b = fit(d, FE); O = {"books": len(d), "left out": n0 - len(d), "means, grown then brief (error)": {c: [f"{m[2 * i]:.2f} ({e[2 * i]:.2f})", f"{m[2 * i + 1]:.2f} ({e[2 * i + 1]:.2f})"] for i, c in enumerate(FE)}, "median hold in days, grown then brief": [round(float(d[d.g == g].hold.median()), 2) for g in (1, 0)], "gap in A after 2021": [round(float(fit(d, [])[1]), 2), round(float(np.std(B0)), 2)], "gap with the five held equal": [round(float(b[1]), 2), round(float(np.std(B1, 0)[1]), 2)], "what each of the five adds": {c: [round(float(b[2 + i]), 2), round(float(np.std(B1, 0)[2 + i]), 2)] for i, c in enumerate(FE)}, "one of the five alone held equal: the gap": {c: round(float(fit(d, [c])[1]), 2) for c in FE}}
    idx = pd.date_range("2018-01-01", LAST); on = M[M.rising.eq(True) & M.agit.eq(True) & (M.up > 0) & M.day.between(idx[0], LAST)]; E = M[M.day.between(idx[0], LAST) & M.known.eq(True)]; E = E.assign(e=E.r - E.groupby(["coin", E.day <= END]).r.transform("mean")); on = E.loc[E.index.intersection(on.index)]; plain = on.groupby("day").e.sum().reindex(idx).fillna(0.); O["the plain bet, Sharpe beyond drift to 2021 and from 2022"] = [round(shp(plain[:END]), 2), esh(plain[Y0:])]
    fams = G.set_index("key").family
    for nm, z in (("grown, all", G.kind != "brief"), ("saw the least", G.least)):
        A = {}
        for k in G.key[z]: v = pd.concat([f_(k, w, index_col=0).A for w in ("bets", "after")]); v.index = pd.to_datetime(v.index); A[k] = v[(v.index >= idx[0]) & (v.index <= LAST)].astype(float)
        T, W, out = together(A, fams, idx); left, w = take_out(T, plain); O[nm + ", held as one, before cost and beyond drift"] = {"books": len(W), "Sharpe from 2022": esh(T[Y0:]), "link with the plain bet": round(float(T[Y0:].corr(plain[Y0:])), 2), "Sharpe without it": esh(left[Y0:])}
    d.round(4).to_csv(L / "held_kind.csv", index=False); return O
def parents():
    I, V = files(); D3 = {q["id"]: L / "made3" / f"{int(q['n']):03d}" for q in pd.read_csv(L / "draw3.csv").to_dict("records")}; g = G[G.kind != "brief"].dropna(subset=["a year after"]).copy(); A, why = {}, {}
    for p in sorted(g.parent.unique()):
        bar = p.rsplit("_", 1)[1]; v = sorted(V[p], key=day)[0].parts[1]
        if p in D3: K = pd.read_csv(f"{D3[p]}.own.csv.gz", index_col=0); own, late = [], []
        else:
            c = [q for q in sorted((S / "04_backtest").glob(f"*/backtests/{p}/chart_bars.csv.gz")) + sorted((S / "04_backtest").glob(f"*/common/backtests/{p}/chart_bars.csv.gz"))]; rec = (next((q for q in c if q.parts[-4] == v), c[0])).parent; pl = next((S / "03_test_plan").glob(f"*/plans/{p}.md"))
            t = pl.read_text(); own = [c.strip() + "USD" for c in re.search(r"^data-instruments: (.*)$", t, re.M)[1].split(",")]; own = [c for c in own if c in CO]
            x = pd.read_csv(rec / "chart_bars.csv.gz", usecols=["window", "timestamp"]); e = x.groupby("window").timestamp.max(); late = e[e.str[:10] > "2025-12-31"]
            K = LB.daily(rec, bar, LB.horizon(t), ("2025-12-31",), own, since=END)["2025-12-31"]
        ok = K is not None and (K.A != 0).sum() >= 30 and K.A.std() > 0; A[p] = float(K.A.mean() / K.A.std() * rt) if ok else np.nan; why[p] = [len(own), "made again" if p in D3 else "own file", len(late)]
    g["parent after"] = g.parent.map(A); O = {"parents": len(A), "without a figure": [p for p, v in A.items() if v != v], "files": pd.Series([w[1] for w in why.values()]).value_counts().to_dict()}; q = g.dropna(subset=["parent after"]).reset_index(drop=True); rg = np.random.default_rng(0); fs = [np.flatnonzero(q.family == z) for z in q.family.unique()]; BS = [q.iloc[np.concatenate([fs[i] for i in rg.integers(0, len(fs), len(fs))])] for _ in range(1000)]
    def st(fn): return [round(float(fn(q)), 2), round(float(np.nanstd([fn(b) for b in BS])), 2)]
    y, x = "a year after", "parent after"; cut = list(q[x].quantile([1 / 3, 2 / 3])); mean = lambda s: (lambda z: z[s(z)][y].mean())
    O["children read"] = len(q); O["the parents' mean A after, a child a vote"] = st(lambda z: z[x].mean()); O["the children's"] = st(lambda z: z[y].mean()); O["parents' less children's"] = st(lambda z: (z[x] - z[y]).mean())
    O["children by the parent's A after"] = {n: [int(s(q).sum()), *st(mean(s)), "net " + str(round(float(q[s(q)].net.mean()), 2))] for n, s in (("parent at or under 0", lambda z: z[x] <= 0), ("parent above 0", lambda z: z[x] > 0), ("lowest third", lambda z: z[x] <= cut[0]), ("middle", lambda z: (z[x] > cut[0]) & (z[x] <= cut[1])), ("highest third", lambda z: z[x] > cut[1]))}
    O["thirds cut at"] = [round(c, 2) for c in cut]; O["rank link"] = st(lambda z: z[x].rank().corr(z[y].rank())); O["b, the child per 1 of the parent"] = st(lambda z: np.polyfit(z[x], z[y], 1)[0]); O["a, the child of a parent at 0"] = st(lambda z: np.polyfit(z[x], z[y], 1)[1])
    late = q.least | (((q["root day"].astype(str) == "2026-11-24") | (q["root day"].astype(str) == "9999")) & (q.verdict != "confirmed"))
    for n, l in (("saw the least", q[q.least]), ("saw the least, root on the 24th or later", q[late])): O[n] = {"books": len(l), "parents' mean": round(float(l[x].mean()), 2), "children's": round(float(l[y].mean()), 2), "parent at or under 0: children, their mean": [int((l[x] <= 0).sum()), round(float(l[l[x] <= 0][y].mean()), 2)]}
    q.round(4).to_csv(L / "held_parents.csv", index=False); return O
if __name__ == "__main__":
    O = {"book": book, "kind": kind, "parents": parents}[sys.argv[1]](); s = json.dumps(O, indent=1, default=str); (L / f"held_{sys.argv[1]}.json").write_text(s + "\n"); print(s)
# Changed on 2026-12-25 before the parents were read (the main checker, CHECKS.md part 39): families are now the true roots (grown.csv), in the parents' reading and in held_book / held_kind; 'saw the least' is told in the parents' reading also with the roots of 2026-11-24 itself or of unknown day (GitHub: 24 November to 3 December).
