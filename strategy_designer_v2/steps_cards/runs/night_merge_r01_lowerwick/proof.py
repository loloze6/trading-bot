"""One-off proof (runs/NIGHT_MERGE_R01_LOWERWICK_RUN.md): LowerWickComponent at several versions gives the same value,
bar by bar, on every bar of every non-final cached Kraken coin, for every parameter set a config uses
(runs/night_merge_fixes/same_output.py's parameter sets, bars and equality: exact, or both NaN).

  VENV_PYTHON runs/night_merge_r01_lowerwick/proof.py COMBINED_FILE      (from the repository root)

The versions: BEFORE (860e904a7b7, the class before both runs), R02 (2f9eae86540, the working branch before this merge: r02's class, merged), R01
(loop20261203b_r01_run's), COMBINED (the file given). A parameter set every compared version refuses at build is
reported as "refused by both" (the same outcome: the backtest stops).
"""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "night_merge_fixes"))
import same_output as S  # noqa: E402

CLS = "LowerWickComponent"
BEFORE, R02, R01 = "860e904a7b7", "2f9eae86540", "origin/loop20261203b_r01_run"


def build(src):
    return S.H.load_class_from_source(src, CLS)


def refused(cls, p):
    try:
        cls(parameters=json.loads(p))
        return None
    except ValueError as e:
        return str(e)


def compare(label, old_src, new_src, sets, data):
    old, new = build(old_src), build(new_src)
    total = 0
    for bar, p in sets:
        ro, rn = refused(old, p), refused(new, p)
        if ro or rn:
            same = bool(ro) and bool(rn)
            print(f"{label} | {bar} | {p} | refused by {'both' if same else 'ONE side only'}: {ro or rn}", flush=True)
            total += 0 if same else 1
            continue
        data.setdefault(bar, S.bars(bar))
        n = diff = 0
        for coin, d in data[bar].items():
            x, y = S.H.values_on(old, json.loads(p), d), S.H.values_on(new, json.loads(p), d)
            n += len(x)
            diff += len(x) != len(y) or sum(not (u == v or (u != u and v != v)) for u, v in zip(x, y))
        total += diff
        print(f"{label} | {bar} | {p} | {len(data[bar])} coins | {n} bars | {diff} differ", flush=True)
    return total


def main():
    comb = Path(sys.argv[1]).read_text()
    src = {k: S.source(k) for k in (BEFORE, R02, R01)}
    sets = {k: S.param_sets(CLS, [k]) for k in (BEFORE, R02, R01)}
    sets[BEFORE] = sorted(set(sets[BEFORE]) | {("1d", '{"relative_to": "close"}')})   # the spec's other setting
    own = lambda k: [s for s in sets[k] if s not in sets[BEFORE]]
    data, total = {}, 0
    print("# 1. each run's class against the class before both, on every existing config's parameters (and {}, and the spec's {\"relative_to\": \"close\"})")
    total += compare("R02 vs BEFORE", src[BEFORE], src[R02], sets[BEFORE], data)
    total += compare("R01 vs BEFORE", src[BEFORE], src[R01], sets[BEFORE], data)
    print("# 2. the combined class against the class before both, every existing config")
    total += compare("COMBINED vs BEFORE", src[BEFORE], comb, sets[BEFORE], data)
    print("# 3. the combined class against r02's class, r02's own configs")
    total += compare("COMBINED vs R02", src[R02], comb, own(R02), data)
    print("# 4. the combined class against r01's class, r01's own configs")
    total += compare("COMBINED vs R01", src[R01], comb, own(R01), data)
    print("# 5. r02's and r01's classes on the same setting (base_period 20, range): the same formula")
    total += compare("R01 vs R02", src[R02], src[R01], own(R02), data)
    print(f"TOTAL differ: {total}")


if __name__ == "__main__":
    main()
