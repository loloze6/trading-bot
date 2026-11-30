"""A18's proofs: step 6 before (the code as it was, kept aside for the proof: --old) and after (06_profitability's
helper) on the same records; a table per record. No model call; reads finished records only.

  python3 read_books.py --old OLD_STEP6.py --old-rule OLD_RULE.yaml RECORD [RECORD ...] > out.json
"""
import argparse, importlib.util, json, sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
sys.path.insert(0, str(STEPS / "06_profitability/helper"))
import check_profitability as new  # noqa: E402


def mod(path):
    spec = importlib.util.spec_from_file_location("old_step6", path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main():
    a = argparse.ArgumentParser()
    a.add_argument("records", nargs="+", type=Path)
    a.add_argument("--old", type=Path, required=True)
    a.add_argument("--old-rule", type=Path, required=True)
    args = a.parse_args()
    old = mod(args.old)
    old_rule, rule = yaml.safe_load(args.old_rule.read_text()), yaml.safe_load((STEPS / "06_profitability/helper/rule.yaml").read_text())
    out = []
    for rec in args.records:
        regime = new.idea_regime(rec)
        o_rows, o_facts = old.check(rec, old_rule)
        n_rows, n_facts = new.check(rec, rule, regime)
        row = {"record": rec.name, "regime": regime}
        for tag, rows, facts in (("calendar", o_rows, o_facts), ("regime_days", n_rows, n_facts)):
            v = {x["measure"]: x["value"] for x in rows}
            row[tag] = {**v, "pays": all(x["passed"] for x in rows), "failed": [x["measure"] for x in rows if not x["passed"]],
                        "days": facts["days"], "share_of_days_in_a_position": facts["share_of_days_in_a_position"],
                        "mean_daily_return_on_days_in_a_position": v.get("avg_daily_return_min", facts.get("mean_daily_return_on_days_in_a_position")),
                        "share_of_days_of_the_regime": facts.get("share_of_days_of_the_regime"),
                        "regime_periods": facts.get("regime_periods")}
        out.append(row)
        c, r = row["calendar"], row["regime_days"]
        print(f"{rec.name} [{regime}]: calendar Sharpe {c['sharpe_min']:.3f} Calmar {c['calmar_min']:.3f} trades/day "
              f"{c['trade_frequency_min']:.4f} pays {c['pays']} | regime days Sharpe {r['sharpe_min']:.3f} Calmar "
              f"{r['calmar_min']:.3f} trades/day {r['trade_frequency_min']:.4f} share {r['share_of_days_of_the_regime']:.3f} "
              f"periods {r['regime_periods']} pays {r['pays']}", file=sys.stderr)
    print(json.dumps(out, indent=1, default=str))


if __name__ == "__main__":
    main()
