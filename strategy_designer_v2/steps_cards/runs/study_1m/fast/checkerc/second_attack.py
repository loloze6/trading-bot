"""After the first print of second_links.py: 0.35 at 2.66 errors, on the line, while Pearson is 0.05 and each single year near 0.1. Why, and is it real?   VENV_PYTHON second_attack.py"""
import numpy as np, pandas as pd, io, contextlib
with contextlib.redirect_stdout(io.StringIO()): import second_links as K
S, L, G, rho, R = K.S, K.L, K.G, K.rho, K.R; x, y = S.A.to_numpy(), S.later.to_numpy(); rng = np.random.default_rng(7); r = rho(x, y); n = len(S)
print(S.sort_values("A")[["n", "id", "bar", "A", "A_after", "past", "later", "later_gross", "past_cost", "past_long"] + [f"y{q}" for q in range(2022, 2027)]].assign(id=S.id.str[:38]).round(2).to_string())
def famerr(lab, m): f, i = np.unique(lab, return_inverse=True); g = [np.flatnonzero(i == j) for j in range(len(f))]; return np.nanstd([(lambda k: rho(x[k], y[k]))(np.concatenate([g[j] for j in rng.integers(0, len(g), len(g))])) for _ in range(m)])
e = [famerr(S.family.to_numpy(), 500) for _ in range(40)]; print("500 draws, 40 times: error from %.3f to %.3f; share of the 40 over the 2.6 mark: %.2f" % (min(e), max(e), np.mean(r / np.array(e) >= 2.6))); eb = famerr(S.brief.to_numpy(), 4000); ef = famerr(S.family.to_numpy(), 4000); print("4,000 draws: by number %.4f -> %.2f errors; by brief (%d) %.4f -> %.2f errors" % (ef, r / ef, S.brief.nunique(), eb, r / eb))
p = np.array([rho(rng.permutation(x), y) for _ in range(20000)]); print("A shuffled among books: spread %.3f, at or above %.4f" % (p.std(), (p >= r).mean()))
# books that hardly trade
S["idle"] = [(L[k].dropna() == 0).mean() for k in S.key]; print("idle share, thirds:", S.idle.quantile([.1, .33, .5, .67, .9]).round(2).to_dict())
for q in (.5, .8, .95): d = S.idle < q; print(f"idle under {q}: {d.sum()} books, link {rho(x[d], y[d]):.2f}; the others {rho(x[~d], y[~d]):.2f}")
for c in range(30, 201, 30): d = (S.casedays >= c).to_numpy(); print(f"case days >= {c}: {d.sum()} books, link {rho(x[d], y[d]):.2f}")
al = R[(R.draw == 2)]; print("no 30-case-days rule:", int((al.A.notna() & al.later.notna()).sum()), "books, link", round(rho(al.A.to_numpy(float), al.later.to_numpy(float)), 3))
# does the t itself persist?
for m in ("A", "B", "avg", "slp"): print(m, "to 2021 against the same t after:", round(rho(S[m].to_numpy(), S[m + "_after"].to_numpy()), 3), "| spread of the t to 2021 %.2f, after %.2f" % (S[m].std(), S[m + "_after"].std()))
print("A after against later net / gross:", round(rho(S.A_after.to_numpy(), y), 2), round(rho(S.A_after.to_numpy(), S.later_gross.to_numpy()), 2), "| A with past Sharpe", round(rho(x, S.past.to_numpy()), 2), "| A with past cost", round(rho(x, S.past_cost.to_numpy()), 2), "| past Sharpe with past cost", round(rho(S.past.to_numpy(), S.past_cost.to_numpy()), 2))
print("past Sharpe, cost and long out:", round(rho(S.past.to_numpy(), y, [S.past_cost.to_numpy(), S.past_long.to_numpy()]), 2), "| A with past Sharpe out", round(rho(x, y, [S.past.to_numpy()]), 2))
# halves
for a, b in (("2022", "2023"), ("2024", "2026"), ("2022", "2024"), ("2025", "2026")): v = L[S.key].loc[a:b]; print(a, b, "A %.2f  past %.2f" % tuple(rho(S[m].to_numpy(), (v.mean() / v.std()).to_numpy()) for m in ("A", "past")))
print("mean of the five years' Sharpe:", round(rho(x, S[[f"y{q}" for q in range(2022, 2027)]].mean(axis=1).to_numpy()), 2), "| Pearson with A held in +-2.5:", round(rho(np.clip(x, -2.5, 2.5), np.clip(y, *np.quantile(y, [.05, .95])), rank=False), 2))
# no skill, costs kept: gross rest average 0, months the same for all
import later_check as C; import pathlib
D = pathlib.Path("/root/chk/d2/made2"); cost = np.array([(lambda b: b[b.index >= C.NEW].c.mean())(C.book(pd.read_csv(D / f"{q:03d}.days.csv.gz", parse_dates=["day"]))) for q in S.n]); M = (L - G)[S.key]; E = G[S.key] - G[S.key].mean(); mo = E.index.to_period("M"); u = mo.unique(); V = E.to_numpy(); ee = np.array([np.nansum(V[mo == q], 0) for q in u]); nn = np.array([np.isfinite(V[mo == q]).sum(0) for q in u]); q = []; sd = L[S.key].std().to_numpy()
for _ in range(10000): k = np.bincount(rng.integers(0, len(u), len(u)), minlength=len(u)); q.append(rho(x, (M.mean().to_numpy() - cost + (k @ ee) / (k @ nn)) / sd))
q = np.array(q); print("no skill, market and costs kept: middle %.2f spread %.2f, 1 in 40 above %.2f, at or above %.4f" % (np.median(q), q.std(), np.quantile(q, .975), (q >= r).mean()), "| market and costs alone, no luck:", round(rho(x, (M.mean().to_numpy() - cost) / sd), 2))
# level: shared months
f = np.unique(R.family)[0]; 
for k in ("brief", "pattern", "child"):
    d = R[R.kind == k]; Z = pd.DataFrame({q: pd.read_csv(f"/root/chk/d2/made{'2' if q[0] == 'e' else ''}/{q[-3:]}.after.csv.gz", index_col=0, parse_dates=[0]).A for q in d.key}); m = Z.index.to_period("M"); u = m.unique(); a, s, c = [np.array([t(Z.to_numpy()[m == i]) for i in u]) for t in (lambda v: np.isfinite(v).sum(0), lambda v: np.nansum(v, 0), lambda v: np.nansum(v ** 2, 0))]; W = np.array([np.bincount(rng.integers(0, len(u), len(u)), minlength=len(u)) for _ in range(2000)]); A, B, Q = W @ a, W @ s, W @ c; t = (B / A) / np.sqrt(Q / A - (B / A) ** 2) * 365 ** .5; print(k, "A after, a root of a year: %.2f, months drawn again %.2f" % (d.A_after_year.mean(), np.nanstd(np.nanmean(t, 1))))
