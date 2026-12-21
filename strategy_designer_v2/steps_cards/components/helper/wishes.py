"""The wishes of the runs and their answers: what the components step reads, and what select_next and run_idea ask it.

A wish is one line step 3 wrote in a run's COMPONENT_WISHLIST.md when it refused an idea as missing-components. Its
answer is one line in components/INDEX.md: `<run> | <plan id> | <wish name> | built: ... | exists: ... | cannot build: ...`.
Card: ../card.md. Code only: no model call.
"""
import re, sys
from pathlib import Path

STEPS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(STEPS / "common"))
from lib import CATALOGUE, catalogue_version, data_version, header_fields  # noqa: E402  (shared helpers, common/lib.py)

WISH = re.compile(r"^- Component:\s*(.+)$", re.M)
# a "cannot build" that is a limit of the data: the version of what the data provided when it was answered (card,
# "A limit of the data")
DATA_LIMIT = re.compile(r"\[a limit of the data; data version ([0-9a-f]{12})\]$")
ANSWERS = ("built", "exists", "cannot build")


def wish_name(line):
    """A wish's name: what step 3 wrote before the first colon (its short name)."""
    return line.split(":", 1)[0].strip().strip("`").strip()


def wishes_of(run, root=STEPS):
    """{plan id: [(wish name, wish text), ...]} from the run's COMPONENT_WISHLIST.md, as it stands."""
    p = root / "03_test_plan" / run / "plans" / "COMPONENT_WISHLIST.md"
    out = {}
    if not p.exists():
        return out
    for block in re.split(r"^## ", p.read_text(encoding="utf-8"), flags=re.M)[1:]:
        pid, _, body = block.partition("\n")
        out[pid.strip()] = [(wish_name(w), w.strip()) for w in WISH.findall(body)]
    return out


def index_path(root=STEPS):
    return root / "components" / "INDEX.md"


def answers(root=STEPS):
    """{(run, plan id, wish name): answer} from components/INDEX.md (the last line wins)."""
    p = index_path(root)
    out = {}
    for l in (p.read_text(encoding="utf-8").splitlines() if p.exists() else []):
        parts = [x.strip() for x in l.split(" | ", 3)]
        if len(parts) == 4 and parts[0].endswith("_run"):
            out[tuple(parts[:3])] = parts[3]
    return out


def answer_kind(answer):
    return next((k for k in ANSWERS if answer.startswith(k + ":")), None)


def data_limit_version(answer):
    """The data version a "cannot build" that is a limit of the data was answered at, or None (any other answer)."""
    m = DATA_LIMIT.search(answer or "")
    return m.group(1) if answer_kind(answer or "") == "cannot build" and m else None


def is_open(answer, version):
    """A wish is open with no line in the index, or when its last answer is a limit of the data answered at another
    version of what the data provides than `version` (today's): asked again once per change (card, "A limit of the
    data")."""
    if answer is None:
        return True
    v = data_limit_version(answer)
    return v is not None and v != version


def open_wishes(runs, root=STEPS, version=None):
    """[(run, plan id, wish name, wish text)] for the open wishes of these runs (`is_open`)."""
    done = answers(root)
    version = version or data_version()
    return [(run, pid, name, text) for run in runs for pid, ws in wishes_of(run, root).items() for name, text in ws
            if is_open(done.get((run, pid, name)), version)]


def answered(runs, root=STEPS):
    """[(run, plan id, wish name, answer)] for the wishes of these runs that have a line in the index."""
    done = answers(root)
    return [(run, pid, name, done[(run, pid, name)]) for run in runs for pid, ws in wishes_of(run, root).items()
            for name, _ in ws if (run, pid, name) in done]


def unblocked(plan, root=STEPS, catalogue=CATALOGUE):
    """True when a missing-components plan's idea can be planned again: every wish of its refusal is answered built
    or exists, and the catalogue has changed since the refusal (a refusal written with today's catalogue would be the
    same refusal again: it stays blocked, a finding on step 3)."""
    from_header = header_fields(Path(plan).read_text(encoding="utf-8"))
    if from_header.get("outcome") != "missing-components":
        return False
    if from_header.get("catalogue") == catalogue_version(catalogue):
        return False
    run, pid = Path(plan).parents[1].name, Path(plan).stem
    ws = wishes_of(run, root).get(pid, [])
    done = answers(root)
    return bool(ws) and all(answer_kind(done.get((run, pid, name), "")) in ("built", "exists") for name, _ in ws)
