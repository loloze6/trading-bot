"""B24 proof (f): addition.py by window, on fixed inputs (night 11, the register and common records as they are).
(1) whether the code before the build, run now, still gives the stored additions/night11.md (it was written before B23:
    the box reader then read the old 60-day profile, so the portfolios rebuilt today differ; not this build's change);
(2) the code after, run on the same inputs as the code before, gives the same whole-period row, the same strategies
    entered and left;
(3) its windows regroup the same days: per year, the windows' days add up to the year's days of (1)."""
import importlib.util, re, sys
from pathlib import Path

STEPS = Path(__file__).resolve().parents[2]
BASE = Path(sys.argv[1])          # the steps_cards folder of the commit before the build


def load(folder, name):
    sys.path.insert(0, str(folder))
    for m in ("combine", "update", "boxes"):
        sys.modules.pop(m, None)
    spec = importlib.util.spec_from_file_location(name, folder / "addition.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    sys.path.pop(0)
    return mod


old = load(BASE / "orchestration" / "combine" / "helper", "addition_old")
t_old = old.text("night11", old.addition(["night11_riserun_run"]))
stored = (STEPS / "orchestration" / "combine" / "additions" / "night11.md").read_text()
print("(1) the code before, run now, equals the stored night11.md (written before B23):", t_old == stored)
(Path(__file__).parent / "addition_night11_by_year_before.md").write_text(t_old)
new = load(STEPS / "orchestration" / "combine" / "helper", "addition_new")
t_new = new.text("night11", new.addition(["night11_riserun_run"]))
(Path(__file__).parent / "addition_night11_by_window.md").write_text(t_new)
row = lambda t, label: next(l for l in t.splitlines() if l.startswith(f"| {label} |"))
print("(2) the whole-period row is the same:", row(t_old, "all years") == row(t_new, "all years"))
tail = lambda t: t[t.index("Entered the portfolio"):]
print("    entered, left and moved the same:", tail(t_old) == tail(t_new))
years = {m.group(1): int(m.group(2)) for m in re.finditer(r"^\| (\d{4}) \| (\d+) \|", t_old, re.M)}
wins = {}
for m in re.finditer(r"^\| w\d+ \((\d{4})\) \| (\d+) \|", t_new, re.M):
    wins[m.group(1)] = wins.get(m.group(1), 0) + int(m.group(2))
print("(3) per year, the windows' days add up to the year's days:", wins == years, f"({len(years)} years)")
