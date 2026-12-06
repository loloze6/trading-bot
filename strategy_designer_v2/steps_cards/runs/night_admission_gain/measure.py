"""Night admission gain (runs/NIGHT_ADMISSION_GAIN_RUN.md): a strategy's gain to the portfolio = the portfolio's yearly
return at a 20 % worst fall with it minus without it, the portfolio "without it" rebuilt by the rules in force
(update.select's rules 1, 2, 4, 5) from the version's candidates less that strategy. Leave-one-out and greedy, on the
whole period and on the first half (windows 1-18), the first half's choice judged on the second half (windows 19+).

  /home/user/venv/bin/python runs/night_admission_gain/measure.py VERSION [VERSION ...]

Reads finished common records only (25 portfolio coins); writes in this folder; nothing in portfolios/.
Why this cannot leak: it reads finished records after the fact to measure a rule; the rules it rebuilds by read no
result beyond step 5's and step 6's answers and the sign of a book's return in each box; the first-half choice reads
windows 1-18 only and is judged on windows 19+.
"""
import json, sys, time
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import binom, spearmanr
STEPS = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
for p in ("orchestration/combine/helper", "orchestration/portfolio_analysis/helper"):
    sys.path.insert(0, str(STEPS / p))
import update as up, combine as cb, boxes as bx, analyse_portfolio as A  # noqa: E402

FIRST = 18                                  # BOX_RULES_TIME_TEST_RUN's halves: windows 1-18, then 19 on
books = json.loads((cb.REG / "books.json").read_text()); rows = {r["key"]: r for r in books}

_cr = {}
_coin_returns = cb.coin_returns
def coin_returns_cached(r, records=""):
    k = (r["key"], records)
    if k not in _cr:
        _cr[k] = _coin_returns(r, records)
    return _cr[k]
cb.coin_returns = coin_returns_cached       # the same reader, read once per book

_wd = {}
def day_window(keys):
    """Each day's window number (the windows of research_2016.json), from the books' records."""
    for k in keys:
        if k not in _wd:
            b = A.book_coin_days(rows[k]); _wd[k] = b[["day", "w"]].drop_duplicates("day").set_index("day").w
    return pd.concat([_wd[k] for k in keys]).groupby(level=0).first()


class Builder:
    def __init__(self, keys):
        self.keys = list(keys)
        self.C = up.cells(rows, self.keys)
        rel = cb.related_on(rows, up.COMMON, bx.DATA); self._pairs = {}
        def related(a, b, regimes):
            k = (a, b, frozenset(regimes))
            if k not in self._pairs:
                self._pairs[k] = rel(a, b, regimes)
            return self._pairs[k]
        self.related = related
        self._built = {}

    def weights(self, removed=frozenset()):
        """Rules 1, 2, 4, 5 on the candidates less `removed` (update.select, with rule 4's answers cached)."""
        removed = frozenset(removed)
        if removed not in self._built:
            ks = [k for k in self.keys if k not in removed]
            known = self.C[self.C.key.isin(set(ks)) & self.C.regime.notna()]
            w, _, _, _ = cb.choose([rows[k] for k in ks], known, related=self.related)
            d, _ = cb.portfolio(w, rows, up.COMMON)
            self._built[removed] = (w, d)
        return self._built[removed]


def half(d, wd, part):
    w = wd.reindex(d.index)
    return d[(w <= FIRST)] if part == "first" else d[(w > FIRST)] if part == "second" else d


def at20(d):
    a = up.at_fall(d); return a["yearly"] if a else None


def summary(d):
    s = cb.stats(d); a = up.at_fall(d)
    return {**s, "at_20pct": a["yearly"] if a else None, "scale": a["scale"] if a else None}


def windows_at_risk(d, wd):
    """Each window's compounded return at the portfolio's own scale over `d` (equal risk)."""
    a = up.at_fall(d)
    return (1 + d * a["scale"]).groupby(wd.reindex(d.index).to_numpy()).prod() - 1


def loo(B, base_removed, part, wd):
    """Leave-one-out from the set built without `base_removed`: each strategy's gain on `part`."""
    w0, d0 = B.weights(base_removed); v0 = at20(half(d0, wd, part)); out = {}
    for k in w0:
        _, d = B.weights(set(base_removed) | {k})
        out[k] = v0 - at20(half(d, wd, part))
    return v0, out


def greedy(B, part, wd):
    removed, path = set(), []
    while True:
        v0, g = loo(B, removed, part, wd)
        k, best = min(g.items(), key=lambda x: x[1])          # the gain of a strategy; its removal gains -gain
        if best >= 0:
            break
        removed.add(k)
        w, _ = B.weights(removed)
        path.append({"removed": k, "portfolio_at_20pct_before": v0, "removal_gains": -best,
                     "books_after": len(w), "entered": sorted(set(w) - set(B.weights(removed - {k})[0]))})
    return removed, path


