"""Reasoning step plan_test (card: ../card.md): one hypothesis's test plan, written before anything runs: a comparison,
or a pipeline plan (a research direction, common/direction.md), or an information request (R4: never a change or a
replay).

  VENV plan_test.py --campaign C --hypothesis H [--model M] [--from DIR] [--out-dir DIR]

Reads the hypothesis H (reasoning/diagnosis/C_run/hypotheses/H.json, else reasoning/read_test/C_run/hypotheses/H.json;
--from DIR reads DIR/H.json), makes one closed-book model call (common/lib.py's `call`), checks the answer in code
(refuses only the unreadable, at most 3 attempts; fixes near misses) and writes reasoning/plan_test/C_run/H.json (or
DIR/H.json with --out-dir).
"""
import argparse, hashlib, json, re, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEP = HERE.parent
REASONING = STEP.parent
STEPS = REASONING.parent
COMMON = STEPS / "common"
sys.path.insert(0, str(COMMON))
from lib import call, with_common, write_atomic  # noqa: E402  (common/lib.py)

ATTEMPTS = 3
KINDS = ("comparison", "pipeline", "untestable")   # the layer's plans (common/hypothesis.md, the frame; R4, 2026-12-10)
NOT_THE_LAYERS = ("change", "replay", "rule", "modify", "remove", "add")   # the operator's tools, never the layer's plan
VERDICTS = ("supported", "rejected", "open")
DIRECTION_KEYS = ("theme", "target_box", "information")              # common/direction.md, "A research direction"
CATALOGUE = REASONING / "information" / "catalogue.md"                   # once reasoning/information/ is merged
CATALOGUE_FIXTURE = HERE / "fixtures" / "catalogue.md"
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


# ---- the vocabulary, read from the definitions themselves (one place for each thing) ----
def _row(text, part):
    m = re.search(rf"^\|\s*\*\*{part}\*\*\s*\|[^|]*\|([^|]*)\|", text, re.M)
    if not m:
        raise SystemExit(f"common/comparison.md: no row '{part}'")
    return m.group(1)


def _ticks(cell):
    """The values of a cell: its backticked words, not those inside a value's explanation in parentheses."""
    while re.search(r"\([^()]*\)", cell):
        cell = re.sub(r"\([^()]*\)", "", cell)
    return [v for v in re.findall(r"`([^`]+)`", cell) if re.fullmatch(r"[a-z_]+", v)]


def vocabulary(comparison=None, category=None):
    """The values a plan may use: comparison.md's lists, idea_category.md's kinds of information, the twelve boxes."""
    c = comparison if comparison is not None else (COMMON / "comparison.md").read_text()
    k = category if category is not None else (COMMON / "idea_category.md").read_text()
    v = {p: _ticks(_row(c, p)) for p in ("subject", "measure", "split", "baseline", "test")}
    v["filter"] = {}
    for part in _row(c, "filter").split(";"):
        key, *vals = _ticks(part)
        v["filter"][key] = vals
    q1 = k.split("## Question 1")[1].split("## Question 2")[0]
    v["information"] = re.findall(r"^\|\s*\*\*([^*]+)\*\*\s*\|", q1, re.M)
    import target_box                              # common/target_box.py: the twelve boxes (regime.md x side)
    v["boxes"] = [f"{r}, {s}" for r, s in target_box.BOXES]
    return v


def check_direction(d, v, fixed):
    """A research direction (common/direction.md): a theme, a box of the twelve or none, a kind of information."""
    if isinstance(d, str):
        d = {"theme": d}
    if not isinstance(d, dict) or not str(d.get("theme") or d.get("theory") or "").strip():
        raise ValueError("a pipeline plan writes its research direction with its theme")
    if "theme" not in d:
        fixed.append("direction: 'theory' read as 'theme'")
    out = {"theme": " ".join(str(d.get("theme") or d.get("theory")).split())}
    box = d.get("target_box") or d.get("box")
    if box in (None, "", "null", "none"):
        out["target_box"] = None
    else:
        import target_box
        b = target_box.parse_box(str(box))
        if b is None:
            raise ValueError(f"direction.target_box {box!r} is not one of the boxes: {'; '.join(v['boxes'])} (or null)")
        out["target_box"] = f"{b[0]}, {b[1]}"
        if out["target_box"] != box:
            fixed.append(f"direction.target_box: {box!r} -> {out['target_box']!r}")
    info = d.get("information")
    out["information"] = fix(info, v["information"], "direction.information", fixed) if info else None
    return out


