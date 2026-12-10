"""The challenge step (reasoning layer, topic 72; card: ../card.md): a verdict read by a red team.

  VENV challenge.py --campaign C --hypothesis H [--model M] [--inputs DIR]

Reads the hypothesis, its plan, its result and its reading (under DIR, default the layer's folder `reasoning/`), makes
one closed-book model call (common/lib.py's `call`) with the checklist, the trading principles and the test vocabulary
pasted from common/, checks the answer, and writes reasoning/challenge/C_run/H.json and that folder's INDEX.md.
Code refuses only an unreadable answer (asked again once, with the fault named); minor deviations are fixed and listed.
"""
import argparse, difflib, json, re, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEP = HERE.parent                      # reasoning/challenge
REASONING = STEP.parent                 # reasoning/
COMMON = REASONING.parent / "common"
sys.path.insert(0, str(COMMON))
from lib import without_examples      # noqa: E402  (no examples in prompts: CLAUDE.md)

MODEL = "claude-opus-5-5"
ITEMS = ["sample", "period", "baseline", "setting", "lookahead", "frame", "aspect"]   # reasoning_cycle.md, the checklist

# The test vocabulary (common/comparison.md, common/change.md): the values a redo may use.
SUBJECTS = ["portfolio", "strategies", "trades"]
MEASURES = ["mean", "sharpe", "calmar", "worst_fall", "return", "share_of_losses", "best_gain", "kept"]
SPLITS = ["period", "year", "window", "market", "market_regime", "coin_regime", "strategy", "coin", "side",
          "source_of_return", "fall"]
BASELINES = ["none", "holding", "random_entry", "other_part"]
TESTS = ["none", "sign_across", "difference"]
COINS, SIDES = ["all", "old"], ["all", "long", "short"]
KINDS = ["add", "modify", "remove"]
ALIASES = {"sign_test": "sign_across", "sign": "sign_across", "binomial": "sign_across", "t_test": "difference",
           "t": "difference", "random": "random_entry", "random_entries": "random_entry", "hold": "holding",
           "buy_and_hold": "holding", "before_after": "other_part", "drawdown": "worst_fall",
           "max_drawdown": "worst_fall", "best_close": "best_gain", "mfe": "best_gain", "share_kept": "kept",
           "strategy": "strategies", "trade": "trades", "reopened": "reopen", "re_open": "reopen", "kept": "keep",
           "keeps": "keep", "removed": "remove", "modified": "modify", "added": "add"}


class Unreadable(Exception):
    """An answer the step cannot use (asked again once)."""


# ---------- the inputs ----------
def inputs(root, campaign, h):
    """The four files of hypothesis h, as {name: (path, text or None)}. The hypothesis, the plan and the reading must
    exist; the result is absent for a `pipeline` plan (not run by the cycle). A plan's kind names its result's step:
    a comparison's, the judge's (a change) or the replay's."""
    run = f"{campaign}_run"
    base = h.split(".")[0]                       # a retest H001.2 tests hypothesis H001 (reasoning/README.md, a test id)
    hyp = next((p for p in (root / "diagnosis" / run / "hypotheses" / f"{base}.json",
                            root / "read_test" / run / "hypotheses" / f"{base}.json") if p.exists()), None)
    plan = next((p for p in (root / "plan_test" / run / f"{h}.json", root / "cycle" / run / "plans" / f"{h}.json")
                 if p.exists()), root / "plan_test" / run / f"{h}.json")   # a retest's plan: the cycle's copy of the redo
    read = root / "read_test" / run / f"{h}.json"
    missing = [n for n, p in (("hypothesis", hyp), ("plan", plan), ("reading", read)) if p is None or not p.exists()]
    if missing:
        sys.exit(f"challenge: {h} of campaign {campaign}: no {', '.join(missing)} file under {root}")
    kind = json.loads(plan.read_text(encoding="utf-8")).get("kind")
    res = root / {"comparison": "comparison", "change": "judge", "replay": "replay"}.get(kind, "comparison") / run / f"{h}.json"
    out = {"hypothesis": hyp, "plan": plan, "result": res, "reading": read}
    return {n: (p, p.read_text(encoding="utf-8") if p.exists() else None) for n, p in out.items()}


