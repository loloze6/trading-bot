"""portfolio_rule_judge (card: ../card.md): a portfolio rule judged honestly, walk-forward, on the years not used to
choose. At each step k (windows 1..k known), the rule builds a portfolio from what was known at the end of window k
(step 6 recomputed on each book's research record cut at that date; the boxes, the box evidence, "the same bet" and the
covariances read on the common records' windows 1..k) and that portfolio runs window k+1. The out-of-sample days of
windows 9 to 32 (2018-2026), joined, are judged at one scale (the yearly return at a 20 % worst fall), by sub-period,
and against another rule, over the rule's own tie-breaks.

  VENV_PYTHON orchestration/portfolio_rule_judge/helper/judge_rule.py --rule NAME [--rule NAME ...] [--draws N]
      [--made-before UTC] [--against NAME] [--out FILE.json]

A rule is three parts (RULES below; the words: common/distinct_bets.md; the parts: orchestration/combine/card.md):
`admit` (who is admitted: "paying" = step 6's five checks at step k; "paying_or_calmar_only" = its checks but the
Calmar; "register_paying" / "register_paying_or_calmar_only" = the register's kinds, read on the whole research record:
the in-sample reference, with the lookahead), `box` (rule 2's box exclusion: "t" = not shown to lose, t above -2;
"sign" = the return above 0 in each box), `choose` (rule 4: "brief" = brief order; "largest" = the largest set of
distinct bets, tie-break `tie`: "least_together" = the card's, "related_strength" = session 1's), `weights` ("rule5" =
1 / the most crowded box; "erc" = equal risk contribution). Step 5 confirmed on the common record is asked of every
book (its verdict is read on the whole record: not corrected here, the card says so).

Why this cannot leak: at step k every input a rule reads is read on days up to the last day of common window k (step
6 on the research record cut at that day; boxes, t, correlations, covariances on common windows 1..k); the portfolio
built at step k runs window k+1 only, whose returns are earned from closes after the decision. The inputs still read on
the whole record are named: step 5's verdict on the common record and, for the `register_*` admissions only (the
reference), the register's kind.
"""
import argparse, gzip, hashlib, json, math, os, pickle, sys, time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
from scipy.optimize import milp, LinearConstraint, Bounds, minimize
from scipy.sparse import lil_matrix
from scipy.stats import binom

HERE = Path(__file__).resolve().parent
FUNC = HERE.parent
STEPS = FUNC.parents[1]
for p in ("orchestration/combine/helper", "common", "06_profitability/helper"):
    sys.path.insert(0, str(STEPS / p))
import update as up, combine as cb, boxes as bx  # noqa: E402
from lib import coin_days  # noqa: E402
import check_profitability as C6  # noqa: E402
import yaml  # noqa: E402

CACHE = Path(os.environ.get("PORTFOLIO_RULE_JUDGE_CACHE", "/tmp/portfolio_rule_judge_cache"))
STEP6 = yaml.safe_load((STEPS / "06_profitability" / "helper" / "rule.yaml").read_text())
FIRST_STEP, LAST_STEP = 8, 31                 # built on windows 1..k, run on window k+1: out of sample windows 9 to 32
SPANS = {"2018-2026": range(9, 33), "2018-21": range(9, 19), "2022-25": range(19, 31), "2026": range(31, 33)}
FALL = up.FALL
RULES = {   # the rules the judge knows by name; a version's rules map to one of them (versions_honest)
    "today": {"admit": "paying", "box": "t", "choose": "brief", "weights": "rule5"},
    "today_sign": {"admit": "paying", "box": "sign", "choose": "brief", "weights": "rule5"},
    "today_in_sample": {"admit": "register_paying", "box": "t", "choose": "brief", "weights": "rule5"},
    "distinct_bets": {"admit": "paying_or_calmar_only", "box": "t", "choose": "largest", "tie": "least_together", "weights": "erc"},
    "distinct_bets_session1_tie": {"admit": "paying_or_calmar_only", "box": "t", "choose": "largest", "tie": "related_strength", "weights": "erc"},
    "distinct_bets_rule5": {"admit": "paying_or_calmar_only", "box": "t", "choose": "largest", "tie": "least_together", "weights": "rule5"},
    "distinct_bets_session1_tie_rule5": {"admit": "paying_or_calmar_only", "box": "t", "choose": "largest", "tie": "related_strength", "weights": "rule5"},
    "today_plus_admission": {"admit": "paying_or_calmar_only", "box": "t", "choose": "brief", "weights": "rule5"},
    "today_plus_largest": {"admit": "paying", "box": "t", "choose": "largest", "tie": "least_together", "weights": "rule5"},
    "today_plus_erc": {"admit": "paying", "box": "t", "choose": "brief", "weights": "erc"},
    "admission_and_largest": {"admit": "paying_or_calmar_only", "box": "t", "choose": "largest", "tie": "least_together", "weights": "rule5"},
}
BOOKS = json.loads((cb.REG / "books.json").read_text())
ROWS = {r["key"]: r for r in BOOKS}


