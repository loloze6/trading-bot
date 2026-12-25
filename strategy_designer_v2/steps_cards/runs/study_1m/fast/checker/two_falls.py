"""v8's worst fall is 18 % and v28's 9 to 10 %, at the live size: more than luck?   CACHE=DIR TWO=DIR VENV_PYTHON -W ignore two_falls.py [own|mix]    -> two_falls.json, two_falls_own.json, two_falls_mix.json
Written before: TOLD FROM LUCK if v28's worst fall is the smaller in 97.5 of 100 paired redraws (blocks of 30 and of 60 days, the same days for both), at the live size; and MORE THAN SMALLER SWINGS if the same holds once v28 is brought to v8's swing. ONE EVENT if, v8's worst stretch taken out of both, the difference is under a third of what it was.
Also by year, the five deepest falls, the worst 30 days. Same book as two_live.py (own costs, netted, at the mark). Why this can't leak: finished days to 2026-08-31, described."""
from two_live import *
def fall(d): return float(T.fall(np.asarray(d)))
def deepest(b, n=5):
    """[first day after the top, day of the bottom, fall %], deepest first"""
    e = (1 + b).cumprod(); u = 1 - e / e.cummax().clip(lower=1); o = []
    for _, z in u.groupby((u <= 0).cumsum()):
        w = z[z > 0]
        if len(w): o.append([str(w.index[0].date()), str(w.idxmax().date()), round(100 * float(w.max()), 1)])
    return sorted(o, key=lambda r: -r[2])[:n]
Q = {}; Bk = {}
for v in PF: x = coin_days(v, True); t = "true" if "true" in x else "least"; Bk[v] = (mat(x.base - x[t] * x.c) + mat(x.mark)).mean(axis=1)
if OWN: Bk = {v: b["2025":] for v, b in Bk.items()}
k = float(Bk["v8"].std() / Bk["v28"].std()); PAIR = {"live size": (Bk["v8"], Bk["v28"]), "v28 at v8's swing": (Bk["v8"], Bk["v28"] * k)}; Q["v28 multiplied by, for v8's swing"] = round(k, 3); Q["swing a day %, v8, v28"] = [round(100 * float(b.std()), 2) for b in Bk.values()]
for n, (a, b) in PAIR.items():
    r = {"worst fall %, v8, v28": [round(100 * fall(z), 1) for z in (a, b)], "five deepest, v8": deepest(a), "five deepest, v28": deepest(b), "by year, v8, v28": {str(y): [round(100 * fall(z[z.index.year == y]), 1) for z in (a, b)] for y in sorted(set(a.index.year))}, "worst day; worst 30 days %": [[round(100 * float(z.min()), 1), round(100 * float(z.rolling(30).sum().min()), 1)] for z in (a, b)]}
    u = np.c_[a, b]
    for L in (30, 60):
        o = []
        for _ in range(4000): s = g.integers(0, len(u) - L + 1, len(u) // L + 1); z = u[(s[:, None] + np.arange(L)).ravel()[:len(u)]]; o.append([fall(z[:, 0]), fall(z[:, 1])])
        o = 100 * np.array(o); d = o[:, 0] - o[:, 1]; r[f"blocks of {L}: v8's fall, v28's (middle; 5 to 95 of 100); difference; v28's the smaller, of 100"] = [[round(float(q), 1) for q in np.quantile(o[:, i], (.5, .05, .95))] for i in (0, 1)] + [[round(float(q), 1) for q in np.quantile(d, (.5, .05, .95))], round(100 * float((d > 0).mean()), 1)]
    f = deepest(a, 1)[0]; m = ~((a.index >= f[0]) & (a.index <= f[1])); r["without v8's worst stretch in both: v8, v28"] = [f[:2], round(100 * fall(a[m]), 1), round(100 * fall(b[m]), 1)]; i = (a.index >= f[0]) & (a.index <= f[1]); r["over v8's worst stretch: v8, v28 %"] = [round(100 * (float((1 + z[i]).prod()) - 1), 1) for z in (a, b)]; f = deepest(b, 1)[0]; i = (a.index >= f[0]) & (a.index <= f[1]); r["over v28's worst stretch: v8, v28 %"] = [f[:2]] + [round(100 * (float((1 + z[i]).prod()) - 1), 1) for z in (a, b)]; Q[n] = r
print("\n".join(f"{n}: {json.dumps(q)}" if not isinstance(q, dict) else n + "\n" + "\n".join(f"  {x}: {json.dumps(y)}" for x, y in q.items()) for n, q in Q.items())); Path(__file__).with_name("two_falls_own.json" if OWN else "two_falls_mix.json" if MIX else "two_falls.json").write_text(json.dumps(Q, indent=1) + "\n")
