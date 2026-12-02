"""REGIME_OR_STRATEGY_TOOL_BUILD_RUN, proof (b): the new code (common/regime.py's later verdict, the reader
orchestration/regime_or_strategy/helper/regime_or_strategy.py) on the picture's fixed inputs gives the picture's
numbers (topics/57_review/regime_or_strategy/out/split.csv on branch regime-or-strategy-picture, candidate 0,
`v_confirmed`: right = held, wrong = late). Reads finished records only; writes proof_b.md beside it.

  VENV_PYTHON runs/regime_or_strategy_tool/proof.py PICTURE_SPLIT_CSV

Why this cannot leak: finished records read after the fact; the verdicts read closes after a day on purpose, no close
after the record's last bar; nothing here feeds a decision.
"""
import json, sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
sys.path.insert(0, str(STEPS / "common"))
sys.path.insert(0, str(STEPS / "orchestration" / "combine" / "helper"))
sys.path.insert(0, str(STEPS / "orchestration" / "portfolio_analysis" / "helper"))
sys.path.insert(0, str(STEPS / "orchestration" / "regime_or_strategy" / "helper"))
import analyse_portfolio as A  # noqa: E402
import regime_or_strategy as RS  # noqa: E402

FALL = -0.10        # a falling-market window (the picture's): holding loses more than 10 % (PORTFOLIO_RULES_QUICK_RUN)
PICTURE = {"rising book (replay, night7_panic 038-02)": "replay_night7_panic_run__038-02_rising-market-range-scaled-continuation_1d",
           "falling book failed on 25 coins (replay, night9_fallcalmfade 070-01.b1.b1)": "replay_night9_fallcalmfade_run__070-01.b1.b1_calm-decline-depth-fade_1d",
           "naming no market, long and short, in v6 and the one generation (paying_rerun 001-01)": "paying_rerun_run__001-01",
           "naming no market, in practice short in falling markets, v6's largest weight (night9_fallcalmfade 074-01.b1.d2)": "night9_fallcalmfade_run__074-01"}


def v6_falling_windows():
    """v6's falling-market windows, as the picture read them (analyse_portfolio.periods on v6)."""
    _, rows, weights = A.version("v6")
    rows = {k: rows.get(k) or {"key": k, "run": k.split("__")[0], "id": k.split("__", 1)[1]} for k in weights}  # 3 left the register
    c = A.contributions(weights, rows)
    port = A.cb.per_coin(weights, rows, A.up.COMMON)[0].groupby(level="day").mean().dropna()
    wday = c.groupby("day").w.first()
    daily = pd.DataFrame({"day": port.index, "ret": port.to_numpy(), "w": wday.reindex(port.index).to_numpy()})
    per = A.periods(daily, A.up.holding(weights, rows), A.rule_bars())
    return [p["window"] for p in per if p["holding_return"] is not None and p["holding_return"] < FALL], weights, rows


def main(picture_csv):
    pic = pd.read_csv(picture_csv)
    pic = pic[pic.measure == "v_confirmed"]
    fallw, v6w, _ = v6_falling_windows()
    books = {r["key"]: r for r in json.loads((A.cb.REG / "books.json").read_text())}
    out = ["# Proof (b): the picture's numbers, by the new code (trend element)", "",
           f"v6's falling-market windows: {', '.join(f'w{w}' for w in fallw)}.", "",
           "| Result | Windows | Verdict | Picture: net / coin-days | New code: net ± se / coin-days | Difference |", "|---|---|---|---|---|---|"]
    lines = []
    for title, prefix in PICTURE.items():
        key = next(k for k in list(v6w) + list(books) if k.startswith(prefix))
        r = books.get(key) or {"run": key.split("__")[0], "id": key.split("__", 1)[1]}
        c = RS.record_result(A.record_of(r))
        for sname, wins in (("all windows", None), ("falling-market windows (v6's)", fallw)):
            s = RS.summary(c, wins)
            p = s["elements"]["trend"]["parts"]
            for pv, nv in (("wrong", "late"), ("right", "held"), ("undetermined", "undetermined")):
                q = pic[(pic.set == title) & (pic.subset == sname) & (pic.verdict == pv)].iloc[0]
                out.append(f"| {title.split('(')[-1].rstrip(')')} | {sname} | {nv} | {q.net:+.2f} / {q.coin_days} "
                           f"| {p[nv]['net']:+.2f} ± {p[nv]['se']:.2f} / {p[nv]['coin_days']} "
                           f"| {p[nv]['net'] - q.net:+.4f} / {p[nv]['coin_days'] - q.coin_days} |")
            lines.append(f"- {title.split('(')[-1].rstrip(')')}, {sname}: " + s["elements"]["trend"]["line"])
    out += ["", "The line for step 7 (trend element):", ""] + lines
    (HERE / "proof_b.md").write_text("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main(sys.argv[1])
