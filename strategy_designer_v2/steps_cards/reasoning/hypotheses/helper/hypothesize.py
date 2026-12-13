"""Write hypotheses (the reasoning layer's step 2; card: ../card.md; definition: common/hypothesis.md, decided
2026-12-13). One closed-book model call per turn:

  VENV reasoning/hypotheses/helper/hypothesize.py --campaign C [--step-back] [--model M]

- Turn 1 (no --step-back): reads the campaign's diagnosis facts (reasoning/diagnosis/C_run/facts.md, step 1's output,
  unchanged) and writes hypotheses: strategies the portfolio lacks, each with one position and a full address.
- A step back (--step-back): also given the hypotheses step 3 found without room (reasoning/room/C_run/H*.json, their
  numbers), writes others from another position or another address.
The prompt pastes the decided definition (common/hypothesis.md, the part above "Read by the code until the rebuild"),
without its examples (lines naming a date or a strategy: findings of past campaigns), the information catalogue's
summary, and every hypothesis the campaign already wrote.

Code checks the answer (minor deviations fixed and recorded in call_<turn>.json, never refused; only an unreadable
answer is sent back once):
- exactly one of the four positions; a box among the twelve (common/target_box.py `parse_box`); a behaviour and an
  information; else the hypothesis is set aside (`incomplete`);
- no two hypotheses of the campaign share (box, position): the later one is set aside (`same box and position`);
- nothing proposes removing, re-weighting or protecting held strategies, or changing a rule (R4): set aside
  (`out of the step`), its words recorded;
- information: each kind named is read against the catalogue (reasoning/information/catalogue.json); a kind no data
  read by the workflow provides gives status `needs information` (an information request); else `open`.
Writes reasoning/hypotheses/C_run/H<nnn>.json (the fields of common/hypothesis.md), call_<turn>.json, answer_<turn>.txt.
"""
import argparse, hashlib, json, re, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEP = HERE.parent                      # reasoning/hypotheses
REASONING = STEP.parent
STEPS = REASONING.parent
ROOT = STEPS.parents[1]
COMMON = STEPS / "common"
sys.path.insert(0, str(COMMON))
from lib import without_examples, write_atomic  # noqa: E402
import target_box as TB  # noqa: E402  (the twelve boxes: parse_box, box_name)

DIAGNOSIS = REASONING / "diagnosis"
ROOM = REASONING / "room"
CATALOGUE_MD = REASONING / "information" / "catalogue.md"
CATALOGUE_JSON = REASONING / "information" / "catalogue.json"
DEFAULT_MODEL = "claude-opus-5-5"

POSITIONS = ("both ways", "rise without cost", "rise with cost", "hedge")          # common/hypothesis.md, "Its position"
KINDS = ("price", "volume", "trades and the order book", "derivatives", "on-chain", "sentiment and news",
         "macro and other markets", "calendar")                                       # common/information.md
FIELDS = ("id", "parent", "statement", "position", "box", "behaviour", "information", "if_true", "if_false",
          "rests_on", "source", "status")                                             # common/hypothesis.md, the fields
# R4 (common/hypothesis.md, "Out of the step"): an action on the held strategies or on a rule. Read on the statement.
OUT_OF_STEP = [
    r"\b(remov\w*|drop\w*|retir\w*|exclud\w*)\b[^.]{0,60}\b(held|existing|current)\b",
    r"\b(held|existing|current)\b[^.]{0,40}\b(remov\w*|drop\w*|retir\w*)\b",
    r"\b(re-?weight\w*|down-?weight\w*|up-?weight\w*)\b",
    r"\b(protect\w*|stop-?loss\w*)\b[^.]{0,60}\b(held|existing|current)\b",
    r"\bchang\w*\b[^.]{0,40}\b(rule|threshold|admission|sizing|label\w*|bar)\b",
]
DECIDED_SECTIONS = ("Business objective", "What a hypothesis is", "The words of this card", "The rule it rests on",
                    "Its position", "Its address", "A hypothesis's fields", "The one check before research",
                    "Out of the step")


