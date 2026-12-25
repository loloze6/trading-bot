"""v28 less v8 in 2025-26 on my own run of all 42 strategies: what the 14 strategies missing from the first files add, one by one, and the difference of the two books with its error.
  CACHE=DIR TWO=DIR_of_later_two VENV_PYTHON -W ignore two_fourteen.py    -> two_fourteen.json
Live size, own costs. By strategy: its daily trades alone, not netted (a sum of these is under the book). The books: netted hour by hour, at the mark.
Found, not foreseen: I looked at the 14 because the full book's fall in 2026 was not in the partial files. A strategy's own bad year is no reason to take it out: nothing here selects.
Why this can't leak: finished days to 2026-08-31, described."""
import sys; sys.argv.append("own")
from two_live import *
th = set(pd.read_csv(W2 / "tables/by_strategy_bot.csv.gz", usecols=["strategy"]).strategy); P = {p: PER[p] for p in ("2025-26", "2025", "2026")}; f = lambda M: {p: round(365e3 * float(M[m].mean(axis=1).mean()), 1) for p, m in P.items()}; Z = {}; B = {}
key = {nm(s["research"]["key"]): s["research"]["key"] for p in PF.values() for s in p["strategies"]}; n = int(P["2025-26"].sum())
for v in PF:
    r = []
    for k, w in WT[v].items():
        x = coin_days(v, True, {k}); r.append([k, BAR[k], "new" if k not in th else "", round(100 * w / sum(WT[v].values()), 1), f(mat(x.base)), f(mat(x.base - x.alone * x.c)), round(100 * float(x.alone.sum()) / n / 24, 2), key[k][:60]])
    r.sort(key=lambda z: z[5]["2025-26"]); Z[v] = {"strategies: name, bar, new, weight of 100, before costs, after, traded a day %, key": r, "by bar, after costs": {b: {p: round(sum(z[5][p] for z in r if z[1] == b), 1) for p in P} for b in ("1d", "4h", "1h")}, "by bar, before costs": {b: {p: round(sum(z[4][p] for z in r if z[1] == b), 1) for p in P} for b in ("1d", "4h", "1h")}, "by bar, traded a day %": {b: round(sum(z[6] for z in r if z[1] == b), 1) for b in ("1d", "4h", "1h")}}
for n0, only in (("all 42", None), ("the 28 of the first files", th)):
    M = {v: (lambda x: mat(x.base - x.true * x.c) + mat(x.mark))(coin_days(v, True, only)) for v in PF}; d = M["v28"].sub(M["v8"], fill_value=0); k = float(M["v8"].mean(axis=1).std() / M["v28"].mean(axis=1).std()); e = (M["v28"] * k).sub(M["v8"], fill_value=0)
    Z[n0] = {"v8": say(M["v8"], P), "v28": say(M["v28"], P), "worst fall v8, v28": [round(100 * float(T.fall(M[v].mean(axis=1)["2025":].to_numpy())), 1) for v in M], "v28 less v8, as they are": say(d, P), "at equal swing": say(e, P), "k": round(k, 3), "by quarter, as they are, euros made": {str(q): round(1e3 * float(z), 1) for q, z in d.mean(axis=1)["2025":].groupby(d["2025":].index.to_period("Q")).sum().items()}}
    s = d.mean(axis=1)["2025":].sort_values(); Z[n0]["days pairs: correlation"] = round(float(M["v8"].mean(axis=1).corr(M["v28"].mean(axis=1))), 2); Z[n0]["lead without its 10 best days; without 10 best and 10 worst"] = [round(365e3 * float(s[a:b].mean()), 1) for a, b in ((0, -10), (10, -10))]
Path(__file__).with_name("two_fourteen.json").write_text(json.dumps(Z, indent=1) + "\n")
for v in PF:
    for z in Z[v]["strategies: name, bar, new, weight of 100, before costs, after, traded a day %, key"]: print(v, *z)
    print(v, {k: x for k, x in Z[v].items() if k[:2] == "by"})
print(json.dumps({k: x for k, x in Z.items() if k not in PF}, indent=0))
