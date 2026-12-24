"""After fact_two.py: v28's lead was +168 in 2022 and -118 in 2023. Is it the market's direction? Written before the answer: YES if the lead's link with the coins' own mean return is under 0 by 2 errors and taking it out leaves both years within one error of the whole's mean.
  CACHE=DIR TWO=DIR VENV_PYTHON -W ignore fact_two_market.py    -> fact_two_market.json
Lead of day t = a + b x (mean return of the same alike coins on day t); held = mean net position. Why this can't leak: a description of finished days."""
import io, contextlib, json; from pathlib import Path
with contextlib.redirect_stdout(io.StringIO()): from fact_two import *
r1 = F.raw()[0].pct_change(fill_method=None).reindex(days); O = {}; HD = {v: x.pivot(index="day", columns="coin", values="held").reindex(days).fillna(0) for v, x in X.items()}; YR = days.year
for w in ("alike", "bot"):
    W_ = weights(B, w); mk = (r1.reindex(columns=W_.columns).clip(-.9, 3).fillna(0) * W_).sum(axis=1); a, b = book(B, w, "v28") * K[w], book(B, w, "v8"); d = a - b; net = {v: (HD[v].reindex(columns=W_.columns).fillna(0) * W_).sum(axis=1) * (K[w] if v == "v28" else 1) for v in HD}; r = {"net held, of the money given, by year: v8, v28": {str(y): [round(float(net[v][YR == y].mean()), 3) for v in net] for y in range(2022, 2027)}, "the coins' mean return a year, simple sum %": {str(y): round(100 * float(mk[YR == y].sum())) for y in range(2022, 2027)}}
    for n, s in (("v8", b), ("v28", a), ("lead", d)):
        A = np.c_[np.ones(len(mk)), mk]; c = np.linalg.lstsq(A, s, rcond=None)[0]; k = len(mk) // 30; e = [np.linalg.lstsq(A[j], s.to_numpy()[j], rcond=None)[0] for _ in range(1000) for j in [(g.integers(0, k, k)[:, None] * 30 + np.arange(30)).ravel()]]; e = np.std(e, axis=0); u = s - c[1] * mk; r[n] = {"follows the coins by, error": [round(float(c[1]), 3), round(float(e[1]), 3)], "euros a year without it, error": [round(365e3 * float(c[0]), 1), round(365e3 * float(e[0]), 1)], "by year, whole / without the market": {str(y): [round(365e3 * float(s[YR == y].mean())), round(365e3 * float(u[YR == y].mean()))] for y in range(2022, 2027)}}
    O[w] = r
print(json.dumps(O, indent=None).replace('"alike"', '\n"alike"').replace('"bot"', '\n"bot"')); Path(__file__).with_suffix(".json").write_text(json.dumps(O, indent=1) + "\n")
