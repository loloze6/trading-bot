"""night_merge: the night sessions' branches merged into the current branch by one tested procedure (next steps 3g).

  python3 orchestration/night_merge/helper/night_merge.py BRANCH [BRANCH ...] --python VENV_PYTHON [--no-tests]

Run from anywhere inside the repository, on the branch that receives the merges, with a clean working tree. For each
branch, in the order given: git's merge; then every index of records (`key: text`, one line per record) both sides
changed is merged record by record, conflict or not (rule 9: git can keep a record's old and new lines); then every
conflict is resolved by the rule of its file, or the merge is stopped and the conflict reported (no guess):
- the components file: three-way, class by class (a class both sides changed differently stops the merge);
- the files the sessions append to (the catalogue, the component index and journal, the brief index, the common
  records' index): three-way, line
  by line; lines both sides inserted at the same place are all kept; lines both sides changed differently stop the merge;
- the catalogue's class count: derived, recomputed from the components file;
- every merged file checked: nothing lost, nothing invented, every Python class defined once;
- the components' classing: rows keyed by class (an extended class's row merged column by column);
- the similarity register's list of books: merged by key;
- the register's derived files (pages, matrix, comparisons): rebuilt once at the end (`ideas_similarities_check.py --all`);
- the portfolio's versions and their analysis: the merge's, never a branch's (the branch's changes there are not taken;
  `update.py` builds the version after the register's rebuild);
- an existing class both sides changed differently (rule 8): kept when one side's class reads every setting of the
  other and gives, on the daily bars of every non-final coin, the other side's values for every config of both sides
  that uses the class; its spec's SETTINGS joined, its build record keeping both records; otherwise the merge stops.
Then both test suites. It reports brief numbers used by more than one brief (next steps 3e). It never pushes.
Card: ../card.md.
"""
import argparse, ast, collections, json, re, subprocess, sys
from pathlib import Path

SC = "strategy_designer_v2/steps_cards"
COMPONENTS = "trading-bot/strategies/strategy_components.py"     # merged class by class
CATALOGUE = f"{SC}/03_test_plan/helper/reference/component_catalogue.md"
LINES = (                                   # appended to by every session: merged line by line
    CATALOGUE,
    f"{SC}/components/INDEX.md",
    f"{SC}/components/journal.jsonl",
    f"{SC}/01_brief/briefs/INDEX.md",
    f"{SC}/orchestration/common_record/INDEX.md",     # one line per common record (2026-12-04, loop20261203b_r01_run)
)
CLASSING = f"{SC}/common/idea_category_components.csv"   # the components' classing: rows keyed by class
REGISTER = f"{SC}/orchestration/ideas_similarities_check"
BOOKS = f"{REGISTER}/register/books.json"
INPUTS = (BOOKS, f"{REGISTER}/register/held.json", f"{REGISTER}/register/returns/")   # what the register is built from


VERSIONS = (f"{SC}/orchestration/combine/portfolios/", f"{SC}/orchestration/portfolio_analysis/")   # their version folders and INDEX.md:
# the merge's only (rule 7); the code and cards beside them (portfolio_analysis/helper/, card.md) merge as any file.
VERSION_SPECS = [x for v in VERSIONS for x in (f":(glob){v}v[0-9]*/**", f"{v}INDEX.md")]


def is_version(path):
    """A file of a portfolio version or of its analysis (rule 7), or their INDEX.md; never the code beside them."""
    v = next((v for v in VERSIONS if path.startswith(v)), None)
    return v is not None and bool(re.match(r"(INDEX\.md$|v\d+[a-z]*/)", path[len(v):]))
SPECS = "trading-bot/tests/built_components/"         # a class's spec: SETTINGS (the defaults first) and its hand computation
BUILDS = f"{SC}/components/builds/"                   # a class's build record: <Class>/answer.md
FINAL = ("XLM", "SOL", "DASH", "UNI", "LINK", "FET", "SHIB")   # common/coins.md, the final coins: never read
DATA = None                                           # rule 8's daily bars; None: <the repository>/trading-bot/local_data