# ---------- the prompt ----------

def decided_part(text):
    """common/hypothesis.md's decided design: the part above "Read by the code until the rebuild"."""
    return text.split("\n# Read by the code until the rebuild", 1)[0]


def is_example(sentence):
    """A sentence carrying a finding of a past campaign: it names a date or a strategy (CLAUDE.md: no case-specific
    example in a prompt)."""
    return bool(re.search(r"\b20\d\d-\d\d-\d\d\b|\b\d{3}-\d{2}(\.\w+)*\b|\bv\d+\b", sentence))


def without_findings(text):
    """Every paragraph's sentences that name a date or a strategy dropped; tables pass through without_examples (their
    example columns dropped). A table row naming one is dropped too."""
    out, para = [], []

    def flush():
        if para:
            sents = re.split(r"(?<=[.!?:;])\s+(?=[A-Z(*`])", " ".join(x.strip() for x in para))
            kept = " ".join(s for s in sents if not is_example(s)).strip()
            if kept:
                out.append(kept)
            para.clear()
    for line in text.splitlines():
        if line.startswith("|") or line.startswith("#") or not line.strip():
            flush()
            if line.startswith("|") and is_example(line):
                continue
            out.append(line)
        elif line.startswith("- "):
            flush()
            para.append(line)
        else:
            para.append(line)
    flush()
    return without_examples("\n".join(out))


def definition_text(hyp_text):
    """What the model is given of the definition: the decided sections, without examples."""
    part = decided_part(hyp_text)
    secs = re.split(r"(?m)^(?=## )", part)
    keep = [s for s in secs if any(s.startswith("## " + t) for t in DECIDED_SECTIONS)]
    return without_findings("".join(keep))


def catalogue_summary(text):
    """The catalogue's summary: its header and its table by kind (not the per-coin tables)."""
    head, _, rest = text.partition("## By kind")
    by_kind = rest.split("\n## ", 1)[0]
    other = re.search(r"(?ms)^\*\*Other assets.*?$", rest)
    return head.strip() + "\n\n## By kind" + by_kind.rstrip() + "\n"


def written_lines(hs):
    return "\n".join(f"- {h['id']} ({h['position']}; {h['box']}; {h['status']}): {h['statement']}" for h in hs) or "None."


def rejected_lines(rejected):
    """Each rejected hypothesis with its room numbers (step 3's verdict file)."""
    out = []
    for v in rejected:
        n = v.get("numbers", {})
        out.append(f"- {v['hypothesis']} ({v['position']}; {v['box']}): no room. Rule: {v['rule']}. Numbers: "
                   + json.dumps({k: n[k] for k in sorted(n) if not isinstance(n[k], (list, dict))}, separators=(", ", ": "))
                   + f". Statement: {v.get('statement', '')}")
    return "\n".join(out)


def request_text(facts_text, definition, catalogue, written, rejected=None):
    parts = ["# The facts (the diagnosis set's results)\n\n" + facts_text,
             "# A hypothesis: the definition\n\n" + definition,
             "# The information catalogue (what a strategy can read today)\n\n" + catalogue,
             "# Hypotheses already written in this campaign\n\n" + written_lines(written)]
    if rejected:
        parts.append("# A step back: these hypotheses have no room in their box (the room check on the portfolio's "
                     "records, with its numbers)\n\n" + rejected_lines(rejected) + "\n\nWrite others from another "
                     "position or another address (box, behaviour, information); each new one names in `parent` the "
                     "rejected hypothesis it replaces.")
    parts.append("Write the hypotheses now: one JSON object, nothing else.")
    return "\n\n".join(parts)


# ---------- the answer ----------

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


def norm_position(v):
    key = re.sub(r"[_\-\s]+", " ", str(v or "")).strip().lower()
    return next((p for p in POSITIONS if p == key), None)


