"""Stage (a), speed and memory of the feed path (record: runs/NIGHT_20261218_DATA_MECHANISM_RUN.md).

  VENV_PYTHON -I .../speed_memory.py FEEDS (comma separated, or "none")

One coin (BTCUSD), hourly bars, 2023-01-01 to 2024-12-31 (17,544 bars), through mechanism_checks.view (the engine's own
registration, pre-merge and per-bar attach). Prints the seconds and the peak resident memory of this process. Run once
per set of feeds, each in its own process.
Why this cannot leak: it reads stored files and runs no strategy."""
import resource, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import mechanism_checks as mc
feeds = [] if sys.argv[1] == "none" else sys.argv[1].split(",")
t0 = time.time()
v = mc.view("BTCUSD", 3600, feeds, "2023-01-01", "2024-12-31")
print({"feeds": feeds, "bars": len(v), "seconds": round(time.time() - t0, 1),
       "peak_rss_mb": round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024)})
