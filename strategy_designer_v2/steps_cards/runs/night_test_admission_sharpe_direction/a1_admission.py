"""Amendment 1 (option fit, "it raises the portfolio's Sharpe"), on v8's and v11's candidates:
(a) the whole period: who is refused, the portfolio's measures and weak windows, against the rule-admitted set;
(b) out of sample: the condition read on windows 1-18 only, the set it keeps judged on windows 19-32 against the
rule-admitted set (each at its own scale read on 19-32; windows beaten; luck binomial, as BOX_RULES_TIME_TEST_RUN).
Read only; writes a1_<v>.json and prints a summary.
Why this cannot leak: finished records read after the fact; the out-of-sample choice reads only days before window 19.

Ran on commit 7080e434551 (branch night-test-admission-sharpe-direction), which held the option `fit` (`combine.fit_filter`); on the operator's decision (2026-12-04) both options were rejected and their code not brought
(runs/NIGHT_20261204_INTEGRATION_RUN.md), so this script runs only from a checkout of that commit.
"""
import json, sys
from math import comb
from pathlib import Path
import numpy as np, pandas as pd
OUT = Path(__file__).resolve().parent
STEPS = OUT.parents[1]
sys.path.insert(0, str(STEPS / "common"))
sys.path.insert(0, str(STEPS / "orchestration" / "combine" / "helper"))
sys.path.insert(0, str(STEPS / "orchestration" / "portfolio_analysis" / "helper"))
import combine as cb, update as up, analyse_portfolio as A, boxes as bx  # noqa: E402

rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
BARS = A.rule_bars()


def wday_of(keys):
    parts = [b[["day", "w"]] for k in keys if (b := A.book_coin_days(rows[k])) is not None]
    return pd.concat(parts).groupby("day").w.first()


def luck(b, n):
    return sum(comb(n, i) for i in range(b, n + 1)) / 2 ** n


def daily(weights):
    return cb.portfolio(weights, rows, up.COMMON)[0]


def whole(weights, wday):
    m = up.measure(weights, rows)["this version"]
    d = daily(weights)
    hold = up.holding(weights, rows)
    per = A.periods(pd.DataFrame({"day": d.index, "ret": d.to_numpy(), "w": wday.reindex(d.index).to_numpy()}), hold, BARS)
    return {"books": len(weights), "sharpe": m["sharpe"], "yearly": m["yearly"], "worst_fall": m["worst_fall"],
            "at_fall": m[up.AT_FALL], "weak_windows": [p["window"] for p in per if p["weak"]]}


def second_half(wts_rule, wts_new, wday, split):
    out = {}
    wins = {}
    for name, w in (("rule", wts_rule), ("chosen", wts_new)):
        d = daily(w); s = d[d.index >= split]
        a = up.at_fall(s); st = cb.stats(s)
        k = a["scale"]
        wr = s.groupby(wday.reindex(s.index).to_numpy()).apply(lambda x: float(np.prod(1 + k * x) - 1))
        wins[name] = wr
        f = d[d.index < split]
        out[name] = {"h2": {**st, "at_fall": a}, "h1": {**cb.stats(f), "at_fall": up.at_fall(f)}}
    j = pd.concat(wins, axis=1).dropna()
    b = int((j.chosen > j.rule).sum()); n = len(j)
    out["windows"] = {int(w): {"rule": round(r.rule, 4), "chosen": round(r.chosen, 4)} for w, r in j.iterrows()}
    out["beats"] = f"{b} of {n}"; out["luck"] = round(luck(b, n), 3)
    return out


for v in sys.argv[1:] or ["v8", "v11"]:
    p = json.loads((up.PORTFOLIOS / v / "portfolio.json").read_text())
    keys = p["candidates"]
    c = up.cells(rows, keys)
    known = c[c.regime.notna()]
    rel = cb.related_on(rows, up.COMMON)
    books = [rows[k] for k in keys]
    w_rule, b_rule, _, log_rule = cb.choose(books, known, related=rel)
    assert {k: round(x, 4) for k, x in w_rule.items()} == {b["key"]: b["weight"] for b in p["books"]}, "rule set differs from stored"
    wday = wday_of(keys)
    split = wday[wday >= 19].index.min()
    fit_all = lambda ch, bxs: cb.fit_filter(ch, bxs, rows, up.COMMON)
    fit_h1 = lambda ch, bxs: cb.fit_filter(ch, bxs, rows, up.COMMON, days=lambda i: i < split)
    w_all, _, _, log_all = cb.choose(books, known, related=rel, fit=fit_all)
    w_h1, _, _, log_h1 = cb.choose(books, known, related=rel, fit=fit_h1)
    res = {"version": v, "split": str(split.date()),
           "rule": {"weights": w_rule, **whole(w_rule, wday)},
           "fit_whole_period": {"refused_in_order": [l for l in log_all if "raise the Sharpe" in l], "weights": w_all,
                                **whole(w_all, wday)},
           "fit_on_1_18": {"refused_in_order": [l for l in log_h1 if "raise the Sharpe" in l], "weights": w_h1,
                           "judged_on_19_32": second_half(w_rule, w_h1, wday, split)},
           "fit_whole_period_on_19_32_not_fair": second_half(w_rule, w_all, wday, split)}
    json.dump(res, open(OUT / f"a1_{v}.json", "w"), indent=1, default=str)
    print(v, "rule", res["rule"]["books"], res["rule"]["sharpe"], res["rule"]["at_fall"], len(res["rule"]["weak_windows"]))
    print(v, "fit all", res["fit_whole_period"]["books"], res["fit_whole_period"]["sharpe"], res["fit_whole_period"]["at_fall"],
          len(res["fit_whole_period"]["weak_windows"]))
    for l in res["fit_whole_period"]["refused_in_order"]: print("   ", l[:150])
    o = res["fit_on_1_18"]
    print(v, "fit 1-18:", len(o["weights"]), "books;", o["judged_on_19_32"]["beats"], "luck", o["judged_on_19_32"]["luck"],
          "h2 at fall rule", o["judged_on_19_32"]["rule"]["h2"]["at_fall"], "chosen", o["judged_on_19_32"]["chosen"]["h2"]["at_fall"],
          "sharpe", o["judged_on_19_32"]["rule"]["h2"]["sharpe"], o["judged_on_19_32"]["chosen"]["h2"]["sharpe"])
    for l in o["refused_in_order"]: print("   ", l[:150])
    print(flush=True)