def section(text, title):
    """A markdown section (from its `## title` heading to the next `## `)."""
    m = re.search(rf"^## {re.escape(title)}.*?(?=^## |\Z)", text, re.S | re.M)
    if not m:
        sys.exit(f"challenge: section '{title}' not found in a definition")
    return m.group(0).strip()


def request(files, root, earlier=()):
    """The request: the definitions (pasted from common/, one place each), then the four files."""
    rd = lambda n: (COMMON / n).read_text(encoding="utf-8")
    parts = ["# The definitions",
             "## The checklist (common/reasoning_cycle.md)\n" + section(rd("reasoning_cycle.md"), "The checklist").split("\n", 1)[1],
             "## The trading principles (common/trading_principles.md, in full)\n" + section(rd("trading_principles.md"), "The principles").split("\n", 1)[1],
             "## The aspects a hypothesis can blame (common/hypothesis.md)\n" + without_examples(section(rd("hypothesis.md"), "The aspects").split("\n", 1)[1]),
             "## The vocabulary of a test: a comparison (common/comparison.md)\n" + section(rd("comparison.md"), "What a comparison is").split("\n", 1)[1]
             + "\n\n" + section(rd("comparison.md"), "Its parts") + "\n\n" + section(rd("comparison.md"), "Rules"),
             "## The vocabulary of a test: a change and its judge (common/change.md)\n" + section(rd("change.md"), "What a change is").split("\n", 1)[1]
             + "\n\n" + section(rd("change.md"), "The judge"),
             "## The vocabulary of a test: a replay (common/replay.md)\n" + plan_test().replay_definition(),
             "## The JSON keys of a test\n"
             '- comparison spec: {"subject", "portfolio" (a path or null), "measure", "split" (a list of 0 to 2), '
             '"filter": {"coins", "sides"}, "baseline", "parts" ("all" or {"choose": [start, end], "judge": [start, end]}), '
             '"period_split" (a date, for other_part and period), "test", "seed"}\n'
             '- change: {"kind", "portfolio" (a path or null), "strategies" (a list or "all"), '
             '"modifier" ({"name", "setting"} or null), "candidate" (a strategy key or null)}\n'
             '- replay: {"part" (step5, admission, sizing or regime), "portfolio" (a path or null), "setting" '
             '({name: value}, the one setting changed), "band_on" (the name the band is taken on, or null), '
             '"setting_kind" (length, share, threshold or none), "chosen_on" ([start, end], ending before the last day)}',
             "# The files of the hypothesis challenged"]
    for name, (path, text) in files.items():
        parts.append(f"## The {name} ({path.relative_to(root)})\n" + (text.strip() if text is not None else
                     "(no result file: the plan is not run by the cycle, or not yet)"))
    if earlier:
        parts.append("# The hypothesis's earlier tests (they did not settle it)\n" + json.dumps(earlier, indent=1, ensure_ascii=False)
                     + "\nA reopen's redo must test what none of these tests already ran (plan_test's rule): never the same test again.")
    return "\n\n".join(parts) + "\n"


# ---------- reading and checking the answer ----------
def parse(text):
    """The answer's JSON object (code fences and text around it ignored)."""
    a, b = text.find("{"), text.rfind("}")
    if a < 0 or b < a:
        raise Unreadable("no JSON object in the answer")
    try:
        d = json.loads(text[a:b + 1])
    except ValueError as e:
        raise Unreadable(f"the JSON object does not parse ({e})")
    if not isinstance(d, dict):
        raise Unreadable("the answer is not a JSON object")
    return d


def near(value, allowed, what, fixed):
    """A value of the vocabulary: exact, an alias, a plural, or a close spelling (fixed and listed); else Unreadable."""
    if not isinstance(value, str):
        raise Unreadable(f"{what}: {value!r} is not one of {allowed}")
    v = re.sub(r"[\s\-]+", "_", value.strip().lower())
    for cand in (v, ALIASES.get(v), v[:-1] if v.endswith("s") else None):
        if cand in allowed:
            if cand != value:
                fixed.append(f"{what}: '{value}' read as '{cand}'")
            return cand
    close = difflib.get_close_matches(v, allowed, n=1, cutoff=0.8)
    if close:
        fixed.append(f"{what}: '{value}' read as '{close[0]}'")
        return close[0]
    raise Unreadable(f"{what}: '{value}' is not one of {allowed}")


