"""After my figures (commit 2c2c5a7b554) and after opening the author's: why the counts differ, and what is left before cost. Looked at AFTER: information only.
  CACHE GR EC as grown_own.py, THEIRS=grown.csv of the author    VENV_PYTHON -W ignore grown_compare.py    -> grown_compare.json
Why this can't leak: the same sizes to 2021, the same files."""
import re, os, json; from pathlib import Path
src = Path("grown_own.py").read_text().rsplit("\nmain()", 1)[0]; exec(compile(src, "grown_own.py", "exec"))
K = cost(); E = json.loads(Path(os.environ["EC"]).read_text()); E["PEPE"] = E["1000PEPE"]; T = pd.read_csv("grown_roots.csv"); own = pd.DataFrame(json.loads(Path("grown_own.json").read_text())["plans"]); T = T.merge(own[["n", "st", "fam", "born", "clean"]], on="n", how="left"); T["key"] = T.run + "__" + T.id
Q = pd.read_csv(os.environ["THEIRS"]); Q["least"] = (Q["root is"] == "after") & (Q.verdict != "confirmed") & (Q.kind != "brief"); T = T.merge(Q[["key", "family", "root is", "verdict", "least"]], on="key", how="left"); O = {}
O["grown there"] = int((Q.kind != "brief").sum()); O["mine not there"] = T.id[T.family.isna()].tolist(); z = T[T.clean.fillna(False).astype(bool) != T.least.fillna(False).astype(bool)]; O["clean differs: n, root, my date, their root is, my parent answer, theirs"] = z[["n", "root", "born", "root is", "st", "verdict"]].astype(str).values.tolist(); O["parent answer differs"] = T[(T.st.fillna("") != T.verdict.fillna(""))][["n", "st", "verdict"]].astype(str).values.tolist(); print(T[["n", "root", "family"]].head(12).to_string())
D = {n: plan(n, K, E) for n in T.n}; B = pd.read_csv(G / "pull/tables/bot_days.csv.gz", parse_dates=["day"]); B = B[B.book == "replay"].set_index("day").reindex(pd.date_range("2018-09-02", END)).fillna(0); bar = pd.read_csv(G / "twins_step5/later/draw.csv").set_index("n").bar; T["bar"] = T.n.map(bar)
def bk(U, fam="root", col="net", a="2016"):
    F = {}
    for f, g in U.groupby(fam): x = pd.concat([D[n][col] / D[n].net[a:CUT].std() for n in g.n], axis=1).mean(axis=1); F[f] = x / x[a:CUT].std()
    x = pd.DataFrame(F).mean(axis=1); return x * .1 / 365 ** .5 / x[a:CUT].std()
def rd(x, bot, fit="after"):
    z = x["2022":]; b = bot["2022":]; k = np.cov(z, b)[0, 1] / b.var() if fit == "after" else np.cov(x["2018-09-02":CUT], bot[:CUT])[0, 1] / bot[:CUT].var(); u = z - k * b; r = np.random.default_rng(4); m = z.index.to_period("M"); I = [np.flatnonzero(m == q) for q in m.unique()]; V = [sh(u.iloc[np.concatenate([I[j] for j in r.integers(0, len(I), len(I))])]) for _ in range(1000)]; return [round(sh(z), 2), round(float(z.corr(b)), 2), round(sh(u), 2), round(float(np.std(V)), 2)]
ours, raw = B.gain_our_cost, B.gain_before_cost; Z = T[~T.n.isin([1, 91])]; L_ = T.least.fillna(False).astype(bool); C_ = Z.clean.fillna(False).astype(bool)
O["columns"] = "Sharpe 2022-26, link with the replay, Sharpe left without it, its error by months"
O["their families, sizes on 2018-21, their members, weight to 2021"] = {"all": rd(bk(T, "family", a="2018"), ours, "to 2021"), "least": rd(bk(T[L_], "family", a="2018"), ours, "to 2021")}
O["mine, their least members"] = rd(bk(T[L_]), ours); O["mine, clean"] = rd(bk(Z[C_]), ours)
O["before any cost, both sides (all; clean)"] = [rd(bk(Z, col="raw"), raw), rd(bk(Z[C_], col="raw"), raw)]
for b in ("1d", "4h", "1h"):
    U = Z[Z.bar == b]; O[f"{b}: plans; after our cost; before cost, both sides"] = [len(U), rd(bk(U), ours), rd(bk(U, col="raw"), raw)]
O["1d clean: plans; after our cost; before cost"] = [int((C_ & (Z.bar == "1d")).sum()), rd(bk(Z[C_ & (Z.bar == "1d")]), ours), rd(bk(Z[C_ & (Z.bar == "1d")], col="raw"), raw)]
O["1d not clean: after our cost"] = rd(bk(Z[~C_ & (Z.bar == "1d")]), ours); O["true roots among their 25 least"] = int(T[L_].root.nunique()); O["traded a day over held in all, middle plan, 1d, 4h, 1h"] = [round(float(np.median([D[n].turn["2022":].mean() / D[n].gross["2022":].mean() for n in Z.n[Z.bar == b]])), 2) for b in ("1d", "4h", "1h")]
Path("grown_compare.json").write_text(json.dumps(O, indent=1) + "\n"); [print(k, ":", json.dumps(v)) for k, v in O.items()]