def kinds_of(text):
    """The kinds of information a text names, in the catalogue's order (a kind named by its first word counts:
    'trades' for 'trades and the order book', 'macro' for 'macro and other markets', 'sentiment', 'news')."""
    t = (text or "").lower()
    alias = {"trades and the order book": ("trades", "order book", "order-book"), "sentiment and news": ("sentiment", "news"),
             "macro and other markets": ("macro", "other markets", "other assets", "other coins", "cross-asset"),
             "on-chain": ("on-chain", "onchain", "on chain"), "derivatives": ("derivative", "funding", "open interest", "basis"),
             "price": ("price",), "volume": ("volume",), "calendar": ("calendar", "weekday", "hour of day", "day of week")}
    return [k for k in KINDS if any(a in t for a in alias[k])]


def available_kinds(catalogue=None):
    """The kinds some data read by the workflow provides (catalogue.json's rows: available and read by the workflow)."""
    d = catalogue if catalogue is not None else json.loads(CATALOGUE_JSON.read_text())
    return sorted({r["kind"] for r in d.get("rows", []) if r.get("available") == "yes"
                   and str(r.get("read_by_the_workflow")).startswith("yes")})


def out_of_step(statement):
    """The words of the statement that act on the held strategies or on a rule (R4), or None."""
    for p in OUT_OF_STEP:
        m = re.search(p, statement or "", re.I)
        if m:
            return m.group(0)
    return None


def clean(hs, first_number, earlier, available, source, parents=()):
    """(the hypotheses kept, the ones set aside with their reason, the minor deviations fixed). `earlier`: the
    campaign's hypotheses already written (their (box, position) taken)."""
    taken = {(h["box"], h["position"]) for h in earlier}
    kept, aside, fixes = [], [], []
    n = first_number
    for k, h in enumerate(hs):
        stmt = " ".join(str(h.get("statement") or "").split())
        pos = norm_position(h.get("position"))
        if pos and pos != h.get("position"):
            fixes.append(f"answer {k + 1}: position '{h.get('position')}' written '{pos}'")
        box = TB.parse_box(str(h.get("box") or ""))
        boxn = TB.box_name({"regime": box[0], "side": box[1]}) if box else None
        if boxn and boxn != h.get("box"):
            fixes.append(f"answer {k + 1}: box '{h.get('box')}' written '{boxn}'")
        info = " ".join(str(h.get("information") or "").split())
        missing = [f for f, v in (("statement", stmt), ("position", pos), ("box", boxn),
                                  ("behaviour", str(h.get("behaviour") or "").strip()), ("information", info)) if not v]
        why = None
        if missing:
            why = "incomplete: " + ", ".join(missing) + " missing or not one of the allowed values"
        elif (boxn, pos) in taken:
            why = "same box and position as an earlier hypothesis"
        elif out_of_step(stmt):
            why = f"out of the step (R4): '{out_of_step(stmt)}'"
        if why:
            aside.append({"answer": k + 1, "why": why, **{f: h.get(f) for f in ("statement", "position", "box")}})
            continue
        taken.add((boxn, pos))
        rests = h.get("rests_on") or []
        rests = [rests] if isinstance(rests, str) else [str(x) for x in rests]
        kinds = kinds_of(info)
        lacking = [x for x in kinds if x not in available]
        parent = h.get("parent") if h.get("parent") in parents else None
        if h.get("parent") and parent is None:
            fixes.append(f"answer {k + 1}: parent '{h.get('parent')}' is not a rejected hypothesis, left empty")
        rec = {"id": f"H{n:03d}", "parent": parent, "statement": stmt, "position": pos, "box": boxn,
               "behaviour": " ".join(str(h["behaviour"]).split()), "information": info,
               "if_true": " ".join(str(h.get("if_true") or "").split()),
               "if_false": " ".join(str(h.get("if_false") or "").split()),
               "rests_on": rests, "source": source,
               "status": "needs information" if lacking or not kinds else "open"}
        if lacking:
            rec["information_request"] = lacking
        if not kinds:
            rec["information_request"] = ["no kind of the catalogue named: " + info]
        kept.append({f: rec[f] for f in FIELDS} | ({"information_request": rec["information_request"]}
                                                   if "information_request" in rec else {}))
        n += 1
    return kept, aside, fixes


