"""REGIME_CONTRACT proof, step 5: does a measure.py program compute a regime? Checked by code (the program's syntax
tree), not by reading: a regime calculation needs a window of 60 bars or more (the old rule's 60-day change, the new
rule's 90-, 200- and 365-day windows), so a program computes one when it calls rolling, ewm, pct_change, diff or shift
with a window of 60 or more (a number, or a name set to one), or names the market profile. It reads the record's
regime when it names a regime column. No data is read.

  python3 check_program.py measure.py [...]          one line per program, and the counts
  python3 check_program.py --stored                  every stored program whose plan names a regime (the baseline)
"""
import ast, re, sys
from pathlib import Path

STEPS = Path(__file__).resolve().parents[2]
WINDOW_CALLS = {"rolling", "ewm", "pct_change", "diff", "shift", "expanding_window"}
LONG = 60


def numbers(tree):
    """Names set to a number anywhere in the program (N = 200)."""
    out = {}
    for n in ast.walk(tree):
        if isinstance(n, ast.Assign) and isinstance(n.value, ast.Constant) and isinstance(n.value.value, (int, float)):
            for t in n.targets:
                if isinstance(t, ast.Name):
                    out[t.id] = n.value.value
    return out


def value(node, names):
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value
    if isinstance(node, ast.Name):
        return names.get(node.id)
    if isinstance(node, ast.UnaryOp) and isinstance(node.operand, ast.Constant):
        return node.operand.value
    return None


def check(code):
    """(long-window calls found, profile named, regime columns read)."""
    tree = ast.parse(code)
    names = numbers(tree)
    long_calls = []
    for n in ast.walk(tree):
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr in WINDOW_CALLS:
            args = list(n.args) + [k.value for k in n.keywords if k.arg in ("window", "periods", "span", "com", "halflife")]
            v = [value(a, names) for a in args]
            if any(isinstance(x, (int, float)) and not isinstance(x, bool) and abs(x) >= LONG for x in v):
                long_calls.append(f"{n.func.attr}({', '.join(str(x) for x in v)}) line {n.lineno}")
    words = {s.value.lower() for s in ast.walk(tree) if isinstance(s, ast.Constant) and isinstance(s.value, str)} | \
            {n.id.lower() for n in ast.walk(tree) if isinstance(n, ast.Name)}
    profile = any("profile" in w for w in words)
    reads = any(w in ("regime_trend", "regime_agitation") for w in words)
    return long_calls, profile, reads


def stored():
    for m in sorted(STEPS.glob("05_verification/*_run/verdicts/*/measure.py")):
        run, rid = m.parts[-4], m.parent.name
        plan = STEPS / "03_test_plan" / run / "plans" / f"{rid}.md"
        if plan.exists() and re.search(r"^Regime:", plan.read_text(), re.M):
            yield m


def main():
    files = list(stored()) if sys.argv[1:] == ["--stored"] else [Path(a) for a in sys.argv[1:]]
    computes = reads = 0
    for f in files:
        try:
            calls, profile, rd = check(f.read_text())
        except SyntaxError:
            print(f"{f}: unreadable"); continue
        c = bool(calls or profile)
        computes += c; reads += rd
        if len(files) < 20 or c is False:
            print(f"{f.relative_to(STEPS) if f.is_relative_to(STEPS) else f}: computes a regime: {'yes' if c else 'no'}"
                  f"{' (' + '; '.join(calls[:3]) + (', the profile named' if profile else '') + ')' if c else ''}; "
                  f"reads the regime columns: {'yes' if rd else 'no'}")
    print(f"programs: {len(files)}; computing a regime: {computes}; reading the regime columns: {reads}")


if __name__ == "__main__":
    main()
