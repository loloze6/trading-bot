"""B23 proof: step 3's code, old or new, on one idea with a FIXED model answer (the fixed input is the idea, its brief
and the model's answer). `--capture FILE` calls the model once and saves its answer; `--answer FILE` replays it.
  python3 step3_fixed_answer.py MAKE_TEST_PLAN_PY IDEA --briefs-dir D --plans-dir OUT (--capture F | --answer F)"""
import importlib.util, sys
from pathlib import Path

path, rest = sys.argv[1], sys.argv[2:]
mode, f = (rest[-2], Path(rest[-1]))
spec = importlib.util.spec_from_file_location("make_test_plan", path)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
real = m.call
if mode == "--capture":
    def call(model, system, request):
        text, cost = real(model, system, request); f.write_text(text); print(f"captured, {cost:.4f} USD"); return text, cost
else:
    def call(model, system, request):
        return f.read_text(), 0.0
m.call = call
sys.argv = [path] + rest[:-2]
m.main()
