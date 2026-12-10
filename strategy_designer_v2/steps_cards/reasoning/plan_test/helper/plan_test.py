"""Reasoning step plan_test (card: ../card.md): one hypothesis's test plan, written before anything runs.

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
KINDS = ("comparison", "change", "replay", "pipeline", "untestable")
OLD_KINDS = {"rule": "replay"}       # before 2026-12-10 a rule was planned in words; it is now a replay (common/replay.md)
VERDICTS = ("supported", "rejected", "open")
BRIEF_KEYS = ("theory", "venue", "instruments", "bar", "period", "side")   # 01_brief/card.md, its closed list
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


def vocabulary(comparison=None, change=None, category=None):
    """The values a plan may use: comparison.md's lists, change.md's kinds, idea_category.md's kinds of information."""
    c = comparison if comparison is not None else (COMMON / "comparison.md").read_text()
    g = change if change is not None else (COMMON / "change.md").read_text()
    k = category if category is not None else (COMMON / "idea_category.md").read_text()
    v = {p: _ticks(_row(c, p)) for p in ("subject", "measure", "split", "baseline", "test")}
    v["filter"] = {}
    for part in _row(c, "filter").split(";"):
        key, *vals = _ticks(part)
        v["filter"][key] = vals
    v["change_kind"] = re.findall(r"^\|\s*\*\*(\w+)\*\*\s*\|", g.split("## The judge")[0], re.M)
    q1 = k.split("## Question 1")[1].split("## Question 2")[0]
    v["information"] = re.findall(r"^\|\s*\*\*([^*]+)\*\*\s*\|", q1, re.M)
    return v


def frame():
    """The replay frame (reasoning/replay/helper/replay.py), loaded from its file: its parts, its band, its judge part
    (one place for the rules of a replay spec)."""
    import importlib.util
    path = REASONING / "replay" / "helper" / "replay.py"
    spec = importlib.util.spec_from_file_location("reasoning_replay_frame", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def parts_dir():
    """Where the frame finds its parts (replay.py, `part_module`: parts/<part>.py beside the frame)."""
    return REASONING / "replay" / "helper" / "parts"


def part_settings(part):
    """A built part's declared settings: its module-level `SETTINGS = {name: "what it is; its unit; its kind: ..."}`,
    read from the file without running it (ast), as {name: {"is": text, "kind": length|share|threshold|none}}; None
    when the part is not built yet (no file) or declares none."""
    import ast
    f = parts_dir() / f"{part}.py"
    if not f.exists():
        return None
    for node in ast.parse(f.read_text()).body:
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "SETTINGS" for t in node.targets):
            d = ast.literal_eval(node.value)
            out = {}
            for name, text in d.items():
                m = re.search(r"kind:\s*(length|share|threshold|none)", str(text))
                out[str(name)] = {"is": str(text), "kind": m.group(1) if m else None}
            return out
    return None


def settings_text():
    """The settings each part takes, for the prompt: a built part's declared names, else "not built yet"."""
    lines = ["## The settings each part takes (`setting`'s names, from the part's own declaration)"]
    for part in frame().PARTS:
        d = part_settings(part)
        if d is None:
            lines.append(f"- **{part}**: not built yet: no names declared; name the setting in plain words")
        else:
            lines += [f"- **{part}**:"] + [f"  - `{n}`: {v['is']}" for n, v in d.items()]
    return "\n".join(lines)


def replay_definition(text=None):
    """common/replay.md as the prompt pastes it: what a replay is, its parts (the table without its examples, file
    paths or parentheses giving cases), its inputs; and the band's rules (the judge's modifiers.RULES, one place)."""
    t = text if text is not None else (COMMON / "replay.md").read_text()

    def sec(title):
        m = re.search(rf"^## {re.escape(title)}.*?(?=^## |\Z)", t, re.S | re.M)
        if not m:
            raise SystemExit(f"common/replay.md: no section '{title}'")
        return m.group(0).strip()

    rows = []
    for line in sec("The parts").splitlines():
        if line.startswith("|"):
            line = re.sub(r"\s*\((?:e\.g\.|examples)[^()]*\)", "", line)
            line = re.sub(r"\s*\([^()]*`[^`]*[/.][^`]*`[^()]*\)", "", line)   # a parenthesis naming a file
            line = re.sub(r"`[^`]*[/.][^`]*`", "", line)
        rows.append(line)
    sys.path.insert(0, str(REASONING / "judge" / "helper"))
    import modifiers as m
    band = "\n".join(f"- `{k}`: {v}" for k, v in m.RULES.items()) + "\n- `none`: a setting of none of these kinds (an added bar with no number): a band of one"
    return "\n\n".join([sec("What a replay is"), "\n".join(rows), settings_text(), sec("The inputs"),
                         "## The band of a replay's setting (`setting_kind`)\n" + band])


