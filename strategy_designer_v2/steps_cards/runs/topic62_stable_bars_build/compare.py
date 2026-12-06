"""Topic 62 build, the proof's comparison (2026-12-04): two common records of one plan (OLD: the base code, 2 x
required_bars loaded in days; NEW: this build, stable_bars loaded in bars), compared file by file on the coin-windows
both hold. Per window: bars.csv.gz, trades.json.gz, forecast_distribution.csv byte for byte (decompressed);
metrics.json and manifest.json as JSON, the differing key paths listed. Not compared: the coin's windows/ folder
(engine log, protocol summary over the coin's windows: its window set differs where windows are added).
Run: python3 compare.py OLD_DIR NEW_DIR [OUT.json]"""
import gzip, json, sys
from pathlib import Path


def read(p):
    return gzip.decompress(p.read_bytes()) if p.suffix == ".gz" else p.read_bytes()


def paths(a, b, at=""):
    """The key paths where two JSON values differ."""
    if isinstance(a, dict) and isinstance(b, dict):
        out = []
        for k in sorted(set(a) | set(b)):
            out += paths(a.get(k, "<absent>"), b.get(k, "<absent>"), f"{at}.{k}")
        return out
    if isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
        out = []
        for i, (x, y) in enumerate(zip(a, b)):
            out += paths(x, y, f"{at}[]")
        return sorted(set(out))
    return [] if a == b else [at or "."]


def windows(d):
    return {(c.name, w.name) for c in d.iterdir() if c.is_dir() for w in c.iterdir() if w.is_dir() and w.name[1:].isdigit()}


old, new = Path(sys.argv[1]), Path(sys.argv[2])
wo, wn = windows(old), windows(new)
shared = sorted(wo & wn)
res = {"old_coin_windows": len(wo), "new_coin_windows": len(wn), "shared": len(shared),
       "added": sorted(f"{c} {w}" for c, w in wn - wo), "removed": sorted(f"{c} {w}" for c, w in wo - wn),
       "byte_identical": {}, "differs": {}, "json_key_paths_differing": {}}
for c, w in shared:
    for f in sorted({p.name for p in (old / c / w).iterdir()} | {p.name for p in (new / c / w).iterdir()}):
        a, b = old / c / w / f, new / c / w / f
        if not a.exists() or not b.exists():
            res["differs"].setdefault(f, []).append(f"{c} {w} (missing on one side)")
            continue
        if f.endswith(".json"):
            for k in paths(json.loads(read(a)), json.loads(read(b))):
                res["json_key_paths_differing"].setdefault(f"{f}:{k}", []).append(f"{c} {w}")
            continue
        same = read(a) == read(b)
        res["byte_identical"].setdefault(f, [0, 0])[0 if same else 1] += 1
        if not same:
            res["differs"].setdefault(f, []).append(f"{c} {w}")
summary = dict(res, added=len(res["added"]), removed=len(res["removed"]),
               differs={k: len(v) for k, v in res["differs"].items()},
               json_key_paths_differing={k: len(v) for k, v in res["json_key_paths_differing"].items()})
print(json.dumps(summary, indent=1))
if len(sys.argv) > 3:
    Path(sys.argv[3]).write_text(json.dumps(res, indent=1))
