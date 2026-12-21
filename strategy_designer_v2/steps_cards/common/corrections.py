"""Corrected data (common/data_use.md, section 3, "Corrected data"; session E, 2026-12-18): which tested ideas of a run
read rows that the data files no longer hold, so they are tested again.

  VENV_PYTHON common/corrections.py --run NAME_run        writes orchestration/loop/<run>/corrections.json

A window of a step 4 record read the rows its manifest describes (the coin, the bar, the first and last bar loaded, the
warm-up included) and recorded their digest (`data_sha256`, trading-bot/reporting/run_artifact.py: the bot's own digest
of timestamp, open, high, low, close, volume). The window's data is **corrected** when today's file, over the same span,
gives another digest (rows changed, added inside the span or removed). Rows added after the span (the data extended) are
not a correction: the span is the manifest's. A window whose file is gone is listed too.

The file corrections.json: {"checked_utc", "ideas": {idea id: {"backtest", "record_sha", "windows": [[coin, window,
why], ...]}}}; `record_sha` is the digest of the record's run.md when checked: once the idea is tested again, its run.md
is a new one, so select_next counts it as tested again (no clock is compared).

Why this cannot leak: it reads finished records and the files' rows over spans already read; nothing here is a decision
of a strategy, and a retest runs the plan unchanged on the engine, which decides each bar on data up to its close.
"""
import argparse, hashlib, json, sys, time
from pathlib import Path

COMMON = Path(__file__).resolve().parent
STEPS = COMMON.parent
DATA = STEPS.parents[1] / "trading-bot" / "local_data"
BARS = {"86400s": "1d", "3600s": "1h", "14400s": "4h"}
COLUMNS = ["timestamp", "open", "high", "low", "close", "volume"]


class Files:
    """The bar files, read once each, as the bot reads them (base_fetcher._load_local: read_csv, then timestamp
    parsed)."""

    def __init__(self, data=DATA):
        self.data, self.cache = Path(data), {}

    def rows(self, symbol, timeframe):
        import pandas as pd
        bar = BARS.get(timeframe) or f"{int(timeframe.rstrip('s')) // 3600}h"
        key = (symbol, bar)
        if key not in self.cache:
            f = self.data / f"kraken_{symbol}_{bar}.csv"
            df = pd.read_csv(f) if f.exists() else None
            if df is not None:
                df["timestamp"] = pd.to_datetime(df["timestamp"])
            self.cache[key] = df
        return self.cache[key]


def digest(df):
    """The bot's own digest of the rows read (reporting/run_artifact.py, data_sha256)."""
    import pandas as pd
    return hashlib.sha256(pd.util.hash_pandas_object(df[COLUMNS], index=False).values.tobytes()).hexdigest()


def window_corrected(manifest, files):
    """Why the rows a window read are not today's rows over the same span, or None when they are."""
    import pandas as pd
    d = manifest.get("data") or {}
    if not d.get("data_sha256") or not d.get("symbols"):
        return None                                    # a record without the digest: nothing to compare
    df = files.rows(d["symbols"][0], d["timeframe"])
    if df is None:
        return "its file is gone"
    span = df[(df.timestamp >= pd.Timestamp(d["start"])) & (df.timestamp <= pd.Timestamp(d["end"]))]
    if digest(span) == d["data_sha256"]:
        return None
    return (f"{len(span)} bars today over its span, {d['bar_count']} read" if len(span) != d["bar_count"]
            else "the same bars, other values")


def record_corrections(record, files):
    """[(coin, window, why)] for the windows of a step 4 record whose data was corrected."""
    import record_files as rf          # the per-period files, loose or packed (common/record_files.py)
    out = []
    for m in rf.glob(record, "*/w*/manifest.json"):
        why = window_corrected(rf.read_json(record, m), files)
        if why:
            out.append((m.parts[0], m.parts[1], why))
    return out


def record_sha(record):
    f = Path(record) / "run.md"
    return hashlib.sha256(f.read_bytes()).hexdigest()[:12] if f.exists() else None


def tested_ideas(run, root=STEPS):
    """{idea id: its step 4 record} for the ideas tested in the run (a verdict of step 5 and a record of step 4)."""
    out = {}
    for v in sorted((root / "05_verification" / run / "verdicts").glob("*/result.json")):
        rid = v.parent.name
        rec = root / "04_backtest" / run / "backtests" / rid
        if (rec / "run.md").exists():
            out[rid.rsplit("_", 1)[0]] = rec
    return out


def check(run, root=STEPS, data=DATA):
    """The run's tested ideas that read corrected data: {idea id: {backtest, record_sha, windows}}."""
    files, out = Files(data), {}
    for idea, rec in tested_ideas(run, root).items():
        w = record_corrections(rec, files)
        if w:
            out[idea] = {"backtest": rec.name, "record_sha": record_sha(rec), "windows": [list(x) for x in w]}
    return out


def path(run, root=STEPS):
    return root / "orchestration" / "loop" / run / "corrections.json"


def write(run, root=STEPS, data=DATA):
    """Checks the run and writes corrections.json: only when an idea is found, or to clear an earlier file (a run with
    nothing found and no file gets none)."""
    found = check(run, root, data)
    p = path(run, root)
    if not found and not p.exists():
        return found
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps({"checked_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "ideas": found},
                            indent=1) + "\n")
    return found


def to_test_again(run, root=STEPS):
    """{idea id: backtest} listed in corrections.json and not tested again since (its record's run.md unchanged)."""
    p = path(run, root)
    ideas = json.loads(p.read_text()).get("ideas", {}) if p.exists() else {}
    return {i: x["backtest"] for i, x in ideas.items()
            if record_sha(root / "04_backtest" / run / "backtests" / x["backtest"]) == x["record_sha"]}


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--run", required=True)
    args = a.parse_args()
    if not args.run.endswith("_run"):
        sys.exit("a run name ends in _run")
    found = write(args.run)
    n = sum(len(x["windows"]) for x in found.values())
    print(f"{args.run}: {len(found)} tested ideas read corrected data ({n} windows)")


if __name__ == "__main__":
    sys.path.insert(0, str(COMMON))  # the pinned environment (common/pinned_environment.md)
    import pinned
    pinned.ensure()
    main()
