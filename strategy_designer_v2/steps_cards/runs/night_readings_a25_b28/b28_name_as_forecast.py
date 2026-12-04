"""B28: sentences where the regime's name alone is the forecast: "in a falling ... market, a coin keeps falling" (the
regime phrase followed directly by the price, or the decline, going on in the name's direction, with no other signal
between). Texts: those of b28_census.py, and for scale every idea file of 02_ideation.
  python3 runs/night_readings_a25_b28/b28_name_as_forecast.py     writes b28_name_as_forecast.csv"""
import csv, re
from pathlib import Path
HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
import importlib.util
spec = importlib.util.spec_from_file_location("census", HERE / "b28_census.py"); census = importlib.util.module_from_spec(spec)
spec.loader.exec_module(census)
P = re.compile(r"in an? (falling|rising|calm,? falling|calm,? rising|agitated,? falling|agitated,? rising)(?:,? (?:calm|agitated))?"
               r"(?: or (?:calm|agitated))?,? (?:market|regime|downtrend|uptrend|profile)(?:,? (?:calm or agitated|of any agitation))?,? "
               r"(?:a coin|coins|the coin|a coin's (?:decline|fall|rise|move)|prices?|the (?:decline|fall|rise|downtrend|uptrend|selling))"
               r"\s+(?:\w+\s+){0,2}?(keeps? (?:falling|rising|sliding|going)|continues?|carr(?:y|ies) on|persists?|goes on|extends?|falls? further|rises? further|drifts? (?:lower|down|higher|up))", re.I)
def texts():
    for kind, f in census.files():
        yield kind, f
    for f in sorted((STEPS / "02_ideation").glob("*_run/ideas/*.md")):
        yield "idea (any run)", f
    for f in sorted((STEPS / "02_ideation").glob("validation/**/*.md")):
        yield "idea (any run)", f
rows, files = [], {}
for kind, f in texts():
    t = re.sub(r"\s+", " ", f.read_text(errors="ignore"))
    for m in P.finditer(t):
        s = t[max(0, t.rfind(".", 0, m.start()) + 1): t.find(".", m.end()) + 1].strip()
        rows.append({"kind": kind, "file": str(f.relative_to(STEPS)), "trend": m.group(1).split()[-1].lower(), "sentence": s[:400]})
        files.setdefault(kind, set()).add(str(f.relative_to(STEPS)))
with open(HERE / "b28_name_as_forecast.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=["kind", "file", "trend", "sentence"]); w.writeheader(); w.writerows(rows)
for k, v in files.items():
    print(k, "files", len(v), "sentences", sum(r["kind"] == k for r in rows))
