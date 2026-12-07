"""The proof of `run_protocol.py --cost-model-override` (runs/BACKTEST_COST_OVERRIDE_BUILD_RUN.md): one fixed small run
(one v8 plan, 3 coins, one research window), called exactly as step 4 calls the wrapper, written to OUT/<label>/<coin>/;
then `compare` lists every file of two labels and every difference.

  VENV_PYTHON -I proof.py run LABEL OUT [--override FILE]      one run (FILE: the override JSON, given to the wrapper)
  VENV_PYTHON -I proof.py compare OUT LABEL_A LABEL_B           every file compared; the differences named
"""
import argparse, difflib, gzip, json, re, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
BT = STEPS.parents[1] / "trading-bot" / "backtest"
sys.path.insert(0, str(STEPS / "04_backtest" / "helper"))
PLAN = STEPS / "03_test_plan/night6_yearlow_run/plans/031-01.g1_weekly-gains-carry-into-saturday_1d_config.json"
COINS = ["FIL", "XRP", "BTC"]
WINDOW = 28                                   # w28 of research_2016.json
RUN_DIR = re.compile(r"\d{8}T\d{6}Z_[0-9a-f]{8}")          # a run id: its time and the config's hash
TIME = re.compile(r"\d{4}-?\d{2}-?\d{2}T\d{2}:?\d{2}:?\d{2}(\.\d+)?Z?|\d{8}T\d{6}Z")


def run(label, out, override):
    import run_backtest as rb
    python = sys.executable
    w = json.loads((STEPS / "04_backtest/windows/research_2016.json").read_text())[WINDOW - 1]
    for c in COINS:
        dest = Path(out) / label / c
        dest.mkdir(parents=True, exist_ok=True)
        p = rb.protocol(python, f"{c}USD", "1d", None, [w])
        (dest / "protocol.json").write_text(json.dumps(p))
        cmd = [python, "run_protocol.py", str(PLAN), str(dest / "protocol.json"), "--out-dir", str(dest / "out"),
               "--legacy-verdict-retired", "--trades-file-in-out-dir"] + (["--cost-model-override", str(override)] if override else [])
        r = subprocess.run(cmd, cwd=BT, capture_output=True, text=True)
        (dest / "log.txt").write_text(r.stdout + r.stderr)
        print(label, c, "exit", r.returncode, flush=True)


def files(root):
    out = {}
    for f in sorted(Path(root).rglob("*")):
        if f.is_file() and f.name != "log.txt":
            rel = RUN_DIR.sub("<run>", f.relative_to(root).as_posix())
            out.setdefault(rel, []).append(f)
    return out


def text(f, label):
    """The file's lines, with the allowed differences normalized: run ids and wall-clock times (<run>, <time>), the
    label in paths (<label>). A spreadsheet: its cells' values."""
    if f.suffix == ".xlsx":
        import openpyxl
        wb = openpyxl.load_workbook(f, read_only=True)
        lines = [f"{ws.title}: {row}" for ws in wb.worksheets for row in ws.iter_rows(values_only=True)]
    else:
        b = f.read_bytes()
        lines = (gzip.decompress(b) if f.suffix == ".gz" else b).decode("utf-8", "replace").splitlines()
    return [TIME.sub("<time>", RUN_DIR.sub("<run>", l.replace(f"/{label}/", "/<label>/"))) for l in lines]


def compare(out, a, b):
    fa, fb = files(Path(out) / a), files(Path(out) / b)
    same, differ = [], {}
    for rel in sorted(set(fa) | set(fb)):
        if rel not in fa or rel not in fb:
            differ[rel] = "only in " + (a if rel in fa else b)
            continue
        ta, tb = [x for f in fa[rel] for x in text(f, a)], [x for f in fb[rel] for x in text(f, b)]
        if ta == tb:
            same.append(rel)
        else:
            d = [l for l in difflib.unified_diff(ta, tb, lineterm="", n=0) if l[:1] in "+-" and l[:3] not in ("+++", "---")]
            differ[rel] = d[:12]
    res = {"files": len(set(fa) | set(fb)), "identical": len(same), "different": len(differ), "differences": differ}
    print(json.dumps(res, indent=1)[:20000])
    return res


def charged(out, label):
    """Per coin, over its trades: the fee per leg (bps; total_commission_percent / 2) and each fill's adverse move from
    its bar's close (bps; buy: fill / close - 1, sell: 1 - fill / close; closes at full precision from
    portfolio_states.csv): what the engine charged."""
    import csv
    res = {}
    for c in COINS:
        run = next((Path(out) / label / c / "out" / "results").glob("*/"))
        close = {r["timestamp"][:10]: float(r["close"]) for r in csv.DictReader(open(run / "portfolio_states.csv"))}
        fees, slips = [], []
        for t in json.loads((run / "trades.json").read_text()):
            fees.append(t["total_commission_percent"] * 100 / 2)
            ci, co = close[t["entry_time"][:10]], close[t["exit_time"][:10]]
            if t["side"] == "LONG":
                slips += [(t["entry_price"] / ci - 1) * 1e4, (1 - t["exit_price"] / co) * 1e4]
            else:
                slips += [(1 - t["entry_price"] / ci) * 1e4, (t["exit_price"] / co - 1) * 1e4]
        res[c] = {"trades": len(fees), "fee_bps_per_leg": [round(min(fees), 4), round(max(fees), 4)] if fees else None,
                  "slippage_bps_per_leg": [round(min(slips), 3), round(max(slips), 3)] if slips else None}
    print(json.dumps(res))
    return res


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("what", choices=["run", "compare", "charged"])
    a.add_argument("args", nargs="+")
    a.add_argument("--override")
    x = a.parse_args()
    if x.what == "run":
        run(x.args[0], x.args[1], x.override)
    elif x.what == "charged":
        Path(x.args[0], f"charged_{x.args[1]}.json").write_text(json.dumps(charged(*x.args), indent=1) + "\n")
    else:
        r = compare(*x.args)
        Path(x.args[0], f"compare_{x.args[1]}_{x.args[2]}.json").write_text(json.dumps(r, indent=1) + "\n")