# ---- the checks: refuse only the unreadable, fix a near miss ----
def _canon(s):
    s = re.sub(r"[\s\-]+", "_", str(s).strip().lower())
    if s.endswith("ies"):
        return s[:-3] + "y"
    return s[:-1] if s.endswith("s") and not s.endswith("ss") else s


def fix(value, allowed, where, fixed):
    """`value` if it is in `allowed`; its allowed spelling if it is a near miss (case, plural, hyphen or space), listed
    in `fixed`; else ValueError (the comparison or the judge could not run it)."""
    if value in allowed:
        return value
    for a in allowed:
        if _canon(a) == _canon(value):
            fixed.append(f"{where}: {value!r} -> {a!r}")
            return a
    raise ValueError(f"{where} {value!r} is not one of {', '.join(allowed)}")


def fix_date(value, where, fixed):
    s = str(value).strip()
    if DATE.match(s):
        return s
    if re.fullmatch(r"\d{4}", s):
        fixed.append(f"{where}: {value!r} -> '{s}-01-01'")
        return f"{s}-01-01"
    if re.fullmatch(r"\d{4}-\d{2}", s):
        fixed.append(f"{where}: {value!r} -> '{s}-01'")
        return f"{s}-01"
    raise ValueError(f"{where} {value!r} is not a date YYYY-MM-DD")


def check_spec(s, v, fixed):
    if not isinstance(s, dict):
        raise ValueError("spec is not an object")
    out = {"subject": fix(s.get("subject"), v["subject"], "spec.subject", fixed),
           "portfolio": s.get("portfolio") or None,
           "measure": fix(s.get("measure"), v["measure"], "spec.measure", fixed)}
    split = s.get("split") or []
    if isinstance(split, str):
        fixed.append(f"spec.split: {split!r} -> [{split!r}]")
        split = [split]
    if len(split) > 2:
        raise ValueError(f"spec.split has {len(split)} dimensions; at most two")
    # A regime split may name one element (comparison.md: `market_regime.agitation`): the split, then its element,
    # checked by the comparison tool below.
    out["split"] = [fix(x.split(".")[0], v["split"], "spec.split", fixed) + "." + x.split(".", 1)[1]
                    if isinstance(x, str) and "." in x else fix(x, v["split"], "spec.split", fixed) for x in split]
    f = s.get("filter") or {}
    out["filter"] = {k: fix(f.get(k, "all"), vals, f"spec.filter.{k}", fixed) for k, vals in v["filter"].items()}
    out["baseline"] = fix(s.get("baseline", "none"), v["baseline"], "spec.baseline", fixed)
    parts = s.get("parts", "all")
    if parts != "all":
        if not isinstance(parts, dict) or set(parts) != {"choose", "judge"}:
            raise ValueError("spec.parts is neither \"all\" nor {\"choose\": [start, end], \"judge\": [start, end]}")
        parts = {k: [fix_date(d, f"spec.parts.{k}", fixed) for d in parts[k]] for k in ("choose", "judge")}
    out["parts"] = parts
    ps = s.get("period_split")
    if ps is None and (out["baseline"] == "other_part" or "period" in out["split"] or out["filter"].get("period", "all") != "all"):
        ps = "2022-01-01"   # the README's default (common/data_use.md: the check half from 2022)
        fixed.append("spec.period_split: missing -> '2022-01-01' (the default)")
    out["period_split"] = fix_date(ps, "spec.period_split", fixed) if ps is not None else None
    out["test"] = fix(s.get("test", "none"), v["test"], "spec.test", fixed)
    out["seed"] = int(s.get("seed") or 0)
    refused = tool_check({k: v_ for k, v_ in out.items() if v_ is not None})
    if refused:
        raise ValueError(f"the comparison tool would refuse this spec: {refused}")
    return out


