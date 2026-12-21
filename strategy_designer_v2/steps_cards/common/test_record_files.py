"""A record's per-period files, loose or packed (record_files.py): the pack is lossless and the same bytes each time;
the readers read loose files and packs alike; a loose file wins over a packed one."""
import json, gzip
from pathlib import PurePosixPath as P

import record_files as rf


def make(root):
    """A small record: two coins, two windows each, their calls' logs, and a window's bars (not a per-period file)."""
    r = root / "rec_1d"
    for c in ("AAAUSD", "BBBUSD"):
        for w in ("w3", "w12"):
            d = r / c / w
            d.mkdir(parents=True)
            (d / "manifest.json").write_text(json.dumps({"coin": c, "w": w, "created_utc": f"2026-12-20T{w[1:]}"}))
            (d / "metrics.json").write_text(json.dumps({"core": {"trade_count": len(w)}}))
            (d / "forecast_distribution.csv").write_text("bin,n\n1,2\n")
            (d / "bars.csv.gz").write_bytes(gzip.compress(b"timestamp,close\n", mtime=0))
        (r / c / "windows").mkdir()
        (r / c / "windows" / "engine_log.txt").write_text("log\n")
        (r / c / "windows" / "trade_diagnostics.json.gz").write_bytes(gzip.compress(b'{"trades": []}', mtime=0))
    (r / "run.md").write_text("# a record\n")
    return r


def files(r):
    return {f.relative_to(r).as_posix(): f.read_bytes() for f in r.rglob("*") if f.is_file()}


def test_packed_then_unpacked_is_the_same_files_and_the_pack_the_same_bytes(tmp_path):
    r = make(tmp_path)
    before = files(r)
    assert rf.pack(r) == 16                                       # 2 coins x 2 windows x 3 files + 2 coins x 2 logs
    assert (r / rf.PACK).exists() and not (r / "AAAUSD" / "w3" / "metrics.json").exists()
    assert (r / "AAAUSD" / "w3" / "bars.csv.gz").exists()          # the bars stay loose (git ignores them)
    assert not (r / "AAAUSD" / "windows").exists()                 # a folder left empty is removed
    first = (r / rf.PACK).read_bytes()
    assert rf.unpack(r) == 16 and files(r) == before
    rf.pack(r)
    assert (r / rf.PACK).read_bytes() == first                     # the same files give the same pack


def test_the_readers_read_loose_files_and_packs_alike(tmp_path):
    r = make(tmp_path)
    seen = lambda: (rf.glob(r, "*/w*/metrics.json"), rf.windows_by_coin(r), rf.coins(r),
                    rf.read_json(r, "BBBUSD/w12/manifest.json"), rf.exists(r, "AAAUSD/windows/engine_log.txt"),
                    rf.read_bytes(r, "AAAUSD/windows/trade_diagnostics.json.gz"), rf.first(r, "AAAUSD/w*/manifest.json") is not None)
    loose = seen()
    rf.pack(r)
    assert seen() == loose
    assert loose[0] == [P("AAAUSD/w12/metrics.json"), P("AAAUSD/w3/metrics.json"), P("BBBUSD/w12/metrics.json"),
                        P("BBBUSD/w3/metrics.json")]
    assert loose[1] == {"AAAUSD": 2, "BBBUSD": 2} and loose[2] == ["AAAUSD", "BBBUSD"]
    for c in ("AAAUSD", "BBBUSD"):                                  # as in a clone: no bars, so no coin folder at all
        for w in ("w3", "w12"):
            (r / c / w / "bars.csv.gz").unlink()
            (r / c / w).rmdir()
        (r / c).rmdir()
    assert rf.coins(r) == ["AAAUSD", "BBBUSD"] and rf.windows_by_coin(r) == {"AAAUSD": 2, "BBBUSD": 2}


def test_a_loose_file_wins_over_the_pack_s_copy(tmp_path):
    r = make(tmp_path)
    rf.pack(r)
    (r / "AAAUSD" / "w3" / "metrics.json").write_text('{"core": {"trade_count": 99}}')     # written after the pack
    assert rf.read_json(r, "AAAUSD/w3/metrics.json")["core"]["trade_count"] == 99
    rf.pack(r)
    assert rf.read_json(r, "AAAUSD/w3/metrics.json")["core"]["trade_count"] == 99 and len(rf.glob(r, "*/w*/metrics.json")) == 4