def universe(made_before=None):
    """The books a rule may choose from: register books with a common record and a research record with a chart file
    (step 6 can be recomputed on it), made before `made_before` (UTC text) when given; by key."""
    return sorted(k for k, r in ROWS.items() if up.has_common_record(r)
                  and (bx.research_record(r) / "chart_bars.csv.gz").exists()
                  and (made_before is None or r.get("made_utc", "") <= made_before))


# ---- the records, read once per book (cached as pickles: CACHE/common, CACHE/research) ----
def _cached(kind, k, build):
    f = CACHE / kind / (hashlib.md5(k.encode()).hexdigest()[:16] + ".pkl")
    if f.exists():
        return pickle.load(open(f, "rb"))
    x = build(k)
    f.parent.mkdir(parents=True, exist_ok=True)
    tmp = f.with_suffix(f".{os.getpid()}.tmp"); pickle.dump(x, open(tmp, "wb")); tmp.replace(f)
    return x


def _common(k):
    """A book's common record per coin-day: window, position, the regime at the close (boxes.day_regimes), the return
    earned to this close (ret) and from it (next_ret), the previous day's regime."""
    rec = up.record_dir(ROWS[k]); b = coin_days(rec)
    if b is None:
        return None
    b["regime"] = bx.day_regimes(b, rec, bx.DATA)
    g = b.groupby(["coin", "window"])
    b["ret"] = g.value.pct_change(); b["next_ret"] = g.value.shift(-1) / b.value - 1
    b["prev_position"] = g.position.shift(1); b["prev_regime"] = g.regime.shift(1)
    b["w"] = b.window.str[1:].astype(int)
    return b[["day", "coin", "w", "position", "prev_position", "regime", "prev_regime", "ret", "next_ret"]].reset_index(drop=True)


def named_regime(k):
    try:
        return C6.idea_regime(bx.research_record(ROWS[k]))
    except Exception:
        return None


def _research(k):
    """A book's research record per coin-day: its return, holding's return (the close), the previous position and
    regime: what step 6 reads."""
    rec = bx.research_record(ROWS[k]); b = coin_days(rec)
    raw = pd.read_csv(rec / "chart_bars.csv.gz", usecols=["coin", "window", "timestamp", "close"])
    raw["day"] = pd.to_datetime(raw.timestamp, format="ISO8601", utc=True).dt.tz_localize(None).dt.normalize()
    b = b.merge(raw.groupby(["coin", "window", "day"], as_index=False).close.last(), on=["coin", "window", "day"], how="left")
    b["regime"] = bx.day_regimes(b, rec, bx.DATA) if named_regime(k) else None
    g = b.groupby(["coin", "window"])
    b["ret"] = g.value.pct_change(); b["h"] = g.close.pct_change()
    b["prev_position"] = g.position.shift(1); b["prev_regime"] = g.regime.shift(1)
    return b[["day", "coin", "window", "ret", "h", "prev_position", "prev_regime"]].dropna(subset=["ret"]).reset_index(drop=True)


