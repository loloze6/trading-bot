"""One-off proof (runs/NIGHT_MERGE_FIXES_RUN.md): a component class at two versions gives the same value, bar by bar,
on real bars, for every parameter set a config uses.

  VENV_PYTHON runs/night_merge_fixes/same_output.py --cls CLASS [CLASS ...] --old REF --new REF|worktree --configs REF [REF ...]

- the parameter sets: every *_config.json in the given refs naming the class (regime and strategy components), with
  its bar (1d, 4h, 1h) from the file name; plus the class's defaults ({}) on 1d;
- the bars: every cached Kraken coin of that bar (trading-bot/local_data/kraken_*_<bar>.csv) except the final coins
  (common/coins.md), each value computed from the rows up to that bar (the component harness's values_on);
- "same": exactly equal (no tolerance), or both NaN. Prints one line per (class, bar, parameters): coins, bars compared, bars that differ.
"""
import argparse, json, re, subprocess, sys
from pathlib import Path

ROOT = Path(subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip())
sys.path.insert(0, str(ROOT / "trading-bot")); sys.path.insert(0, str(ROOT / "trading-bot" / "tests"))
import numpy as np, pandas as pd
import component_harness as H

FINAL = {"XLM", "SOL", "DASH", "UNI", "LINK", "FET", "SHIB"}      # common/coins.md, the final group: never used
COMP = "trading-bot/strategies/strategy_components.py"


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True, cwd=ROOT, check=True).stdout


def source(ref):
    return (ROOT / COMP).read_text() if ref == "worktree" else git("show", f"{ref}:{COMP}")


def walk(x, cls, out):
    if isinstance(x, dict):
        if str(x.get("class", "")).endswith("." + cls):
            out.append(x.get("params") or {})
        for v in x.values():
            walk(v, cls, out)
    elif isinstance(x, list):
        for v in x:
            walk(v, cls, out)


def param_sets(cls, refs, only=None, defaults=True):
    sets = {("1d", "{}")} if defaults else set()
    for ref in refs:
        files = git("grep", "-l", cls, ref, "--", "*_config.json").splitlines()
        for f in files:
            path = f.split(":", 1)[1]
            if only and only not in path:
                continue
            m = re.search(r"_(1d|4h|1h)_config\.json$", path)
            found = []
            walk(json.loads(git("show", f"{ref}:{path}")), cls, found)
            for p in found:
                sets.add((m.group(1) if m else "1d", json.dumps(p, sort_keys=True)))
    return sorted(sets)


def bars(bar):
    out = {}
    for f in sorted(H.DATA.glob(f"kraken_*_{bar}.csv")):
        coin = f.stem.split("_")[1].replace("USD", "")
        if coin in FINAL:
            continue
        d = pd.read_csv(f)
        d["timestamp"] = pd.to_datetime(d["timestamp"])
        out[coin] = d.reset_index(drop=True)
    return out


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--cls", nargs="+", required=True)
    a.add_argument("--old", required=True)
    a.add_argument("--new", required=True)
    a.add_argument("--configs", nargs="+", required=True)
    a.add_argument("--only", help="only the configs whose path holds this text (a run's own plans)")
    a.add_argument("--extra", action="append", default=[], help="CLASS:BAR:JSON params also compared")
    args = a.parse_args()
    old_src, new_src = source(args.old), source(args.new)
    data, total_diff = {}, 0
    for cls in args.cls:
        old, new = H.load_class_from_source(old_src, cls), H.load_class_from_source(new_src, cls)
        sets = param_sets(cls, args.configs, args.only, defaults=not args.only)
        sets += [(e.split(":", 2)[1], e.split(":", 2)[2]) for e in args.extra if e.split(":", 2)[0] == cls]
        for bar, p in sets:
            data.setdefault(bar, bars(bar))
            n = diff = 0
            for coin, d in data[bar].items():
                x, y = H.values_on(old, json.loads(p), d), H.values_on(new, json.loads(p), d)
                n += len(x)
                diff += len(x) != len(y) or sum(not (u == v or (u != u and v != v)) for u, v in zip(x, y))
            total_diff += diff
            print(f"{cls} | {bar} | {p} | {len(data[bar])} coins | {n} bars | {diff} differ", flush=True)
    print(f"TOTAL differ: {total_diff}")


if __name__ == "__main__":
    main()
