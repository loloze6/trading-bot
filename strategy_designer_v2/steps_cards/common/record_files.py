"""A record's per-period files, loose or packed (session E, 2026-12-20; the operator: "ok for reco" = pack, do not
delete, "backtest data should not be lost"; `runs/E1220_RUN.md`).

**A per-period file** is a file step 4 writes for one coin and one period (a window `wK`): `manifest.json`,
`metrics.json`, `forecast_distribution.csv`; and, per coin and engine call (`windows/` or `fold_X/`), its logs
`engine_log.txt`, `protocol_summary.json.gz`, `trade_diagnostics.json.gz`. These are the files git tracks today, three
or more per window (1.5 million of the repository's 1.75 million). **A pack** holds a record's per-period files in one
file, `<record>/periods.zip`: one per record, because a record is written once, read together and rerun as a whole (a
pack per run folder would be rewritten, and stored again in git, at every record the run adds). Lossless: each member is
the file's bytes, unchanged (stored as is when already gzipped, deflated otherwise); unpacking gives the same bytes. The
same files give the same pack, byte for byte (members sorted, fixed times and modes). A window's bars and trades
(`wK/bars.csv.gz`, `wK/trades.json.gz`) are not per-period files in this sense: git ignores them and they stay loose.

**Readers read loose files and packs alike** (`exists`, `glob`, `read_bytes`, `read_text`, `read_json`): a loose file
first, else the pack's member. **The writer** (`pack`) is called by step 4's writers once a record's windows are all
run; it checks the pack against the files before it removes them. The 1.67 million existing files are not repacked
(the operator's decision).

Why this cannot leak: it moves bytes between files; it reads no price and decides nothing.
"""
import fnmatch, io, json, os, zipfile
from pathlib import Path, PurePosixPath

PACK = "periods.zip"
WINDOW_FILES = ("manifest.json", "metrics.json", "forecast_distribution.csv")     # in <COIN>/wK/
CALL_FILES = ("engine_log.txt", "protocol_summary.json.gz", "trade_diagnostics.json.gz")   # in <COIN>/<call folder>/
DATE = (1980, 1, 1, 0, 0, 0)                                                      # zip's earliest time: no clock in a pack


def per_period(record):
    """The record's loose per-period files, as paths relative to the record, sorted."""
    record = Path(record)
    out = []
    for f in record.glob("*/*/*"):
        if f.is_file() and f.name in WINDOW_FILES + CALL_FILES:     # in any of a coin's folders (a call's log can sit
            out.append(PurePosixPath(f.relative_to(record).as_posix()))   # in a window's folder: step 4's fallback)
    return sorted(out)


def pack_bytes(record, members):
    """The pack of these members of the record, as bytes (the same files give the same bytes)."""
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        for m in sorted(members):
            info = zipfile.ZipInfo(str(m), date_time=DATE)
            info.external_attr = 0o644 << 16
            info.compress_type = zipfile.ZIP_STORED if str(m).endswith(".gz") else zipfile.ZIP_DEFLATED
            z.writestr(info, (Path(record) / m).read_bytes())
    return buf.getvalue()


def pack(record):
    """Packs the record's loose per-period files into `periods.zip`, checks every member against its file, then removes
    the loose files and the folders they leave empty. A pack already there keeps its members that have no loose file (a
    loose file is newer: it wins). Returns the number of files packed; a record with nothing loose to pack is left as
    it is."""
    record = Path(record)
    if not per_period(record):
        return 0
    unpack(record, keep_loose=True)
    loose = per_period(record)
    part = record / (PACK + ".part")
    part.write_bytes(pack_bytes(record, loose))
    with zipfile.ZipFile(part) as z:                               # the check: every member is its file's bytes
        for m in loose:
            if z.read(str(m)) != (record / m).read_bytes():
                part.unlink()
                raise RuntimeError(f"{record}: the pack's {m} differs from the file; nothing removed")
    _forget(record)
    os.replace(part, record / PACK)
    for m in loose:
        (record / m).unlink()
    for d in sorted({(record / m).parent for m in loose}, reverse=True):
        if d.exists() and not any(d.iterdir()):
            d.rmdir()
    return len(loose)


