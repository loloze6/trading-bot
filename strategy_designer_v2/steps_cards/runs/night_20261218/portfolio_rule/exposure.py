"""The designer's question 3 (06:08 UTC): does the new rule earn more per dollar put in the market, or because it puts
more dollars in? For today's rules and the new rule, walk-forward as stage 4 (the 197 books, k = 8..31, the judge's own
functions), each day's money in the market as a share of capital: rule 6 gives each coin of the day an equal share of
capital, and in it each held strategy w x |its position at the previous close| (long and short both counted), so the
day's gross = the mean over the day's coins of sum_k w_k |position|; the largest coin's share = its gross / the coins.
Then at each rule's 20 %-fall scale: the gross's mean, 95th percentile, maximum, the largest coin's share; and both
rules at the same money: (a) the new rule scaled to today's mean gross; (b) each at a scale whose largest day is 100 %
of capital.
  VENV_PYTHON runs/night_20261218/portfolio_rule/exposure.py
Why this cannot leak: the same walk-forward as the judge; positions and returns read after the fact."""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import binom
HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[2]
sys.path.insert(0, str(STEPS / "orchestration" / "portfolio_rule_judge" / "helper"))
import judge_rule as J  # noqa: E402
import update as up, combine as cb  # noqa: E402
RULES = ["today", "distinct_bets"]
TEN = set(json.loads((HERE / "calmar_only_without_common_record.json").read_text()))
KEYS = [k for k in J.universe() if k not in TEN and not k.startswith("v8coins_direction_run")]   # stage 4's pool
POOL = json.loads((HERE / "stage4_parts.json").read_text())["universe"]


def pos(k):
    b = J.common(k); b = b[b.ret.notna()]; b = b[~b.set_index(["day", "coin"]).index.duplicated()]
    return b.set_index(["day", "coin"]).prev_position.abs().fillna(0.0)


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
        R = pd.concat([J.coin_ret(x).rename(x) * v for x, v in w.items() if v], axis=1)
        P = pd.concat([pos(x).rename(x) * v for x, v in w.items() if v], axis=1).reindex(R.index)
        keep = J.day_window(KEYS).reindex(R.index.get_level_values("day")).isin(WJ).to_numpy()
        R, P = R[keep], P[keep]
        alive = R.notna().any(axis=1)
        R, P = R[alive], P[alive]
        coin_ret = R.sum(axis=1, min_count=1); coin_gross = P.sum(axis=1)
        n = coin_ret.groupby(level="day").transform("size")
        day = pd.DataFrame({"ret": coin_ret.groupby(level="day").mean(), "gross": coin_gross.groupby(level="day").mean(),
                            "top_coin": (coin_gross / n).groupby(level="day").max()})
        out[name] = day
    return k, out


def window(d):
    return J.day_window(KEYS).reindex(d.index).to_numpy()


def at(ret, k):
    y = (1 + k * ret).prod() ** (365 / len(ret)) - 1
    return round(float(y), 4), round(up.worst_fall(k * ret), 4)


if __name__ == "__main__":
    assert len(KEYS) == POOL, (len(KEYS), POOL)
    J.build_cache(KEYS)
    S = {n: [] for n in RULES}
    with ProcessPoolExecutor(2) as ex:
        for k, out in ex.map(one, range(8, 32)):
            for n in RULES:
                S[n].append(out[n])
            print(k, flush=True)
    S = {n: pd.concat(v).sort_index() for n, v in S.items()}
    ref = pd.read_csv(HERE / "stage4_parts.daily.csv.gz", index_col=0, parse_dates=True)
    check = {n: float((S[n].ret - ref[n].reindex(S[n].index)).abs().max()) for n in RULES}   # the judge's own series
    print("largest difference from stage 4's series:", check, flush=True)
    res, k20 = {"largest difference from stage 4's daily series": check}, {}
    for n, d in S.items():
        k20[n] = up.at_fall(d.ret)["scale"]
        g = d.gross * k20[n]
        res[n] = {"scale at a 20 % fall": k20[n], "yearly at a 20 % fall": at(d.ret, k20[n])[0],
                  "gross at that scale: mean / 95th pct / max": [round(float(g.mean()), 3), round(float(g.quantile(.95)), 3), round(float(g.max()), 3)],
                  "largest coin's share of capital: mean / max": [round(float((d.top_coin * k20[n]).mean()), 3), round(float((d.top_coin * k20[n]).max()), 3)],
                  "sharpe": round(float(cb.sharpe(d.ret)), 3),
                  "return per unit of mean gross (yearly at a 20 % fall / mean gross)": round(at(d.ret, k20[n])[0] / float(g.mean()), 3)}
    t, nw = S["today"], S["distinct_bets"]
    same_k = k20["today"] * t.gross.mean() / nw.gross.mean()
    cap = {n: 1.0 / float(S[n].gross.max()) for n in RULES}

    def won(ka, kb):
        wa = (1 + ka * t.ret).groupby(window(t.ret)).prod() - 1; wb = (1 + kb * nw.ret).groupby(window(nw.ret)).prod() - 1
        j = wa.index.intersection(wb.index); w = int((wb[j] > wa[j]).sum())
        return f"{w} of {len(j)} (luck {binom.sf(w - 1, len(j), 0.5):.1%})"
    res["same money: the new rule at today's mean gross"] = {
        "today (its 20 % scale)": {"mean gross": round(float(t.gross.mean() * k20["today"]), 3), "yearly, worst fall": at(t.ret, k20["today"])},
        "new rule": {"scale": round(same_k, 3), "mean gross": round(float(nw.gross.mean() * same_k), 3), "yearly, worst fall": at(nw.ret, same_k),
                     "max gross": round(float(nw.gross.max() * same_k), 3)},
        "windows above today's": won(k20["today"], same_k)}
    res["at most 100 % of capital on any day"] = {n: {"scale": round(cap[n], 3), "mean gross": round(float(S[n].gross.mean() * cap[n]), 3),
                                                      "yearly, worst fall": at(S[n].ret, cap[n])} for n in RULES}
    res["at most 100 % of capital on any day"]["windows above today's"] = won(cap["today"], cap["distinct_bets"])
    print(json.dumps(res, indent=1)); (HERE / "exposure.json").write_text(json.dumps(res, indent=1))
