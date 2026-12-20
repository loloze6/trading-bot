"""Stage D's proof (record: runs/NIGHT_20261217_DATA_MAP_RUN.md): what runs today gives the same files after the
change (CLAUDE.md, shared code), and a strategy that reads funding now runs.

  VENV_PYTHON -I strategy_designer_v2/steps_cards/runs/night_20261217/data_map/proof_same_files.py BASE_TREE NEW_TREE OUT

For each fixed case (a strategy config, a coin, a bar, windows) it runs the engine wrapper exactly as step 4 does
(04_backtest/helper/run_backtest.py: the protocol from the tree's own fold loader and venue resolver, then
`run_protocol.py CONFIG PROTOCOL --out-dir ... --legacy-verdict-retired --trades-file-in-out-dir`), once in each tree,
then compares every file of the two output folders byte by byte. The differences allowed are named in ALLOWED_KEYS: a
manifest's git commit and run time, and its `feeds.dropped` (the change itself: `["funding_rate"]` before, `[]` after);
any other difference is reported. Writes OUT/proof.json.

Why this cannot leak: it runs finished configs on dates already used; no decision reads its output.
"""
import filecmp, json, re, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[4]
V8 = REPO / "trading-bot/portfolios/v8_24coins/strategies"
WINDOWS = [{"label": "2021-01", "test": {"start": "2021-01-01", "end": "2021-04-30"}},    # fold B (choose part)
           {"label": "2023-01", "test": {"start": "2023-01-01", "end": "2023-04-30"}}]    # fold A (check part)
CASES = [  # (name, config, symbol, bar): v8 strategies that read no feed, on portfolio coins (no final coin)
    ("077-01 1d BTC", V8 / "077-01.b1_choppy-agitated-width-graded-rebound_1d.json", "BTCUSD", "1d"),
    ("031-01 1d ETH", V8 / "031-01.g1_weekly-gains-carry-into-saturday_1d.json", "ETHUSD", "1d"),
    ("018-05 1h ADA", V8 / "018-05_hourly-plunge-loss-before-close.b1_plunge-in-uptrend-rebounds_1h.json", "ADAUSD", "1h"),
    ("092-01 4h XRP", V8 / "092-01.e1.e1.e1_long-run-pause-continues_4h.json", "XRPUSD", "4h"),
]
FUNDING_CASE = ("reads funding 1d BTC", HERE / "reads_funding_1d.json", "BTCUSD", "1d")


