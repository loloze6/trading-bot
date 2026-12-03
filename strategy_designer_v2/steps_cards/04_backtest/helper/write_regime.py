"""Each bar's regime written in a backtest record already on disk (common/regime.md, the regime's contract, rule 2):
the same writer step 4 calls for a new record (common/regime.py, write_record), for a record made before the contract
(2026-11-30), so that steps 5 and 6 read it without rerunning the engine.

  VENV_PYTHON write_regime.py RECORD [RECORD ...]

What it writes: the two columns (regime_trend, regime_agitation) appended to every window's bars.csv.gz, by the method
the record's plan declares (its `regime-method:` line; none, or the plan not on disk: the standard method), at the
record's bar size (run.md's data line); and run.md's `- Regime method:` line after its data line. A record that already
holds them is left as it is. Nothing else in the record changes (the regime's measures stay as step 4 wrote them).

Why this cannot leak: a bar's states use closes up to that bar's close, from the coin's price file.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common"))
import regime  # noqa: E402  (common/regime.py)


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for rec in sys.argv[1:]:
        n, lacking = regime.write_record(Path(rec))
        print(f"{rec}: {n} bars written ({lacking} without a price row: unknown)")


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common"))  # the pinned environment (common/pinned_environment.md)
    import pinned
    pinned.ensure()
    main()
