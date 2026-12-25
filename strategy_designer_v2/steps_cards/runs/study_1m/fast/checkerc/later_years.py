"""After the first print of later_links.py (its past Sharpe link sits in 2023 and 2024): the same by year with the market taken out, and by later period.   VENV_PYTHON later_years.py"""
import numpy as np, pandas as pd, io, contextlib
with contextlib.redirect_stdout(io.StringIO()): import later_links as K
U, L, G, rho, rng = K.U, K.L, K.G, K.rho, K.rng; f = np.unique(U.family, return_inverse=True)[1]; w = U.w.to_numpy(); sh = lambda X: (X.mean() / X.std()).where(X.notna().sum() > 100).to_numpy() * 365 ** .5
rows = []
for nm, a, b in [(str(y), str(y), str(y)) for y in range(2022, 2027)] + [("2022-2023", "2022", "2023"), ("2024-2026", "2024", "2026"), ("2025-2026", "2025", "2026"), ("all but 2023-2024", None, None)]:
    for lab, X in (("net", L), ("market out", G)):
        X = X[U.key]; X = X[~X.index.year.isin([2023, 2024])] if a is None else X.loc[a:b]; y = sh(X); r = {"later": nm, "days": lab}
        for m in ("A", "B", "past", "past_alpha", "past_net_long"):
            x = U[m].to_numpy(float); e = np.nanstd([rho(x, y, w * np.bincount(rng.integers(0, f.max() + 1, f.max() + 1), minlength=f.max() + 1)[f]) for _ in range(300)]); r[m] = f"{rho(x, y, w):+.2f} ± {e:.2f}"
        rows.append(r)
print(pd.DataFrame(rows).to_string()); pd.DataFrame(rows).to_csv("later_years.csv", index=False)
MK = __import__("later_check").market(); print("market Sharpe by year", (MK.groupby(MK.index.year).mean() / MK.groupby(MK.index.year).std() * 365 ** .5).round(2).to_dict())
D = U[U.who == "drawn"]; q = D.past.rank(pct=True); print("drawn, later net Sharpe by third of past Sharpe:", [round(D.later[(q > a) & (q <= a + 1/3 + 1e-9)].mean(), 2) for a in (0, 1/3, 2/3)], "middle", [round(D.later[(q > a) & (q <= a + 1/3 + 1e-9)].median(), 2) for a in (0, 1/3, 2/3)])