def protocol(python, tree, symbol, bar):
    bt = tree / "trading-bot" / "backtest"
    code = ("import json, sys; sys.path.insert(0, '.'); sys.path.insert(0, '..'); import venue_resolver as vr;"
            f"p = {{'symbols': [{symbol!r}], 'timeframe': {bar!r}, 'windows': {WINDOWS!r}}};"
            "p.update(vr.resolve('kraken', 'perp')); print(json.dumps(p))")
    r = subprocess.run([python, "-c", code], cwd=bt, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(r.stderr[-800:])
    return json.loads(r.stdout)


def run(python, tree, config, symbol, bar, out):
    out.mkdir(parents=True, exist_ok=True)
    proto = protocol(python, tree, symbol, bar)
    (out / "protocol.json").write_text(json.dumps(proto))
    r = subprocess.run([python, "run_protocol.py", str(config), str(out / "protocol.json"), "--out-dir",
                        str(out / "out"), "--legacy-verdict-retired", "--trades-file-in-out-dir"],
                       cwd=tree / "trading-bot" / "backtest", capture_output=True, text=True, timeout=3 * 3600)
    (out / "log.txt").write_text(r.stdout + r.stderr)
    return r.returncode, proto


def files(folder):
    """{relative path with the run folder's name replaced by its window: absolute path}."""
    out = {}
    summ = folder / "protocol_summary.json"
    ids = {}
    if summ.exists():
        for r in json.loads(summ.read_text()).get("results", []):
            ids[r["run_id"]] = r["window"]
    for p in sorted(folder.rglob("*")):
        if p.is_file():
            rel = str(p.relative_to(folder))
            for rid, w in ids.items():
                rel = rel.replace(rid, f"<run {w}>")
            out[rel] = p
    return out


#: A key of a JSON file allowed to differ: what names this run (its id, the protocol file's path), when it ran, the
#: code's commit, and the change itself (feeds.dropped).
ALLOWED_KEYS = re.compile(r"(^|\.)(git_sha|created_utc|created_at|run_id|protocol_run_id|protocol_file)$|feeds\.dropped$")


def json_diff(a, b):
    """The keys of two JSON files that differ, dotted (lists indexed: results[0].run_id)."""
    A, B = json.loads(a.read_text()), json.loads(b.read_text())
    diffs = []

    def walk(x, y, path):
        if isinstance(x, dict) and isinstance(y, dict):
            for k in sorted(set(x) | set(y)):
                walk(x.get(k), y.get(k), f"{path}.{k}" if path else k)
        elif isinstance(x, list) and isinstance(y, list) and len(x) == len(y):
            for i, (u, v) in enumerate(zip(x, y)):
                walk(u, v, f"{path}[{i}]")
        elif x != y:
            diffs.append(path)
    walk(A, B, "")
    return diffs


def xlsx_same(a, b):
    """Two spreadsheets hold the same sheets and cells (an .xlsx is a zip that stamps its creation time)."""
    import pandas as pd
    A, B = pd.read_excel(a, sheet_name=None), pd.read_excel(b, sheet_name=None)
    return A.keys() == B.keys() and all(A[k].equals(B[k]) for k in A)


def compare(a_dir, b_dir):
    fa, fb = files(a_dir), files(b_dir)
    report = {"only_before": sorted(set(fa) - set(fb)), "only_after": sorted(set(fb) - set(fa)), "same": 0,
              "differ_allowed": [], "differ": []}
    for rel in sorted(set(fa) & set(fb)):
        if filecmp.cmp(fa[rel], fb[rel], shallow=False):
            report["same"] += 1
        elif rel.endswith(".json"):
            d = json_diff(fa[rel], fb[rel])
            bad = [k for k in d if not ALLOWED_KEYS.search(k)]
            (report["differ"] if bad else report["differ_allowed"]).append({"file": rel, "keys": d})
        elif rel.endswith(".xlsx") and xlsx_same(fa[rel], fb[rel]):
            report["differ_allowed"].append({"file": rel, "why": "same cells; the zip's creation time differs"})
        else:
            report["differ"].append({"file": rel})
    return report


def main():
    base, new, out = (Path(x).resolve() for x in sys.argv[1:4])
    again = "--compare-only" not in sys.argv     # --compare-only: compare the folders of an earlier call again
    python = sys.executable
    result = {"windows": WINDOWS, "cases": []}
    for name, config, symbol, bar in CASES:
        rc_a = run(python, base, config, symbol, bar, out / "before" / name.replace(" ", "_"))[0] if again else None
        rc_b = run(python, new, config, symbol, bar, out / "after" / name.replace(" ", "_"))[0] if again else None
        rep = compare(out / "before" / name.replace(" ", "_") / "out", out / "after" / name.replace(" ", "_") / "out")
        result["cases"].append({"case": name, "exit_before": rc_a, "exit_after": rc_b, **rep})
        print(name, rc_a, rc_b, rep["same"], "same,", len(rep["differ_allowed"]), "allowed,", len(rep["differ"]),
              "differ", rep["only_before"][:3], rep["only_after"][:3], flush=True)
    name, config, symbol, bar = FUNDING_CASE
    rc_a = run(python, base, config, symbol, bar, out / "before" / "funding")[0] if again else None
    rc_b = run(python, new, config, symbol, bar, out / "after" / "funding")[0] if again else None
    log_a = (out / "before" / "funding" / "log.txt").read_text()
    result["funding_case"] = {"case": name, "exit_before": rc_a, "exit_after": rc_b,
                              "before_refused_by": "FeedRequirementError" if "FeedRequirementError" in log_a else None}
    print(result["funding_case"])
    (out / "proof.json").write_text(json.dumps(result, indent=1, default=str))


if __name__ == "__main__":
    main()
