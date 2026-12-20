"""The proof of the merge of the data mechanism's line with session B's (record: runs/NIGHT_20261218_DATA_MECHANISM_RUN.md,
"The merge"): a rerun on fixed inputs in each parent and in the merged tree, compared file by file.

  VENV_PYTHON -I .../proof_merge.py PARENT_TREE MERGED_TREE OUT CASES
CASES: "nofeed" (4 v8 strategies that read no feed x 2 windows: the night before's cases), "funding" (a strategy
reading funding, BTC, 1d and 1h, windows 2021-01 and 2026-01), "othercoins" (session B's fixture reading the run's other
coins, BTC with a list of 12 coins, 1d, the same windows). Each case runs step 4's exact call (run_protocol.py) in both
trees; every file of the two output folders is compared byte for byte, allowed apart only: the run's ids and times, the
commit mark (proof_same_files.ALLOWED_KEYS). Writes OUT/proof_<cases>.json.

Why this cannot leak: it runs finished configs on dates already used; no decision reads its output.
"""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "night_20261217" / "data_map"))
import proof_same_files as p   # noqa: E402

REPO = HERE.parents[4]
WIN = [{"label": "2021-01", "test": {"start": "2021-01-01", "end": "2021-04-30"}},
       {"label": "2026-01", "test": {"start": "2026-01-01", "end": "2026-04-30"}}]
LIST = ["BTCUSD", "ETHUSD", "XRPUSD", "LTCUSD", "ADAUSD", "DOGEUSD", "DOTUSD", "AVAXUSD", "ATOMUSD", "BCHUSD",
        "TRXUSD", "FILUSD"]


def run(tree, config, symbol, bar, out, windows, coin_list=None):
    out.mkdir(parents=True, exist_ok=True)
    p.WINDOWS = windows
    proto = p.protocol(sys.executable, tree, symbol, bar)
    if coin_list:
        proto["coin_list"] = coin_list
    (out / "protocol.json").write_text(json.dumps(proto))
    r = subprocess.run([sys.executable, "run_protocol.py", str(config), str(out / "protocol.json"), "--out-dir",
                        str(out / "out"), "--legacy-verdict-retired", "--trades-file-in-out-dir"],
                       cwd=tree / "trading-bot" / "backtest", capture_output=True, text=True, timeout=3 * 3600)
    (out / "log.txt").write_text(r.stdout + r.stderr)
    return r.returncode


def main():
    parent, merged, out = (Path(x).resolve() for x in sys.argv[1:4])
    cases = sys.argv[4].split(",")
    plan = []
    if "nofeed" in cases:
        plan += [(n, c, s, b, p.WINDOWS, None) for n, c, s, b in p.CASES]
    if "funding" in cases:
        cfg = HERE.parents[1] / "night_20261217" / "data_map" / "reads_funding_1d.json"
        plan += [("funding 1d BTC", cfg, "BTCUSD", "1d", WIN, None), ("funding 1h BTC", cfg, "BTCUSD", "1h", WIN, None)]
    if "othercoins" in cases:
        cfg = REPO / "trading-bot/tests/fixtures/other_coins/reads_the_other_coins_1d.json"
        plan += [("other coins 1d BTC", cfg, "BTCUSD", "1d", WIN, LIST)]
    result = []
    for name, cfg, sym, bar, wins, lst in plan:
        tag = name.replace(" ", "_")
        ra = run(parent, cfg, sym, bar, out / "parent" / tag, wins, lst)
        rb = run(merged, cfg, sym, bar, out / "merged" / tag, wins, lst)
        rep = p.compare(out / "parent" / tag / "out", out / "merged" / tag / "out")
        result.append({"case": name, "exit_parent": ra, "exit_merged": rb, **rep})
        print(name, ra, rb, rep["same"], "same,", len(rep["differ_allowed"]), "allowed,", len(rep["differ"]), "differ",
              rep["differ"][:4], rep["only_before"][:3], rep["only_after"][:3], flush=True)
    (out / f"proof_{'_'.join(cases)}.json").write_text(json.dumps(result, indent=1, default=str))


if __name__ == "__main__":
    main()
