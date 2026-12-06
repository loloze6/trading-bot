"""Topic 63's measure: v16's candidates and rules, rule 2's box condition read as evidence (a box fails only when its
t <= -2, step 5's level), against today's (a box fails when its mean <= 0). Writes nothing in the repository."""
import json, math, sys
sys.path.insert(0, "orchestration/combine/helper")
import boxes as bx, update as up, combine as cb

def box_t(record):
    b = bx.coin_days(record)
    b["regime"] = bx.day_regimes(b, record, bx.DATA)
    b["next_return"] = b.groupby(["coin", "window"]).value.shift(-1) / b.value - 1
    held = b[b.regime.notna() & (b.position.abs() > 1e-9)].copy()
    held["side"] = held.position.gt(0).map({True: "long", False: "short"})
    out = {}
    for (p, s), g in held.groupby(["regime", "side"]):
        x = g.next_return.dropna()
        out[(p, s)] = x.mean() / x.std() * math.sqrt(len(x)) if len(x) > 1 and x.std() > 0 else float("nan")
    return out

books = json.loads((cb.REG / "books.json").read_text()); rows = {r["key"]: r for r in books}
keys = json.load(open("orchestration/combine/portfolios/v16/portfolio.json"))["candidates"]
c = up.cells(rows, keys)
known = c[c.regime.notna()].copy()
ts = {}
for k in known[known.in_boxes].key.unique():
    ts[k] = box_t(up.record_dir(rows[k]))
known["t"] = [ts.get(k, {}).get((p, s), float("nan")) for k, p, s in zip(known.key, known.regime, known.box_side)]
related = cb.related_on(rows, up.COMMON, bx.DATA)
out = {}
for name, ret in (("today: mean above 0", known["return"]),
                  ("evidence: t above -2", known["t"].map(lambda t: -1.0 if t <= -2 else 1.0))):
    k2 = known.copy(); k2["return"] = ret
    w, boxes, crowd, log = cb.choose([rows[k] for k in keys], k2, related=related)
    m = up.measure(w, rows)
    out[name] = {"books": sorted(w), "weights": w, "measures": m, "left_out": log}
    v = m.get("this version") or {}
    print(name, len(w), "books |", {x: v.get(x) for x in v if not isinstance(v.get(x), (list, dict))}, "| at 20%:", v.get(up.AT_FALL))
a, b = (set(out[n]["books"]) for n in out)
print("enter under evidence:", sorted(x.split("__")[1][:70] for x in b - a))
print("leave under evidence:", sorted(x.split("__")[1][:70] for x in a - b))
for n in out:
    for l in out[n]["left_out"]:
        if "related to" in l and l.rsplit(": ", 1)[1] in (b - a) | (a - b): pass
json.dump({n: {"books": v["books"], "measures": v["measures"], "left_out": v["left_out"]} for n, v in out.items()},
          open(sys.argv[1], "w"), indent=1, default=str)