def unpack(record, keep_loose=False):
    """Writes every member of the record's pack back as its loose file (the same bytes) and removes the pack. Returns
    the number of files written. `keep_loose`: a member whose loose file exists is not written (the loose file wins)."""
    record = Path(record)
    if not (record / PACK).exists():
        return 0
    with zipfile.ZipFile(record / PACK) as z:
        names = [n for n in z.namelist() if not (keep_loose and (record / n).exists())]
        for n in names:
            f = record / n
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_bytes(z.read(n))
    _forget(record)
    (record / PACK).unlink()
    return len(names)


_CACHE = {}


def _open(record):
    """The record's pack, opened once per pack and modification time (read only), and its member names; (None, empty)
    without a pack."""
    p = Path(record) / PACK
    if not p.exists():
        return None, set()
    key = (str(p.resolve()), p.stat().st_mtime_ns)
    if key not in _CACHE:
        z = zipfile.ZipFile(p)
        _CACHE[key] = (z, set(z.namelist()))
    return _CACHE[key]


def _members(record):
    return _open(record)[1]


def _forget(record):
    """Closes and forgets the record's cached pack (before it is replaced or removed)."""
    p = str((Path(record) / PACK).resolve())
    for k in [k for k in _CACHE if k[0] == p]:
        _CACHE.pop(k)[0].close()


def exists(record, rel):
    rel = str(PurePosixPath(rel))
    return (Path(record) / rel).exists() or rel in _members(record)


def read_bytes(record, rel):
    """A per-period file's bytes: the loose file, else the pack's member."""
    rel = str(PurePosixPath(rel))
    f = Path(record) / rel
    if f.exists():
        return f.read_bytes()
    z, names = _open(record)
    if rel in names:
        return z.read(rel)
    raise FileNotFoundError(f)


def read_text(record, rel, encoding="utf-8"):
    return read_bytes(record, rel).decode(encoding)


def read_json(record, rel):
    return json.loads(read_bytes(record, rel))


def glob(record, pattern):
    """The record's files matching `pattern` (as Path.glob, each part matched alone, e.g. "*/w*/metrics.json"),
    loose and packed, as relative paths, sorted."""
    record = Path(record)
    parts = PurePosixPath(pattern).parts
    loose = {PurePosixPath(f.relative_to(record).as_posix()) for f in record.glob(pattern) if f.is_file()} \
        if record.is_dir() else set()
    packed = {PurePosixPath(n) for n in _members(record)
              if len(PurePosixPath(n).parts) == len(parts)
              and all(fnmatch.fnmatchcase(a, b) for a, b in zip(PurePosixPath(n).parts, parts))}
    return sorted(loose | packed)


def first(record, pattern):
    """The first file matching `pattern`: for a loose record, the one `Path.glob` gives first (as the readers took it
    before packs existed, so their results do not move); for a packed one, the first member in name order; None if none."""
    record = Path(record)
    f = next((x for x in record.glob(pattern) if x.is_file()), None) if record.is_dir() else None
    if f is not None:
        return PurePosixPath(f.relative_to(record).as_posix())
    g = glob(record, pattern)
    return g[0] if g else None


def windows_by_coin(record, name="metrics.json"):
    """{coin folder: how many of its windows hold `name`} (the windows run), loose and packed, coins sorted; only
    coins with at least one."""
    out = {}
    for m in glob(record, f"*/w*/{name}"):
        out[m.parts[0]] = out.get(m.parts[0], 0) + 1
    return dict(sorted(out.items()))


def coins(record):
    """The record's coin folders, loose and packed, sorted (in a clone, a packed record's coins exist only in its pack:
    its bars and trades are not in git)."""
    record = Path(record)
    loose = {p.name for p in record.iterdir() if p.is_dir()} if record.is_dir() else set()
    return sorted(loose | {PurePosixPath(n).parts[0] for n in _members(record) if len(PurePosixPath(n).parts) > 1})


def folders(record, coin):
    """A coin's folders in the record (its windows `wK` and its calls' folders), loose and packed, sorted."""
    d = Path(record) / coin
    loose = {p.name for p in d.iterdir() if p.is_dir()} if d.is_dir() else set()
    return sorted(loose | {PurePosixPath(n).parts[1] for n in _members(record)
                           if len(PurePosixPath(n).parts) > 2 and PurePosixPath(n).parts[0] == coin})