def derived(path):
    """A register file `ideas_similarities_check.py --all` rewrites from its inputs (pages, matrix, comparisons)."""
    return path.startswith(f"{REGISTER}/register/") and not path.startswith(INPUTS)
COUNT = re.compile(r"There are (?:\d+|N) classes")   # derived: recomputed from the components file, never merged


def git(*args, check=True, root=None):
    p = subprocess.run(["git", *args], capture_output=True, text=True, cwd=root)
    if check and p.returncode:
        raise RuntimeError(f"git {' '.join(args)}: {p.stderr.strip() or p.stdout.strip()}")
    return p.stdout


def stage(n, path, root=None):
    """A conflicted file's version: 1 the common ancestor, 2 ours, 3 theirs ('' when that side has none)."""
    p = subprocess.run(["git", "show", f":{n}:{path}"], capture_output=True, text=True, cwd=root)
    return p.stdout if p.returncode == 0 else ""


def keyed(text):
    """An index of one line per record, `key: text` (rule 9): (its header, its lines by key), or None when a line is
    not `key: text` or a key is listed twice. The header is the `#` and blank lines before the first record."""
    head, lines = [], {}
    for line in text.splitlines():
        if not lines and (not line.strip() or line.startswith("#")):
            head.append(line)
        elif ": " not in line or line.split(": ", 1)[0] in lines:
            return None
        else:
            lines[line.split(": ", 1)[0]] = line
    return head, lines


def merge_keyed(base, ours, theirs):
    """Rule 9: an index of one line per record merged record by record. From the base, each side's records added,
    changed or removed; a record both sides changed differently is a fault (no guess). Records in key order when this
    side's are, else this side's order then the other side's new ones. Returns (text, faults), or None when a side is
    not such an index."""
    sides = [keyed(x) for x in (base, ours, theirs)]
    if None in sides:
        return None
    (_, b), (head, o), (_, t) = sides
    faults = [f"record {k}: both sides changed it differently" for k in sorted(set(b) | set(o) | set(t))
              if o.get(k) != b.get(k) and t.get(k) != b.get(k) and o.get(k) != t.get(k)]
    merged = {k: (t if o.get(k) == b.get(k) else o).get(k) for k in [*o, *[k for k in t if k not in o], *b]}
    merged = {k: v for k, v in merged.items() if v is not None}
    order = sorted(merged) if list(o) == sorted(o) else [*[k for k in o if k in merged], *[k for k in merged if k not in o]]
    return "".join(x + "\n" for x in head + [merged[k] for k in order]), faults


def keyed_indexes(root):
    """Rule 9's files in a merge under way: every INDEX.md both sides changed since their common ancestor, a
    version's (rule 7) excepted. Git can merge such a file without a conflict and keep a record's old and new lines."""
    base = git("merge-base", "HEAD", "MERGE_HEAD", root=root).strip()
    changed = [set(git("diff", "--name-only", base, side, root=root).splitlines()) for side in ("HEAD", "MERGE_HEAD")]
    return sorted(p for p in changed[0] & changed[1] if p.endswith("/INDEX.md") and not is_version(p))


def at(rev, path, root):
    """A file's text at a revision ('' when it has none there)."""
    p = subprocess.run(["git", "show", f"{rev}:{path}"], capture_output=True, text=True, cwd=root)
    return p.stdout if p.returncode == 0 else ""


def merge_lines(base, ours, theirs):
    """git's three-way line merge. Where both sides only inserted lines at the same place, ours then theirs; where both
    changed the same lines of the base, a fault (no guess). Returns (text, faults)."""
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        f = {k: Path(d) / k for k in ("ours", "base", "theirs")}
        for k, v in (("ours", ours), ("base", base), ("theirs", theirs)):
            f[k].write_text(v)
        out = subprocess.run(["git", "merge-file", "-p", "--diff3", str(f["ours"]), str(f["base"]), str(f["theirs"])],
                             capture_output=True, text=True).stdout
    text, faults, i, lines = [], [], 0, out.splitlines(keepends=True)
    while i < len(lines):
        if not lines[i].startswith("<<<<<<< "):
            text.append(lines[i]); i += 1
            continue
        part, sides = "ours", {"ours": [], "base": [], "theirs": []}
        i += 1
        while not lines[i].startswith(">>>>>>> "):
            if lines[i].startswith("||||||| "):
                part = "base"
            elif lines[i].startswith("======="):
                part = "theirs"
            else:
                sides[part].append(lines[i])
            i += 1
        i += 1
        if any(l.strip() for l in sides["base"]):
            lines_, why = merge_hunk(sides["base"], sides["ours"], sides["theirs"])
            if why:
                faults.append("both sides changed the same lines: " + why)
            text += lines_
        else:
            text += sides["ours"] + sides["theirs"]
    return "".join(text), faults


