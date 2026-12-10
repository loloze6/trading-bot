"""Stub of reasoning/plan_test/helper/plan_test.py --campaign C --hypothesis T."""
from _stub import ROOT, FIX, COST, arg, log, put, hypothesis
c, t = arg("--campaign"), arg("--hypothesis")
log("plan_test", t)
h = hypothesis(c, t)
plan = FIX.get("plans", {}).get(t) or {"kind": h["test_kind"]}
body = {"comparison": {"spec": {"subject": "portfolio", "measure": "return", "split": ["market"], "baseline": "holding",
                                "parts": "all", "test": "sign_across", "seed": 0}},
        "change": {"change": {"kind": "modify", "portfolio": None, "strategies": "all",
                              "modifier": {"name": "stub", "setting": 1}, "candidate": None}},
        "pipeline": {"brief": f"a brief for {t}"}, "rule": {"rule": f"a rule change for {t}"}, "untestable": {"request": f"funding for {t}"}}
put(ROOT / "plan_test" / f"{c}_run" / f"{t}.json",
    {"hypothesis": t, "expected": ["if true: ...", "if false: ..."], **body.get(plan["kind"], {}), **plan,
     "cost": COST})