def check_spec(s, fixed):
    """A comparison specification in the vocabulary of common/comparison.md (defaults filled, near misses fixed)."""
    if not isinstance(s, dict):
        raise Unreadable("redo.spec is not an object")
    out = {"subject": near(s.get("subject"), SUBJECTS, "redo.spec.subject", fixed),
           "portfolio": s.get("portfolio"),
           "measure": near(s.get("measure"), MEASURES, "redo.spec.measure", fixed)}
    split = s.get("split") or []
    split = [split] if isinstance(split, str) else split
    if not isinstance(split, list) or len(split) > 2:
        raise Unreadable(f"redo.spec.split: {split!r} is not a list of at most two splits")
    out["split"] = [near(x, SPLITS, "redo.spec.split", fixed) for x in split]
    f = s.get("filter") if isinstance(s.get("filter"), dict) else {}
    if not isinstance(s.get("filter"), dict):
        fixed.append("redo.spec.filter missing: all coins, all sides")
    out["filter"] = {"coins": near(f.get("coins", "all"), COINS, "redo.spec.filter.coins", fixed),
                     "sides": near(f.get("sides", "all"), SIDES, "redo.spec.filter.sides", fixed)}
    out["baseline"] = near(s.get("baseline", "none"), BASELINES, "redo.spec.baseline", fixed)
    parts = s.get("parts", "all")
    if parts != "all" and not (isinstance(parts, dict) and {"choose", "judge"} <= set(parts)):
        raise Unreadable(f"redo.spec.parts: {parts!r} is neither \"all\" nor {{choose, judge}}")
    out["parts"] = parts
    if s.get("period_split") or out["baseline"] == "other_part" or "period" in out["split"]:
        out["period_split"] = s.get("period_split") or "2022-01-01"
        if not s.get("period_split"):
            fixed.append("redo.spec.period_split missing: 2022-01-01 (the check half)")
    out["test"] = near(s.get("test", "none"), TESTS, "redo.spec.test", fixed)
    out["seed"] = s.get("seed", 0)
    refused = tool_check(out)
    if refused:
        raise Unreadable(f"the comparison tool would refuse the redo's spec: {refused}")
    return out


def tool_check(spec):
    """The comparison tool's own check of a specification (reasoning/comparison/helper/compare.py, `read_spec`): the one
    place that knows which measures, splits and baselines each subject accepts. Its refusal, as a message, or None."""
    import importlib.util
    path = Path(__file__).resolve().parents[2] / "comparison" / "helper" / "compare.py"
    spec_ = importlib.util.spec_from_file_location("reasoning_compare", path)
    mod = importlib.util.module_from_spec(spec_)
    spec_.loader.exec_module(mod)
    try:
        mod.read_spec({k: v for k, v in spec.items() if v is not None or k == "portfolio"})
    except mod.Invalid as e:
        return str(e)
    return None


def check_change(c, fixed):
    """A change in the vocabulary of common/change.md."""
    if not isinstance(c, dict):
        raise Unreadable("redo.change is not an object")
    out = {"kind": near(c.get("kind"), KINDS, "redo.change.kind", fixed), "portfolio": c.get("portfolio")}
    st = c.get("strategies", "all")
    out["strategies"] = st if st == "all" or isinstance(st, list) else [st]
    m = c.get("modifier")
    if out["kind"] == "modify":
        if not (isinstance(m, dict) and m.get("name")):
            raise Unreadable("redo.change: a modify change has no modifier {name, setting}")
        name = re.sub(r"[^a-z0-9]+", "_", str(m["name"]).lower()).strip("_")
        if name != m["name"]:
            fixed.append(f"redo.change.modifier.name: '{m['name']}' read as '{name}'")
        m = {"name": name, "setting": m.get("setting")}
    out["modifier"] = m if out["kind"] == "modify" else None
    out["candidate"] = c.get("candidate")
    if out["kind"] == "add" and not out["candidate"]:
        raise Unreadable("redo.change: an add change names no candidate")
    return out