def modifiers():
    """The judge's modifiers (reasoning/judge/helper/modifiers.py, its registry): name, what it does (its docstring's
    rule, before its source), its setting's kind and band, its default setting."""
    sys.path.insert(0, str(REASONING / "judge" / "helper"))
    import modifiers as m
    out = []
    for name, d in m.MODIFIERS.items():
        doc = " ".join((d["fn"].__doc__ or "").split("Source:")[0].split())
        out.append({"name": name, "does": doc, "setting": m.RULES[d["kind"]],
                    "example": d["setting"]})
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


def check_change(c, v, mods, fixed):
    if not isinstance(c, dict):
        raise ValueError("change is not an object")
    out = {"kind": fix(c.get("kind"), v["change_kind"], "change.kind", fixed), "portfolio": c.get("portfolio") or None}
    st = c.get("strategies", "all")
    if isinstance(st, str) and st != "all":
        fixed.append(f"change.strategies: {st!r} -> [{st!r}]")
        st = [st]
    out["strategies"] = st
    out["modifier"], out["candidate"] = None, c.get("candidate") or None
    if out["kind"] == "modify":
        m = c.get("modifier")
        if not isinstance(m, dict):
            raise ValueError("a modify change names its modifier: {\"name\": ..., \"setting\": number}")
        name = fix(m.get("name"), [x["name"] for x in mods], "change.modifier.name", fixed)
        out["modifier"] = {"name": name, "setting": _number(m.get("setting"), "change.modifier.setting", fixed)}
    if out["kind"] == "add" and not out["candidate"]:
        raise ValueError("an add change names its candidate")
    if out["kind"] == "remove" and (st == "all" or not st):
        raise ValueError("a remove change names the strategies it removes")
    return out


SETTING_KINDS = ("length", "share", "threshold", "none")


def check_replay(r, fixed):
    """A replay spec (common/replay.md, "The spec") checked by the frame's own rules: the part is one of the frame's,
    the setting an object, `band_on` a key of it holding a number when the kind has a band, `chosen_on` two dates
    ending before the last day (else the rule would be chosen on the judge part), and a band the frame can make."""
    if not isinstance(r, dict):
        raise ValueError("replay is not an object")
    fr = frame()
    out = {"part": fix(r.get("part"), list(fr.PARTS), "replay.part", fixed), "portfolio": r.get("portfolio") or None}
    setting = r.get("setting")
    if not isinstance(setting, dict) or not setting:
        raise ValueError("replay.setting is not an object naming the one setting changed, {name: value}")
    setting = dict(setting)
    kind = fix(r.get("setting_kind") or "none", SETTING_KINDS, "replay.setting_kind", fixed)
    band_on = r.get("band_on") or None
    declared = part_settings(out["part"])
    if declared is None:
        fixed.append(f"replay.setting: the part {out['part']} is not built yet (or declares no SETTINGS): its names "
                     "are not checked")
    else:
        unknown = [n for n in setting if n not in declared]
        if unknown:
            raise ValueError(f"replay.setting {', '.join(map(repr, unknown))} is not a setting of the part "
                             f"{out['part']} ({', '.join(declared)})")
        named = [band_on] if kind != "none" and band_on in declared else list(setting) if kind == "none" else []
        for n in named:
            if declared[n]["kind"] and declared[n]["kind"] != kind:
                raise ValueError(f"replay.setting_kind {kind!r} is not the kind the part {out['part']} declares for "
                                 f"{n!r} ({declared[n]['kind']!r})")
    if kind == "none":
        if band_on:
            fixed.append(f"replay.band_on: {band_on!r} -> None (a setting of kind none has a band of one)")
        band_on = None
    else:
        if band_on not in setting:
            raise ValueError(f"replay.band_on {band_on!r} is not a key of replay.setting ({', '.join(setting)}): "
                             f"a setting of kind {kind} names the value its band is taken on")
        setting[band_on] = _number(setting[band_on], f"replay.setting.{band_on}", fixed)
    out.update({"setting": setting, "band_on": band_on, "setting_kind": kind})
    ch = r.get("chosen_on")
    if not isinstance(ch, list) or len(ch) != 2:
        raise ValueError("replay.chosen_on is not [start, end]: the days the replayed rule reads to decide")
    ch = [fix_date(d, "replay.chosen_on", fixed) for d in ch]
    if ch[0] > ch[1]:
        raise ValueError(f"replay.chosen_on {ch}: its start is after its end")
    out["chosen_on"] = ch
    # The frame's rule (replay.py, `run`): chosen_on reaching the last day leaves no judge part.
    import pandas as pd
    if pd.Timestamp(ch[1]) >= pd.Timestamp.today().normalize():
        raise ValueError(f"replay.chosen_on ends on {ch[1]}, not before the last day: the replayed rule would be chosen "
                         "on the judge part (common/replay.md); choose it on an earlier part and leave the days after "
                         "it to judge")
    try:
        fr.settings_of(out)
    except Exception as e:            # the frame cannot make the band: the spec cannot run
        raise ValueError(f"the replay frame cannot make the band of this setting: {e}")
    return out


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