def merge_hunk(base, ours, theirs):
    """One conflict hunk, line by line: git joins changes on neighbouring lines into one hunk; here each side's changes
    are placed against the base's lines, and only lines both sides changed differently are a fault (the same change on
    both sides is kept once). Inserts both sides made at the same place are kept, ours first. Returns (lines, why) with why empty when merged."""
    import difflib
    def changes(side):
        out = []
        for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, base, side, autojunk=False).get_opcodes():
            if tag == "replace" and i2 - i1 == j2 - j1:  # rows edited in place: one change per row
                out += [(i1 + k, i1 + k + 1, side[j1 + k:j1 + k + 1]) for k in range(i2 - i1)]
            elif tag != "equal":
                out.append((i1, i2, side[j1:j2]))
        return out
    co = changes(ours)
    ct = [c for c in changes(theirs) if c not in co]        # the same change made by both sides is one change
    for a1, a2, _ in co:
        for b1, b2, _ in ct:
            if max(a1, b1) < min(a2, b2):
                return ours + theirs, " ".join("".join(base[max(a1, b1):min(a2, b2)]).split())[:120]
    out, i = [], 0
    for i1, i2, new in sorted(co + ct, key=lambda c: (c[0], c[1] - c[0])):
        out += base[i:i1] if i1 > i else []
        out += new
        i = max(i, i2)
    return out + base[i:], ""


def units(text):
    """A Python file cut into its top-level blocks: ('__head__', the lines before the first), then one per class or
    function, keyed by its name (decorators and the comments right above it included)."""
    out, key, buf, pending = [], "__head__", [], []
    for line in text.splitlines(keepends=True):
        m = re.match(r"(?:async\s+)?(?:class|def)\s+(\w+)", line)
        if m:
            out.append((key, "".join(buf)))
            key, buf, pending = m.group(1), pending + [line], []
        elif line.startswith(("@", "#")) or (not line.strip() and pending):
            pending.append(line)
        elif not line.strip():
            pending.append(line)
        else:
            buf += pending + [line]
            pending = []
    out.append((key, "".join(buf + pending)))
    return out


def merge_python(base, ours, theirs):
    """Three-way, block by block (`units`): a block one side changed takes that side's version; one both changed
    differently is a fault; a block one side removed (the other unchanged) goes; theirs' new blocks come after ours.
    Returns (text, faults)."""
    b, o, t = dict(units(base)), units(ours), dict(units(theirs))
    keys, faults, merged = {k for k, _ in o}, [], []
    for k, v in o:
        if k in t:
            if t[k] != b.get(k) and v == b.get(k):
                v = t[k]
            elif t[k] != v and v != b.get(k) and t[k] != b.get(k):
                faults.append(f"block changed on both sides: {k}")
        elif k in b and v == b[k]:
            continue                                      # theirs removed it, ours did not change it
        merged.append(v)
    merged += [v for k, v in units(theirs) if k not in keys and k not in b]
    return "".join(merged), faults


def with_count(text, components):
    """The catalogue's class count, recomputed from the components file."""
    n = len(re.findall(r"^class \w+\(", components, re.M))
    return COUNT.sub(f"There are {n} classes", text, count=1)


