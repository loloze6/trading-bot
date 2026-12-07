"""Fix 4's proof (runs/COIN_CHOICE_REPLAY_RUN.md): the usable-window rule before and after the fix (the plan's bar
file must cover the warm-up and the window), for v8's 15 plans on its 25 portfolio coins (the common records) and on
the 7 final coins (the final test's records), against the windows each record holds. Writes fix4_proof.json.

  VENV_PYTHON -I fix4_proof.py --python VENV_PYTHON
"""
import argparse, json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
for p in ("common", "orchestration/common_record/helper", "orchestration/combine/helper"):
    sys.path.insert(0, str(STEPS / p))
import coins  # noqa: E402
import common_record as cr  # noqa: E402
import combine as cb  # noqa: E402

FINAL = "final_XLM-SOL-DASH-UNI-LINK-FET-SHIB"


def main(python):
    v8 = json.loads((STEPS / "orchestration/combine/portfolios/v8/portfolio.json").read_text())
    rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
    windows = json.loads(cr.WINDOWS.read_text())
    out, changes = {}, []
    for b in v8["books"]:
        r = rows[b["key"]]
        plan, _, _ = cr.find_plan(r["run"], r["id"])
        bar = coins.header_bar(plan) if hasattr(coins, "header_bar") else cr.header_fields(plan.read_text())["data-bar"]
        warm = coins.plan_warmup(python, plan.with_name(plan.stem + "_config.json"), bar)
        for group, coin_list, folder in (("portfolio25", coins.portfolio_group(), "common"), ("final7", coins.FINAL, FINAL)):
            old = cr.coin_windows(windows, coin_list, warmup_seconds=warm)
            new = cr.coin_windows(windows, coin_list, warmup_seconds=warm, bar=bar)
            rec = STEPS / "04_backtest" / r["run"] / folder / "backtests" / r["id"]
            for c in coin_list:
                ran = sorted(int(m.parent.name[1:]) for m in (rec / f"{c}USD").glob("w*/metrics.json"))
                o, n = old[c][0], new[c][0]
                if o != n or n != ran:
                    why = {k: [w for w in v if w in set(o) - set(n)] for k, v in new[c][1].items()}
                    changes.append({"book": r["id"][:40], "bar": bar, "group": group, "coin": c,
                                    "old_rule": len(o), "new_rule": len(n), "record_ran": len(ran),
                                    "dropped_by_fix": sorted(set(o) - set(n)), "added_by_fix": sorted(set(n) - set(o)),
                                    "new_rule_but_not_in_record": sorted(set(n) - set(ran)),
                                    "in_record_but_dropped_by_new_rule": sorted(set(ran) - set(n)),
                                    "reasons": {k: v for k, v in why.items() if v}})
            out.setdefault(group, {}).setdefault(bar, 0)
            out[group][bar] += sum(len(new[c][0]) != len(old[c][0]) for c in coin_list)
    res = {"pairs_changed_by_bar": out, "changes": changes}
    (HERE / "fix4_proof.json").write_text(json.dumps(res, indent=1) + "\n")
    print(json.dumps(out))
    for c in changes:
        print(c["group"], c["bar"], c["coin"], c["book"][:20], "old", c["old_rule"], "new", c["new_rule"], "ran", c["record_ran"],
              "dropped", c["dropped_by_fix"], "ran-not-new", c["in_record_but_dropped_by_new_rule"], "new-not-ran", c["new_rule_but_not_in_record"])


if __name__ == "__main__":
    sys.path.insert(0, str(STEPS / "common"))
    import pinned
    pinned.ensure()
    a = argparse.ArgumentParser(); a.add_argument("--python", required=True)
    main(a.parse_args().python)
