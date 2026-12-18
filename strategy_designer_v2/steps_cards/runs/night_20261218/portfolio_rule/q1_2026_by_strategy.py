"""The designer's question 1 (03:15 UTC): 2026 goes against both rules and more against the new one. Which strategies
carry the 2026 result under each rule, and which part of the new rule moves weight onto them? For each walk-forward
step k = 18..31 (the portfolio built on windows 1..k, run on window k+1: 2022-25 = windows 19-30, the control; 2026 =
windows 31-32), each rule's held strategies and weights (the judge's own functions, its own tie-break), and each
strategy's contribution to the portfolio's return in window k+1 (common/contribution.md: weight x its return on a
coin-day / the coins of that day, summed), at the rule's own one scale (stage 4's).
  VENV_PYTHON runs/night_20261218/portfolio_rule/q1_2026_by_strategy.py
Why this cannot leak: the same walk-forward as the judge (inputs on windows 1..k, step 6 cut at that date); the
contributions are read after the fact."""
import json, os, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[2]
sys.path.insert(0, str(STEPS / "orchestration" / "portfolio_rule_judge" / "helper"))
import judge_rule as J  # noqa: E402
RULES = ["today", "today_plus_admission", "today_plus_largest", "today_plus_erc", "admission_and_largest", "distinct_bets"]
KEYS = J.universe()


def contributions(w, WJ):
    R = pd.concat([J.coin_ret(k).rename(k) * x for k, x in w.items() if x], axis=1)
    R = R[J.day_window(KEYS).reindex(R.index.get_level_values("day")).isin(WJ).to_numpy()]
    n = R.notna().any(axis=1).groupby(level="day").transform("sum")          # the coins of that day
    return R.div(n, axis=0).sum()


def one(k):
    W, WJ = frozenset(range(1, k + 1)), frozenset([k + 1])
    cutoff = J.day_window(KEYS)[J.day_window(KEYS) <= k].index.max()
    s6 = {x: J.step6_at(x, cutoff) for x in KEYS}
    kinds = {"paying": {x for x, (o, c) in s6.items() if o and c}, "paying_or_calmar_only": {x for x, (o, c) in s6.items() if o}}
    same, out = J.SameBet(W), {}
    for name in RULES:
        r = J.RULES[name]
        adm, boxes = J.admitted(KEYS, kinds[r["admit"]], W, r.get("box", "t"))
        chosen = J.brief(adm, boxes, same) if r["choose"] == "brief" else J.largest(adm, boxes, same, r.get("tie", "least_together"))[0]
        w = J.weights(chosen, boxes, r["weights"], W, KEYS)
        c = contributions(w, WJ)
        out[name] = {"weights": w, "contrib": c.to_dict(), "calmar_only": [x for x in chosen if x not in kinds["paying"]]}
    return k, out


if __name__ == "__main__":
    J.build_cache(KEYS)
    res = {}
    with ProcessPoolExecutor(3) as ex:
        for k, out in ex.map(one, range(18, 32)):
            res[k] = out; print(k, flush=True)
    parts = json.loads((HERE / "stage4_parts.json").read_text())["rules"]
    scale = {n: parts[n]["figures"]["scale"] for n in RULES}
    summary = {}
    for name in RULES:
        rows = []
        for k, out in res.items():
            for key, c in out[name]["contrib"].items():
                rows.append({"key": key, "window": k + 1, "c": c * scale[name], "w": out[name]["weights"][key],
                             "calmar_only": key in out[name]["calmar_only"]})
        D = pd.DataFrame(rows)
        s = {}
        for span, ws in (("2022-25", range(19, 31)), ("2026", range(31, 33))):
            d = D[D.window.isin(ws)]; by = d.groupby("key").c.sum().sort_values()
            s[span] = {"total": round(float(by.sum()), 4), "losers": int((by < 0).sum()), "winners": int((by > 0).sum()),
                       "worst 5": [(k.split("__", 1)[1][:45], round(float(v), 4)) for k, v in by.head(5).items()],
                       "worst 3 share of the losses": round(float(by.head(3).sum() / by[by < 0].sum()), 2) if (by < 0).any() else None,
                       "Calmar-only strategies' sum": round(float(d[d.calmar_only].c.sum()), 4),
                       "mean weight": round(float(d.groupby("window").w.sum().mean()), 3)}
        summary[name] = s
    (HERE / "q1_2026_by_strategy.json").write_text(json.dumps({"scale": scale, "summary": summary,
        "detail": {str(k): {n: {"weights": {a: round(b, 4) for a, b in o["weights"].items()}, "contrib": {a: round(b, 5) for a, b in o["contrib"].items()}}
                            for n, o in out.items()} for k, out in res.items()}}, indent=1))
    print(json.dumps({"scale": scale, "summary": summary}, indent=1))