def compare(B, chosen_removed, wd, part="second"):
    """The set chosen (built without `chosen_removed`) against the rule-admitted set, on `part`, each at its own scale
    read on `part`; windows beaten and the luck figure."""
    _, d0 = B.weights(); _, d1 = B.weights(chosen_removed)
    a, b = half(d0, wd, part), half(d1, wd, part)
    ea, eb = windows_at_risk(a, wd), windows_at_risk(b, wd)
    j = ea.index.intersection(eb.index); n = len(j); beat = int((eb[j] > ea[j] + 1e-12).sum())
    return {"rule set": summary(a), "chosen set": summary(b), "windows": n, "chosen beats rule set in": beat,
            "luck": round(float(binom.sf(beat - 1, n, 0.5)), 3) if n else None,
            "by_window": {int(x): {"rule set": round(float(ea[x]), 4), "chosen": round(float(eb[x]), 4)} for x in j}}


def short(k):
    return k.split("__", 1)[1][:48]


def run(v):
    t = time.time()
    p = json.loads((up.PORTFOLIOS / v / "portfolio.json").read_text())
    B = Builder(p["candidates"])
    w0, d0 = B.weights()
    stored = {b["key"]: b["weight"] for b in p["books"]}
    assert set(w0) == set(stored) and all(abs(w0[k] - stored[k]) < 1e-3 for k in w0), "rebuild differs from the version"
    wd = day_window(list(w0) + [k for k in B.keys if k in rows])
    m = json.loads((up.PORTFOLIOS / v / "measures.json").read_text())["portfolio_coins"]["this version"]
    res = {"version": v, "candidates": len(B.keys), "books": len(w0),
           "as built (measures.json)": {"sharpe": m["sharpe"], "at_20pct": m[up.AT_FALL]["yearly"]},
           "rebuilt here": {p_: summary(half(d0, wd, p_)) for p_ in ("whole", "first", "second")}}
    # 1. leave-one-out on each part
    L = {}
    for part in ("whole", "first", "second"):
        _, L[part] = loo(B, frozenset(), part, wd)
    loo_t = pd.DataFrame({"key": list(w0), "weight": [round(w0[k], 4) for k in w0],
                          **{f"gain_{p_}": [round(L[p_][k], 4) for k in w0] for p_ in L}})
    loo_t.sort_values("gain_whole").to_csv(OUT / f"loo_{v}.csv", index=False)
    res["loo"] = {p_: {"cost the portfolio": int(sum(x < 0 for x in L[p_].values())), "of": len(w0)} for p_ in L}
    rho = spearmanr(loo_t.gain_first, loo_t.gain_second)
    res["loo"]["first vs second half, rank correlation of the gains"] = {"rho": round(float(rho.statistic), 3), "p": round(float(rho.pvalue), 3)}
    first_neg = loo_t[loo_t.gain_first < 0]
    res["loo"]["costing on the first half: still costing on the second"] = f"{int((first_neg.gain_second < 0).sum())} of {len(first_neg)}"
    # 2. greedy, whole period and first half
    G = {}
    for part in ("whole", "first"):
        removed, path = greedy(B, part, wd)
        G[part] = removed
        res[f"greedy_{part}"] = {"removed": [short(k) for k in sorted(removed)], "path": [{**s_, "removed": short(s_["removed"]),
                                  "entered": [short(e) for e in s_["entered"]]} for s_ in path],
                                 "books": len(B.weights(removed)[0]),
                                 "at_20pct_on_" + part: at20(half(B.weights(removed)[1], wd, part))}
    # 3. the first half's choices judged on the second half
    loo_first = frozenset(first_neg.key)
    res["judged on the second half"] = {
        "leave-one-out on the first half (remove every strategy whose removal gains there)": {"removed": [short(k) for k in sorted(loo_first)], **compare(B, loo_first, wd)},
        "greedy on the first half": {"removed": [short(k) for k in sorted(G["first"])], **compare(B, frozenset(G["first"]), wd)},
        "greedy on the whole period (saw the second half: not a fair test)": {"removed": [short(k) for k in sorted(G["whole"])], **compare(B, frozenset(G["whole"]), wd)}}
    res["seconds"] = round(time.time() - t)
    (OUT / f"result_{v}.json").write_text(json.dumps(res, indent=1, default=str))
    print(json.dumps({k: x for k, x in res.items() if k != "judged on the second half"}, indent=1, default=str))
    for n, x in res["judged on the second half"].items():
        print(f"{v} | {n}: removed {x['removed']}; 2nd half at 20 %: rule set {x['rule set']['at_20pct']:+.1%} "
              f"(Sharpe {x['rule set']['sharpe']}), chosen {x['chosen set']['at_20pct']:+.1%} (Sharpe {x['chosen set']['sharpe']}); "
              f"beats in {x['chosen beats rule set in']} of {x['windows']} (luck {x['luck']})")
    print(loo_t.sort_values("gain_whole").assign(key=lambda t_: t_.key.map(short)).to_string(index=False))
    sys.stdout.flush()


if __name__ == "__main__":
    for v in sys.argv[1:]:
        run(v)