_mem = {}
def common(k):
    if ("c", k) not in _mem:
        _mem[("c", k)] = _cached("common", k, _common)
    return _mem[("c", k)]


def research(k):
    if ("r", k) not in _mem:
        _mem[("r", k)] = _cached("research", k, _research)
    return _mem[("r", k)]


def build_cache(keys, workers=4):
    """Every book's common record; the research record of those that have a chart file."""
    with ProcessPoolExecutor(workers) as ex:
        list(ex.map(common, keys, chunksize=4))
        list(ex.map(research, [k for k in keys if (bx.research_record(ROWS[k]) / "chart_bars.csv.gz").exists()], chunksize=4))


# ---- the dates ----
_dw = None
def day_window(keys=None):
    """Each day's common window number (the windows of research_2016.json, the same in every common record), read on
    every register book with a common record (whatever the universe judged)."""
    global _dw
    if _dw is None:
        alls = sorted(k for k, r in ROWS.items() if up.has_common_record(r))
        parts = [common(k)[["day", "w"]].drop_duplicates("day") for k in alls if common(k) is not None]
        _dw = pd.concat(parts).drop_duplicates("day").set_index("day").w.sort_index()
    return _dw


def on(d, W, keys):
    w = day_window(keys).reindex(d.index); return d[w.isin(set(W)).to_numpy()]


# ---- step 6 at a date (its five checks, rule.yaml, on the research record cut at `cutoff`) ----
def in_named(labels, name):
    if not name:
        return np.ones(len(labels), bool)
    words = name.split()
    return np.array([isinstance(l, str) and all(w in l.split() for w in words) for l in labels])


def step6_at(k, cutoff):
    """(every check but the Calmar passed, the Calmar passed) on the research record's days up to `cutoff`, on the days
    of the idea's regime: step 6's own measures (check_profitability.sharpe, calmar_parts; rule.yaml's bars)."""
    b = research(k); b = b[b.day <= cutoff]
    b = b[in_named(b.prev_regime.to_numpy(), named_regime(k))]
    if len(b) < 30:
        return False, False
    book = {w: g.groupby("day").ret.mean() for w, g in b.groupby("window")}
    hd = {w: g.dropna(subset=["h"]).groupby("day").h.mean() for w, g in b.groupby("window")}
    order = sorted(book, key=lambda w: book[w].index.min())
    r = np.concatenate([book[w].to_numpy() for w in order]); hh = np.concatenate([hd[w].to_numpy() for w in order if len(hd[w])])
    loo = min(C6.sharpe(np.concatenate([book[x].to_numpy() for x in order if x != w] or [np.empty(0)])) for w in order) if len(order) > 1 else C6.sharpe(r)
    pos = b.prev_position.abs().to_numpy() > 1e-9; entries = int((pos & ~np.r_[False, pos[:-1]]).sum())
    others = C6.sharpe(r) > STEP6["sharpe_min"] and C6.sharpe(r) - C6.sharpe(hh) > STEP6["sharpe_vs_hold_min"] and \
        loo > STEP6["leave_one_window_out_sharpe_min"] and entries / len(b) >= STEP6["trade_frequency_min"]
    return bool(others), bool(C6.calmar_parts(r)[2] > STEP6["calmar_min"])


# ---- rule 1 (boxes) and rule 2's box evidence on windows W ----
def read_boxes(k, W):
    b = common(k)
    if b is None:
        return None
    b = b[b.w.isin(W)]; known = b[b.regime.notna()]; held = known[known.position.abs() > 1e-9]
    side = np.where(held.position > 0, "long", "short"); cells = {}
    for p, s in bx.BOXES:
        m = (held.regime.to_numpy() == p) & (side == s); x = held.next_ret[m]
        cells[(p, s)] = {"presence": m.sum() / len(held) if len(held) else 0.0, "return": x.mean() if len(x) else None, "t": bx.t_of(x)}
    return [bb for bb, v in cells.items() if v["presence"] >= bx.PLACE], cells


