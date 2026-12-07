"""Part 1 of live-sizing-factors (adapted from E26 proof 2: only the folder is an argument): compare the component values, master against merged, per config x coin x component."""
import glob, json, collections
import numpy as np
from pathlib import Path
O = Path(__import__("sys").argv[1])
rows, tot = [], collections.Counter()
for fm in sorted(glob.glob(str(O / "master__*.npz"))):
    fg = fm.replace("master__", "merged__")
    a, b = np.load(fm), np.load(fg)
    _, cfg, coin = Path(fm).stem.split("__")
    assert (a["ts"] == b["ts"]).all()
    ka, kb = list(a["keys"]), list(b["keys"])
    assert ka == kb, (cfg, ka, kb)
    for j, k in enumerate(ka):
        ra, rb, va, vb = a["ready"][:, j], b["ready"][:, j], a["raw"][:, j], b["raw"][:, j]
        both = ra & rb
        same = both & ((va == vb) | (np.isnan(va) & np.isnan(vb)))
        rel = np.where(both & ~same, np.abs(va - vb) / np.maximum(np.abs(va), 1e-300), 0)
        r = dict(cfg=cfg, coin=coin, comp=k, cls=str(a["classes"][j]), bars=len(ra), ready_master=int(ra.sum()),
                 ready_merged=int(rb.sum()), ready_only_master=int((ra & ~rb).sum()), ready_only_merged=int((rb & ~ra).sum()),
                 both=int(both.sum()), identical=int(same.sum()), differ=int((both & ~same).sum()),
                 max_rel=float(rel.max()) if len(rel) else 0.0,
                 req=(int(a["required_bars"]), int(b["required_bars"])), errors=(int(a["errors"]), int(b["errors"])))
        rows.append(r)
        for f in ("both", "identical", "differ", "ready_only_master", "ready_only_merged"):
            tot[f] += r[f]
print(json.dumps(dict(tot)), "pairs", len(glob.glob(str(O / "master__*.npz"))))
bycls = collections.defaultdict(collections.Counter)
for r in rows:
    for f in ("both", "identical", "differ", "ready_only_master", "ready_only_merged"):
        bycls[(r["cls"], r["cfg"][:12], r["comp"])][f] += r[f]
for k, v in sorted(bycls.items()):
    if v["differ"] or v["ready_only_master"] or v["ready_only_merged"]:
        print(k, dict(v))
print("errors:", {(r["cfg"][:12], r["coin"]): r["errors"] for r in rows if r["errors"] != (0, 0)})
print("required_bars changed:", sorted({(r["cfg"][:12],) + r["req"] for r in rows if r["req"][0] != r["req"][1]}))
mx = [r for r in rows if r["differ"]]
for r in sorted(mx, key=lambda r: -r["max_rel"])[:5]: print("max rel", r["cfg"][:12], r["coin"], r["comp"], r["differ"], r["max_rel"])
json.dump(rows, open(O.parent / "compare_rows.json", "w"), indent=0)
