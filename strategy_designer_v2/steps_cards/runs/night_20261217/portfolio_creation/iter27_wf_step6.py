"""Iteration 27: step 6's five checks recomputed at every walk-forward step on the common record, windows 1..k (no
lookahead in the admission's kind), and the four portfolios: P_k / W_k pools, brief order / largest independent set.

  /home/user/venv/bin/python runs/night_20261217/portfolio_creation/iter27_wf_step6.py

Why this cannot leak: at step k, step 6's checks, the boxes, the box t, the correlations and the sets are read on
windows 1..k of the common records; the weights run on window k+1 only. Step 5's answer on the common record is the one
whole-record verdict left. Holding: each coin's close-to-close return from its daily data file on the same coin-days.
"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import binom
sys.path.insert(0, str(Path(__file__).resolve().parent))
import frame as F  # noqa: E402
import iter3_one_bet as I3, iter6_rules_both_ways as I6, iter7_pool as I7, iter12_min_degree as I12, mis as M  # noqa: E402
import combine as cb, boxes as bx  # noqa: E402
import regime as RG  # noqa: E402
sys.path.insert(0, str(F.STEPS / "06_profitability" / "helper"))
import check_profitability as C6  # noqa: E402
import yaml  # noqa: E402

RULE = yaml.safe_load((F.STEPS / "06_profitability" / "helper" / "rule.yaml").read_text())
ALL = F.pool(("paying", "confirmed"))
_hold, _reg = {}, {}


def hold(coin):
    if coin not in _hold:
        _hold[coin] = F.up.close_to_close(coin)
    return _hold[coin]


def named_regime(k):
    if k not in _reg:
        try:
            _reg[k] = C6.idea_regime(bx.research_record(F.ROWS[k]))
        except Exception:
            _reg[k] = None
    return _reg[k]


def in_named(labels, name):
    if not name:
        return np.ones(len(labels), bool)
    words = name.split()
    return np.array([isinstance(l, str) and all(w in l.split() for w in words) for l in labels])


def step6_k(k, W):
    """(passed checks without Calmar, Calmar passed) on the common record, windows W."""
    b = F.frame(k)
    b = b[b.w.isin(W) & b.ret.notna()]
    b = b[in_named(b.prev_regime.to_numpy(), named_regime(k))]
    if len(b) < 30:
        return False, False
    h = np.array([hold(c).get(d, np.nan) for c, d in zip(b.coin, b.day)])
    b = b.assign(h=h)
    book, hd = {}, {}
    for w, g in b.groupby("w"):
        book[w] = g.groupby("day").ret.mean(); hd[w] = g.dropna(subset=["h"]).groupby("day").h.mean()
    hd = {w: s for w, s in hd.items() if len(s)}
    if not hd:
        return False, False
    r = np.concatenate([book[w].to_numpy() for w in sorted(book)]); hh = np.concatenate([hd[w].to_numpy() for w in sorted(hd)])
    loo = min(C6.sharpe(np.concatenate([book[x].to_numpy() for x in sorted(book) if x != w] or [np.empty(0)])) for w in book) if len(book) > 1 else C6.sharpe(r)
    pos = b.prev_position.abs().to_numpy() > 1e-9
    entries = int((pos & ~np.r_[False, pos[:-1]]).sum())
    days = len(b)
    others = C6.sharpe(r) > RULE["sharpe_min"] and C6.sharpe(r) - C6.sharpe(hh) > RULE["sharpe_vs_hold_min"] and \
        loo > RULE["leave_one_window_out_sharpe_min"] and entries / days >= RULE["trade_frequency_min"]
    return bool(others), bool(C6.calmar_parts(r)[2] > RULE["calmar_min"])


def admitted(keys, WE, kinds):
    boxes, losing = F.boxes_and_losing(keys, WE)
    adm = [k for k in keys if k in kinds and k in boxes and F.step5(k) == "confirmed" and k not in losing]
    return sorted(adm, key=lambda k: (F.ROWS[k].get("made_utc", ""), k)), boxes


def largest(adm, boxes, WE):
    D = I3.distance(adm, boxes, WE); R = D <= 1 - cb.RELATED + 1e-12; np.fill_diagonal(R, False); st = np.where(R, 1 - D, 0).sum(axis=1)
    return cb.rule5({x: boxes[x] for x in [adm[i] for i in M.largest_independent_set(R, st)[0]]})[0]


def step(k):
    F.clear(); WE, WJ = frozenset(range(1, k + 1)), frozenset([k + 1])
    s6 = {x: step6_k(x, WE) for x in ALL}
    P = {x for x, (o, c) in s6.items() if o and c}; Wd = {x for x, (o, c) in s6.items() if o}
    out, n = {}, {}
    for pname, kinds in (("P_k", P), ("W_k", Wd)):
        adm, boxes = admitted(ALL, WE, kinds)
        wb = I12.build(adm, boxes, WE); wl = largest(adm, boxes, WE)
        out[(pname, "brief")] = I7.on(F.portfolio(wb), WJ); out[(pname, "largest")] = I7.on(F.portfolio(wl), WJ)
        n[(pname, "brief")] = len(wb); n[(pname, "largest")] = len(wl); n[(pname, "admitted")] = len(adm)
    n["P_k register-paying overlap"] = len(P & set(F.pool(("paying",)))); n["P_k size"] = len(P); n["W_k size"] = len(Wd)
    return k, out, n


if __name__ == "__main__":
    S, N = {}, {}
    with ProcessPoolExecutor(3) as ex:
        for k, out, n in ex.map(step, range(8, 32)):
            print(k, {str(a): b for a, b in n.items()}, flush=True)
            for key, s in out.items():
                S.setdefault(key, []).append(s)
            for key, v in n.items():
                N.setdefault(str(key), []).append(v)
    S = {key: pd.concat(v).sort_index() for key, v in S.items()}; base = ("P_k", "brief")
    res = {"means": {key: round(float(np.mean(v)), 1) for key, v in N.items()}}
    for p, Wp in {"9-32": frozenset(range(9, 33)), "9-18": frozenset(range(9, 19)), "19-32": frozenset(range(19, 33))}.items():
        r = {}
        for key, s in S.items():
            d = I7.on(s, Wp); r[" + ".join(key)] = {"at20": I7.at20(d), "sharpe": round(cb.sharpe(d), 3)}
            if key != base:
                won, nw = I7.windows_won(I7.on(S[base], Wp), d, Wp); r[" + ".join(key)].update({"won vs P_k + brief": f"{won} of {nw}", "luck": round(float(binom.sf(won - 1, nw, 0.5)), 3)})
        res[p] = r
    print(json.dumps(res, indent=1)); (Path(__file__).resolve().parent / "iter27_wf_step6.json").write_text(json.dumps(res, indent=1))
