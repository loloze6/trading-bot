"""After second_attack.py: is it the side held (single years follow the market), and does the t itself persist once side and cost are out?   VENV_PYTHON second_side.py"""
import numpy as np, io, contextlib
with contextlib.redirect_stdout(io.StringIO()): import second_links as K
S, rho = K.S, K.rho; rng = np.random.default_rng(11); f, inv = np.unique(S.family, return_inverse=True); g = [np.flatnonzero(inv == i) for i in range(len(f))]; v = lambda c: S[c].to_numpy(float); Z = [v("past_cost"), v("past_long")]; Zn = [v("past_cost"), v("past_net_long")]
def show(n, a, b, z=(), rank=True):
    F = [(lambda k: rho(a[k], b[k], [q[k] for q in z], rank))(np.concatenate([g[j] for j in rng.integers(0, len(g), len(g))])) for _ in range(1000)]; print(f"{n:52s} {rho(a, b, list(z), rank):+.2f} ± {np.nanstd(F):.2f} (families)")
for y in range(2022, 2027): show(f"A, {y}", v("A"), v(f"y{y}")); show(f"A, {y}, cost and net long out", v("A"), v(f"y{y}"), Zn)
show("A against A after", v("A"), v("A_after")); show("A against A after, cost and long out", v("A"), v("A_after"), Z); show("A against A after, cost and net long out", v("A"), v("A_after"), Zn)
show("Pearson, A against A after", v("A"), v("A_after"), rank=False); show("Pearson, later gross", v("A"), v("later_gross"), rank=False); d = v("bar") if 0 else None
q = S.A.rank(pct=True)
for c in ("A_after", "later_gross", "later"): print(c, "mean by third of A:", [round(S[c][(q > a) & (q <= a + 1/3 + 1e-9)].mean(), 2) for a in (0, 1/3, 2/3)])
print("A >= 1:", int((S.A >= 1).sum()), "books, later net", S.later[S.A >= 1].mean().round(2), "gross", S.later_gross[S.A >= 1].mean().round(2), "A after", S.A_after[S.A >= 1].mean().round(2), "| A >= 2:", int((S.A >= 2).sum()))
