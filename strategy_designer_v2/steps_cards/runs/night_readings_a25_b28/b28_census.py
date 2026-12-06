"""B28: where the workflow's texts name a regime, and where a sentence reads its name as a forecast (a candidate list,
classified by hand in the run's reading).

  python3 runs/night_readings_a25_b28/b28_census.py      writes runs/night_readings_a25_b28/b28_census.csv

Texts read: the writers' prompts (01_brief/helper/system_prompt.md, 02_ideation/helper/system_prompt.md, the step 7
lines' prompts 07*/helper/*.md, 07_common/helper/*.md), the briefs (01_brief/briefs/*.md), and the ideas of the last
3 days (the runs started 2026-12-02 23:58 to 2026-12-03 13:23 UTC by their loop journals: night20261203_r01..r04,
loop20261203b_r02, r03, r05). One row per sentence that names a regime's trend word (rising, falling, choppy) in a
regime sense; flagged `forecast_wording` when the same sentence also says the move goes on (keep/continue/persist/...).
"""
import csv, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
RUNS = ["night20261203_r01_run", "night20261203_r02_run", "night20261203_r03_run", "night20261203_r04_run",
        "loop20261203b_r02_run", "loop20261203b_r03_run", "loop20261203b_r05_run"]
REGIME = re.compile(r"\b(rising|falling|choppy)\b(?:[ ,]+(calm|agitated))?\s*(market|regime|profile|box|coins?|period|trend)?", re.I)
NAMED = re.compile(r"\b(in an? |the |a )?(rising|falling|choppy)(,? (calm|agitated))? (market|regime|profile|box|period)\b|"
                   r"\bregime[: ]+\"?(rising|falling|choppy)|\b(rising|falling|choppy) (calm|agitated)\b", re.I)
FORECAST = re.compile(r"\bkeeps? (falling|rising|going|dropping|declining|sliding)\b|\bcontinu\w* (to )?(fall|rise|drop|decline|slide|lower|higher|down|up)|"
                      r"\b(fall|decline|rise|slide|trend|downtrend|uptrend|selling|move)s? (continues|persists|carries on|goes on|extends)|"
                      r"\bwill (keep|continue|fall|rise|go on)|\bfurther (fall|decline|downside|losses|drop)|\bmore downside\b|"
                      r"\bthe (fall|decline|trend|rise) (is likely to |tends to )?(continue|persist|extend)", re.I)


def sentences(text):
    text = re.sub(r"\s+", " ", text)
    return re.split(r"(?<=[.!?])\s+|\s+-\s+(?=[A-Z])", text)


def files():
    for f in [STEPS / "01_brief/helper/system_prompt.md", STEPS / "02_ideation/helper/system_prompt.md"]:
        yield "prompt", f
    for f in sorted(STEPS.glob("07*/helper/*.md")):
        yield "prompt", f
    for f in sorted((STEPS / "01_brief/briefs").glob("*.md")):
        yield "brief", f
    for r in RUNS:
        for f in sorted((STEPS / "02_ideation" / r / "ideas").glob("*.md")):
            yield "idea (last 3 days)", f
        for f in sorted((STEPS / "01_brief" / r / "briefs").glob("*.md")):
            yield "brief of the last 3 days' runs", f


def main():
    rows, counts = [], {}
    for kind, f in files():
        n_named = n_fc = 0
        for s in sentences(f.read_text(errors="ignore")):
            if not NAMED.search(s):
                continue
            n_named += 1
            fc = bool(FORECAST.search(s))
            n_fc += fc
            rows.append({"kind": kind, "file": str(f.relative_to(STEPS)), "forecast_wording": int(fc), "sentence": s[:600]})
        c = counts.setdefault(kind, [0, 0, 0, 0])
        c[0] += 1; c[1] += n_named > 0; c[2] += n_named; c[3] += n_fc
    with open(HERE / "b28_census.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["kind", "file", "forecast_wording", "sentence"]); w.writeheader(); w.writerows(rows)
    for k, (files_, with_, named, fc) in counts.items():
        print(f"{k}: files {files_}, naming a regime {with_}, sentences naming one {named}, with forecast wording {fc}")


if __name__ == "__main__":
    main()
