"""The diagnosis (reasoning layer, card: ../card.md). Once per campaign:

  VENV reasoning/diagnosis/helper/diagnose.py --campaign C [--portfolio P] [--model M] [--facts FACTS.md]

1. The diagnosis set (code): every comparison of helper/diagnosis_set.json is run by the comparison step,
   `reasoning/comparison/helper/compare.py SPEC.json --out RESULT.json` (the layer's contract, reasoning/README.md; found
   at that fixed path beside this step, so it works as soon as the comparison step is merged), with the portfolio P set
   in each specification. Writes diagnosis/C_run/facts.json (every specification and result) and facts.md (compact
   tables). With --facts, a facts.md given by hand is used instead (the exercise's fixed input) and nothing is run.
2. The hypotheses (one closed-book model call, common/lib.py's `call`): the facts, common/hypothesis.md's aspects and
   fields (without examples: no case-specific example in a prompt), common/trading_principles.md, the information catalogue's summary,
   and the hypotheses the campaign already gave a verdict. Writes one file per hypothesis (hypotheses/H001.json, the
   fields of common/hypothesis.md, source "diagnosis", status "open", and rests_on), call.json and answer.txt.
Code refuses only an unreadable answer (sent back once with the reason, then the step stops); minor deviations are
fixed and recorded in call.json.
"""
import argparse, hashlib, json, re, subprocess, sys, tempfile, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEP = HERE.parent                      # reasoning/diagnosis
REASONING = STEP.parent                 # reasoning
STEPS = REASONING.parent                # steps_cards
ROOT = STEPS.parents[1]                 # the repository
COMMON = STEPS / "common"
sys.path.insert(0, str(COMMON))
from lib import without_examples, frame_aspects, in_frame, OUT_OF_FRAME, LAYER_TEST_KINDS  # noqa: E402  (common/lib.py)
import portfolio_gap  # noqa: E402  (the portfolio's gap, common/portfolio_gap.md)

COMPARE = REASONING / "comparison" / "helper" / "compare.py"          # the contract's path (reasoning/README.md)
CATALOGUE = REASONING / "information" / "catalogue.md"                # the information step's summary, once merged
CATALOGUE_FIXTURE = HERE / "fixtures" / "catalogue_20261209.md"       # meanwhile (card, section 9)
LIVE = ROOT / "trading-bot" / "portfolios" / "v8_24coins" / "portfolio.json"
SET = HERE / "diagnosis_set.json"
TEST_KINDS = ("comparison", "change", "rule", "pipeline")                     # common/hypothesis.md, `test_kind`
# The layer writes only hypotheses in its frame (common/hypothesis.md, "What the reasoning layer writes"; R4): the
# others are recorded with status "out of frame", never tested by the layer.
FIELDS = ("aspect", "statement", "if_true", "if_false", "test_kind", "rests_on")
DEFAULT_MODEL = "claude-opus-5-5"


# ---------- 1. the diagnosis set ----------

def run_set(entries, portfolio, compare=COMPARE, python=sys.executable):
    """Each comparison of the set, run by compare.py on portfolio P: [{name, question, spec, result | error}]."""
    if not Path(compare).exists():
        sys.exit(f"{compare} not found: the comparison step is not merged yet (give --facts FACTS.md meanwhile)")
    out = []
    with tempfile.TemporaryDirectory() as tmp:
        for e in entries:
            spec = dict(e["spec"], portfolio=str(portfolio))
            sp, rp = Path(tmp) / f"{e['name']}.spec.json", Path(tmp) / f"{e['name']}.result.json"
            sp.write_text(json.dumps(spec, indent=1))
            p = subprocess.run([python, str(compare), str(sp), "--out", str(rp)], capture_output=True, text=True)
            item = {"name": e["name"], "question": e["question"], "spec": spec}
            if p.returncode == 0 and rp.exists():
                item["result"] = json.loads(rp.read_text())
            else:
                item["error"] = (p.stderr or p.stdout or f"exit {p.returncode}").strip()[-600:]
            out.append(item)
    return out


def fmt(v):
    """A value for a table: floats rounded for a reader (4 significant digits, one decimal above 100)."""
    if isinstance(v, bool) or v is None:
        return "" if v is None else str(v).lower()
    if isinstance(v, float):
        return f"{v:.1f}" if abs(v) >= 100 else f"{v:.4g}"
    if isinstance(v, (list, dict)):
        return json.dumps(v, separators=(",", ":"))
    return str(v).replace("|", "/").replace("\n", " ")