def union_faults(path, base, ours, theirs, merged):
    """What a merge must keep: every line of each side, as often as that side has it, unless the other side removed
    it; no line more often than the two sides' additions allow; in Python, the file parses, each class once."""
    out = []
    c = {k: collections.Counter(l for l in v.splitlines() if l.strip() and not COUNT.search(l)) for k, v in
         (("base", base), ("ours", ours), ("theirs", theirs), ("merged", merged))}
    for line in set(c["ours"]) | set(c["theirs"]) | set(c["merged"]):
        m, o, t, b = c["merged"][line], c["ours"][line], c["theirs"][line], c["base"][line]
        if m < max(o, t) and not (o < b or t < b):
            out.append(f"line lost: {line[:80]!r}")
        elif m > max(o + t - b, o, t):
            out.append(f"line repeated: {line[:80]!r}")
    if path.endswith(".py"):
        try:
            tree = ast.parse(merged)
        except SyntaxError as e:
            return out + [f"does not parse: {e}"]
        names = collections.Counter(n.name for n in tree.body if isinstance(n, ast.ClassDef))
        out += [f"class defined {k} times: {n}" for n, k in names.items() if k > 1]
    return out


def merge_rows(base, ours, theirs, key="component"):
    """The components' classing (common/idea_category.md): one row per class, keyed by its class. A row one side added
    or changed takes that side's; a row one side removed (the other unchanged) goes; the other side's new rows come
    after this side's. A row both sides changed (an extended class, a class both added): merged column by column, the
    per-setting columns (`*_by_setting`, rules joined by ";") as the union of both sides' rules, every other column
    three-way; a column both changed differently is a fault. Written with LF line endings. Returns (text, faults)."""
    import csv, io
    read = lambda t: list(csv.DictReader(io.StringIO(t or "")))
    b, o, t = ({r[key]: r for r in read(x)} for x in (base, ours, theirs))
    cols = list((read(ours) or read(theirs) or [{}])[0])
    faults, out = [], []

    def merged_row(k):
        x, y, z = b.get(k, {}), o[k], t[k]
        row = {}
        for c in cols:
            vb, vo, vt = x.get(c, ""), y.get(c, ""), z.get(c, "")
            if c.endswith("_by_setting"):
                rules = []
                for v in (vo, vt):
                    rules += [r.strip() for r in v.split(";") if r.strip() and r.strip() not in rules]
                row[c] = ";".join(rules)
            elif vo == vt or vt == vb:
                row[c] = vo
            elif vo == vb:
                row[c] = vt
            else:
                faults.append(f"row {k}: column {c} changed on both sides ({vo!r}, {vt!r})")
                row[c] = vo
        return row

    for k, r in o.items():
        if k in t:
            out.append(r if t[k] == r or t[k] == b.get(k) else t[k] if r == b.get(k) else merged_row(k))
        elif k in b and r == b[k]:
            continue                                      # theirs removed it, ours did not change it
        else:
            out.append(r)
    out += [r for k, r in t.items() if k not in o and k not in b]
    f = io.StringIO()
    w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
    w.writeheader()
    w.writerows([{c: r.get(c, "") for c in cols} for r in out])
    keys = collections.Counter(r[key] for r in out)
    faults += [f"row {k} {n} times" for k, n in keys.items() if n > 1]
    return f.getvalue(), faults


def merge_books(base, ours, theirs):
    """The register's books by key: ours, then theirs' new keys; a key both sides changed differently is a fault."""
    b = {x["key"]: x for x in json.loads(base or "[]")}
    o, t = json.loads(ours or "[]"), json.loads(theirs or "[]")
    keys = {x["key"]: x for x in o}
    faults = []
    for x in t:
        k = x["key"]
        if k not in keys:
            keys[k] = x
            o.append(x)
        elif keys[k] != x and b.get(k) != x and b.get(k) != keys[k]:
            faults.append(f"book changed on both sides: {k}")
    return json.dumps(o, indent=2) + "\n", faults


def brief_number_clashes(root):
    """Brief numbers used by more than one brief file in step 1's list (next steps 3e)."""
    by = collections.defaultdict(list)
    for p in sorted((Path(root) / SC / "01_brief" / "briefs").glob("[0-9][0-9][0-9]_*.md")):
        by[p.name[:3]].append(p.stem)
    return {n: v for n, v in by.items() if len(v) > 1}


