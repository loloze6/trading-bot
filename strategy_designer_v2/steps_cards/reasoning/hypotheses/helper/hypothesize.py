"""Write hypotheses (the reasoning layer's step 2; card: ../card.md; definition: common/hypothesis.md, decided
2026-12-13, its order of steps decided 2026-12-14, A1). One closed-book model call per turn:

  VENV reasoning/hypotheses/helper/hypothesize.py --campaign C [--model M] [--max-places N]

Step 3 has checked the room of every (box, position) pair first (reasoning/room/C_run/pairs.json, `room.py --pairs`).
This step writes one hypothesis for each pair with room that has none yet in the campaign (at most N per call, default
30; the chain calls again for the rest): the statement, behaviour, information, if_true, if_false and rests_on, from
the campaign's diagnosis facts (reasoning/diagnosis/C_run/facts.md, step 1's output, unchanged). The box and the
position are set by code from the pair. The prompt pastes the decided definition (common/hypothesis.md, the part above
"Read by the code until the rebuild"), without its examples (sentences naming a date or a strategy), the information
catalogue's summary, and the pairs given, each with its room numbers.

Code checks the answer (minor deviations fixed and recorded in call_<turn>.json, never refused; only an unreadable
answer is sent back once):
- each answer names a pair given (by its number, else by its box and position); one hypothesis per pair; a statement,
  a behaviour and an information; else set aside (`incomplete`, `not a pair given`, `pair already written`);
- nothing proposes removing, re-weighting or protecting held strategies, or changing a rule (R4): set aside
  (`out of the step`), its words recorded;
- information (only the kinds the strategy needs, A4): each kind named is read against the catalogue
  (reasoning/information/catalogue.json); a kind no data read by the workflow provides gives status
  `needs information` (an information request); else `open`.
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


def place_lines(places):
    """Each pair given, numbered, with its room numbers (step 3's pairs.json)."""
    out = []
    for k, x in enumerate(places, 1):
        pts = ", ".join(f"{f}: {v:+.2f}" for f, v in x["points_by_fall"].items())
        shr = ", ".join(f"{f}: {v:.4f}" for f, v in x["share_by_fall"].items() if v is not None)
        lead = f" The need: {x['need']}" if x.get("need") else ""
        out.append(f"{k}. box \"{x['box']}\", position \"{x['position']}\".{lead} Room: {x['rule']}. The portfolio's points in "
                   f"this box by fall: {pts}; the rest of the time: {x['points_rest']:+.2f}. The box's share of the "
                   f"portfolio's coin-days by fall: {shr}; the rest of the time: {x['share_rest'] or 0:.4f}.")
    return "\n".join(out)


def request_text(facts_text, definition, catalogue, places):
    return "\n\n".join([
        "# The facts (the diagnosis set's results)\n\n" + facts_text,
        "# A hypothesis: the definition\n\n" + definition,
        "# The information catalogue (what a strategy can read today)\n\n" + catalogue,
        "# The places with room (checked by code on the portfolio's records): one hypothesis for each\n\n" + place_lines(places),
        "Write the hypotheses now: one JSON object, nothing else."])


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


def clean(hs, places, first_number, available, source="diagnosis"):
    """(the hypotheses kept, the answers set aside with their reason, the minor deviations fixed). `places`: the pairs
    given, in their order (box and position set from them)."""
    kept, aside, fixes, done = [], [], [], set()
    n = first_number
    for k, h in enumerate(hs):
        idx = h.get("place")
        place = places[idx - 1] if isinstance(idx, int) and 1 <= idx <= len(places) else None
        if place is None:                                   # by its box and position
            box = TB.parse_box(str(h.get("box") or ""))
            boxn = TB.box_name({"regime": box[0], "side": box[1]}) if box else None
            pos = norm_position(h.get("position"))
            place = next((x for x in places if x["box"] == boxn and x["position"] == pos), None)
            if place is not None:
                fixes.append(f"answer {k + 1}: place '{idx}' read from its box and position")
        stmt = " ".join(str(h.get("statement") or "").split())
        info = " ".join(str(h.get("information") or "").split())
        missing = [f for f, v in (("statement", stmt), ("behaviour", str(h.get("behaviour") or "").strip()),
                                  ("information", info)) if not v]
        why = None
        if place is None:
            why = "not a pair given"
        elif (place["box"], place["position"]) in done:
            why = "pair already written"
        elif missing:
            why = "incomplete: " + ", ".join(missing) + " missing"
        elif out_of_step(stmt):
            why = f"out of the step (R4): '{out_of_step(stmt)}'"
        if why:
            aside.append({"answer": k + 1, "why": why, "place": idx, "statement": h.get("statement")})
            continue
        done.add((place["box"], place["position"]))
        rests = h.get("rests_on") or []
        rests = [rests] if isinstance(rests, str) else [str(x) for x in rests]
        kinds = kinds_of(info)
        lacking = [x for x in kinds if x not in available]
        rec = {"id": f"H{n:03d}", "parent": None, "statement": stmt, "position": place["position"], "box": place["box"],
               "behaviour": " ".join(str(h["behaviour"]).split()), "information": info,
               "if_true": " ".join(str(h.get("if_true") or "").split()),
               "if_false": " ".join(str(h.get("if_false") or "").split()),
               "rests_on": rests, "source": source,
               "status": "needs information" if lacking or not kinds else "open"}
        out = {f: rec[f] for f in FIELDS}
        if lacking or not kinds:
            out["information_request"] = lacking or ["no kind of the catalogue named: " + info]
        kept.append(out)
        n += 1
    return kept, aside, fixes


def campaign_hypotheses(campaign):
    d = STEP / f"{campaign}_run"
    return [json.loads(p.read_text()) for p in sorted(d.glob("H[0-9]*.json"))] if d.exists() else []


def places_to_write(campaign, written):
    """The pairs with room (room/C_run/pairs.json) that have no hypothesis yet in the campaign, in the grid's order."""
    f = ROOM / f"{campaign}_run" / "pairs.json"
    if not f.exists():
        sys.exit(f"{f} not found: run step 3's pairs first (room.py --campaign {campaign} --pairs)")
    taken = {(h["box"], h["position"]) for h in written}
    return [x for x in json.loads(f.read_text())["pairs"] if x["room"] and (x["box"], x["position"]) not in taken]


def main(argv=None, call=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--campaign", required=True)
    ap.add_argument("--model", default=DEFAULT_MODEL)
    ap.add_argument("--max-places", type=int, default=30)
    a = ap.parse_args(argv)
    if call is None:
        from lib import call

    run = STEP / f"{a.campaign}_run"
    run.mkdir(parents=True, exist_ok=True)
    facts = DIAGNOSIS / f"{a.campaign}_run" / "facts.md"
    if not facts.exists():
        sys.exit(f"{facts} not found: run step 1 (the diagnosis's facts) first")
    written = campaign_hypotheses(a.campaign)
    places = places_to_write(a.campaign, written)[:a.max_places]
    if not places:
        sys.exit("hypotheses: every pair with room already has its hypothesis")
    turn = 1 + len(list(run.glob("call_*.json")))
    system = (HERE / "system_prompt.md").read_text()
    request = request_text(facts.read_text(), definition_text((COMMON / "hypothesis.md").read_text()),
                           catalogue_summary(CATALOGUE_MD.read_text()), places)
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
    record = {"turn": turn, "model": a.model, "prompt_sha256": sha, "calls": len(calls), "cost": round(cost, 4),
              "cost_per_call": calls, "seconds": round(time.time() - t0, 1),
              "places_given": [f"{x['box']} / {x['position']}" for x in places], "written_before": len(written)}
    if hs is None:
        record["refused"] = "no readable JSON list of hypotheses, twice"
        write_atomic(run / f"call_{turn}.json", json.dumps(record, indent=1) + "\n")
        sys.exit("hypotheses: the answer could not be read (answer kept)")
    nums = [int(h["id"][1:]) for h in written]
    kept, aside, fixes = clean(hs, places, max(nums, default=0) + 1, available_kinds())
    for h in kept:
        write_atomic(run / f"{h['id']}.json", json.dumps(h, indent=1, ensure_ascii=False) + "\n")
    record.update(answers=len(hs), written=[h["id"] for h in kept], set_aside=aside, fixed=fixes,
                  places_left=len(places) - len(kept),
                  by_position={p: sum(h["position"] == p for h in kept) for p in POSITIONS},
                  needs_information=[h["id"] for h in kept if h["status"] == "needs information"])
    write_atomic(run / f"call_{turn}.json", json.dumps(record, indent=1, ensure_ascii=False) + "\n")
    print(f"hypotheses {a.campaign} turn {turn}: {len(places)} places given, {len(hs)} answers, {len(kept)} written, "
          f"{len(aside)} set aside; {len(calls)} call(s), {cost:.4f} USD, {record['seconds']} s")
    return kept, record


if __name__ == "__main__":
    import pinned                       # the pinned environment (common/pinned_environment.md)
    pinned.ensure()
    main()
