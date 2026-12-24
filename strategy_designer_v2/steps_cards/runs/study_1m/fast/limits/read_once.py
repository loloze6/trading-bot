"""Runs final.py `read` as committed, unchanged, and keeps the trades of each reading (STUDY_CACHE/final_trades_*.pkl) so that the worst hour and the worst fall can be valued by the minute without a second reading.
  STUDY_CACHE=DIR VENV_PYTHON limits/read_once.py"""
import runpy, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); import book, sim
first = book.result
def result(rule, name, *a, **k): r = first(rule, name, *a, **k); r[1].to_pickle(sim.CACHE.parent / f"final_trades_{name.replace(' ', '_')}.pkl"); return r
book.result = result; sys.argv = ["final.py", "read"]; runpy.run_path(str(Path(__file__).resolve().parent / "final.py"), run_name="__main__")
