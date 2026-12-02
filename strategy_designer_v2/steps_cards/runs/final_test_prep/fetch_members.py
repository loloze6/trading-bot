"""Read chosen members of Kraken's full OHLCVT archive (5 parts read as one file) by HTTP byte ranges."""
import sys, zipfile, urllib.request, io, time
from pathlib import Path
BASE = "https://assets.kraken.com/marketing/institutions/Kraken_OHLCVT_Full.zip.part0{}"
H = {"User-Agent": "research-client"}
def req(url, rng=None, method="GET"):
    h = dict(H)
    if rng: h["Range"] = rng
    for t in range(6):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=h, method=method), timeout=120)
        except Exception as e:
            print("retry", url, e, file=sys.stderr); time.sleep(2 ** t)
    raise SystemExit("failed " + url)
sizes = [int(req(BASE.format(i), method="HEAD").headers["Content-Length"]) for i in range(5)]
offs = [sum(sizes[:i]) for i in range(5)]
class Multi(io.RawIOBase):
    def __init__(s): s.pos = 0; s.size = sum(sizes); s.got = 0
    def seekable(s): return True
    def readable(s): return True
    def tell(s): return s.pos
    def seek(s, o, w=0):
        s.pos = o if w == 0 else (s.pos + o if w == 1 else s.size + o); return s.pos
    def read(s, n=-1):
        if n < 0: n = s.size - s.pos
        n = min(n, s.size - s.pos); out = b""
        while n > 0:
            i = max(j for j in range(5) if offs[j] <= s.pos); a = s.pos - offs[i]; b = min(sizes[i], a + n) - 1
            d = req(BASE.format(i), f"bytes={a}-{b}").read(); out += d; s.pos += len(d); n -= len(d); s.got += len(d)
        return out
    def readinto(s, b):
        d = s.read(len(b)); b[:len(d)] = d; return len(d)
f = Multi(); zf = zipfile.ZipFile(io.BufferedReader(f, 1 << 20))
print("parts", sizes, "members", len(zf.namelist()))
want, out = sys.argv[2:], Path(sys.argv[1])
for name in zf.namelist():
    if Path(name).name in want:
        (out / Path(name).name).write_bytes(zf.read(name))   # zipfile checks CRC32
        print("ok", name, zf.getinfo(name).file_size)
print("bytes read", f.got)
