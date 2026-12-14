"""why_records (runs/WHY_RECORDS_RUN.md): one held strategy's common record run again, unchanged, keeping the engine's
full per-bar output (bars.csv.gz: every column of the decision chain, with holding_target_allocation since
2026-12-14), into OUT/<id>/ (not the committed record folder). Then its chart file, compared line by line with the
committed common record's chart file on the same coins: the proof that the run is the record.

  VENV_PYTHON why_records.py --key REGISTER_KEY --out DIR --python VENV_PYTHON [--coins BTC,ETH,...]

Writes OUT/<id>/proof.json and prints it. Why this cannot leak: it reruns finished records with their own configs and
windows (step 4's runner, the data use's coin rule); the final coins are never run (coins.portfolio_group()).
"""
import argparse, gzip, json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
for p in (STEPS / "common", STEPS / "04_backtest" / "helper", STEPS / "orchestration" / "common_record" / "helper"):
    sys.path.insert(0, str(p))
import coins
import common_record as cr
import chart_files

REGISTER = STEPS / "orchestration" / "ideas_similarities_check" / "register" / "books.json"


def lines(path, keep):
    with gzip.open(path, "rt") as fh:
        head, *rest = fh.read().splitlines()
    return head, [l for l in rest if l.split(",", 1)[0] in keep]


def main(argv=None):
    a = argparse.ArgumentParser()
    a.add_argument("--key", required=True)
    a.add_argument("--out", required=True, type=Path)
    a.add_argument("--python", required=True)
    a.add_argument("--coins")
    o = a.parse_args(argv)
    row = next(r for r in json.loads(REGISTER.read_text()) if r["key"] == o.key)
    plan, _, _ = cr.find_plan(row["run"], row["id"])
    group = coins.portfolio_group()
    coin_list = [c for c in o.coins.split(",")] if o.coins else group
    assert set(coin_list) <= set(group), "a coin outside the portfolio group"
    dest = o.out / row["id"]
    windows = json.loads(cr.WINDOWS.read_text(encoding="utf-8"))
    line = cr.backtest(plan, o.python, dest, windows, coin_list)
    chart_files.write(dest)
    keep = {c + "USD" for c in coin_list}
    committed = STEPS / "04_backtest" / row["run"] / "common" / "backtests" / row["id"] / "chart_bars.csv.gz"
    h0, old = lines(committed, keep)
    h1, new = lines(dest / "chart_bars.csv.gz", keep)
    diff = [i for i, (x, y) in enumerate(zip(old, new)) if x != y]
    bars = sorted(dest.glob("*/w*/bars.csv.gz"))
    with_hold = sum("holding_target_allocation" in gzip.open(f, "rt").readline() for f in bars)
    proof = {"key": o.key, "id": row["id"], "plan": str(plan.relative_to(STEPS)), "coins": coin_list, "run": line,
             "chart_header_same": h0 == h1, "chart_lines_committed": len(old), "chart_lines_new": len(new),
             "chart_lines_differing": len(diff) + abs(len(old) - len(new)),
             "identical": h0 == h1 and old == new, "first_differences": [(old[i], new[i]) for i in diff[:3]],
             "bars_files": len(bars), "bars_files_with_holding_target": with_hold}
    (dest / "proof.json").write_text(json.dumps(proof, indent=1) + "\n")
    print(json.dumps(proof, indent=1))


if __name__ == "__main__":
    main()