def boxes_and_losing(keys, W, box="t"):
    boxes, losing = {}, set()
    for k in keys:
        res = read_boxes(k, W)
        if res is None or not res[0]:
            continue
        boxes[k] = res[0]
        for bb in res[0]:
            c = res[1][bb]
            if (box == "t" and c["t"] is not None and c["t"] <= cb.LOSING_T) or (box == "sign" and (c["return"] is None or c["return"] <= 0)):
                losing.add(k); break
    return boxes, losing


# ---- rule 4's measure ("the same bet", common/distinct_bets.md) on windows W ----
class SameBet:
    def __init__(self, W):
        self.W, self.ser, self.pair = frozenset(W), {}, {}

    def series(self, k, regimes):
        key = (k, regimes)
        if key not in self.ser:
            b = common(k); b = b[b.w.isin(self.W) & b.ret.notna()]
            b = b[~b.set_index(["day", "coin"]).index.duplicated()]
            self.ser[key] = b[b.regime.isin(set(regimes))].groupby("day").ret.mean()
        return self.ser[key]

    def corr(self, a, b, regimes):
        regimes = frozenset(regimes); key = (min(a, b), max(a, b), regimes)
        if key not in self.pair:
            j = pd.concat([self.series(a, regimes), self.series(b, regimes)], axis=1, join="inner").dropna()
            self.pair[key] = (len(j), abs(j.corr().iloc[0, 1]) if len(j) > 2 else np.nan)
        return self.pair[key]

    def related(self, a, b, boxes):
        sh = set(boxes[a]) & set(boxes[b])
        if not sh:
            return False
        n, c = self.corr(a, b, {p for p, _ in sh})
        return bool(n >= cb.MIN_DAYS and c >= cb.RELATED)

    def graph(self, adm, boxes):
        """C: the correlation in size of each pair compared (a shared box, MIN_DAYS days); R: the same bet."""
        n = len(adm); C = np.zeros((n, n)); cmp_ = np.zeros((n, n), bool)
        for i in range(n):
            for j in range(i + 1, n):
                sh = set(boxes[adm[i]]) & set(boxes[adm[j]])
                if sh:
                    m, c = self.corr(adm[i], adm[j], {p for p, _ in sh})
                    if m >= cb.MIN_DAYS and c == c:
                        C[i, j] = C[j, i] = c; cmp_[i, j] = cmp_[j, i] = True
        R = cmp_ & (C >= cb.RELATED - 1e-12)
        return C, R, cmp_


# ---- rule 4: brief order, or the largest set of distinct bets ----
def brief(adm, boxes, same, order=None):
    seq = adm if order is None else order
    chosen = []
    for k in seq:
        if not any(same.related(o, k, boxes) for o in chosen):
            chosen.append(k)
    return chosen


def _independent_constraint(R, nv):
    n = len(R); edges = [(i, j) for i in range(n) for j in range(i + 1, n) if R[i, j]]
    A = lil_matrix((max(len(edges), 1), nv))
    for r, (i, j) in enumerate(edges):
        A[r, i] = 1; A[r, j] = 1
    return A, len(edges)


