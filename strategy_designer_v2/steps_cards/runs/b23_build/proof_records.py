"""B23 proof of the records' rename: what the readers make of the stored records, written before the rename (the code
and the records as they were) and after it (the new code on the renamed records), the word "profile" read as "regime":
the regime map (the register's map file), the target box rule's table, the earlier ideas each box takes, the earlier
ideas the side pass concerns, and the idea fields step 3 reads from every idea file.
  python3 runs/b23_build/proof_records.py OUT.json"""
import hashlib, json, sys
from pathlib import Path
STEPS = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(STEPS / "common"), str(STEPS / "orchestration/ideas_similarities_check/helper")]
import lib, target_box as tb, earlier_idea_sides as eis  # noqa: E402
import ideas_similarities_check as isc  # noqa: E402

norm = lambda s: s.replace("PROFILE", "REGIME").replace("Profile", "Regime").replace("market profile", "regime").replace("profile", "regime")
reg = isc.REGISTER
mk = getattr(isc, "write_regime_map", None) or getattr(isc, "write_profile_map")
mk(reg)
mapf = reg / ("REGIME_MAP.md" if (reg / "REGIME_MAP.md").exists() and hasattr(isc, "write_regime_map") else "PROFILE_MAP.md")
names = getattr(tb, "REGIMES", None) or tb.PROFILES
c = tb.choose()
out = {"map": norm(mapf.read_text()), "choose": norm(json.dumps(c, sort_keys=True, default=str)),
       "box_ideas": {f"{p}, {s}": sorted(tb.box_ideas("b23_none_run", {("regime" if hasattr(tb, "REGIMES") else "profile"): p, "side": s}))
                     for p in names for s in ("long", "short")},
       "concerned": norm(json.dumps(eis.concerned(), sort_keys=True, default=str))}
fields = hashlib.sha256()
ideas = [f for f in sorted(STEPS.glob("*/*_run/ideas/*.md")) + sorted(STEPS.glob("07*/*_run/*/ideas/*.md"))
         if f.read_text().startswith("---\n")]
for f in ideas:
    fields.update(norm(lib.idea_fields(f.read_text())).encode())
out["idea_fields_sha"] = fields.hexdigest()
out["idea_files"] = len(ideas)
Path(sys.argv[1]).write_text(json.dumps(out, indent=1, sort_keys=True, default=str))
print({k: (len(v) if isinstance(v, (str, dict)) else v) for k, v in out.items()})