def reads(source, cls):
    """The settings a version of a class reads (each `parameters.get("...")` in its block; the components step's
    `component_harness.old_params`)."""
    block = dict(units(source)).get(cls) or ""
    return set(re.findall(r"parameters\.get\(\s*[\"'](\w+)[\"']", block))


def configs_of(cls, ref, root):
    """Every parameter set a config of this ref gives the class (strategy and regime components of every
    `*_config.json`), as sorted JSON."""
    found = set()

    def walk(x):
        if isinstance(x, dict):
            if str(x.get("class", "")).endswith("." + cls):
                found.add(json.dumps(x.get("params") or {}, sort_keys=True))
            for v in x.values():
                walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)
    for line in git("grep", "-l", cls, ref, "--", "*_config.json", check=False, root=root).splitlines():
        try:
            walk(json.loads(git("show", line, root=root)))
        except ValueError:
            continue
    return found


def daily_bars(root):
    """Every non-final coin's daily Kraken bars (common/coins.md: the final coins never)."""
    import pandas as pd
    out = {}
    for f in sorted(Path(DATA or Path(root) / "trading-bot" / "local_data").glob("kraken_*USD_1d.csv")):
        coin = f.stem.split("_")[1][:-3]
        if coin not in FINAL:
            d = pd.read_csv(f)
            d["timestamp"] = pd.to_datetime(d["timestamp"])
            out[coin] = d.reset_index(drop=True)
    return out


def values(cls, params, d):
    """The class's value on every bar of d once warm, each from the rows up to that bar (`component_harness.values_on`);
    "refused" when the class refuses the parameters."""
    try:
        c = cls(parameters=dict(params))
        out = []
        for t in range(max(c.get_required_periods(), 1) - 1, len(d)):
            c.update(d.iloc[: t + 1])
            out.append(float(c.raw_value()) if c.is_ready() else float("nan"))
        return out
    except Exception:
        return "refused"


def load_class(source, cls, root):
    """A class from one side's version of the components file."""
    sys.path.insert(0, str(Path(root) / "trading-bot"))
    try:
        ns = {"__name__": "side_strategy_components"}
        exec(compile(source, "side_strategy_components.py", "exec"), ns)
        return ns[cls]
    finally:
        sys.path.remove(str(Path(root) / "trading-bot"))


def same_values(a, b):
    if isinstance(a, str) or isinstance(b, str):
        return a == b
    return len(a) == len(b) and all(x == y or (x != x and y != y) for x, y in zip(a, b))


def class_kept(cls, base, ours, theirs, root, refs=("HEAD", "MERGE_HEAD"), bars=None):
    """Rule 8: an existing class both sides changed differently. The side whose class reads every setting of the other
    (this side's when both read the same) is kept if, on real bars, it gives for every config that uses the class the
    values its results were computed with: a config both sides had before (and the defaults {}) the class before both
    changes; a side's own new config that side's class. Returns (side or None, lines)."""
    ro, rt = reads(ours, cls), reads(theirs, cls)
    side = "ours" if ro >= rt else "theirs" if rt >= ro else None
    if side is None:
        return None, [f"{cls}: changed on both sides; neither side's class reads every setting of the other "
                      f"(this side {sorted(ro)}, the branch {sorted(rt)})"]
    mb = git("merge-base", *refs, root=root).strip()
    before = configs_of(cls, mb, root) | {"{}"}
    own = {"ours": configs_of(cls, refs[0], root) - before, "theirs": configs_of(cls, refs[1], root) - before}
    src = {"before": base, "ours": ours, "theirs": theirs}
    kept = load_class(src[side], cls, root)
    checks = [(p, "before") for p in sorted(before)] + [(p, s) for s in ("ours", "theirs") for p in sorted(own[s])]
    bars = daily_bars(root) if bars is None else bars
    n, diffs, made = 0, [], {}
    for p, who in checks:
        if who == side:
            continue                                       # the kept class against itself
        made.setdefault(who, load_class(src[who], cls, root))
        differ = 0
        for d in bars.values():
            a, b = values(kept, json.loads(p), d), values(made[who], json.loads(p), d)
            n += len(a) if not isinstance(a, str) else 1
            if not same_values(a, b):
                differ += 1 if isinstance(a, str) or isinstance(b, str) else \
                    max(len(a) != len(b), sum(not (x == y or (x != x and y != y)) for x, y in zip(a, b)))
        if differ:
            diffs.append(f"{p} against {dict(before='the class before both', ours='this side', theirs='the branch')[who]}"
                         f"{'' if who == 'before' else chr(39) + 's class'}: {differ}")
    whose = "this side's" if side == "ours" else "the branch's"
    if diffs or not bars:
        return None, [f"{cls}: changed on both sides; {whose} class reads every setting of the other but "
                      + (f"gives other values (bars differing, by config: {'; '.join(diffs)})" if diffs
                         else "no daily bars to compare on")]
    return side, [f"{cls}: changed on both sides; {whose} class kept (rule 8: it reads every setting of the other, and "
                  f"gives the same values on {n} bars of {len(bars)} coins: {len(before)} configs' parameters from "
                  f"before both, {len(own['ours'])} this side's own, {len(own['theirs'])} the branch's own)"]