def table(rows, columns=None):
    """Markdown table of a list of rows (dicts, or lists with their column names)."""
    if columns is None:
        columns = []
        for r in rows:
            columns += [k for k in r if k not in columns]
        rows = [[r.get(c) for c in columns] for r in rows]
    lines = ["| " + " | ".join(map(str, columns)) + " |", "|" + "---|" * len(columns)]
    lines += ["| " + " | ".join(fmt(x) for x in r) + " |" for r in rows]
    return lines


def flat(rows):
    """A list of rows (dicts whose values are all plain), so one table."""
    return bool(rows) and all(isinstance(r, dict) and not any(isinstance(v, (list, dict)) for v in r.values())
                              for r in rows)


def render(obj, depth=0):
    """Any result, whatever its exact keys (common/comparison.md fixes its content, not its JSON shape): every list of
    rows as a table (every row and every count kept), every other value as a line, nested parts under their key."""
    lines = []
    if isinstance(obj, dict):
        if isinstance(obj.get("rows"), list) and isinstance(obj.get("columns"), list):
            lines += table(obj["rows"], obj["columns"])
            obj = {k: v for k, v in obj.items() if k not in ("rows", "columns")}
        for k, v in obj.items():
            if isinstance(v, list) and flat(v):
                lines += [f"*{k}*", *table(v)]
            elif isinstance(v, list) and v and all(isinstance(r, dict) for r in v):
                lines.append(f"*{k}*")
                for r in v:
                    lines += render(r, depth + 1)
            elif isinstance(v, dict):
                lines += [f"*{k}*", *render(v, depth + 1)]
            else:
                lines.append(f"- {k}: {fmt(v)}")
    elif isinstance(obj, list) and flat(obj):
        lines += table(obj)
    elif isinstance(obj, list) and obj and all(isinstance(r, dict) for r in obj):
        for r in obj:
            lines += render(r, depth + 1)
    else:
        lines.append(fmt(obj))
    return lines


def facts_md(facts, portfolio):
    """The facts as a reader takes them in: one section per comparison, its question, then its result's tables."""
    out = [f"# The diagnosis set's facts", "", f"Portfolio: `{portfolio}`. Each section: one comparison of the "
           f"diagnosis set (`reasoning/diagnosis/helper/diagnosis_set.json`); counts always shown.", ""]
    falls, days = portfolio_gap.facts_results({"comparisons": facts})
    if falls is not None:
        out += ["## the_portfolio_gap", "*The gap (common/portfolio_gap.md), written by code from falls_by_box and "
                "loss_days_by_box: where the portfolio's falls come from, by market state (the coin's regime at the "
                "previous close), its loss in points of return over its deepest falls (each fall one case), the largest "
                "first.*", "", *portfolio_gap.table_md(falls, days), ""]
    for f in facts:
        out += [f"## {f['name']}", f"*{f['question']}*", ""]
        res = f.get("result")
        if res is None:
            out += [f"Failed: {f.get('error', 'no result')}", ""]
            continue
        if isinstance(res, dict):
            res = {k: v for k, v in res.items() if k not in ("spec", "specification")}   # the spec is in facts.json
        out += render(res) + [""]
    return "\n".join(out)


# ---------- 2. the hypotheses ----------



def sections(text, starts):
    """The `## ` sections of a Markdown file whose heading starts with one of `starts`, in the file's order."""
    parts = re.split(r"(?m)^(?=## )", text)
    return "".join(p for p in parts if any(p.startswith("## " + s) for s in starts))


def hypothesis_definition(hyp_text):
    """What the model needs of common/hypothesis.md: its aspects, the layer's frame and its fields, without the example
    column (the definition's other sections carry examples from past campaigns; what a good hypothesis is, is in the
    prompt)."""
    return without_examples(sections(hyp_text, ("The aspects", "What the reasoning layer writes", "The fields")))


def aspects(hyp_text):
    """The fixed aspect list, read from common/hypothesis.md's table (its first column, in bold)."""
    sec = hyp_text.split("## The aspects", 1)[1].split("\n## ", 1)[0]
    return [m.group(1).strip() for m in re.finditer(r"^\|\s*\*\*([^*]+)\*\*", sec, re.M)]