def largest(adm, boxes, same, tie="least_together", seed=None, time_limit=300):
    """The largest set of distinct bets (no two the same bet; an exact integer program), and among the largest the
    tie-break: "least_together" (the lowest sum of the correlations over the held pairs compared: the card's),
    "related_strength" (the lowest sum of each held book's correlations with the books it is the same bet as: session
    1's), or a random second weight (`seed`: the rule's own tie-breaks, drawn). Returns (held keys, solved to optimality)."""
    n = len(adm)
    if n == 0:
        return [], True
    C, R, cmp_ = same.graph(adm, boxes)
    A, ne = _independent_constraint(R, n)
    cons = [LinearConstraint(A.tocsr(), -np.inf, 1)] if ne else []
    if seed is not None or tie == "related_strength":
        s = np.random.default_rng(seed).random(n) if seed is not None else np.where(R, C, 0).sum(axis=1)
        eps = 1e-3 / (1 + s.max()) / n
        res = milp(-(1.0 - eps * s), constraints=cons, integrality=np.ones(n), bounds=Bounds(0, 1), options={"time_limit": time_limit})
        x = np.round(res.x).astype(int)
        return [adm[i] for i in range(n) if x[i]], bool(res.status == 0)
    res = milp(-np.ones(n), constraints=cons, integrality=np.ones(n), bounds=Bounds(0, 1), options={"time_limit": time_limit})
    size = int(round(-res.fun))
    pr = [(i, j) for i in range(n) for j in range(i + 1, n) if cmp_[i, j] and not R[i, j]]
    nv = n + len(pr)
    A2 = lil_matrix((ne + len(pr) + 1, nv))
    for r, (i, j) in enumerate((i, j) for i in range(n) for j in range(i + 1, n) if R[i, j]):
        A2[r, i] = 1; A2[r, j] = 1
    for r, (i, j) in enumerate(pr):                       # y_ij >= x_i + x_j - 1
        A2[ne + r, i] = 1; A2[ne + r, j] = 1; A2[ne + r, n + r] = -1
    A2[ne + len(pr), :n] = 1                              # exactly the largest size
    lo = np.r_[-np.inf * np.ones(ne + len(pr)), size]; hi = np.r_[np.ones(ne + len(pr)), size]
    c = np.r_[np.zeros(n), [C[i, j] for i, j in pr]] + np.r_[1e-9 * np.arange(n), np.zeros(len(pr))]   # then by key order
    res2 = milp(c, constraints=[LinearConstraint(A2.tocsr(), lo, hi)], integrality=np.r_[np.ones(n), np.zeros(len(pr))],
                bounds=Bounds(0, 1), options={"time_limit": time_limit})
    x = np.round(res2.x[:n]).astype(int)
    return [adm[i] for i in range(n) if x[i]], bool(res.status == 0 and res2.status == 0)


# ---- the weights ----
_x = {}
def alone(k):
    """A book's daily return on its own (rule 6 on it alone: the mean over its coins of the day)."""
    if k not in _x:
        _x[k] = portfolio({k: 1.0})
    return _x[k]


def erc(S):
    """Equal risk contribution on the covariance S (Spinu's convex form; Maillard, Roncalli, Teiletche 2010)."""
    n = len(S); b = np.ones(n) / n
    f = lambda y: 0.5 * y @ S @ y - b @ np.log(y)
    g = lambda y: S @ y - b / y
    r = minimize(f, np.ones(n) / np.sqrt(np.diag(S).mean()) / n, jac=g, bounds=[(1e-10, None)] * n, method="L-BFGS-B",
                 options={"maxiter": 5000, "ftol": 1e-15, "gtol": 1e-12})
    return r.x / r.x.sum()


def weights(chosen, boxes, how, W, keys):
    if not chosen:
        return {}
    if how == "rule5":
        return cb.rule5({k: boxes[k] for k in chosen})[0]
    Xm = on(pd.concat({k: alone(k) for k in chosen}, axis=1).fillna(0.0), W, keys)
    return dict(zip(chosen, erc(Xm.cov().to_numpy())))


# ---- rule 6: the portfolio's daily return ----
_ret = {}
def coin_ret(k):
    if k not in _ret:
        b = common(k); b = b[b.ret.notna()]; b = b[~b.set_index(["day", "coin"]).index.duplicated()]
        _ret[k] = b.set_index(["day", "coin"]).ret
    return _ret[k]


def portfolio(w):
    R = pd.concat([coin_ret(k).rename(k) * x for k, x in w.items() if x], axis=1)
    return R.sum(axis=1, min_count=1).dropna().groupby(level="day").mean().dropna()


# ---- one walk-forward step ----
def admitted(keys, kinds, W, box):
    boxes, losing = boxes_and_losing(keys, W, box)
    adm = [k for k in keys if k in kinds and k in boxes and cb.common_step5(ROWS[k]) == "confirmed" and k not in losing]
    return sorted(adm, key=lambda k: (ROWS[k].get("made_utc", ""), k)), boxes