def row_of(text, start):
    return next((l for l in text.splitlines(keepends=True) if l.startswith(start)), None)


def as_kept(path, cls, other, kept):
    """The other side's version of a class kept by rule 8 read as the kept side's: its block, its catalogue row."""
    if path == COMPONENTS:
        o, k = dict(units(other)).get(cls), dict(units(kept)).get(cls)
        return other.replace(o, k) if o and k else other
    o, k = row_of(other, f"| `{cls}` |"), row_of(kept, f"| `{cls}` |")
    return other.replace(o, k) if o and k else other


def without(text, classes):
    """A components file without these classes' blocks (rule 8's classes, checked on their own)."""
    return "".join(v for k, v in units(text) if k not in classes)


def kept_row(merged, cls, kept, ours, theirs, key="component"):
    """A rule 8 class's classing row: the kept side's, its per-setting columns (`*_by_setting`) the union of both
    sides' rules, this side's first (rule 4's join)."""
    import csv, io
    rows = list(csv.DictReader(io.StringIO(merged)))
    k = next((r for r in csv.DictReader(io.StringIO(kept)) if r[key] == cls), None)
    side = lambda t: next((r for r in csv.DictReader(io.StringIO(t)) if r[key] == cls), {})
    o, t = side(ours), side(theirs)
    if not rows or k is None:
        return merged
    for c in k:
        if c.endswith("_by_setting"):
            rules = []
            for v in (o.get(c, ""), t.get(c, "")):
                rules += [x.strip() for x in (v or "").split(";") if x.strip() and x.strip() not in rules]
            k[c] = ";".join(rules)
    f = io.StringIO()
    w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows([{c: (k if r[key] == cls else r).get(c, "") for c in rows[0]} for r in rows])
    return f.getvalue()


def merged_spec(kept, other):
    """A rule 8 class's spec: the kept side's (its hand computation), its SETTINGS joined with the other side's."""
    get = lambda t: ast.literal_eval(re.search(r"^SETTINGS = (.*)$", t, re.M).group(1))
    sk, so = get(kept), get(other)
    return re.sub(r"^SETTINGS = .*$", lambda m: "SETTINGS = " + json.dumps(sk + [x for x in so if x not in sk]), kept,
                  count=1, flags=re.M)


