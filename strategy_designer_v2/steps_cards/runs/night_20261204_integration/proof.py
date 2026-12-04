"""The proof (NIGHT_20261204_INTEGRATION_RUN.md): v8 and v13 (the latest) rebuilt (rules 1 to 5 from their own
candidates, step 11, the analysis) with the code before the integration (BEFORE) and after it (AFTER), by rebuild.py:
every file compared byte for byte; where one differs, what differs (the analysis's "no box" rows and column, by
value). Writes proof.md beside this script.

  VENV_PYTHON runs/night_20261204_integration/proof.py BEFORE AFTER
"""
import filecmp, gzip, io, json, sys
from pathlib import Path
import pandas as pd
HERE = Path(__file__).resolve().parent
before, after = Path(sys.argv[1]), Path(sys.argv[2])
NO_BOX = ("no box, warm-up", "no box, unsettled")
L = ["# The proof: v8 and v13 rebuilt before and after the integration", "",
     "| Version | Files | Identical, byte for byte | Differing |", "|---|---|---|---|"]
detail = []
for v in ("v8", "v13"):
    files = sorted(p.relative_to(before / v) for p in (before / v).rglob("*") if p.is_file())
    diff = [str(f) for f in files if not filecmp.cmp(before / v / f, after / v / f, shallow=False)]
    L.append(f"| {v} | {len(files)} | {len(files) - len(diff)} | {', '.join(diff) or 'none'} |")
    for f in diff:
        b, a = before / v / f, after / v / f
        if f.endswith("contributions.csv.gz"):
            x, y = pd.read_csv(b), pd.read_csv(a)                  # summed by (window, book, group, category)
            keep = lambda t: t[~t.group.isin(("no box",) + NO_BOX)].sort_values(list(t.columns)).reset_index(drop=True)
            rest_same = keep(x).equals(keep(y))
            k = [c for c in x.columns if c not in ("group", "contribution", "coin_days")]
            nb_x = x[x.group.eq("no box")].groupby(k)[["contribution", "coin_days"]].sum()
            nb_y = y[y.group.isin(NO_BOX)].groupby(k)[["contribution", "coin_days"]].sum()
            split_same = (nb_x.index.equals(nb_y.index) and (nb_x.coin_days == nb_y.coin_days).all()
                          and ((nb_x.contribution - nb_y.contribution).abs() < 1e-7).all())   # the file stores each sum rounded (1e-8)
            pts = y[y.group.isin(NO_BOX)].groupby("group").contribution.sum() * 100
            detail.append(f"- {v} `{f}`: every row outside \"no box\" identical: {rest_same}; \"no box\" "
                          f"({x[x.group.eq('no box')].contribution.sum() * 100:.2f} points, "
                          f"{int(x[x.group.eq('no box')].coin_days.sum())} coin-days) split into "
                          + ", ".join(f"{g} {s:.2f}" for g, s in pts.items())
                          + f", the same coin-days and money by window, book and category: {split_same}; "
                          f"\"no box\" left after: {int(y.group.eq('no box').sum())} rows")
        elif f.endswith("analysis.md"):
            xb, ya = b.read_text().splitlines(), a.read_text().splitlines()
            gone = [l for l in xb if l not in set(ya)]; new = [l for l in ya if l not in set(xb)]
            other_gone = [l for l in gone if "no box" not in l]; other_new = [l for l in new if "no box" not in l]
            detail.append(f"- {v} `{f}`: {len(gone)} lines replaced by {len(new)}; lines not naming \"no box\" that "
                          f"differ: {len(other_gone)} gone, {len(other_new)} new"
                          + ("" if not (other_gone or other_new) else
                             " (" + "; ".join(l[:120] for l in (other_gone + other_new)[:6]) + ")"))
        else:
            detail.append(f"- {v} `{f}`: differs (see the run file)")
L += ["", "What differs, and why:", ""] + (detail or ["- nothing"])
(HERE / "proof.md").write_text("\n".join(L) + "\n")
print("\n".join(L))
