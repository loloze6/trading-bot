"""Finding 65 (variant 14: six true ideas of other markets in one book, 0.57 to 2021 against the 0.86 asked), made again from the six lines' daily gains after 9 bps (second_book/daily.csv.gz, taken as given: Yahoo refused my requests, so the prices are not rebuilt here).
  CACHE=DIR VENV_PYTHON -W ignore fact_book14.py    -> fact_book14.json
Equal risk: each line over the larger of its last 90 days' swing and its whole past's, known the day before, refreshed at month ends, over the number of lines (3 at least). No netting, no timing rules (worth 0.00 by its author).
HOLDS if I find 0.54 (9 bps) within 0.05, the spring of 1994, and no fair change brings 0.86. WHERE A YES COULD HIDE: the scale capped; swing over 250 days; from 1996, from 2004; the best weights read AFTERWARDS (a ceiling nobody could have had); each line dropped; only the two best.
Why this can't leak: scales look back; to 2021-12-31 only; the ceiling is hindsight on purpose."""
import itertools, json; from pathlib import Path
import numpy as np, pandas as pd, os
C = Path(os.environ["CACHE"]); X = pd.read_csv(C / "second_daily.csv.gz", index_col=0, parse_dates=True); X = X[[c for c in X if c.split()[0] in ("1", "3", "5", "6", "8", "11")]]; X.columns = [c.split()[0] for c in X]
sh = lambda d: round(float(d.mean() / d.std() * 252 ** .5), 2); E = (X.index.to_period("M") != pd.Series(X.index.to_period("M"), X.index).shift(-1)).to_numpy() if False else np.r_[X.index.month[1:] != X.index.month[:-1], True]
def scale(win=90, cap=None):
    v = pd.DataFrame({c: np.maximum(X[c].dropna().rolling(win, min_periods=60).std(), X[c].dropna().expanding(60).std()).shift(1).reindex(X.index) for c in X}); s = (.01 / v).replace(np.inf, np.nan); return s.clip(upper=cap) if cap else s
def book(s, lines=list(X), least=3):
    s = s[lines]; n = s.notna().sum(axis=1); z = s.div(n.where(n >= least), axis=0); z = z[E].fillna(0).reindex(X.index).ffill().fillna(0).shift(1).fillna(0); b = (z * X[lines]).sum(axis=1); return b[z.abs().sum(axis=1).ne(0).idxmax():], z
O = {}; yrs = {"from 1993": "1993", "1996": "1996", "2004": "2004"}; per = lambda b: {k: sh(b[a:]) for k, a in yrs.items()}
b, z = book(scale()); T = pd.read_csv(C / "book14_daily.csv.gz", index_col=0, parse_dates=True)["frozen, (a) 9 bps"].dropna(); T = T[T.ne(0).idxmax():]; O["as frozen, 9 bps"] = per(b); O["theirs, same days"] = per(T); O["link by day with theirs"] = round(float(b.corr(T)), 3)
O["largest scale of a line, when"] = {c: [round(float(scale()[c].max()), 1), str(scale()[c].idxmax().date()), round(float(scale()[c].median()), 1)] for c in X}; O["three worst days"] = {str(d.date()): round(100 * float(v), 1) for d, v in b.nsmallest(3).items()}; O["days of the short-fall line in its first 60 with a gain or loss"] = int((X["1"].dropna()[:200] != 0).sum())
for n, s in (("scale never over 8", scale(cap=8.)), ("never over 5", scale(cap=5.)), ("swing over 250 days", scale(250)), ("swing over 250 days, never over 8", scale(250, 8.))): O[n] = per(book(s)[0])
O["without one line, scale never over 8"] = {c: per(book(scale(cap=8.), [x for x in X if x != c])[0]) for c in X}; O["trend and winter alone, never over 8"] = per(book(scale(cap=8.), ["5", "8"], 2)[0])
O["each line"] = {c: per(X[c].dropna()) for c in X}
S = (X * scale(cap=8.).shift(0)).dropna()
def top(Y): m, V = Y.mean().to_numpy(), Y.cov().to_numpy(); return max(round(float((m[list(i)] @ np.linalg.solve(V[np.ix_(i, i)], m[list(i)])) ** .5 * 252 ** .5), 2) for k in range(1, 7) for i in itertools.combinations(range(6), k) if (np.linalg.solve(V[np.ix_(i, i)], m[list(i)]) >= 0).all())
O["CEILING: the best weights read afterwards, 9 bps"] = {k: top(S[a:]) for k, a in yrs.items()}; O["error of a Sharpe"] = {k: round((252 / len(X[a:])) ** .5, 2) for k, a in yrs.items()}
for k, v in O.items(): print(k, json.dumps(v))
Path(__file__).with_suffix(".json").write_text(json.dumps(O, indent=1) + "\n")
