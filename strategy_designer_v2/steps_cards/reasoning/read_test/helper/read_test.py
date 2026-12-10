"""read_test: the verdict on one hypothesis by its plan's expected outcomes, and the new hypotheses the result points
to (card: ../card.md; the layer's contracts: ../../README.md).

  VENV reasoning/read_test/helper/read_test.py --campaign C --hypothesis H [--model M] [--inputs DIR]

H is a test id: a hypothesis's id (H001), or a retest (H001.2, its plan the challenge's redo copied by the cycle).
Reads the hypothesis (diagnosis/C_run/hypotheses/H001.json, or read_test/C_run/hypotheses/H001.json for a child), the
plan (plan_test/C_run/H.json, else cycle/C_run/plans/H.json) and the result (comparison/C_run/H.json for a comparison
plan, judge/C_run/H.json for a change, replay/C_run/H.json for a replay), all under --inputs (default: reasoning/); writes read_test/C_run/H.json and
each child read_test/C_run/hypotheses/H00k.json in this step's own folder. One closed-book model call (common/lib.py's call);
an answer code cannot read is sent back with the reason, up to two times.
"""
import argparse, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEP = HERE.parent                       # reasoning/read_test/
REASONING = STEP.parent                  # reasoning/
COMMON = REASONING.parent / "common"
sys.path.insert(0, str(COMMON))
from lib import frame_aspects, in_frame, OUT_OF_FRAME  # noqa: E402  (the layer's frame, common/hypothesis.md; R4)

VERDICTS = ("supported", "rejected", "open")
ASPECTS = ("market", "data drawn", "information", "regime", "ideas", "test", "judge", "portfolio", "sizing", "execution")
TEST_KINDS = ("comparison", "change", "rule", "pipeline")       # common/hypothesis.md, test_kind
RESULT_FOLDER = {"comparison": "comparison", "change": "judge", "replay": "replay"}   # a plan's kind -> its result's step
CHILD_FIELDS = ("aspect", "statement", "if_true", "if_false", "test_kind", "rests_on")
HYPOTHESIS_FIELDS = ("id", "parent", "aspect", "statement", "if_true", "if_false", "test_kind", "rests_on", "source",
                     "status")
MAX_CHILDREN = 3
SEND_BACKS = 2
DEFAULT_MODEL = "claude-opus-5-5"


class Unreadable(ValueError):
    """An answer code cannot read: sent back to the model with this reason."""


def note(text):
    """One line on standard error for each fix code makes (visibility, not a log file)."""
    print(f"read_test: {text}", file=sys.stderr, flush=True)


# ---------- the inputs ----------
def hypothesis_dirs(inputs, campaign):
    """The campaign's hypothesis folders: the diagnosis's (under --inputs) and this step's children."""
    return [inputs / "diagnosis" / f"{campaign}_run" / "hypotheses", STEP / f"{campaign}_run" / "hypotheses"]


def campaign_hypotheses(inputs, campaign):
    """{id: hypothesis} of every hypothesis file of the campaign (diagnosis first, then children)."""
    out = {}
    for d in hypothesis_dirs(inputs, campaign):
        for f in sorted(d.glob("H*.json")) if d.is_dir() else []:
            h = json.loads(f.read_text(encoding="utf-8"))
            out[h.get("id", f.stem)] = h
    return out


def next_free_number(inputs, campaign):
    """The next free H number of the campaign: the highest number among its hypothesis files, plus one."""
    nums = [int(m.group(1)) for d in hypothesis_dirs(inputs, campaign) if d.is_dir()
            for f in d.glob("H*.json") if (m := re.fullmatch(r"H(\d+)", f.stem))]
    return max(nums, default=0) + 1


def hypothesis_of(test_id):
    """The hypothesis a test id is about: H001.2 -> H001 (README, "a test id")."""
    return test_id.split(".")[0]


