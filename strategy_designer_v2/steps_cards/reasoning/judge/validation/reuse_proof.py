"""The proof that the judge reuses the portfolio creation's code without a change of behaviour (reading.md, "The judge
reuses the portfolio creation's code", R1 to R5). Run once before the change and once after, then compare:

    VENV_PYTHON reasoning/judge/validation/reuse_proof.py OUT_DIR
    diff -r BEFORE_DIR AFTER_DIR

Writes one JSON file per output; run times, commits and build times are left out (they differ by nature).
"""
import json, sys
from pathlib import Path

STEPS = Path(__file__).resolve().parents[3]
for _p in (STEPS / "common", STEPS / "reasoning/judge/helper", STEPS / "reasoning/replay/helper/parts",
           STEPS / "orchestration/combine/helper"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

import pandas as pd  # noqa: E402

OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)
CHANGES = Path(__file__).resolve().parent / "changes"


def write(name, obj):
    (OUT / f"{name}.json").write_text(json.dumps(obj, indent=1, default=str, sort_keys=False) + "\n")


def r1_judge():
    import judge as jg
    for f in sorted(CHANGES.glob("*.json")):
        res = jg.judge(json.loads(f.read_text()))
        res.pop("seconds", None)
        write(f"R1_judge_{f.stem}", res)


def r2_choose():
    import combine as cb
    import update as up
    v = cb.FUNC / "portfolios" / "v21"
    cells = pd.read_csv(v / "boxes.csv")
    cells = cells[cells.regime.notna()].copy()
    cells["in_boxes"] = cells.in_boxes.astype(bool)
    rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
    keys = [k for k in dict.fromkeys(cells.key) if k in rows]
    w, boxes, crowd, log = cb.choose([rows[k] for k in keys], cells, related=cb.related_on(rows, up.COMMON))
    write("R2_choose_v21", {"weights": w, "boxes": boxes, "crowd": {f"{p} | {s}": n for (p, s), n in crowd.items()}, "log": log})


def r3_sizing():
    import sizing as sz
    res = sz.for_version("v21")
    for k in ("commit", "made_utc"):
        res.pop(k)
    write("R3_sizing_v21", res)


def r4_book():
    import portfolio_book as pb
    B = pb.Book(538.0, pb.LIVE)
    w = dict(B.weights)
    one_out = {k: v for k, v in w.items() if k != sorted(w)[0]}
    out = {}
    for name, ww in (("file", None), ("one_out", one_out)):
        for start in (None, pb.SPLIT):
            f = B.version_factors(ww, None, start)
            out[f"version_factors {name} {start}"] = f
            out[f"factors_fall {name} {start}"] = B.factors_fall(ww, None, start)
            cs = B.file["coin_scaling"]
            for fname, cf, corr in (("at the file's factors", cs["coin_scalar"], cs["correlation_factor"]),
                                    ("at the measured factors", f["coin_factor"], f["correlation_factor"])):
                cf = {c: cf.get(c + "USD", cs["default_scalar"]) for c in B.coins} if fname.startswith("at the file") else cf
                V = B.at_factors(cf, corr)
                out[f"at_factors {fname} {name} {start}: factors_fall"] = V.factors_fall(ww, None, start)
                out[f"at_factors {fname} {name} {start}: m"] = [float(x) for x in V.m[:50]]
    write("R4_book_live", out)


def r5_step5():
    import step5
    import portfolio_book as pb
    B = pb.Book(538.0, pb.LIVE)
    leaving = [k for k in B.weights if pb.short(k).startswith("018-05.b1")]
    write("R5_step5_weights_after", {"leaving": leaving, "weights": step5.weights_after({}, None, leaving)})


if __name__ == "__main__":
    import pinned
    pinned.ensure()
    for f in (r4_book, r3_sizing, r2_choose, r5_step5, r1_judge):
        f()
        print("done", f.__name__, flush=True)
