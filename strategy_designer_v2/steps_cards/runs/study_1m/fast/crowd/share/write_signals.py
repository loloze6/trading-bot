"""Every signal of the crowd direction, failed ones too, in the common format (fast.share_signal): share/signals/<name>.csv.gz, days to 2021, one row a change.
  STUDY_CACHE=/root/crowd_data VENV_PYTHON -W ignore runs/study_1m/fast/crowd/share/write_signals.py
Ranked rules give a way between -1 and 1. Why this can't leak: `known_at` is the close of the bar that decided (fast.share_signal); each rule's own note is in crowd.py, minutes.py, more.py."""
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import crowd as K, minutes as M, more as R; fast = K.fast; HOURS = {"noticed": 72, "looked_up": 72, "anchor": 120, "winners": 120, "lottery": 120, "crowded": 120}
def one(n):
    if n in ("worst", "first", "ends"): px = R.quarters(); w = getattr(M, n)(px, 4); n = "panic_worst15" + ("" if n == "worst" else "_" + n)
    elif n == "alone": px = fast.panel("1h"); w = R.alone(px)
    elif n == "habit_day": px = fast.panel("1d"); w = R.habit(px, 2.5, 1, 30)[0]
    elif n == "habit_hour": px = fast.panel("1h"); w = R.habit(px, 4, 24, 720)[0]
    else: h = n in K.HOURLY; px = fast.panel("1h" if h else "1d"); w = K.signal(n, px, K.extra() if h else None)
    return n, fast.share_signal(n, w, px, HOURS.get(n, 24), folder=Path(__file__).resolve().parent)
if __name__ == "__main__":
    with ProcessPoolExecutor(4) as ex:
        for n, k in ex.map(one, K.HOURLY + K.DAILY + ["worst", "first", "ends", "alone", "habit_day", "habit_hour"]): print(n, k, end=" | ")
