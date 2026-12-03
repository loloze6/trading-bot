"""Write a portfolio folder from a research portfolio version (live_preparation/02_portfolio_config.md).

    python live/tools/portfolio_from_research.py VERSION --coins "BTC, ETH, ..." --out portfolios/<name>

Reads the research version (strategy_designer_v2/steps_cards/orchestration/combine/portfolios/<VERSION>/portfolio.json:
its strategies and weights), finds each strategy's plan as the research finds it (common_record.find_plan) and copies
its config unchanged into <out>/strategies/; its bar size is the plan's `data-bar`. The coins are given (stage 3's
choice). Writes <out>/portfolio.json. The folder is what trades; the bot never reads the research's folders while running.
"""
import argparse
import json
import re
import shutil
import sys
from pathlib import Path

BOT = Path(__file__).resolve().parents[2]
STEPS = BOT.parent / "strategy_designer_v2" / "steps_cards"


def build(version, coins, out):
    sys.path[:0] = [str(STEPS / "orchestration" / "common_record" / "helper"), str(STEPS / "common"),
                    str(STEPS / "04_backtest" / "helper")]
    import common_record as cr
    books = {b["key"]: b for b in json.loads((STEPS / "orchestration" / "ideas_similarities_check" / "register"
                                              / "books.json").read_text(encoding="utf-8"))}
    version_doc = json.loads((STEPS / "orchestration" / "combine" / "portfolios" / version / "portfolio.json")
                             .read_text(encoding="utf-8"))
    out = Path(out)
    if out.exists():
        sys.exit(f"{out} exists: give a new folder")
    (out / "strategies").mkdir(parents=True)
    strategies = []
    for b in version_doc["books"]:
        r = books[b["key"]]
        plan, _, _ = cr.find_plan(r["run"], r["id"])
        cfg = plan.with_name(r["id"] + "_config.json")
        bar = re.search(r"(?m)^data-bar:\s*(\S+)", plan.read_text(encoding="utf-8")).group(1)
        dest = out / "strategies" / f"{r['id']}.json"
        shutil.copyfile(cfg, dest)
        strategies.append({"config": f"strategies/{dest.name}", "bar": bar, "weight": b["weight"],
                           "research": {"key": b["key"], "plan": str(plan.relative_to(STEPS))}})
    doc = {"research_version": version, "research_commit": version_doc.get("commit"),
           "coins": [c if c.endswith("USD") else f"{c}USD" for c in coins], "strategies": strategies}
    (out / "portfolio.json").write_text(json.dumps(doc, indent=1) + "\n", encoding="utf-8")
    return out


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("version")
    a.add_argument("--coins", required=True, help='e.g. "BTC, ETH" (research naming, USD added)')
    a.add_argument("--out", required=True)
    args = a.parse_args()
    print(build(args.version, [c.strip().upper() for c in args.coins.split(",") if c.strip()], args.out))
