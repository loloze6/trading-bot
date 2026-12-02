"""Dry check before the final test: dates only. For each v8 strategy x coin, the windows the workflow's own count
keeps (common_record.coin_windows with coins.plan_warmup at the plan's bar), the reasons for those left out, and, for
1h/4h plans, the windows whose bar-size file does not cover the window (dates of that file only)."""
import json, sys, datetime as dt, csv
from pathlib import Path
STEPS = Path("/home/user/trading-bot/strategy_designer_v2/steps_cards")
sys.path.insert(0, str(STEPS / "common")); sys.path.insert(0, str(STEPS / "orchestration/combine/helper"))
sys.path.insert(0, str(STEPS / "orchestration/common_record/helper"))
import coins, final_test as ft, combine as cb, common_record as cr
py = sys.argv[1]; out = Path(sys.argv[2])
print("refusal(v8):", repr(ft.refusal("v8")))
port = json.loads((cb.FUNC / "portfolios/v8/portfolio.json").read_text())
rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
windows = json.loads(coins.WINDOWS.read_text())
groups = {"final": list(coins.FINAL), "portfolio": coins.portfolio_group()}
_bars = {}
def bar_days(c, bar):
    """The UTC days with at least one row in the coin's bar-size file (dates only), or None when there is no file."""
    p = coins.DATA / f"kraken_{c}USD_{bar}.csv"
    if not p.exists(): return None
    if (c, bar) not in _bars:
        with open(p) as f:
            next(f); _bars[c, bar] = sorted({dt.date.fromisoformat(r[0][:10]) for r in csv.reader(f) if r})
    return _bars[c, bar]
res = []
for b in port["books"]:
    r = rows[b["key"]]
    plan_own = STEPS / "03_test_plan" / r["run"] / "plans" / f"{r['id']}.md"
    plan = cr.find_plan(r["run"], r["id"])[0]
    bar = cr.header_fields(plan.read_text())["data-bar"]
    w = coins.plan_warmup(py, plan.with_name(plan.stem + "_config.json"), bar)
    row = {"key": b["key"], "id": r["id"], "run": r["run"], "bar": bar, "weight": b["weight"], "warmup_days": coins.warmup_days(w), "plan_in_own_run": plan_own.exists(), "plan": str(plan.relative_to(STEPS))}
    for g, cl in groups.items():
        per = cr.coin_windows(windows, cl, coins.usable, w)
        row[g] = {}
        for c, (keep, left) in per.items():
            short = []
            if bar != "1d":
                d = bar_days(c, bar)
                for k in keep:
                    s, e = (dt.date.fromisoformat(windows[k-1]["test"][x]) for x in ("start", "end"))
                    if d is None or coins.longest_hole(d, s, e) > coins.HOLE_DAYS: short.append(k)
            row[g][c] = {"kept": keep, "left": left, "kept_but_no_bar_file": short}
    res.append(row)
out.write_text(json.dumps(res, indent=1))
for row in res:
    f = row["final"]; p = row["portfolio"]
    nf = sum(len(v["kept"]) for v in f.values()); np_ = sum(len(v["kept"]) for v in p.values())
    nf2 = sum(len(v["kept"]) - len(v["kept_but_no_bar_file"]) for v in f.values())
    np2 = sum(len(v["kept"]) - len(v["kept_but_no_bar_file"]) for v in p.values())
    print(row["id"], row["bar"], row["warmup_days"], " ".join(f"{c}:{len(v['kept'])}" for c, v in f.items()),
          f"final {nf}/{32*7} ({nf/7:.1f}/coin) port {np_}/{32*25} ({np_/25:.1f}/coin) | with bar file: final {nf2} port {np2}")
