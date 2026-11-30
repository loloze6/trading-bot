"""The regime retest's reading (runs/REGIME_RETEST_RUN.md): before against after, from the files in after/.
Step 6 first (computed from the record alone). Step 5 apart: the stored criterion often carries the old rule.
The "before" of step 5 is read by today's "no effect" rule (common/verdicts.md, in code since 2026-11-27) applied to
the stored result, so that a night run before that date is not counted as a change."""
import json, collections, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[2]
sys.path.insert(0, str(STEPS / "05_verification" / "helper"))
sys.path.insert(0, str(STEPS / "common"))
import make_verdict as mv  # noqa: E402

rows = [json.loads(f.read_text()) for f in sorted((HERE / "after").glob("*.json"))]
order = json.loads((HERE / "order.json").read_text())
daily = [r for r in order if r["key"].endswith("_1d")]
OLD_RULE = re.compile(r"profile|60[- ]?(bar|day)|shift\(60\)|pct_change\(60\)|\b60\b|percentile|rank", re.I)


def before5(r):
    """The stored verdict, read by today's no-effect rule."""
    run, rid = r["key"].split("/", 1)
    v = json.loads((STEPS / "05_verification" / run / "verdicts" / rid / "result.json").read_text())
    if v.get("status") in ("inconclusive", "rejected"):
        plan = (STEPS / "03_test_plan" / run / "plans" / f"{rid}.md").read_text()
        e = mv.effect_check(v, plan)
        if e and e["no_effect"]:
            return "no effect"
    return v.get("status")


def carries_old_rule(r):
    run, rid = r["key"].split("/", 1)
    return bool(OLD_RULE.search((STEPS / "05_verification" / run / "verdicts" / rid / "measure.py").read_text()))


def val(s, name):
    return next((m["value"] for m in s.get("measures") or [] if m["measure"] == name), None)


for r in rows:
    r["b5"], r["old_rule"] = before5(r), carries_old_rule(r)
    r["regime"] = " ".join(x for x in (r["trend"], r["swing"]) if x)
pay = lambda s: s["step6"] == "profitable enough"
print(f"{len(rows)} ideas reread of {len(daily)} daily ideas ({len(order)} named a regime; {len(order) - len(daily)} on 4-hour bars left out)")
same_thr = sum(1 for r in rows if {(m["measure"], m["threshold"]) for m in r["before"].get("measures") or []} ==
               {(m["measure"], m["threshold"]) for m in r["after"].get("measures") or []})
print(f"step 6's checks and thresholds the same before and after: {same_thr} of {len(rows)}")
cw = sum(r["after"]["coin_windows"] for r in rows) / sum(r["before"]["coin_windows"] for r in rows)
print(f"coin-windows run, after / before: {100 * cw:.0f} %")


def med(xs):
    xs = sorted(x for x in xs if isinstance(x, (int, float)))
    return xs[len(xs) // 2] if xs else float("nan")


print("\n== STEP 6: does the book pay (valid under both rules)")
print(f"{'ideas naming':22} {'n':>4} {'pay before':>10} {'pay after':>9} {'kept':>5} {'lost':>5} {'new':>4} | median Sharpe before, after | median mean daily return in position (bps) before, after")
groups = [("all", rows)] + [(g, [r for r in rows if r["trend"] == g]) for g in ("falling", "choppy", "rising")] + \
    [("no trend (agitation)", [r for r in rows if not r["trend"]]), ("a trend alone", [r for r in rows if not r["swing"]]),
     ("an agitation", [r for r in rows if r["swing"]])] + \
    [(g, [r for r in rows if r["regime"] == g]) for g in sorted({r["regime"] for r in rows})]
for name, sel in groups:
    if not sel:
        continue
    b, a = [pay(r["before"]) for r in sel], [pay(r["after"]) for r in sel]
    print(f"{name:22} {len(sel):4d} {sum(b):10d} {sum(a):9d} {sum(x and y for x, y in zip(b, a)):5d} {sum(x and not y for x, y in zip(b, a)):5d} {sum(y and not x for x, y in zip(b, a)):4d} | "
          f"{med(val(r['before'], 'sharpe_min') for r in sel):6.2f} {med(val(r['after'], 'sharpe_min') for r in sel):6.2f} | "
          f"{1e4 * med(val(r['before'], 'avg_daily_return_min') for r in sel):6.1f} {1e4 * med(val(r['after'], 'avg_daily_return_min') for r in sel):6.1f}")
better = sum(1 for r in rows if isinstance(val(r["after"], "sharpe_min"), (int, float)) and isinstance(val(r["before"], "sharpe_min"), (int, float))
             and val(r["after"], "sharpe_min") > val(r["before"], "sharpe_min"))
print(f"ideas whose Sharpe is higher after: {better} of {len(rows)}")

print("\n== STEP 5: is the idea real (the stored criterion; before read by today's no-effect rule)")
for name, sel in (("criteria that do NOT carry the old rule", [r for r in rows if not r["old_rule"]]),
                  ("criteria that carry the old rule (not valid: shown, not counted)", [r for r in rows if r["old_rule"]])):
    b, a = collections.Counter(r["b5"] for r in sel), collections.Counter(r["after"]["step5"] for r in sel)
    print(f"{name}: {len(sel)} ideas")
    for k in sorted(set(b) | set(a), key=str):
        print(f"   {str(k):16} before {b[k]:4d}   after {a[k]:4d}")

print("\n== the books that pay after")
for r in sorted(rows, key=lambda r: (not pay(r["before"]), r["key"])):
    if pay(r["after"]):
        print(f"  {'kept' if pay(r['before']) else 'NEW '} {r['key']} [{r['regime']}] Sharpe {val(r['before'], 'sharpe_min'):.2f} -> {val(r['after'], 'sharpe_min'):.2f}; step 5 before {r['b5']}, after {r['after']['step5']}{' (old-rule criterion)' if r['old_rule'] else ''}")
print("\n== the books that paid before and no longer do")
for r in rows:
    if pay(r["before"]) and not pay(r["after"]):
        print(f"  LOST {r['key']} [{r['regime']}] Sharpe {val(r['before'], 'sharpe_min'):.2f} -> {val(r['after'], 'sharpe_min'):.2f}")