def merge_branch(branch, root):
    """One branch merged and committed; the faults that stopped it (the merge aborted), or []."""
    fetched = subprocess.run(["git", "fetch", "-q", "origin", branch], capture_output=True, cwd=root).returncode == 0
    p = subprocess.run(["git", "merge", "--no-ff", "--no-commit", "FETCH_HEAD" if fetched else branch],
                       capture_output=True, text=True, cwd=root)
    conflicted = [l for l in git("diff", "--name-only", "--diff-filter=U", root=root).splitlines() if l]
    faults, kept = [], {}                                     # kept: rule 8's classes, by name: "ours" or "theirs"
    ruled = set()                                             # rule 9's files: merged record by record
    if subprocess.run(["git", "rev-parse", "-q", "--verify", "MERGE_HEAD"], capture_output=True, cwd=root).returncode == 0:
        base = git("merge-base", "HEAD", "MERGE_HEAD", root=root).strip()
        for path in keyed_indexes(root):                     # conflicted or not: git can keep a record twice
            r = merge_keyed(*(at(rev, path, root) for rev in (base, "HEAD", "MERGE_HEAD")))
            if r is None:
                continue                                      # not one line per record: the rules below
            merged, f = r
            faults += [f"{path}: {x}" for x in f]
            (Path(root) / path).write_text(merged)
            git("add", path, root=root)
            ruled.add(path)
    if COMPONENTS in conflicted:
        base, ours, theirs = (stage(n, COMPONENTS, root) for n in (1, 2, 3))
        existing = set(re.findall(r"^class (\w+)", base, re.M))     # rule 8: an existing class, never a function
        for f in merge_python(base, ours, theirs)[1]:
            cls = f.split(": ", 1)[1]
            if cls in existing:
                side, lines = class_kept(cls, base, ours, theirs, root)
                print("".join(f"  rule 8: {x}\n" for x in lines), end="")
                if side:
                    kept[cls] = side
                else:
                    faults += [f"{COMPONENTS}: {x}" for x in lines]
    for path in conflicted:
        if path in ruled:
            continue                                          # merged by rule 9 above
        if is_version(path):
            continue                                          # the branch's versions are not taken (below); not read:
                                                              # some are compressed (contributions.csv.gz)
        base, ours, theirs = stage(1, path, root), stage(2, path, root), stage(3, path, root)
        real = (base, ours, theirs)
        if path in (COMPONENTS, CATALOGUE):
            for cls, side in kept.items():
                if side == "ours":
                    theirs = as_kept(path, cls, theirs, ours)
                else:
                    ours = as_kept(path, cls, ours, theirs)
        cls = Path(path).stem if path.startswith(SPECS) else Path(path).parent.name if path.startswith(BUILDS) else None
        if cls in kept and path.startswith(SPECS):
            merged = merged_spec(*((ours, theirs) if kept[cls] == "ours" else (theirs, ours)))
        elif cls in kept and path == f"{BUILDS}{cls}/answer.md":
            merged = ours.rstrip("\n") + f"\n\n---\n\n# The same class built by {branch} (both builds kept; the class " \
                     f"kept is {'this side' if kept[cls] == 'ours' else branch}'s: night_merge rule 8)\n\n" + theirs
        elif path == COMPONENTS or path in LINES:
            if path == CATALOGUE:                             # the count is derived: set after the merge
                base, ours, theirs = (COUNT.sub("There are N classes", x) for x in (base, ours, theirs))
            merged, f = (merge_python if path == COMPONENTS else merge_lines)(base, ours, theirs)
            if path == COMPONENTS and kept:                   # rule 8: the checks on the three real sides, its classes
                f += union_faults(path, *(without(x, kept) for x in real + (merged,)))      # set apart; each of them
                f += [x for x in union_faults(path, merged, merged, merged, merged)]        # the kept side's exactly
                f += [f"{c}: not the kept side's" for c, sd in kept.items()
                      if dict(units(merged)).get(c) != dict(units(real[1 if sd == "ours" else 2])).get(c)]
            else:
                f += union_faults(path, base, ours, theirs, merged)
            faults += [f"{path}: {x}" for x in f]
        elif path == CLASSING:
            merged, f = merge_rows(base, ours, theirs)
            for cls, side in kept.items():                    # rule 8: the kept side's row, the rules joined
                merged = kept_row(merged, cls, ours if side == "ours" else theirs, ours, theirs)
            faults += [f"{path}: {x}" for x in f]
        elif path == BOOKS:
            merged, f = merge_books(base, ours, theirs)
            faults += [f"{path}: {x}" for x in f]
        elif derived(path):
            merged = ours                                     # rebuilt at the end
        else:
            faults.append(f"{path}: a conflict no rule covers")
            continue
        (Path(root) / path).write_text(merged)
        git("add", path, root=root)
    for spec in VERSION_SPECS:                                # this side's versions kept; the branch's added files leave
        if git("ls-files", "--", spec, root=root).strip():
            git("restore", "--source=HEAD", "--staged", "--worktree", "--", spec, root=root)
    if p.returncode and not conflicted:
        faults.append(f"git merge failed: {p.stderr.strip()[:300]}")
    cat = Path(root) / CATALOGUE
    if not faults and cat.exists() and (Path(root) / COMPONENTS).exists():
        fixed = with_count(cat.read_text(), (Path(root) / COMPONENTS).read_text())
        if fixed != cat.read_text():
            cat.write_text(fixed)
            git("add", CATALOGUE, root=root)
    if faults:
        git("merge", "--abort", check=False, root=root)
        return faults, conflicted
    rule8 = "".join(f"; rule 8: {c}, {'the branch' if s == 'theirs' else 'this side'}'s kept" for c, s in kept.items())
    git("commit", "-q", "-m", f"Merge night branch {branch} (night_merge: {len(conflicted)} conflicts resolved by rule{rule8})", root=root)
    return [], conflicted


