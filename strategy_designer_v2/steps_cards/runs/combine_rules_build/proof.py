"""COMBINE_RULES_BUILD's proofs (runs/COMBINE_RULES_BUILD_RUN.md): (b) the new combine code on the quick calculation's
fixed input (the 97 candidates naming no market + the replay's 25, built as portfolio_rules_quick/rules.py builds
them), compared with one_generation.json's entry "no rule 3, shared days 0.6"; (c) what update.py's selection gives on
today's register candidates, compared with v6, without writing anything in portfolios/.
Why this cannot leak: it reads finished records after the fact. Writes only proof.json beside it."""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
for p in ("orchestration/combine/helper", "orchestration/ideas_similarities_check/helper"):
    sys.path.insert(0, str(STEPS / p))
import update as up, combine as cb
from ideas_similarities_check import book_side

books = json.loads((cb.REG / "books.json").read_text()); rows = {r["key"]: r for r in books}
base = up.candidates(books)
ORD = {o["key"].replace("/", "__") for o in json.load(open(STEPS / "topics/57_review/regime_retest/order.json"))}
nomarket = [k for k in base if k not in ORD]
new = []
for f in sorted((STEPS / "orchestration/common_record").glob("replay_*/*.json")):
    r = json.loads(f.read_text()); run, rid = f.parent.name, f.stem; key = f"{run}__{rid}"
    rows[key] = {"key": key, "run": run, "id": rid, "bar": rid.rsplit("_", 1)[1], "kind": "paying",
                 "side": book_side(STEPS / "04_backtest" / run / "backtests" / rid), "made_utc": r.get("made_utc", ""),
                 "common_step5": r["step5"]["status"], "common_step6": r["step6"]["status"]}
    if up.has_common_record(rows[key]): new.append(key)
keys = sorted(nomarket + new)
print("fixed input:", len(nomarket), "naming no market +", len(new), "replay =", len(keys), flush=True)
_, w, _, _, log = up.select(keys, rows)
ref = json.loads((STEPS / "runs/portfolio_rules_quick/one_generation.json").read_text())["no rule 3, shared days 0.6"]
want = ref["books"]
same_books = set(w) == set(want)
max_dw = max(abs(w.get(k, 0) - want.get(k, 0)) for k in set(w) | set(want))
m = up.measure(w, rows)["this version"]
b = {"books": len(w), "same_books": same_books, "max_weight_difference": max_dw,
     "only_new": sorted(set(w) - set(want)), "only_quick": sorted(set(want) - set(w)),
     "sharpe": m["sharpe"], "worst_fall": m["worst_fall"], "yearly": m["yearly"], "at_20pct": m[up.AT_FALL],
     "quick": {k: ref["measures"][k] for k in ("sharpe", "worst_fall", "yearly", "at_worst_fall_20pct")}}
print("(b)", json.dumps(b), flush=True)

# (c) today's register candidates, by update.py's selection, not written
rows = {r["key"]: r for r in books}
_, w6new, _, _, log6 = up.select(base, rows)
v6 = json.loads((up.PORTFOLIOS / "v6" / "portfolio.json").read_text())
w6 = {x["key"]: x["weight"] for x in v6["books"]}
m6 = up.measure(w6new, rows)
c = {"candidates": len(base), "v6_candidates": len(v6["candidates"]), "same_list_as_v6": sorted(v6["candidates"]) == base,
     "books_new_rules": len(w6new), "books_v6": len(w6), "kept_from_v6": sorted(set(w6) & set(w6new)),
     "entered": sorted(set(w6new) - set(w6)), "left": sorted(set(w6) - set(w6new)),
     "weights": {k: round(x, 4) for k, x in sorted(w6new.items())},
     "measures": {k: v for k, v in m6["this version"].items() if k != "coins"}, "holding_sharpe": m6[up.HOLDING]["sharpe"],
     "ready": m6["ready"], "left_out": log6}
print("(c)", json.dumps({k: v for k, v in c.items() if k not in ("left_out", "weights")}), flush=True)
(HERE / "proof.json").write_text(json.dumps({"b": {**b, "weights": {k: round(x, 6) for k, x in sorted(w.items())}}, "c": c}, indent=1, default=str))