def read_inputs(inputs, campaign, tid):
    """(hypothesis, plan, result, campaign's hypotheses, result file) for test id tid; exits with a plain message when
    one is missing, or when the plan's kind has no result (pipeline, untestable)."""
    hyps, hid = campaign_hypotheses(inputs, campaign), hypothesis_of(tid)
    if hid not in hyps:
        sys.exit(f"read_test: hypothesis {hid} not found in {', '.join(map(str, hypothesis_dirs(inputs, campaign)))}")
    plans = [inputs / "plan_test" / f"{campaign}_run" / f"{tid}.json", inputs / "cycle" / f"{campaign}_run" / "plans" / f"{tid}.json"]
    plan_file = next((f for f in plans if f.exists()), None)
    if plan_file is None:
        sys.exit(f"read_test: no plan for {tid} ({', '.join(map(str, plans))})")
    plan = json.loads(plan_file.read_text(encoding="utf-8"))
    kind = plan.get("kind")
    folder = RESULT_FOLDER.get(kind)
    if folder is None:
        sys.exit(f"read_test: {tid}'s plan is of kind {kind!r}: no result to read here (a pipeline plan is run by "
                 "run_brief after the operator's switch 3; an untestable one is an information request)")
    result_file = inputs / folder / f"{campaign}_run" / f"{tid}.json"
    if not result_file.exists():
        sys.exit(f"read_test: no result for {tid} ({result_file})")
    rel = f"{folder}/{campaign}_run/{tid}.json"
    return hyps[hid], plan, json.loads(result_file.read_text(encoding="utf-8")), hyps, rel


def outcome_ids(plan):
    """The plan's outcome ids, in order: each outcome's `id`, else its position (1, 2, ...)."""
    out = []
    for i, o in enumerate(plan.get("expected") or [], 1):
        out.append(str(o.get("id") or i) if isinstance(o, dict) else str(i))
    return out


def outcome_verdicts(plan):
    """{outcome id: the verdict it gives when met}, for the outcomes that carry one (plan_test's shape)."""
    out = {}
    for i, o in zip(outcome_ids(plan), plan.get("expected") or []):
        v = clean_word(o.get("verdict")) if isinstance(o, dict) else ""
        if v in VERDICTS:
            out[i] = v
    return out


def hypothesis_definition(text):
    """hypothesis.md as a prompt pastes it (its "In prompts" rule): the aspects table without its examples column."""
    lines, in_table = [], False
    for line in text.splitlines():
        if line.startswith("| Aspect |"):
            in_table = True
        if in_table and line.startswith("|"):
            cells = line.strip().strip("|").split("|")
            line = "| " + " | ".join(c.strip() for c in cells[:-1]) + " |"
        elif in_table:
            in_table = False
        lines.append(line)
    return "\n".join(lines)


# ---------- the request ----------
def request(hyp, plan, result, others):
    """The request: the definitions, the hypothesis, its plan, its result, the campaign's other hypotheses."""
    def block(title, text):
        return f"# {title}\n\n{text.strip()}\n"
    plan_shown = dict(plan)
    plan_shown.pop("cost", None)
    plan_shown["expected"] = [dict(o, id=i) if isinstance(o, dict) else {"id": i, "outcome": o}
                              for i, o in zip(outcome_ids(plan), plan.get("expected") or [])]
    lines = [f"- {h.get('id')} [{h.get('aspect')}; {h.get('status')}] {h.get('statement')}" for h in others]
    frame = ", ".join(frame_aspects())
    return "\n".join([
        block("The definition of a hypothesis", hypothesis_definition((COMMON / "hypothesis.md").read_text(encoding="utf-8"))),
        block("The trading principles", (COMMON / "trading_principles.md").read_text(encoding="utf-8")),
        block("The hypothesis tested", json.dumps(hyp, indent=1, ensure_ascii=False)),
        block("Its test plan (the expected outcomes were fixed before the test ran)", json.dumps(plan_shown, indent=1, ensure_ascii=False)),
        block("The test's result", json.dumps(result, indent=1, ensure_ascii=False)),
        block("The campaign's other hypotheses", "\n".join(lines) or "(none)"),
        block("The aspects in the layer's frame (a new hypothesis names one of them)", frame),
        "Give the verdict, as the system prompt says: one JSON object in a ```json block.",
    ])


