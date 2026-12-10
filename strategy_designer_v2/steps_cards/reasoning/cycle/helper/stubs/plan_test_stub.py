"""Stub of reasoning/plan_test/helper/plan_test.py --campaign C --hypothesis T."""
from _stub import ROOT, FIX, COST, arg, log, put, hypothesis
c, t = arg("--campaign"), arg("--hypothesis")
log("plan_test", t)
h = hypothesis(c, t)
plan = FIX.get("plans", {}).get(t) or {"kind": h["test_kind"]}
body = {"comparison": {"spec": {"subject": "portfolio", "measure": "return", "split": ["market"], "baseline": "holding",
                                "parts": "all", "test": "sign_across", "seed": 0}},
        "pipeline": {"direction": {"theme": f"a theme for {t}", "target_box": "falling calm, short", "information": "price"}}, "untestable": {"request": f"funding for {t}"}}
put(ROOT / "plan_test" / f"{c}_run" / f"{t}.json",
    {"hypothesis": t, "expected": ["if true: ...", "if false: ..."], **body.get(plan["kind"], {}), **plan,
     "cost": COST})