def register(campaign):
    """The campaign's register (reasoning/cycle/C_run/hypotheses.json, the cycle's), as a list; [] if none yet."""
    p = REASONING / "cycle" / f"{campaign}_run" / "hypotheses.json"
    if not p.exists():
        return []
    d = json.loads(p.read_text())
    return d.get("hypotheses", []) if isinstance(d, dict) else d


def request_text(facts_text, hyp_text, principles, catalogue, tested):
    done = "\n".join(f"- {h.get('id')} ({h.get('aspect')}, {h.get('status')}): {h.get('statement')}" for h in tested)
    return "\n\n".join([
        "# The facts (the diagnosis set's results)\n\n" + facts_text,
        "# A hypothesis: its aspects and its fields\n\n" + hyp_text,
        "# The trading principles (no hypothesis may contradict them)\n\n" + principles,
        "# The information catalogue (what a strategy can read today)\n\n" + catalogue,
        "# Hypotheses already given a verdict in this campaign\n\n" + (done or "None."),
        "Write the hypotheses now: one JSON object, nothing else."])


def parse(text):
    """The hypotheses of an answer (a list of dicts), or None if no readable JSON list is in it."""
    t = re.sub(r"```(?:json)?", "", text)
    for a, b in (("{", "}"), ("[", "]")):
        i, j = t.find(a), t.rfind(b)
        if i < 0 or j <= i:
            continue
        try:
            d = json.loads(t[i:j + 1])
        except ValueError:
            continue
        hs = d.get("hypotheses") if isinstance(d, dict) else d
        if isinstance(hs, list):
            hs = [h for h in hs if isinstance(h, dict)]
            if hs:
                return hs
    return None


def norm(value, allowed):
    """A value written in another case or with _ or - is fixed to its allowed spelling; None if none matches."""
    key = re.sub(r"[_\-\s]+", " ", str(value or "")).strip().lower()
    return next((a for a in allowed if a.lower() == key), None)


def clean(hs, allowed_aspects, first_number, frame=None):
    """The hypothesis files' contents, and the minor deviations fixed (recorded, never refused). A hypothesis out of
    the layer's frame (its aspect or its test kind) is written with status "out of frame"."""
    frame = frame if frame is not None else frame_aspects()
    out, fixes = [], []
    for k, h in enumerate(hs):
        hid = f"H{first_number + k:03d}"
        rec = {"id": hid, "parent": None}
        for f in FIELDS:
            v = h.get(f)
            if v in (None, "", []):
                fixes.append(f"{hid}: {f} missing, left empty")
                v = [] if f == "rests_on" else ""
            rec[f] = v
        if isinstance(rec["rests_on"], str):
            rec["rests_on"] = [rec["rests_on"]]
        for f, allowed in (("aspect", allowed_aspects), ("test_kind", TEST_KINDS)):
            n = norm(rec[f], allowed)
            if n is None and rec[f]:
                fixes.append(f"{hid}: {f} '{rec[f]}' not in the list, kept as written")
            elif n is not None and n != rec[f]:
                fixes.append(f"{hid}: {f} '{rec[f]}' written '{n}'")
                rec[f] = n
        for f in ("statement", "if_true", "if_false"):
            rec[f] = " ".join(str(rec[f]).split())
        rec.update(source="diagnosis", status="open" if in_frame(rec["aspect"], rec["test_kind"], frame) else OUT_OF_FRAME)
        if rec["status"] == OUT_OF_FRAME:
            fixes.append(f"{hid}: out of the layer's frame (aspect {rec['aspect']!r}, test kind {rec['test_kind']!r}): "
                         "recorded, never tested")
        out.append({k2: rec[k2] for k2 in ("id", "parent", "aspect", "statement", "if_true", "if_false",
                                           "test_kind", "source", "status", "rests_on")})
    return out, fixes


def next_number(campaign, folder):
    ids = [str(h.get("id", "")) for h in register(campaign)] + [p.stem for p in folder.glob("H*.json")]
    nums = [int(i[1:]) for i in ids if re.fullmatch(r"H\d+", i)]
    return max(nums, default=0) + 1