# ---------- the checks ----------
def parse(text):
    """The JSON object of the answer (in a ```json block, or the first {...}); Unreadable if none."""
    m = re.search(r"```(?:json)?\s*(\{.*\})\s*```", text, re.S)
    raw = m.group(1) if m else text[text.find("{"): text.rfind("}") + 1]
    try:
        obj = json.loads(raw)
    except ValueError:
        raise Unreadable("no JSON object could be read; answer with one JSON object in a ```json block")
    if not isinstance(obj, dict):
        raise Unreadable("the answer is not a JSON object")
    return obj


def clean_word(value):
    """Lower case, no markup, single spaces: '**Rejected**' -> 'rejected', 'data_drawn' -> 'data drawn'."""
    return re.sub(r"\s+", " ", re.sub(r"[*_`\"'.]", " ", str(value or ""))).strip().lower()


def match_outcome(value, ids):
    """The plan's outcome id an answer names ('E3 (mixed)' -> 'E3', 'outcome 2' -> '2'), 'none', or None."""
    v = str(value or "").strip()
    if v in ids:
        return v
    if clean_word(v) in ("none", "no outcome", "no outcome met", ""):
        return "none"
    low = {i.lower(): i for i in ids}
    head = re.split(r"[\s:(,\-]+", re.sub(r"^(outcome|expected outcome)\s*", "", v, flags=re.I).strip("()[]*` "))[0]
    return low.get(head.lower().strip("()[]*` "))


def check(answer, ids, given=None):
    """The verdict, outcome met and children, fixed where the deviation is minor; Unreadable where it is not. `given`:
    {outcome id: verdict} written in the plan; the outcome met's verdict is then the plan's, by code."""
    verdict = clean_word(answer.get("verdict"))
    if verdict not in VERDICTS:
        raise Unreadable(f"the verdict {answer.get('verdict')!r} is not one of supported, rejected, open")
    outcome = match_outcome(answer.get("outcome_met"), ids)
    if outcome is None:
        raise Unreadable(f"outcome_met {answer.get('outcome_met')!r} names no outcome of the plan ({', '.join(ids)}) "
                         "and is not none")
    if outcome != str(answer.get("outcome_met")).strip():
        note(f"outcome_met {answer.get('outcome_met')!r} read as {outcome!r}")
    if outcome in (given or {}) and verdict != given[outcome]:
        note(f"outcome {outcome} gives {given[outcome]!r} in the plan: verdict {verdict!r} set to it")
        verdict = given[outcome]
    if outcome == "none" and verdict != "open":
        note(f"no outcome met: verdict {verdict!r} set to 'open' (the definition)")
        verdict = "open"
    reading = str(answer.get("reading") or "").strip()
    if not reading:
        raise Unreadable("the reading is empty")
    children = answer.get("new_hypotheses") or []
    if not isinstance(children, list):
        raise Unreadable("new_hypotheses is not a list")
    if len(children) > MAX_CHILDREN:
        note(f"{len(children)} new hypotheses: the first {MAX_CHILDREN} kept")
        children = children[:MAX_CHILDREN]
    kept = []
    for k, c in enumerate(children, 1):
        if not isinstance(c, dict):
            raise Unreadable(f"new hypothesis {k} is not an object")
        missing = [f for f in CHILD_FIELDS if not str(c.get(f) or "").strip()]
        if missing:
            raise Unreadable(f"new hypothesis {k} lacks {', '.join(missing)}")
        aspect, kind = clean_word(c["aspect"]), clean_word(c["test_kind"])
        if aspect not in ASPECTS:
            raise Unreadable(f"new hypothesis {k}: aspect {c['aspect']!r} is not one of {', '.join(ASPECTS)}")
        if kind not in TEST_KINDS:
            raise Unreadable(f"new hypothesis {k}: test_kind {c['test_kind']!r} is not one of {', '.join(TEST_KINDS)}")
        child = dict(c, aspect=aspect, test_kind=kind)
        if kind == "pipeline":
            child["gap_points"] = gap_number(c.get("gap_points"))
            child["gap_evidence"] = " ".join(str(c.get("gap_evidence") or "").split())
        kept.append(child)
    # A supported hypothesis ends in its research direction (common/reasoning_cycle.md; R4): one child of kind pipeline.
    if verdict == "supported" and not any(c["test_kind"] == "pipeline" for c in kept):
        raise Unreadable("the verdict is supported: one new hypothesis is its research direction, test_kind pipeline, "
                         "with gap_points and gap_evidence read from this result")
    return {"verdict": verdict, "outcome_met": outcome, "reading": reading, "children": kept}


