"""The regime replay's reading (runs/REGIME_REPLAY_RUN.md): per regime, the ideas that pay before (old rule, calendar),
on 2026-11-29 (new regime, calendar: after/) and now (new regime, step 6 on the days of the regime: replay/)."""
import json, collections, statistics as st
from pathlib import Path
HERE = Path(__file__).resolve().parent
now = {f.stem: json.loads(f.read_text()) for f in sorted((HERE / "replay").glob("*.json"))}
night = {f.stem: json.loads(f.read_text()) for f in sorted((HERE / "after").glob("*.json"))}
keys = sorted(set(now) & set(night))
print(f"{len(now)} ideas replayed; {len(keys)} also in the night of 2026-11-29")
pay = lambda s: s["step6"] == "profitable enough"


def val(s, name):
    return next((m["value"] for m in s.get("measures") or [] if m["measure"] == name), None)


rows = []
for k in keys:
    n, a = now[k], night[k]
    rows.append({"key": n["key"], "regime": " ".join(x for x in (n["trend"], n["swing"]) if x), "trend": n["trend"], "swing": n["swing"],
                 "before": pay(n["before"]), "night": pay(a["after"]), "now": pay(n["after"]),
                 "sharpe": (val(n["before"], "sharpe_min"), val(a["after"], "sharpe_min"), val(n["after"], "sharpe_min")),
                 "calmar": (val(n["before"], "calmar_min"), val(a["after"], "calmar_min"), val(n["after"], "calmar_min")),
                 "fails": [m["measure"] for m in n["after"].get("measures") or [] if not m["passed"]],
                 "share": (n.get("step6_result") or {}).get("informative", {}).get("share_of_days_of_the_regime"),
                 "periods": (n.get("step6_result") or {}).get("informative", {}).get("regime_periods")})


def med(xs):
    xs = [x for x in xs if isinstance(x, (int, float))]
    return st.median(xs) if xs else float("nan")


print("\n| Ideas naming | Ideas | Paid before | Night of 11-29 (calendar) | Now (days of the regime) | of which also before | new | Median Sharpe before / night / now | Median Calmar | Days of the regime |")
print("|---|---|---|---|---|---|---|---|---|---|")
groups = [("all", rows)] + [(g, [r for r in rows if r["regime"] == g]) for g in sorted({r["regime"] for r in rows})] + \
    [("falling (all kinds)", [r for r in rows if r["trend"] == "falling"]), ("choppy (all kinds)", [r for r in rows if r["trend"] == "choppy"]),
     ("rising (all kinds)", [r for r in rows if r["trend"] == "rising"]), ("a trend alone", [r for r in rows if not r["swing"]]),
     ("an agitation (alone or with a trend)", [r for r in rows if r["swing"]])]
for name, sel in groups:
    if not sel:
        continue
    print(f"| {name} | {len(sel)} | {sum(r['before'] for r in sel)} | {sum(r['night'] for r in sel)} | {sum(r['now'] for r in sel)} | {sum(r['now'] and r['before'] for r in sel)} | {sum(r['now'] and not r['before'] for r in sel)} | "
          + " / ".join(f"{med(r['sharpe'][i] for r in sel):.2f}" for i in range(3)) + " | " + " / ".join(f"{med(r['calmar'][i] for r in sel):.2f}" for i in range(3))
          + f" | {100 * med(r['share'] for r in sel):.0f} % |")
print("\nWhich checks fail now (ideas failing each; an idea can fail several):", dict(collections.Counter(f for r in rows for f in r["fails"])))
only = collections.Counter(tuple(r["fails"]) for r in rows if not r["now"])
print("The most frequent sets of failed checks:", only.most_common(6))
lost = [r for r in rows if r["before"] and not r["now"]]
print(f"\nPaid before and not now: {len(lost)}; fail:", dict(collections.Counter(f for r in lost for f in r["fails"])))
sig = collections.Counter((round(r["sharpe"][2], 3), round(r["calmar"][2], 3)) for r in rows if r["now"] and r["sharpe"][2] is not None)
print(f"\nPaying now: {sum(r['now'] for r in rows)} ideas, {len(sig)} distinct books by (Sharpe, Calmar) to the third decimal")
print("\n== the ideas that pay now")
for r in sorted(rows, key=lambda r: (r["regime"], r["key"])):
    if r["now"]:
        print(f"  [{r['regime']}] {r['key']}: Sharpe {r['sharpe'][0]:.2f} / {r['sharpe'][1]:.2f} / {r['sharpe'][2]:.2f}; Calmar {r['calmar'][0]:.2f} / {r['calmar'][1]:.2f} / {r['calmar'][2]:.2f}; {'paid before' if r['before'] else 'NEW'}; days of the regime {100 * (r['share'] or 0):.0f} %, {r['periods']} periods")