def main(argv=None, call=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--campaign", required=True)
    ap.add_argument("--portfolio", default=str(LIVE))
    ap.add_argument("--model", default=DEFAULT_MODEL)
    ap.add_argument("--facts", help="a facts.md given by hand (the exercise); the diagnosis set is then not run")
    a = ap.parse_args(argv)
    if call is None:
        from lib import call
    from lib import write_atomic

    run = STEP / f"{a.campaign}_run"
    hyp_dir = run / "hypotheses"
    hyp_dir.mkdir(parents=True, exist_ok=True)

    # 1. the facts
    if a.facts:
        facts_text = Path(a.facts).read_text()
        facts = {"portfolio": a.portfolio, "given_by_hand": str(Path(a.facts).resolve().relative_to(ROOT))
                 if Path(a.facts).resolve().is_relative_to(ROOT) else a.facts, "comparisons": []}
    else:
        entries = json.loads(SET.read_text())
        comps = run_set(entries, a.portfolio)
        facts = {"portfolio": a.portfolio, "comparisons": comps}
        facts_text = facts_md(comps, a.portfolio)
        failed = [c["name"] for c in comps if "error" in c]
        print(f"diagnosis set: {len(comps) - len(failed)} of {len(comps)} comparisons ran"
              + (f"; failed: {', '.join(failed)}" if failed else ""))
    write_atomic(run / "facts.json", json.dumps(facts, indent=1) + "\n")
    write_atomic(run / "facts.md", facts_text if facts_text.endswith("\n") else facts_text + "\n")

    # 2. the hypotheses
    hyp_full = (COMMON / "hypothesis.md").read_text()
    catalogue_path = CATALOGUE if CATALOGUE.exists() else CATALOGUE_FIXTURE
    tested = [h for h in register(a.campaign) if h.get("status") not in (None, "open")]
    system = (HERE / "system_prompt.md").read_text()
    request = request_text(facts_text, hypothesis_definition(hyp_full), (COMMON / "trading_principles.md").read_text(),
                           catalogue_path.read_text(), tested)
    sha = hashlib.sha256((system + "\n" + request).encode()).hexdigest()
    t0, cost, calls, answer, hs = time.time(), 0.0, [], "", None
    ask = request
    for attempt in (1, 2):
        answer, c = call(a.model, system, ask)
        cost += c
        calls.append(round(c, 4))
        hs = parse(answer)
        if hs is not None:
            break
        ask = (request + "\n\nYour previous answer could not be read: it held no JSON object with a list "
               "\"hypotheses\" of objects. Answer again with that JSON object only.")
    write_atomic(run / "answer.txt", answer)
    record = {"model": a.model, "prompt_sha256": sha, "calls": len(calls), "cost": round(cost, 4),
              "cost_per_call": calls, "seconds": round(time.time() - t0, 1),
              "catalogue": str(catalogue_path.relative_to(ROOT)), "tested_pasted": len(tested)}
    if hs is None:
        record["refused"] = "no readable JSON list of hypotheses, twice"
        write_atomic(run / "call.json", json.dumps(record, indent=1) + "\n")
        sys.exit("diagnosis: the answer could not be read (answer.txt kept)")

    allowed = aspects(hyp_full)
    out, fixes = clean(hs, allowed, next_number(a.campaign, hyp_dir))
    for h in out:
        write_atomic(hyp_dir / f"{h['id']}.json", json.dumps(h, indent=1) + "\n")
    kept = [h for h in out if h["status"] != OUT_OF_FRAME]
    covered = sorted({h["aspect"] for h in kept})
    record.update(hypotheses=len(out), in_frame=len(kept), out_of_frame=[h["id"] for h in out if h not in kept],
                  aspects_covered=covered, aspects_count=len(covered),
                  by_test_kind={k: sum(h["test_kind"] == k for h in out) for k in TEST_KINDS},
                  within_8_to_15=8 <= len(out) <= 15, at_least_4_aspects=len(covered) >= 4, fixed=fixes)
    write_atomic(run / "call.json", json.dumps(record, indent=1) + "\n")
    print(f"diagnosis {a.campaign}: {len(out)} hypotheses, {len(kept)} in the frame, on {len(covered)} aspects; "
          f"{len(calls)} call(s), {cost:.4f} USD, {record['seconds']} s")
    return out


if __name__ == "__main__":
    import pinned                       # the pinned environment (common/pinned_environment.md)
    pinned.ensure()
    main()
