"""The direction's ranking on today's v8 (runs/RESEARCH_LOOP_BUILD_RUN.md): the money's order (no failed try) against
the ranking with today's failed tries.  VENV_PYTHON runs/research_loop_build/v8_ranking.py"""
import json, sys, time
from pathlib import Path
STEPS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(STEPS / "common"))
import pinned
pinned.ensure()
import target_box as tb

t0 = time.time()
d, v = tb.direction_file()
failed = tb.failed_tries()
zero = tb.ranking(d["table"], {})
rank = tb.ranking(d["table"], failed)
first = lambda r: next(((x["regime"], x["side"]) for x in r if x["ranked"] > 0), None)
print(f"version {v}; the analysis's box: {d['regime']}, {d['side']}")
print(f"no failed try: {first(zero)}; with today's counts: {first(rank)}; read in {time.time() - t0:.0f} s")
print("| Rank | Box | Need | Supply | Money left | Failed tries | Divided |\n|---|---|---|---|---|---|---|")
for i, x in enumerate(rank, 1):
    print(f"| {i} | {x['regime']}, {x['side']} | {x['need']:+.2f} | {x['supply']:+.2f} | {x['score']:+.2f} | {x['failed']} | {x['ranked']:+.2f} |")
