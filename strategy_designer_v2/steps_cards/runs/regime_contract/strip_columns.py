"""REGIME_CONTRACT proof W: a copy of a record made as if before the contract: the two regime columns removed from every
bars.csv.gz (the engine's text kept), and run.md's method line removed.   python3 strip_columns.py RECORD_COPY"""
import gzip, sys
from pathlib import Path

rec = Path(sys.argv[1])
for f in rec.glob("*/w*/bars.csv.gz"):
    lines = gzip.decompress(f.read_bytes()).decode().splitlines()
    assert lines[0].endswith(",regime_trend,regime_agitation")
    f.write_bytes(gzip.compress(("\n".join(l.rsplit(",", 2)[0] for l in lines) + "\n").encode()))
run = rec / "run.md"
run.write_text("".join(l for l in run.read_text().splitlines(keepends=True) if not l.startswith("- Regime method: ")))
