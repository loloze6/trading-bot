"""B24 proof (g): a run given no direction, and a run given a box only, get the same theme note (the only part of the
prompts that reads the run's direction: steps 1, 2 and every step 7 line paste it) from the code before and after the
build, byte for byte. Usage: proof_prompts.py BASE_STEPS_CARDS (the steps_cards folder of the commit before)."""
import importlib.util, json, sys, tempfile
from pathlib import Path

NEW = Path(__file__).resolve().parents[2] / "common" / "target_box.py"
OLD = Path(sys.argv[1]) / "common" / "target_box.py"


def load(path, name):
    sys.path.insert(0, str(path.parent))
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    sys.path.pop(0)
    return m


old, new = load(OLD, "tb_old"), load(NEW, "tb_new")
steps = Path(tempfile.mkdtemp())
cases = {"no_run_file": None}
runs = sorted(Path(__file__).resolve().parents[2].glob("orchestration/loop/*_run/target_box.json"))
for f in runs:                                      # every run given a box so far, its file as written
    cases[f.parent.name] = json.loads(f.read_text())
same = 0
for run, box in cases.items():
    if box is not None:
        p = steps / "orchestration" / "loop" / run / "target_box.json"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(box))
    a, b = old.theme_note(run, steps), new.theme_note(run, steps)
    same += a == b
    print(f"{run}: {'same' if a == b else 'DIFFERENT'} ({len(a)} characters)")
print(f"{same} of {len(cases)} the same, byte for byte")