def plan_test():
    """plan_test's module (reasoning/plan_test/helper/plan_test.py), loaded from its file: the replay's definition as a
    prompt pastes it and the check of a replay spec (one place each)."""
    import importlib.util
    path = Path(__file__).resolve().parents[2] / "plan_test" / "helper" / "plan_test.py"
    spec = importlib.util.spec_from_file_location("reasoning_plan_test", path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def check_replay(r, fixed):
    """A replay spec, checked by plan_test's check (the replay frame's rules); its refusal is Unreadable."""
    try:
        return plan_test().check_replay(r, fixed)
    except ValueError as e:
        raise Unreadable(f"redo.{e}")


def check_redo(r, fixed):
    """The redo in plan_test's shape: {"kind", "spec" | "change" | "replay", "expected"}; a bare spec, change or replay
    spec is wrapped."""
    if not isinstance(r, dict):
        raise Unreadable("a reopen has no redo (a comparison, a change or a replay)")
    if "part" in r and "kind" not in r:
        fixed.append("redo: a bare replay spec, wrapped")
        r = {"kind": "replay", "expected": r.get("expected", []), "replay": {k: v for k, v in r.items() if k != "expected"}}
    if "subject" in r and "kind" not in r:
        fixed.append("redo: a bare spec, wrapped")
        r = {"kind": "comparison", "expected": r.get("expected", []), "spec": {k: v for k, v in r.items() if k != "expected"}}
    elif r.get("kind") in KINDS:
        fixed.append("redo: a bare change, wrapped")
        r = {"kind": "change", "expected": r.get("expected", []), "change": {k: v for k, v in r.items() if k != "expected"}}
    kind = near(r.get("kind"), ["comparison", "change", "replay"], "redo.kind", fixed)
    out = {"kind": kind}
    if kind == "comparison":
        out["spec"] = check_spec(r.get("spec"), fixed)
    elif kind == "change":
        out["change"] = check_change(r.get("change"), fixed)
    else:
        out["replay"] = check_replay(r.get("replay"), fixed)
    exp = r.get("expected") or []
    exp = [exp] if isinstance(exp, str) else [str(x) for x in exp]
    if not exp:
        fixed.append("redo.expected missing: the reversing outcome is not stated")
    out["expected"] = exp
    return out


def check(d, n_principles):
    """The answer checked: returns (decision, checklist, principles, redo, why, fixed); Unreadable on a major fault."""
    fixed = []
    decision = near(d.get("decision"), ["keep", "reopen"], "decision", fixed)
    cl = d.get("checklist")
    if not isinstance(cl, dict):
        raise Unreadable("no checklist object")
    checklist = {}
    for k, v in cl.items():
        key = difflib.get_close_matches(re.sub(r"[\s\-]+", "_", str(k).strip().lower()), ITEMS, n=1, cutoff=0.75)
        if not key:
            fixed.append(f"checklist: extra item '{k}' left out")
            continue
        if key[0] != k:
            fixed.append(f"checklist: '{k}' read as '{key[0]}'")
        checklist[key[0]] = v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)
    missing = [i for i in ITEMS if not str(checklist.get(i, "")).strip()]
    if missing:
        raise Unreadable(f"checklist items not answered: {', '.join(missing)}")
    principles = []
    for p in d.get("principles") or []:
        p = p if isinstance(p, dict) else {"principle": str(p), "why": ""}
        raw = str(p.get("principle", ""))
        m = re.search(r"P\s*(\d+)", raw, re.I)
        pid = f"P{int(m.group(1))}" if m else raw
        if pid != raw:
            fixed.append(f"principle '{raw}' read as '{pid}'")
        if not (m and 1 <= int(m.group(1)) <= n_principles):
            fixed.append(f"principle '{raw}' is not one of P1 to P{n_principles} (kept as written)")
        principles.append({"principle": pid, "why": str(p.get("why", ""))})
    redo = d.get("redo")
    if decision == "reopen":
        redo = check_redo(redo, fixed)
    elif redo:
        fixed.append("a keep with a redo: the redo kept as information, the decision stands")
    return decision, checklist, principles, redo or None, str(d.get("why", "")), fixed