def step(args):
    """Step k: for each rule and each draw of its tie-breaks, the portfolio built on windows 1..k, run on window k+1.
    Returns k, {(rule, draw): (out-of-sample daily returns, the books held)}."""
    k, keys, rules, draws = args
    W, WJ = frozenset(range(1, k + 1)), frozenset([k + 1])
    cutoff = day_window(keys)[day_window(keys) <= k].index.max()
    need6 = any(not r["admit"].startswith("register") for r in rules.values())
    s6 = {x: step6_at(x, cutoff) for x in keys} if need6 else {}
    kinds = {"paying": {x for x, (o, c) in s6.items() if o and c}, "paying_or_calmar_only": {x for x, (o, c) in s6.items() if o},
             "register_paying": {x for x in keys if ROWS[x]["kind"] == "paying"}, "register_paying_or_calmar_only": set(keys)}
    same, out = SameBet(W), {}
    for name, r in rules.items():
        adm, boxes = admitted(keys, kinds[r["admit"]], W, r.get("box", "t"))
        for d in range(draws + 1):                       # draw 0: the rule's own tie-break; 1..draws: drawn
            if r["choose"] == "brief":
                order = None if d == 0 else list(np.random.default_rng(20261218 + 1000 * k + d).permutation(adm))
                chosen, opt = brief(adm, boxes, same, order), True
            else:
                chosen, opt = largest(adm, boxes, same, r.get("tie", "least_together"), None if d == 0 else 20261218 + 1000 * k + d)
            w = weights(chosen, boxes, r["weights"], W, keys)
            out[(name, d)] = (on(portfolio(w), WJ, keys) if w else pd.Series(dtype=float), sorted(w), len(adm), opt)
    return k, out


# ---- the judge's measures ----
def at20(d):
    a = up.at_fall(d); return a["yearly"] if a else None


def scale(d):
    a = up.at_fall(d); return a["scale"] if a else None


def by_window(d, keys, k=None):
    k = scale(d) if k is None else k
    return (1 + d * k).groupby(day_window(keys).reindex(d.index).to_numpy()).prod() - 1


def figures(d, keys):
    """At one scale (the one giving a 20 % worst fall over 2018-2026): the yearly return, Sharpe and worst fall over the
    whole span and in each sub-period; also each sub-period at its own scale (session 1's tables)."""
    k = scale(d); out = {"scale": k}
    for name, Wr in SPANS.items():
        x = on(d, Wr, keys)
        if not len(x):
            continue
        y = (1 + k * x).prod() ** (365 / len(x)) - 1
        out[name] = {"yearly_at_one_scale": round(float(y), 4), "worst_fall_at_one_scale": round(up.worst_fall(k * x), 4),
                     "sharpe": round(float(cb.sharpe(x)), 3), "at_20pct_own_scale": at20(x), "days": len(x)}
    return out


def windows_won(base, d, keys):
    wa, wb = by_window(base, keys), by_window(d, keys)
    j = wa.index.intersection(wb.index); n = len(j); won = int((wb[j] > wa[j] + 1e-12).sum())
    return {"won": won, "of": n, "luck": round(float(binom.sf(won - 1, n, 0.5)), 4) if n else None}