def check(answer, v, mods):
    """The plan from the model's answer: (plan, fixed). ValueError when it is unreadable."""
    fixed = []
    kind = answer.get("kind")
    if _canon(kind) in OLD_KINDS:
        fixed.append(f"kind: {kind!r} -> {OLD_KINDS[_canon(kind)]!r}")
        kind = OLD_KINDS[_canon(kind)]
    kind = fix(kind, KINDS, "kind", fixed)
    plan = {"kind": kind}
    if kind == "comparison":
        plan["spec"] = check_spec(answer.get("spec"), v, fixed)
    elif kind == "change":
        plan["change"] = check_change(answer.get("change"), v, mods, fixed)
    elif kind == "replay":
        plan["replay"] = check_replay(answer.get("replay"), fixed)
        plan["rule"] = str(answer.get("rule") or "").strip()
    elif kind == "pipeline":
        b = answer.get("brief") or {}
        if isinstance(b, str):
            b = {"theory": b}
        if not str(b.get("theory") or "").strip():
            raise ValueError("a pipeline plan writes a brief with its theory")
        dropped = [k for k in b if k not in BRIEF_KEYS]
        if dropped:
            fixed.append(f"brief: dropped {', '.join(dropped)} (not step 1's fields)")
        plan["brief"] = {k: b[k] for k in BRIEF_KEYS if b.get(k)}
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
                    "test_run": pj.get("spec") or pj.get("change") or pj.get("replay") or pj.get("brief") or pj.get("rule"),
                    "expected": pj.get("expected"), "verdict": r.get("verdict"), "reading": (r.get("reading") or "")[:1500],
                    "challenge": c.get("decision")})
    return out


def request_of(h, mods, catalogue, earlier=()):
    shown = {k: h.get(k) for k in ("statement", "aspect", "if_true", "if_false")}
    ml = "\n".join(f"- `{m['name']}`: {m['does']} Setting: {m['setting']}. Default setting: {m['example']}." for m in mods)
    return (f"[THE HYPOTHESIS]\n{json.dumps(shown, indent=2)}\n"
            f"The kind of test its author expected (a guess; you choose): {h.get('test_kind', 'not said')}\n\n"
            f"[THE MODIFIERS A CHANGE CAN USE]\n{ml}\nThe kinds `add` and `remove` need no modifier.\n\n"
            f"[THE REPLAY: A RULE OF THE WORKFLOW RUN AGAIN]\n{replay_definition()}\n\n"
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
    v, mods = vocabulary(), modifiers()
    catalogue = (CATALOGUE if CATALOGUE.exists() else CATALOGUE_FIXTURE).read_text()
    system = with_common((HERE / "system_prompt.md").read_text())
    request = request_of(h, mods, catalogue, earlier_tests(args.campaign, args.hypothesis))
    sha = hashlib.sha256((system + "\n" + request).encode()).hexdigest()[:12]

    cost, retry, t0 = 0.0, "", time.time()
    for attempt in range(1, ATTEMPTS + 1):
        text, c = call(args.model, system, request + retry)
        cost += c
        try:
            plan, fixed = check(parse(text), v, mods)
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
