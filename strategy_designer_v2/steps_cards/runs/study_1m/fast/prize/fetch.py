"""Binance spot, 1h closes, the 25 research coins, 2019-10 to 2026-08 -> /root/prize/close.pkl. Free, client name "research-client". From 2025 the files' times are in microseconds."""
import io, time, zipfile, urllib.request, urllib.error; from concurrent.futures import ThreadPoolExecutor; import pandas as pd
CO = "BTC LTC XRP BCH ETH ADA ATOM ALGO TRX DOT AVAX NEAR SUI ZEC XMR CRV AAVE INJ LDO ONDO FIL GRT TAO DOGE PEPE".split()
def month(j):
    c, m = j
    for i in range(6):
        try: b = urllib.request.urlopen(urllib.request.Request(f"https://data.binance.vision/data/spot/monthly/klines/{c}USDT/1h/{c}USDT-1h-{m}.zip", headers={"User-Agent": "research-client"}), timeout=60).read(); break
        except urllib.error.HTTPError as e:
            if e.code == 404: return None
            time.sleep(2 ** i)
        except Exception: time.sleep(2 ** i)
    else: raise SystemExit(f"{c} {m}: not fetched")
    z = zipfile.ZipFile(io.BytesIO(b)); d = pd.read_csv(z.open(z.namelist()[0]), header=None, usecols=[0, 4]); d = d[pd.to_numeric(d[0], errors="coerce").notna()].astype(float); t = d[0].astype("int64"); t = t.where(t < 10 ** 14, t // 1000); return c, pd.Series(d[4].to_numpy(), pd.to_datetime(t.to_numpy(), unit="ms"))
if __name__ == "__main__":
    with ThreadPoolExecutor(24) as ex: G = [x for x in ex.map(month, [(c, str(m)) for c in CO for m in pd.period_range("2019-10", "2026-08", freq="M")]) if x]
    D = {}; [D.setdefault(c, []).append(s) for c, s in G]; C = pd.DataFrame({c: (lambda x: x[~x.index.duplicated()].sort_index())(pd.concat(v)) for c, v in D.items()}).asfreq("h"); C.index += pd.Timedelta("1h"); C = C[:"2026-09-01 00:00"]; C.to_pickle("/root/prize/close.pkl"); print(C.shape, C.index[0], C.index[-1], "(stamped at the hour's close)"); print(C.apply(lambda s: f"{s.first_valid_index()} {s.last_valid_index()} holes {int(s[s.first_valid_index():s.last_valid_index()].isna().sum())}").to_string())
