"""REGISTER_ONE_GENERATION: the register before (a saved copy, argv[1]) and after (the working tree), entry by entry.
Writes compare.json beside it and prints the reading's numbers."""
import gzip, json, sys
from collections import Counter
from pathlib import Path
HERE = Path(__file__).resolve().parent; STEPS = HERE.parents[1]
sys.path.insert(0, str(STEPS / "orchestration" / "combine" / "helper"))
import update as up  # noqa: E402
before, after = Path(sys.argv[1]), STEPS / "orchestration" / "ideas_similarities_check" / "register"
B = {r["key"]: r for r in json.loads((before / "books.json").read_text())}
A = {r["key"]: r for r in json.loads((after / "books.json").read_text())}
order = {d["key"].replace("/", "__") for d in json.loads((STEPS / "topics/57_review/regime_retest/order.json").read_text())}
left, entered, stay = sorted(set(B) - set(A)), sorted(set(A) - set(B)), sorted(set(A) & set(B))
rb = json.loads((HERE / "rebuild.json").read_text())
out = {"books": {"before": len(B), "after": len(A)},
       "kinds": {"before": Counter(r["kind"] for r in B.values()), "after": Counter(r["kind"] for r in A.values())},
       "left": len(left), "left_kinds": Counter(B[k]["kind"] for k in left),
       "left_not_in_order_json": [k for k in left if k not in order],
       "in_order_json_still_in_register": [k for k in A if k in order],
       "entered": len(entered), "entered_kinds": Counter(A[k]["kind"] for k in entered),
       "entered_not_replay": [k for k in entered if not A[k]["run"].startswith("replay_")]}
same = [k for k in stay if json.dumps(B[k], sort_keys=True) == json.dumps(A[k], sort_keys=True)]
out["stay"] = len(stay); out["stay_rows_identical"] = len(same)
out["stay_rows_differing"] = {k: sorted(f for f in set(B[k]) | set(A[k]) if B[k].get(f) != A[k].get(f)) for k in stay if k not in same}
ret_diff = []
for k in stay:
    f, g = before / "returns" / f"{k}.csv.gz", after / "returns" / f"{k}.csv.gz"
    if f.exists() or g.exists():
        if not (f.exists() and g.exists()) or gzip.decompress(f.read_bytes()) != gzip.decompress(g.read_bytes()):
            ret_diff.append(k)
out["committed_returns_differing"] = ret_diff
skipped = set(rb["not_compared_here"])
moved = Counter(); pair_diff = 0; pairs = 0
for k in stay:
    if k in skipped:
        continue
    cb_, ca = (json.loads((d / "comparisons" / f"{k}.json").read_text()) for d in (before, after))
    for f in ("nearest_relative", "nearest_held"):
        nb, na = cb_.get(f), ca.get(f)
        moved[(f, "same" if (nb and nb["other"]["key"]) == (na and na["other"]["key"]) else "moved")] += 1
    ob = {o["other"]["key"]: o for o in cb_["others"]}
    for o in ca["others"]:
        p = ob.get(o["other"]["key"])
        if p is None:
            continue
        pairs += 1
        x = {k2: v for k2, v in o.items() if k2 != "other"}; y = {k2: v for k2, v in p.items() if k2 != "other"}
        if json.dumps(x, sort_keys=True) != json.dumps(y, sort_keys=True):
            pair_diff += 1
out["nearest"] = {f"{a} {b}": n for (a, b), n in sorted(moved.items())}
out["pairs_with_same_two_books"] = pairs; out["pairs_differing"] = pair_diff
out["not_compared_here"] = len(skipped)
out["stale_comparisons_naming_a_book_that_left"] = [k for k in skipped if any(
    (json.loads((after / "comparisons" / f"{k}.json").read_text()).get(f) or {}).get("other", {}).get("key") in set(left)
    for f in ("nearest_relative", "nearest_held"))]
out["candidates"] = {"before": len(up.candidates(list(B.values()))), "after": len(up.candidates(list(A.values())))}
(HERE / "compare.json").write_text(json.dumps(out, indent=1, default=dict) + "\n")
print(json.dumps(out, indent=1, default=dict))