def n_principles():
    return len(re.findall(r"^\| P\d+ \|", (COMMON / "trading_principles.md").read_text(encoding="utf-8"), re.M))


# ---------- the run ----------
def index(folder):
    """INDEX.md: one line per challenge in the folder (rebuilt from the files)."""
    lines = ["# Challenges", "", "| Hypothesis | Decision | Principles | Redo | Cost (USD) |", "|---|---|---|---|---|"]
    for f in sorted(folder.glob("H*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        lines.append(f"| {d['hypothesis']} | {d['decision']} | {', '.join(p['principle'] for p in d['principles']) or '-'} "
                     f"| {(d.get('redo') or {}).get('kind', '-') if d['decision'] == 'reopen' else '-'} | {d.get('cost', 0):.4f} |")
    return "\n".join(lines) + "\n"


def earlier_tests(campaign, h, root=REASONING):
    """The hypothesis's tests before this one: plan_test's own function (reasoning/plan_test/helper/plan_test.py,
    `earlier_tests`, one place), loaded from its file."""
    import importlib.util
    path = Path(__file__).resolve().parents[2] / "plan_test" / "helper" / "plan_test.py"
    spec = importlib.util.spec_from_file_location("reasoning_plan_test", path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.earlier_tests(campaign, h, root)


def run(campaign, h, model=MODEL, root=REASONING, out_root=STEP, call=None):
    if call is None:
        from lib import call
    from lib import write_atomic, utc_now
    files = inputs(Path(root), campaign, h)
    system = (HERE / "system_prompt.md").read_text(encoding="utf-8")
    req, cost, t0, faults = request(files, Path(root), earlier_tests(campaign, h, root)), 0.0, time.time(), []
    folder = Path(out_root) / f"{campaign}_run"
    folder.mkdir(parents=True, exist_ok=True)
    for attempt in (1, 2):
        text, c = call(model, system, req if attempt == 1 else
                       req + f"\n\n# Your previous answer could not be used\n{faults[-1]}\nAnswer again: the whole JSON object.\n")
        cost += c
        try:
            decision, checklist, principles, redo, why, fixed = check(parse(text), n_principles())
            break
        except Unreadable as e:
            faults.append(str(e))
            print(f"challenge: {h}: answer {attempt} unreadable: {e}", file=sys.stderr)
            (folder / f"{h}.unreadable_{attempt}.txt").write_text(text, encoding="utf-8")
    else:
        sys.exit(f"challenge: {h}: two unreadable answers ({'; '.join(faults)}); saved in {folder}; cost {cost:.4f} USD")
    out = {"hypothesis": h, "decision": decision, "checklist": {i: checklist[i] for i in ITEMS}, "principles": principles,
           "redo": redo, "why": why, "cost": round(cost, 6), "model": model, "seconds": round(time.time() - t0, 1),
           "fixed": fixed + [f"answer 1 unreadable: {f}" for f in faults], "at": utc_now()}
    write_atomic(folder / f"{h}.json", json.dumps(out, indent=1, ensure_ascii=False) + "\n")
    write_atomic(folder / "INDEX.md", index(folder))
    print(f"challenge: {h}: {decision}; principles {[p['principle'] for p in principles]}; "
          f"redo {(redo or {}).get('kind')}; {cost:.4f} USD", file=sys.stderr)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--campaign", required=True)
    ap.add_argument("--hypothesis", required=True)
    ap.add_argument("--model", default=MODEL)
    ap.add_argument("--inputs", default=str(REASONING), help="the reasoning folder the four files are read from")
    a = ap.parse_args(argv)
    run(a.campaign, a.hypothesis, a.model, Path(a.inputs))


if __name__ == "__main__":
    import pinned  # the pinned environment (common/pinned_environment.md)
    pinned.ensure()
    main()