def judge(rule_names, keys, draws=0, against=None, workers=3):
    rules = {n: RULES[n] for n in rule_names}
    t0 = time.time(); series, held, adm, opt = {}, {}, {}, {}
    with ProcessPoolExecutor(workers) as ex:
        for k, out in ex.map(step, [(k, keys, rules, draws) for k in range(FIRST_STEP, LAST_STEP + 1)]):
            for key, (s, h, a, o) in out.items():
                series.setdefault(key, []).append(s); held.setdefault(key, []).append(len(h)); adm.setdefault(key, []).append(a)
                opt.setdefault(key, []).append(o)
                if key[1] == 0:
                    held.setdefault(("names", key[0]), {})[k] = h
    S = {key: pd.concat(v).sort_index() for key, v in series.items()}
    res = {"universe": len(keys), "steps": f"{FIRST_STEP}-{LAST_STEP}", "draws": draws, "seconds": round(time.time() - t0),
           "rules": {}}
    for n in rule_names:
        d = S[(n, 0)]
        r = {"parts": rules[n], "held_mean": round(float(np.mean(held[(n, 0)])), 1), "admitted_mean": round(float(np.mean(adm[(n, 0)])), 1),
             "all_solved_to_optimality": all(all(opt[(n, i)]) for i in range(draws + 1)), "figures": figures(d, keys),
             "held_by_step": held[("names", n)]}
        if draws:
            vals = [at20(S[(n, i)]) for i in range(1, draws + 1)]
            r["draws_at_20pct_2018_2026"] = {"10/50/90": [round(float(np.percentile(vals, q)), 4) for q in (10, 50, 90)],
                                            "own tie-break's percentile": round(float(np.mean([v < at20(d) for v in vals])), 2)}
        res["rules"][n] = r
    if against:
        for n in rule_names:
            if n == against:
                continue
            c = {"windows_won_2018_2026": windows_won(S[(against, 0)], S[(n, 0)], keys)}
            for span in ("2018-21", "2022-25", "2026"):
                ba, bb = on(S[(against, 0)], SPANS[span], keys), on(S[(n, 0)], SPANS[span], keys)
                ka, kb = scale(S[(against, 0)]), scale(S[(n, 0)])
                wa, wb = by_window(ba, keys, ka), by_window(bb, keys, kb); j = wa.index.intersection(wb.index)
                won = int((wb[j] > wa[j] + 1e-12).sum()); c[f"windows_won_{span}"] = {"won": won, "of": len(j), "luck": round(float(binom.sf(won - 1, len(j), 0.5)), 4)}
            if draws:
                pa = [at20(S[(against, i)]) for i in range(1, draws + 1)]; pb = [at20(S[(n, i)]) for i in range(1, draws + 1)]
                c["draws_above, paired"] = f"{sum(b > a for a, b in zip(pa, pb))} of {draws}"
                c["own above the other's 90th percentile"] = bool(at20(S[(n, 0)]) > np.percentile(pa, 90))
            res["rules"][n]["against " + against] = c
    return res, S


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--rule", action="append", required=True, choices=sorted(RULES))
    a.add_argument("--draws", type=int, default=0, help="random tie-breaks (orders for brief order) per rule, paired by draw")
    a.add_argument("--made-before", default=None, help="only books made before this UTC time (a version's era)")
    a.add_argument("--against", default=None, help="the rule the others are compared with, window by window")
    a.add_argument("--out", default=None)
    a.add_argument("--workers", type=int, default=3)
    args = a.parse_args()
    keys = universe(args.made_before)
    build_cache(sorted(k for k, r in ROWS.items() if up.has_common_record(r)), args.workers + 1)
    res, S = judge(args.rule, keys, args.draws, args.against, args.workers)
    res["made_before"] = args.made_before
    txt = json.dumps(res, indent=1, default=str)
    if args.out:
        Path(args.out).write_text(txt + "\n")
        pd.DataFrame({n: S[(n, 0)] for n in args.rule}).to_csv(Path(args.out).with_suffix(".daily.csv.gz"))
    for n, r in res["rules"].items():
        f = r["figures"]
        print(f"{n}: held {r['held_mean']}; 2018-2026 at a 20 % fall {f['2018-2026']['at_20pct_own_scale']:+.1%} (Sharpe "
              f"{f['2018-2026']['sharpe']}); at one scale 2018-21 {f['2018-21']['yearly_at_one_scale']:+.1%}, 2022-25 "
              f"{f['2022-25']['yearly_at_one_scale']:+.1%}, 2026 {f['2026']['yearly_at_one_scale']:+.1%}")


if __name__ == "__main__":
    sys.path.insert(0, str(STEPS / "common"))
    import pinned
    pinned.ensure()
    main()
