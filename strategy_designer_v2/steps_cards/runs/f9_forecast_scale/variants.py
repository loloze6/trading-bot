"""F9: write the emulated records (emulate.py) of 074-01 and 092-01 under each rule of rules.py, into
SCRATCH_DIR/emu_<074|092>_<rule>/<id>/chart_bars.csv.gz, for measure.py. The rule "as_is" rebuilt and emulated is the
baseline a variant is compared with (the same approximations on both sides).

  VENV_PYTHON variants.py SCRATCH_DIR
"""
import gzip, sys
from pathlib import Path
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import rules as R  # noqa: E402
from emulate import emulate  # noqa: E402

scratch = Path(sys.argv[1]).resolve()
built = {R.I074: R.rules_074(R.series_074(scratch))[0], R.I092: R.rules_092(R.REC[R.I092])[0]}
for i, res in built.items():
    for rule in ("as_is", "target10", "nonzero10", "speaking10"):
        new = {c: f[rule] for c, f in res.items()}
        d = emulate(R.REC[i], new)
        dest = scratch / f"emu_{i[:3]}_{rule}" / i
        dest.mkdir(parents=True, exist_ok=True)
        (dest / "chart_bars.csv.gz").write_bytes(gzip.compress(d.to_csv(index=False).encode(), mtime=0))
        print(i[:6], rule, len(d), flush=True)
