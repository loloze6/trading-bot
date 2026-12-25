"""After SECOND.md: my figures against theirs, book by book, and the one that differs (share held long).   VENV_PYTHON second_compare.py THEIR_sample2.csv"""
import sys, csv, numpy as np, pandas as pd, io, contextlib
T = pd.read_csv(sys.argv[1])
with contextlib.redirect_stdout(io.StringIO()): import second_links as K
import later_check as C
id_ = {("e" if t == "draw2.csv" else "d1") + f"{int(r['n']):03d}": f"{r['run']}__{r['id']}" for t in ("draw2.csv", "draw.csv") for r in csv.DictReader(open("/root/chk/d2/" + t))}
R = K.R.assign(key=K.R.key.map(id_)); q = T[(T.table == "link") & (T.draw.astype(str).str[0] == "2")].merge(R, on="key", suffixes=("_t", "")); print(len(q), "books of the question")
for a, b in (("A_t", "A"), ("B_t", "B"), ("avg_t", "avg"), ("slp_t", "slp"), ("past Sharpe", "past"), ("cost", "past_cost"), ("long", "past_long"), ("later net", "later"), ("later gross", "later_gross"), ("own_t", "own")): g = (q[a] - q[b]).abs(); print(f"{b:12s} largest gap {g.max():.5f}, books over 0.001: {(g > .001).sum()}, missing {g.isna().sum()}")
S = K.S; n = [f"{i:03d}" for i in S.n]
def share(i): d = pd.read_csv(f"/root/chk/d2/made2/{i}.days.csv.gz", parse_dates=["day"]); d = d[d.day < C.NEW]; return (d.prev_pos > 0).sum() / max((d.prev_pos != 0).sum(), 1)
S["long_held"] = [share(i) for i in n]; g = np.abs(q.set_index("n").loc[S.n, "long"].to_numpy() - S.long_held.to_numpy()); print("long among the days held: largest gap to theirs", np.nanmax(g).round(5))
K.out.clear(); print("cost and long (among days held) out:", K.link(S, "A", Z=["past_cost", "long_held"])); d = K.out[-1]; print({k: round(v, 3) for k, v in d.items() if isinstance(v, float)})
v = lambda c: S[c].to_numpy(float); rng = np.random.default_rng(3); f, inv = np.unique(S.family, return_inverse=True); g = [np.flatnonzero(inv == i) for i in range(len(f))]; D = []
for _ in range(3000): k = np.concatenate([g[j] for j in rng.integers(0, len(g), len(g))]); D.append(K.rho(v("A")[k], v("later")[k]) - K.rho(v("own")[k], v("later")[k]))
print("A's link less the plan's own t's link: %.2f ± %.2f" % (K.rho(v("A"), v("later")) - K.rho(v("own"), v("later")), np.nanstd(D)))
t = T[T["a year to 2021"].notna()].merge(R, on="key", suffixes=("_t", "")); print(len(t), "books of the level; gaps", [(a, round(float((t[a] - t[b]).abs().max()), 4)) for a, b in (("t after", "A_after"), ("a year after", "A_after_year"), ("a year to 2021", "A_year"), ("t to 2021", "A"))], "kinds differ:", int((t.kind_t != t.kind).sum()))
