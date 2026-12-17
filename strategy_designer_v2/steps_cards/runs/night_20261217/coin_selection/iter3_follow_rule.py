"""Iteration 3: a rule on "follows the market", chosen with what was known before 2022, judged 2022-2026-08.

Primary (fixed before the measure): at every window start (4 months) from 2022, keep the half of the eligible pool
coins with the highest correlation with the market over the 365 days before. Band (as change.md's for a share): keep
2/3, 1/2, 1/3. Also: a yearly review; the rule inside the tested coins only. References: the present choice (the
tested coins eligible at each date), all eligible coins, 500 random lists of the rule's size.

Coins read: the pool (28: 19 tested non-final coins, 9 replay coins); the market from the 30 readable coins.
Why this cannot leak: rules.py (lists fixed at each review from data before it, judged after).
"""
import json
import cslib as lib
import rules

res = {}
for every in ("window", "year"):
    for pool_name, pool in (("pool 28", lib.POOL), ("tested 19", lib.POOL_TESTED)):
        for share in (2 / 3, 1 / 2, 1 / 3):
            name = f"follow, keep {share:.2f}, {every} review, {pool_name}"
            s, r, p = rules.run(lambda tr, el, share=share: rules.pick(tr, el, "follow", share), every=every, pool=pool)
            res[name] = {"from 2022": rules.report(s, r), "picks": p}
            m = res[name]["from 2022"]
            print(f"{name:52s} rule {m['rule']['sharpe']:.2f} / {m['rule']['at20']:.3f}  tested {m['tested']['sharpe']:.2f} / "
                  f"{m['tested']['at20']:.3f}  all {m['all']['sharpe']:.2f} / {m['all']['at20']:.3f}  random {m['random, median']['sharpe']:.2f} / "
                  f"{m['random, median']['at20']:.3f}  luck {m['luck']['sharpe']:.3f} / {m['luck']['at20']:.3f}  windows {m['windows_rule_above_tested']}", flush=True)
(lib.HERE / "iter3_follow_rule.json").write_text(json.dumps(res, indent=1, default=str))
