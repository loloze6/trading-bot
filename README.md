# Final coins: hourly and 4-hour Kraken files (data branch, 2026-12-02)

`final_coins_1h_4h.tar.gz` holds the 1h and 4h files of XLM, DASH, FET and SHIB (four of the seven final coins;
SOL, UNI and LINK already have theirs in the working branch), the 40 lines they add to
`trading-bot/local_data/coverage.yaml` (as a patch) and the files' SHA-256 sums. Report:
`strategy_designer_v2/steps_cards/runs/FINAL_TEST_PREP_RUN.md` on branch `final-test-prep`.

Source: Kraken's full OHLCVT archive (`Kraken_OHLCVT_Full.zip.part00..04`, the same archive as `runs/DATA_COINS_RUN.md`),
only the four `<COIN>USD_60.csv` members read by byte ranges; rows kept to 2025-12-31 23:00 UTC (the end of every other
hourly file); ingested with `trading-bot/tools/ingest_kraken_archive.py --resolution 60`, 4h derived with
`trading-bot/tools/derive_kraken_bars.py --hours 4`.

## Restore, from the repository's root, on the branch that will use them
```
git fetch origin final-coins-data
git show FETCH_HEAD:final_coins_1h_4h.tar.gz > /tmp/fc.tar.gz
mkdir /tmp/fc && tar xzf /tmp/fc.tar.gz -C /tmp/fc
(cd /tmp/fc/local_data && sha256sum -c ../SHA256SUMS)
cp /tmp/fc/local_data/*.csv trading-bot/local_data/
git apply /tmp/fc/coverage.yaml.patch          # adds the 8 files' coverage entries; refuses if they are already there
```
Archive SHA-256: f4bda7dbd27b4488e17c32cd35012745e6790e6db2b2c834f0d875500134e168

Why this can't leak: raw price files only, every row a finished UTC hour before 2026; nothing reads them before the
final test (step 12); the ingest's own holdout guard checked them; `local_data/holdout_sealed/` was not opened.
