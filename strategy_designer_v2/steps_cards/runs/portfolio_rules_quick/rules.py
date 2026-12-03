"""Quick calculation (operator, 2026-12-01): one generation of candidates (the 97 naming no market + the 25 new-regime
books), rule 3 dropped, rule 4's correlation on the coin-days of the shared boxes' regimes, bar at 0.5 / 0.6 / 0.7 / 0.8.
Nothing published. Reads finished records only."""
import json, sys, itertools
from pathlib import Path
import pandas as pd, numpy as np
STEPS = Path("/root/rf3/strategy_designer_v2/steps_cards")
for p in ("orchestration/combine/helper", "orchestration/portfolio_analysis/helper", "orchestration/ideas_similarities_check/helper"):
    sys.path.insert(0, str(STEPS / p))
import update as up, combine as cb, boxes as bx
import analyse_portfolio as A
from ideas_similarities_check import book_side
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
books = json.loads((cb.REG / "books.json").read_text()); rows = {r["key"]: r for r in books}
base = up.candidates(books)
ORD = {o["key"].replace("/", "__") for o in json.load(open("/home/user/trading-bot/strategy_designer_v2/steps_cards/topics/57_review/regime_retest/order.json"))}
nomarket = [k for k in base if k not in ORD]
new = []
for f in sorted((STEPS / "orchestration/common_record").glob("replay_*/*.json")):
    r = json.loads(f.read_text()); run, rid = f.parent.name, f.stem; key = f"{run}__{rid}"
    rows[key] = {"key": key, "run": run, "id": rid, "bar": rid.rsplit("_", 1)[1], "kind": "paying",
                 "side": book_side(STEPS / "04_backtest" / run / "backtests" / rid), "made_utc": r.get("made_utc", ""),
                 "common_step5": r["step5"]["status"], "common_step6": r["step6"]["status"]}
    if up.has_common_record(rows[key]): new.append(key)
keys = sorted(nomarket + new)
c = up.cells(rows, keys)
known = c[c.regime.notna()]
boxes = known[known.in_boxes].groupby("key").apply(lambda g: list(zip(g.regime, g.box_side)), include_groups=False).to_dict()
ret = known.groupby("key").return_in_boxes.first().to_dict()
adm = [k for k in keys if k in boxes and (ret.get(k) or 0) > 0]
print("candidates", len(keys), "admitted by rule 2", len(adm), flush=True)
frames = {}
def frame(k):
    if k not in frames:
        rec = up.record_dir(rows[k]); b = bx.coin_days(rec)
        b["regime"] = bx.day_regimes(b, rec)
        b["ret"] = b.groupby(["coin", "window"]).value.pct_change()
        b = b.dropna(subset=["ret"]); b = b[~b.set_index(["day", "coin"]).index.duplicated()]
        frames[k] = b.set_index(["day", "coin"])[["ret", "regime"]]
    return frames[k]
def corr(a, b, shared=True):
    fa, fb = frame(a), frame(b)
    if shared:
        regs = {p for p, s in set(boxes[a]) & set(boxes[b])}
        fa, fb = fa[fa.regime.isin(regs)], fb[fb.regime.isin(regs)]
    j = pd.concat([fa.ret.groupby(level="day").mean(), fb.ret.groupby(level="day").mean()], axis=1, join="inner").dropna()
    return len(j), (abs(j.corr().iloc[0, 1]) if len(j) > 2 else np.nan)
order = sorted(adm, key=lambda k: rows[k].get("made_utc", ""))
pairs = {}
for a, b in itertools.combinations(order, 2):
    if set(boxes[a]) & set(boxes[b]):
        pairs[(a, b)] = (corr(a, b, True), corr(a, b, False))
P = pd.DataFrame([{"a": a, "b": b, "days_shared": v[0][0], "corr_shared": v[0][1], "days_all": v[1][0], "corr_all": v[1][1]} for (a, b), v in pairs.items()])
P.to_csv(out / "pairs.csv", index=False)
ok = P[P.days_shared >= cb.MIN_DAYS]
print("pairs sharing a box", len(P), "; with a year of shared-box days", len(ok))
for q in (0.5, 0.6, 0.7, 0.8, 0.9):
    print(f"  pairs at or above {q}: shared-box days {int((ok.corr_shared >= q).sum())}; all days {int((P[P.days_all >= cb.MIN_DAYS].corr_all >= q).sum())}")
print("  quantiles of corr on shared-box days", ok.corr_shared.quantile([.5, .75, .9, .95, .99]).round(2).to_dict(), flush=True)
def choose(thr, shared, family):
    kept = adm
    if family:
        fam = {}
        for k in sorted(adm, key=lambda k: (cb.generations(rows[k]), rows[k].get("made_utc", ""))): fam.setdefault(cb.family(rows[k]), k)
        kept = [k for k in adm if k in set(fam.values())]
    chosen = []
    for k in [k for k in order if k in kept]:
        def rel(o):
            key = (o, k) if (o, k) in pairs else (k, o)
            if key not in pairs: return False
            n, x = pairs[key][0 if shared else 1]
            return n >= cb.MIN_DAYS and x >= thr
        if not any(rel(o) for o in chosen): chosen.append(k)
    crowd = {}
    for k in chosen:
        for b in boxes[k]: crowd[b] = crowd.get(b, 0) + 1
    return {k: 1 / max(crowd[b] for b in boxes[k]) for k in chosen}, crowd
res = {}
for name, thr, shared, family in (("today's rules", .5, False, True), ("no rule 3, rule 4 all days 0.5", .5, False, False),
        ("no rule 3, shared days 0.5", .5, True, False), ("no rule 3, shared days 0.6", .6, True, False),
        ("no rule 3, shared days 0.7", .7, True, False), ("no rule 3, shared days 0.8", .8, True, False)):
    w, crowd = choose(thr, shared, family)
    m = up.measure(w, rows)["this version"]
    p = {"version": name, "books": [{"key": k, "weight": x} for k, x in w.items()], "candidates": keys}
    A.version = lambda v, steps=STEPS, p=p: (p, rows, {b["key"]: b["weight"] for b in p["books"]})
    A.FUNC = out
    a = A.analyse(name, out_dir=out / name.replace(" ", "_").replace("'", "").replace(",", "").replace(".", ""))
    weak = [(x["window"], round(x["return"] * 100, 1)) for x in a["periods"] if x["weak"]]
    res[name] = {"books": w, "new": sum(k in new for k in w), "weights_sum": sum(w.values()), "max_weight": max(w.values()),
                 "measures": {k: (float(v) if not isinstance(v, (dict, list, str)) else v) for k, v in m.items()}, "weak": weak,
                 "direction": [a["direction"]["regime"], a["direction"]["side"]], "crowd": {f"{p} {s}": n for (p, s), n in crowd.items()}}
    print(f"{name}: kept {len(w)} ({res[name]['new']} new), weights {sum(w.values()):.2f} (max {max(w.values()):.2f}); Sharpe {m['sharpe']:.2f}, yearly {m['yearly']:+.1%}, fall {m['worst_fall']:.1%}, Calmar {m['calmar']:.2f}, at 20% {m['at_worst_fall_20pct']['yearly']:+.1%}; weak {weak}; direction {res[name]['direction']}", flush=True)
(out / "rules.json").write_text(json.dumps(res, indent=1, default=str))