def gap_number(value):
    """The gap's size in points of return (common/direction.md), a number, or None when the result measures none."""
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return round(abs(float(value)), 2)
    m = re.search(r"-?\d+(?:\.\d+)?", str(value or ""))
    return round(abs(float(m.group(0))), 2) if m else None


# ---------- the step ----------
def main(argv=None):
    ap = argparse.ArgumentParser(description="The verdict on one hypothesis, by its plan's expected outcomes.")
    ap.add_argument("--campaign", required=True)
    ap.add_argument("--hypothesis", required=True)
    ap.add_argument("--model", default=DEFAULT_MODEL)
    ap.add_argument("--inputs", default=str(REASONING), help="the folder holding the other steps' folders")
    a = ap.parse_args(argv)
    tid = a.hypothesis
    from lib import call, write_atomic  # noqa: E402  (common/lib.py)

    inputs, hid = Path(a.inputs).resolve(), hypothesis_of(tid)
    hyp, plan, result, hyps, result_rel = read_inputs(inputs, a.campaign, tid)
    ids = outcome_ids(plan)
    if not ids:
        sys.exit(f"read_test: {tid}'s plan has no expected outcomes")
    system = (HERE / "system_prompt.md").read_text(encoding="utf-8")
    req = request(hyp, plan, result, [h for k, h in sorted(hyps.items()) if k != hid])
    cost, retry, out = 0.0, "", None
    for attempt in range(SEND_BACKS + 1):
        text, c = call(a.model, system, req + retry)
        cost += c
        try:
            out = check(parse(text), ids, outcome_verdicts(plan))
            break
        except Unreadable as e:
            note(f"answer sent back ({attempt + 1}): {e}")
            retry = f"\n\nYour previous answer could not be read: {e}. Answer again, the whole JSON object."
    if out is None:
        sys.exit(f"read_test: no readable answer after {SEND_BACKS + 1} calls ({cost:.4f} USD)")

    run = STEP / f"{a.campaign}_run"
    (run / "hypotheses").mkdir(parents=True, exist_ok=True)
    n, new = next_free_number(inputs, a.campaign), []
    for c in out["children"]:
        cid = f"H{n:03d}"
        n += 1
        child = {"id": cid, "parent": hid, "aspect": c["aspect"], "statement": c["statement"].strip(),
                 "if_true": c["if_true"].strip(), "if_false": c["if_false"].strip(), "test_kind": c["test_kind"],
                 "rests_on": f"{result_rel}: {str(c['rests_on']).strip()}", "source": "reading",
                 "status": "open" if in_frame(c["aspect"], c["test_kind"]) else OUT_OF_FRAME}
        if c["test_kind"] == "pipeline":
            child.update(gap_points=c["gap_points"], gap_evidence=c["gap_evidence"] or result_rel)
        write_atomic(run / "hypotheses" / f"{cid}.json", json.dumps(child, indent=1, ensure_ascii=False) + "\n")
        new.append(cid)
    verdict = {"hypothesis": tid, "verdict": out["verdict"], "outcome_met": out["outcome_met"],
               "reading": out["reading"], "new_hypotheses": new, "cost": round(cost, 4)}
    write_atomic(run / f"{tid}.json", json.dumps(verdict, indent=1, ensure_ascii=False) + "\n")
    print(f"{tid}: {out['verdict']} (outcome {out['outcome_met']}); new hypotheses: "
          f"{', '.join(new) or 'none'}; {cost:.4f} USD")
    return verdict


if __name__ == "__main__":
    import pinned  # the pinned environment (common/pinned_environment.md)
    pinned.ensure()
    main()