def main():
    a = argparse.ArgumentParser()
    a.add_argument("branches", nargs="+")
    a.add_argument("--python", required=True, help="a venv with trading-bot/requirements.txt (the register, the tests)")
    a.add_argument("--no-tests", action="store_true")
    args = a.parse_args()
    root = git("rev-parse", "--show-toplevel").strip()
    if git("status", "--porcelain", "--untracked-files=no", root=root).strip():
        sys.exit("the working tree has changes: commit or stash them first")
    touched = False
    for b in args.branches:
        faults, conflicted = merge_branch(b, root)
        if faults:
            print(f"{b}: NOT merged (the merge was aborted):")
            print("".join(f"  - {f}\n" for f in faults), end="")
            sys.exit(1)
        touched |= any(c == BOOKS or derived(c) for c in conflicted) or bool(
            git("diff", "--name-only", "HEAD^1", "HEAD", "--", f"{REGISTER}/register", root=root).strip())
        print(f"{b}: merged ({len(conflicted)} conflicts resolved by rule{': ' + ', '.join(Path(c).name for c in conflicted) if conflicted else ''})")
    if touched:
        r = subprocess.run([args.python, f"{REGISTER}/helper/ideas_similarities_check.py", "--all"], capture_output=True,
                           text=True, cwd=root)
        print(f"register rebuilt (--all): exit {r.returncode}; {(r.stdout.strip().splitlines() or [''])[-1][:200]}")
        if r.returncode:
            sys.exit(1)
        git("add", "-A", f"{REGISTER}/register", root=root)
        if git("diff", "--cached", "--name-only", root=root).strip():
            git("commit", "-q", "-m", "Similarity register rebuilt over every book after the night merges (night_merge)", root=root)
    # Step 10 (common/data_use.md): after the register's rebuild, a new portfolio version when the list of candidates
    # changed (orchestration/combine/card.md); with no new common record it writes nothing.
    r = subprocess.run([args.python, f"{SC}/orchestration/combine/helper/update.py"], capture_output=True, text=True, cwd=root)
    print(f"portfolio update: exit {r.returncode}; {((r.stdout + r.stderr).strip().splitlines() or [''])[-1][:200]}")
    git("add", "-A", f"{SC}/orchestration/combine/portfolios", f"{SC}/orchestration/portfolio_analysis", root=root)
    if git("diff", "--cached", "--name-only", root=root).strip():
        git("commit", "-q", "-m", "Portfolio version built after the night merges (combine/update.py), and its analysis", root=root)
    for n, v in brief_number_clashes(root).items():
        print(f"brief number {n} used by {len(v)} briefs: {', '.join(v)}")
    if not args.no_tests:
        for name, cmd, cwd in (("cards", [args.python, "-m", "pytest", "-q", SC], root),
                               ("bot", [args.python, "-m", "pytest", "-q"], str(Path(root) / "trading-bot"))):
            r = subprocess.run(cmd, capture_output=True, text=True, cwd=cwd)
            print(f"{name} tests: {(r.stdout.strip().splitlines() or ['no output'])[-1]}")
    print("done: nothing pushed")


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))  # the pinned environment (common/pinned_environment.md)
    import pinned
    pinned.ensure()
    main()
