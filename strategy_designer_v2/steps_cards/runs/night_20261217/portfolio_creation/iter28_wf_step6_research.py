"""Iteration 28: step 6's five checks recomputed on each book's RESEARCH record cut at the last day of common window k,
the kinds at step k (paying_k, A2_k), and today's rules / C2 on them, against the register's kinds, on the 197 books
whose research record has a chart file.

  /home/user/venv/bin/python runs/night_20261217/portfolio_creation/iter28_wf_step6_research.py

Why this cannot leak: at step k, step 6 reads the research record's days up to the last day of common window k only;
the boxes, box t, correlations and sets read common windows 1..k; the weights run on window k+1 only; step 5's answer
on the common record is the one whole-record verdict left (and, in the two reference portfolios, the register's kind).
"""
import json, pickle, hashlib, os, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import binom
sys.path.insert(0, str(Path(__file__).resolve().parent))
import frame as F  # noqa: E402
import iter7_pool as I7, iter12_min_degree as I12, iter27_wf_step6 as I27  # noqa: E402
import combine as cb, boxes as bx  # noqa: E402
from lib import coin_days  # noqa: E402

RCACHE = Path(os.environ.get("PC_RCACHE", "/tmp/claude-0/s/127807144334/scratchpad/pc_rcache"))
UNIVERSE = [k for k in I27.ALL if (bx.research_record(F.ROWS[k]) / "chart_bars.csv.gz").exists()]


def rframe(k):
    f = RCACHE / (hashlib.md5(k.encode()).hexdigest()[:16] + ".pkl")
    if f.exists():
        return pickle.load(open(f, "rb"))
    rec = bx.research_record(F.ROWS[k]); b = coin_days(rec)
    raw = pd.read_csv(rec / "chart_bars.csv.gz", usecols=["coin", "window", "timestamp", "close"])
    raw["day"] = pd.to_datetime(raw.timestamp, format="ISO8601", utc=True).dt.tz_localize(None).dt.normalize()
    b = b.merge(raw.groupby(["coin", "window", "day"], as_index=False).close.last(), on=["coin", "window", "day"], how="left")
    b["regime"] = bx.day_regimes(b, rec, bx.DATA) if I27.named_regime(k) else None
    g = b.groupby(["coin", "window"])
    b["ret"] = g.value.pct_change(); b["h"] = g.close.pct_change()
    b["prev_position"] = g.position.shift(1); b["prev_regime"] = g.regime.shift(1)
    out = b[["day", "coin", "window", "ret", "h", "prev_position", "prev_regime"]].dropna(subset=["ret"]).reset_index(drop=True)
    RCACHE.mkdir(parents=True, exist_ok=True); pickle.dump(out, open(f, "wb")); return out


def step6_cut(k, cutoff):
    b = rframe(k); b = b[b.day <= cutoff]
    b = b[I27.in_named(b.prev_regime.to_numpy(), I27.named_regime(k))]
    if len(b) < 30:
        return False, False
    book = {w: g.groupby("day").ret.mean() for w, g in b.groupby("window")}
    hd = {w: g.dropna(subset=["h"]).groupby("day").h.mean() for w, g in b.groupby("window")}
    order = sorted(book, key=lambda w: book[w].index.min())
    r = np.concatenate([book[w].to_numpy() for w in order]); hh = np.concatenate([hd[w].to_numpy() for w in order if len(hd[w])])
    loo = min(I27.C6.sharpe(np.concatenate([book[x].to_numpy() for x in order if x != w] or [np.empty(0)])) for w in order) if len(order) > 1 else I27.C6.sharpe(r)
    pos = b.prev_position.abs().to_numpy() > 1e-9; entries = int((pos & ~np.r_[False, pos[:-1]]).sum())
    R6 = I27.RULE
    others = I27.C6.sharpe(r) > R6["sharpe_min"] and I27.C6.sharpe(r) - I27.C6.sharpe(hh) > R6["sharpe_vs_hold_min"] and \
        loo > R6["leave_one_window_out_sharpe_min"] and entries / len(b) >= R6["trade_frequency_min"]
    return bool(others), bool(I27.C6.calmar_parts(r)[2] > R6["calmar_min"])


def step(k):
    F.clear(); WE, WJ = frozenset(range(1, k + 1)), frozenset([k + 1])
    dw = F.day_window(); cutoff = dw[dw <= k].index.max()
    s6 = {x: step6_cut(x, cutoff) for x in UNIVERSE}
    pay_k = {x for x, (o, c) in s6.items() if o and c}; wide_k = {x for x, (o, c) in s6.items() if o}
    pay_r = {x for x in UNIVERSE if F.ROWS[x]["kind"] == "paying"}; wide_r = set(UNIVERSE)
    out, n = {}, {"paying_k": len(pay_k), "A2_k": len(wide_k - pay_k), "paying_k also register-paying": len(pay_k & pay_r)}
    for name, kinds, how in (("today, register kinds", pay_r, "brief"), ("C2, register kinds", wide_r, "largest"),
                             ("today, kinds at step k", pay_k, "brief"), ("C2, kinds at step k", wide_k, "largest")):
        adm, boxes = I27.admitted(UNIVERSE, WE, kinds)
        w = (I12.build(adm, boxes, WE) if how == "brief" else I27.largest(adm, boxes, WE)) if adm else {}
        out[name] = I7.on(F.portfolio(w), WJ) if w else None; n[name + " held"] = len(w)
    return k, out, n


if __name__ == "__main__":
    print("universe", len(UNIVERSE), flush=True)
    with ProcessPoolExecutor(3) as ex:
        list(ex.map(rframe, UNIVERSE, chunksize=4))
    print("research frames built", flush=True)
    S, N = {}, {}
    with ProcessPoolExecutor(3) as ex:
        for k, out, n in ex.map(step, range(8, 32)):
            print(k, n, flush=True)
            for key, s in out.items():
                if s is not None:
                    S.setdefault(key, []).append(s)
            for key, v in n.items():
                N.setdefault(key, []).append(v)
    S = {key: pd.concat(v).sort_index() for key, v in S.items()}
    res = {"universe": len(UNIVERSE), "means": {key: round(float(np.mean(v)), 1) for key, v in N.items()}}
    for p, Wp in {"9-32": frozenset(range(9, 33)), "9-18": frozenset(range(9, 19)), "19-32": frozenset(range(19, 33))}.items():
        r = {}
        for key, s in S.items():
            d = I7.on(s, Wp); r[key] = {"at20": I7.at20(d), "sharpe": round(cb.sharpe(d), 3)}
        for c2, t in (("C2, register kinds", "today, register kinds"), ("C2, kinds at step k", "today, kinds at step k")):
            won, nw = I7.windows_won(I7.on(S[t], Wp), I7.on(S[c2], Wp), Wp)
            r[c2]["won vs " + t] = f"{won} of {nw}"; r[c2]["luck"] = round(float(binom.sf(won - 1, nw, 0.5)), 3)
        res[p] = r
    print(json.dumps(res, indent=1)); (Path(__file__).resolve().parent / "iter28_wf_step6_research.json").write_text(json.dumps(res, indent=1))