def _number(x, where, fixed):
    if isinstance(x, (int, float)) and not isinstance(x, bool):
        return x
    s = str(x).strip()
    m = re.fullmatch(r"(\d+)\s*/\s*(\d+)", s)
    if m:
        n = round(int(m.group(1)) / int(m.group(2)), 4)
    else:
        m = re.match(r"(-?\d+(?:\.\d+)?)", s)
        if not m:
            raise ValueError(f"{where} {x!r} is not a number")
        n = float(m.group(1))
        n = int(n) if n.is_integer() else n
    fixed.append(f"{where}: {x!r} -> {n}")
    return n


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


def check_expected(e, fixed):
    if not isinstance(e, list) or not e:
        raise ValueError("no expected outcome: write each as {\"id\", \"rule\", \"verdict\"}")
    out = []
    for i, x in enumerate(e, 1):
        if not isinstance(x, dict) or not str(x.get("rule") or "").strip():
            raise ValueError(f"expected outcome {i} has no rule")
        out.append({"id": str(x.get("id") or f"E{i}"),
                    "rule": x["rule"].strip(),
                    "verdict": fix(str(x.get("verdict", "")).strip(), VERDICTS, f"expected[{i}].verdict", fixed)})
    return out


def check(answer, v):
    """The plan from the model's answer: (plan, fixed). ValueError when it is unreadable, or when it is not one of the
    layer's kinds (a change, a replay: the operator's tools, R4)."""
    fixed = []
    kind = answer.get("kind")
    if _canon(kind) in NOT_THE_LAYERS:
        raise ValueError(f"kind {kind!r}: the reasoning layer plans a comparison or a pipeline (a research direction), "
                         "never a change of the portfolio or of a rule of the workflow")
    kind = fix(kind, KINDS, "kind", fixed)
    plan = {"kind": kind}
    if kind == "comparison":
        plan["spec"] = check_spec(answer.get("spec"), v, fixed)
    elif kind == "pipeline":
        plan["direction"] = check_direction(answer.get("direction") or answer.get("brief"), v, fixed)
    else:
        r = answer.get("request")
        if not isinstance(r, dict):
            raise ValueError("an untestable plan writes its information request")
        plan["request"] = {"kind": fix(r.get("kind"), v["information"], "request.kind", fixed),
                           **{k: r[k] for k in ("coins", "from", "to", "why") if r.get(k) is not None}}
    plan["expected"] = [] if kind == "untestable" else check_expected(answer.get("expected"), fixed)
    plan["why"] = str(answer.get("why") or "").strip()
    return plan, fixed


def parse(text):
    """The answer's JSON object (in a fenced block or bare); ValueError when there is none."""
    m = re.search(r"```(?:json)?\s*\n(.*?)```", text, re.S)
    src = m.group(1) if m else text
    i = src.find("{")
    if i < 0:
        raise ValueError("no JSON object in the answer")
    try:
        obj, _ = json.JSONDecoder().raw_decode(src[i:])
    except ValueError as e:
        raise ValueError(f"the JSON object cannot be read ({e})")
    if not isinstance(obj, dict):
        raise ValueError("the answer is not a JSON object")
    return obj


# ---- the call ----
def hypothesis_file(campaign, hid, source=None):
    """The hypothesis's file; a test id H001.2 is a new test of hypothesis H001 (reasoning/README.md, a test id)."""
    base = hid.split(".")[0]
    dirs = [Path(source)] if source else [REASONING / d / f"{campaign}_run" / "hypotheses" for d in ("diagnosis", "read_test")]
    for d in dirs:
        if (d / f"{base}.json").exists():
            return d / f"{base}.json"
    raise SystemExit(f"hypothesis {base} not found in {', '.join(map(str, dirs))}")


def earlier_tests(campaign, hid, root=None):
    """The tests this hypothesis already had in the campaign, before test id hid: each one's plan (kind, test,
    expected) and its reading (verdict, the reader's words, the challenge's decision), so that a new test does not
    repeat one already run. Empty for a first test."""
    root = Path(root or REASONING)
    run, base = f"{campaign}_run", hid.split(".")[0]
    n = int(hid.split(".")[1]) if "." in hid else 1
    out = []
    for k in range(1, n):
        tid = base if k == 1 else f"{base}.{k}"
        plan = next((p for p in (root / "plan_test" / run / f"{tid}.json", root / "cycle" / run / "plans" / f"{tid}.json")
                     if p.exists()), None)
        if plan is None:
            continue
        pj = json.loads(plan.read_text())
        rd = root / "read_test" / run / f"{tid}.json"
        ch = root / "challenge" / run / f"{tid}.json"
        r = json.loads(rd.read_text()) if rd.exists() else {}
        c = json.loads(ch.read_text()) if ch.exists() else {}
        out.append({"test": tid, "kind": pj.get("kind"),
                    "test_run": pj.get("spec") or pj.get("direction") or pj.get("change") or pj.get("replay") or pj.get("brief"),
                    "expected": pj.get("expected"), "verdict": r.get("verdict"), "reading": (r.get("reading") or "")[:1500],
                    "challenge": c.get("decision")})
    return out


