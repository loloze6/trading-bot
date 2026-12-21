"""Rerun proof of commit f047643c781 (a veto's transforms count in the regime detector's history length), record:
runs/NIGHT_20261218_DATA_MECHANISM_RUN.md. Each case runs step 4's exact call (run_protocol.py) in a tree before the
commit (its trading-bot/ from git, the same data files) and in this tree; every output file is compared byte for byte
(proof_same_files.compare). Cases: the 4 v8 strategies of the night before's proof (their lookback is unchanged:
expected the same files); the 2 earlier configs whose lookback changes and the lending run's 2 plans (expected to
change: trades and the main figures before and after are reported).

  VENV_PYTHON -I .../proof_veto_runs.py TREE_BEFORE LENDING_PLAN_DIR OUT   -> OUT/proof_veto_runs.json
Why this cannot leak: it reruns finished configs on dates already used; no decision reads its output.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import proof_merge as pm   # noqa: E402
p = pm.p
REPO = pm.REPO

before, lend, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), Path(sys.argv[3]).resolve()
PL = REPO / "strategy_designer_v2/steps_cards/03_test_plan"
plan = [(n, c, s, b, "same") for n, c, s, b in p.CASES] + [
    ("night6 031-02.g1.b1 1d BTC", PL / "night6_indecision_run/plans/031-02.g1.b1_deep-down-day-bounce-more-coins_1d_config.json", "BTCUSD", "1d", "changes"),
    ("night6 031-02.b1.b2.b2 1d BTC", PL / "night6_yearlow_run/plans/031-02.b1.b2.b2_sharp-rebound-near-low-fails_1d_config.json", "BTCUSD", "1d", "changes"),
    ("lending 133-01 1d BTC", lend / "133-01_expensive-leverage-fall-continues_1d_config.json", "BTCUSD", "1d", "changes"),
    ("lending 133-02 1d BTC", lend / "133-02_cheap-leverage-fall-rebounds_1d_config.json", "BTCUSD", "1d", "changes"),
]


def figures(folder):
    res = {}
    for m in sorted(folder.rglob("metrics.json")):
        c = json.loads(m.read_text())["core"]
        res[str(m.parent.relative_to(folder))] = {k: c.get(k) for k in ("trade_count", "net_return_pct", "sharpe", "max_drawdown_pct")}
    return res


result = []
for name, cfg, sym, bar, expect in plan:
    tag = name.replace(" ", "_")
    ra = pm.run(before, cfg, sym, bar, out / "before" / tag, p.WINDOWS)
    rb = pm.run(REPO, cfg, sym, bar, out / "after" / tag, p.WINDOWS)
    rep = p.compare(out / "before" / tag / "out", out / "after" / tag / "out")
    row = {"case": name, "expected": expect, "exit_before": ra, "exit_after": rb, "same": rep["same"],
           "differ": rep["differ"], "before": figures(out / "before" / tag / "out"),
           "after": figures(out / "after" / tag / "out")}
    result.append(row)
    print(name, expect, ra, rb, rep["same"], "same,", len(rep["differ"]), "differ", flush=True)
    (out / "proof_veto_runs.json").write_text(json.dumps(result, indent=1, default=str))
(HERE / "proof_veto_runs.json").write_text(json.dumps(result, indent=1, default=str) + "\n")
