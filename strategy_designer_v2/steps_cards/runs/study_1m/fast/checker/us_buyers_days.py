"""us_buyers: which days make the two versions differ, and the checks of us_buyers.py on THEIR version.  CACHE=DIR VENV_PYTHON us_buyers_days.py -> us_buyers_days.json      To 2021 only."""
import json, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
import us_buyers as U, us_buyers_same as S
C = U.closes("1h"); R, F = U.book(C); a = "2017-02-10"; w1, w0 = (U.hold(S.market(f, "2017-01-01")) for f in (True, False)); d1, d0 = (U.day(U.gain(w, R, F))[a:] for w in (w1, w0)); g = (d1 - d0); K = U.kraken("BTC").reindex(R.index); out = {}
top = g.abs().nlargest(8).index.sort_values(); out["days that differ most: theirs %, mine %, hours without a bitcoin price on Kraken that day and the day before"] = {str(t.date()): [round(100 * float(d1[t]), 1), round(100 * float(d0[t]), 1), int(K[str((t - pd.Timedelta(days=1)).date()):str(t.date())].isna().sum())] for t in top}
out["sum of the difference, %"] = round(100 * float(g.sum()), 1); out["days that differ"] = int((g.abs() > 1e-6).sum())
e = K.isna()[a:]; e = e[e]; out["Kraken's empty hours from 2017-02 by month"] = {str(k): int(v) for k, v in e.groupby(e.index.to_period("M")).size().items()}
rng = np.random.default_rng(1)
for a0 in (a, "2018-01-01"):
    W, r, f = w1[a0:].to_numpy(), R[a0:].to_numpy(), F[a0:].to_numpy(); nd = len(W) // 24; m = (r - f)[:nd * 24].reshape(nd, 24).sum(1)
    def one(p): h = np.roll(p, 1); q = (h * (r - f) - np.abs(np.diff(h, prepend=h[0])) * 9.5e-4)[:nd * 24].reshape(nd, 24).sum(1); b = np.cov(q, m)[0, 1] / m.var(ddof=1); x = q - b * m; return q.mean() / q.std() * nd ** .5, x.mean() / x.std() * nd ** .5
    t = one(W); Z = np.array([one(np.roll(W, s)) for s in rng.integers(720, len(W) - 720, 2000)]); out[f"theirs from {a0}: t, t beyond the market; placebo as good, of 100"] = [round(float(x), 2) for x in t] + [round(100 * float((Z[:, i] >= t[i]).mean()), 2) for i in (0, 1)]
for k in (0, 5, 10): b = d1.drop(d1.nlargest(k).index); out[f"theirs without the {k} best days: t, beyond the market"] = [U.T(b), U.beyond(b, U.day(R - F))[0]]
print(json.dumps(out, indent=1)); U.Path(__file__).with_name("us_buyers_days.json").write_text(json.dumps(out, indent=1) + "\n")