def request_of(h, catalogue, v, earlier=()):
    shown = {k: h.get(k) for k in ("statement", "aspect", "if_true", "if_false", "parent", "gap_points", "gap_evidence")
             if h.get(k) not in (None, "")}
    return (f"[THE HYPOTHESIS]\n{json.dumps(shown, indent=2)}\n"
            f"The kind of test its author expected (a guess; you choose): {h.get('test_kind', 'not said')}\n"
            + ("It is the research direction of a supported hypothesis (its parent): write the pipeline plan.\n"
               if h.get("parent") and h.get("test_kind") == "pipeline" else "")
            + f"\n[THE BOXES A DIRECTION CAN NAME (a market state at the previous close, and a side)]\n"
            + "; ".join(v["boxes"]) + "\n\n"
            f"[THE KINDS OF INFORMATION]\n" + "; ".join(v["information"]) + "\n\n"
            f"[THE INFORMATION CATALOGUE]\n{catalogue}\n\n"
            + (f"[THE EARLIER TESTS OF THIS HYPOTHESIS]\n{json.dumps(list(earlier), indent=2)}\n"
               "They did not settle it. Write a different test that separates if_true from if_false where they could "
               "not (the reading says what they did not show); never the same test again.\n\n" if earlier else "")
            + "Write the test plan of this hypothesis: one JSON object, in the format.")


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--campaign", required=True)
    a.add_argument("--hypothesis", required=True)
    a.add_argument("--model", default="claude-opus-5-5")
    a.add_argument("--from", dest="source", help="the folder holding H.json (default: the campaign's diagnosis, then read_test)")
    a.add_argument("--out-dir", type=Path, help="default: reasoning/plan_test/C_run")
    args = a.parse_args()

    h = json.loads(hypothesis_file(args.campaign, args.hypothesis, args.source).read_text())
    v = vocabulary()
    catalogue = (CATALOGUE if CATALOGUE.exists() else CATALOGUE_FIXTURE).read_text()
    system = with_common((HERE / "system_prompt.md").read_text())
    request = request_of(h, catalogue, v, earlier_tests(args.campaign, args.hypothesis))
    sha = hashlib.sha256((system + "\n" + request).encode()).hexdigest()[:12]

    cost, retry, t0 = 0.0, "", time.time()
    for attempt in range(1, ATTEMPTS + 1):
        text, c = call(args.model, system, request + retry)
        cost += c
        try:
            plan, fixed = check(parse(text), v)
            break
        except ValueError as e:
            print(f"answer refused: {e}", file=sys.stderr)
            retry = f"\n\nYour previous answer was refused: {e}. Give your answer again, in the format.\n[YOUR PREVIOUS ANSWER]\n{text}"
    else:
        sys.exit(f"no readable plan after {ATTEMPTS} attempts; cost {cost:.4f} USD")

    out = {"hypothesis": args.hypothesis, **plan, "cost": round(cost, 4),
           "call": {"model": args.model, "prompt_sha": sha, "seconds": round(time.time() - t0, 1),
                    "attempts": attempt, "fixed": fixed}}
    d = (args.out_dir or STEP / f"{args.campaign}_run").resolve()
    d.mkdir(parents=True, exist_ok=True)
    write_atomic(d / f"{args.hypothesis}.json", json.dumps(out, indent=2) + "\n")
    print(f"plan_test {args.campaign} {args.hypothesis}: {plan['kind']}, {len(plan['expected'])} outcomes, "
          f"{len(fixed)} fixed; cost {cost:.4f} USD")


if __name__ == "__main__":
    import pinned   # the pinned environment (common/pinned_environment.md)
    pinned.ensure()
    main()
