"""Proof, second half: the analysis of v8 and v11 by the code BEFORE the options (the branch's base, copied for the
time of the proof as analyse_portfolio_base_tmp.py, then removed) into proof/<v>/analysis_base/, compared file by file
with the analysis by the code WITH the options at their defaults (proof/<v>/analysis/). Writes proof_base.json."""
import filecmp, gzip, json, sys
from pathlib import Path
OUT = Path(__file__).resolve().parent
STEPS = OUT.parents[1]
sys.path.insert(0, str(STEPS / "common"))
sys.path.insert(0, str(STEPS / "orchestration" / "combine" / "helper"))
sys.path.insert(0, str(STEPS / "orchestration" / "portfolio_analysis" / "helper"))
import analyse_portfolio_base_tmp as B  # noqa: E402
res = {}
for v in sys.argv[1:] or ["v8", "v11"]:
    d = OUT / "proof" / v
    B.analyse(v, out_dir=d / "analysis_base")
    files = {}
    for f in sorted((d / "analysis_base").iterdir()):
        g = d / "analysis" / f.name
        files[f.name] = (gzip.open(f).read() == gzip.open(g).read()) if f.suffix == ".gz" else filecmp.cmp(f, g, shallow=False)
    res[v] = files
    print(v, files, flush=True)
json.dump(res, open(OUT / "proof_base.json", "w"), indent=1)