def campaign_hypotheses(campaign):
    d = STEP / f"{campaign}_run"
    return [json.loads(p.read_text()) for p in sorted(d.glob("H[0-9]*.json"))] if d.exists() else []


def rejected_verdicts(campaign, written):
    """Step 3's verdicts with no room, not yet answered by a step back (no hypothesis names them as parent)."""
    d = ROOM / f"{campaign}_run"
    answered = {h.get("parent") for h in written}
    out = []
    for p in sorted(d.glob("H[0-9]*.json")) if d.exists() else []:
        v = json.loads(p.read_text())
        if v.get("verdict") == "rejected" and v["hypothesis"] not in answered:
            out.append(v)
    return out


def main(argv=None, call=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--campaign", required=True)
    ap.add_argument("--step-back", action="store_true")
    ap.add_argument("--model", default=DEFAULT_MODEL)
    a = ap.parse_args(argv)
    if call is None:
        from lib import call

    run = STEP / f"{a.campaign}_run"
    run.mkdir(parents=True, exist_ok=True)
    facts = DIAGNOSIS / f"{a.campaign}_run" / "facts.md"
    if not facts.exists():
        sys.exit(f"{facts} not found: run step 1 (the diagnosis's facts) first")
    written = campaign_hypotheses(a.campaign)
    rejected = rejected_verdicts(a.campaign, written) if a.step_back else []
    if a.step_back and not rejected:
        sys.exit("step back: no rejected hypothesis left to answer")
    turn = 1 + len(list(run.glob("call_*.json")))
    system = (HERE / "system_prompt.md").read_text()
    request = request_text(facts.read_text(), definition_text((COMMON / "hypothesis.md").read_text()),
                           catalogue_summary(CATALOGUE_MD.read_text()), written, rejected)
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
    write_atomic(run / f"answer_{turn}.txt", answer)
    record = {"turn": turn, "kind": "step back" if a.step_back else "first", "model": a.model, "prompt_sha256": sha,
              "calls": len(calls), "cost": round(cost, 4), "cost_per_call": calls, "seconds": round(time.time() - t0, 1),
              "rejected_given": [v["hypothesis"] for v in rejected], "written_before": len(written)}
    if hs is None:
        record["refused"] = "no readable JSON list of hypotheses, twice"
        write_atomic(run / f"call_{turn}.json", json.dumps(record, indent=1) + "\n")
        sys.exit("hypotheses: the answer could not be read (answer kept)")
    nums = [int(h["id"][1:]) for h in written]
    kept, aside, fixes = clean(hs, max(nums, default=0) + 1, written, available_kinds(),
                               "reading" if a.step_back else "diagnosis", {v["hypothesis"] for v in rejected})
    for h in kept:
        write_atomic(run / f"{h['id']}.json", json.dumps(h, indent=1, ensure_ascii=False) + "\n")
    record.update(answers=len(hs), written=[h["id"] for h in kept], set_aside=aside, fixed=fixes,
                  by_position={p: sum(h["position"] == p for h in kept) for p in POSITIONS},
                  needs_information=[h["id"] for h in kept if h["status"] == "needs information"])
    write_atomic(run / f"call_{turn}.json", json.dumps(record, indent=1, ensure_ascii=False) + "\n")
    print(f"hypotheses {a.campaign} turn {turn}: {len(hs)} answers, {len(kept)} written, {len(aside)} set aside; "
          f"{len(calls)} call(s), {cost:.4f} USD, {record['seconds']} s")
    return kept, record


if __name__ == "__main__":
    import pinned                       # the pinned environment (common/pinned_environment.md)
    pinned.ensure()
    main()
