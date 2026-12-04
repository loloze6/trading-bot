# Stage 4: hosting, then a connectivity run

(`00_plan.md`, stage 4. Words: `03_operations.md` (a run, a start, a clean stop, a hard stop), `02_paper_mode.md`,
`02_records.md`.)
Status: **specification in discussion with the operator, decision by decision** (started 2026-12-04). Nothing built.

## Business objective, one question
**Where does the bot run so that it is always on, restarts by itself after a crash or a reboot, tells the operator
when it is down, and keeps the keys safe; and does a 2 to 3 day `paper` run there prove it connects, reads prices on
time, records its orders and survives a restart?**

## The words
| Word | Meaning |
|---|---|
| **The host** | the machine the bot runs on, always on, rented; the operator administers it |
| **The service** | the bot's process as the host's service manager (systemd) runs it: started at boot, restarted after a crash |
| **The connectivity run** | a `paper` run of 2 to 3 days on the host; judged on connection, timing, records and restarts, never on profit |

## Today (measured 2026-12-04, before any host)
A `paper` run of v8 on 21 coins (the 14 coins where all 15 strategies were tested and the 7 final coins: 315
instances), on a simulated clock with the local hourly files (the measurement script: `04_hosting/measure_paper.py`):

| What | Measured |
|---|---|
| Memory, at its peak | 1.1 GB |
| Warm-up at each start (one core at 100 %) | about 17 min (1,001 s) |
| Each hourly cycle after the warm-up | about 2 s (median of 3) |
| Disk per start | 31 MB (the warm-up's candles); the records add well under 1 MB a day |
| Processor | one core: `paper` feeds its instances in one process |
| The code and its environment | the code 21 MB (`trading-bot/` without `local_data/`); the venv 0.55 GB |

**Warm-up (checked 2026-12-04, at the designer's request):** `run_portfolio --mode paper|live` runs
`live/portfolio_paper.py`, not the legacy `core/launcher.py`. Each instance is fed exactly 2 × `required_bars` of its
own bars before its first decision, from Kraken's completed hourly candles, as the backtest; `required_bars` is the
largest of the regime detector's and the strategies' needs (`strategies/main_strategy.py`), so a regime needing 475
daily bars gets 950 days. An instance not covered or not ready: the run refuses to start, naming each
(`02_warm_up.md`). Measured above: 315 of 315 instances warmed, none refused.

**Finding:** a start is blind for the warm-up (about 17 min here). A start at 14:50 decides its 15:00 cycle at about
15:07: the replay proof's 60 s timing check fails that cycle. Measured on the host in the connectivity run; no code
change proposed now.

## The decisions
| # | Decision | Status |
|---|---|---|
| D1 | Where | **decided**: Hetzner Cloud, Germany (Nuremberg) |
| D2 | The host's size | **decided**: CPX22, 4 GB, about 21.59 EUR a month |
| D3 | The system and the install | in discussion |
| D4 | Restart after a crash or a reboot | to discuss |
| D5 | The key | to discuss |
| D6 | Access to the host | to discuss |
| D7 | Alerts | to discuss |
| D8 | Seeing the state | to discuss |
| D9 | Updates | to discuss |
| D10 | The connectivity run's portfolio | to discuss |
| D11 | The connectivity run's checks and pass condition | to discuss |

### D1. Where: Hetzner Cloud, Germany (decided)
A rented virtual server (VPS) at Hetzner, Nuremberg, billed by the hour, no commitment; the price: D2. Helsinki
(Finland, EU, 1.20 EUR a month cheaper) would do as well.

| Option | Why not |
|---|---|
| OVHcloud, France (the first recommendation) | the small plan sold out and no European location available on 2026-12-04 (the operator's screenshots); the plan offered was a year paid in advance |
| AWS Lightsail Paris, DigitalOcean | better known, 4 to 5 times the price (about 24 USD a month) for the same size; nothing the bot needs |
| A home machine | power, network and sleep are the operator's; the recorder once lost 4 h to a silent suspend |
| A managed container service | a long process with files on disk: more set-up, about 10 to 20 EUR a month |

**Distance to Kraken does not matter:** the bot decides 3 s after each hour; Kraken publishes the hour's candle within
2 s; Paris to Frankfurt is about 10 ms. **The country:** Kraken ties the account to where the operator lives (France);
Germany is in the EU. Not certain of Kraken's rules on server addresses: the first command on the host is the
read-only check (`python main.py live_check`), without then with the key; a refusal would cost a few cents (delete the
server).

### D2. The host's size: Hetzner CPX22, 4 GB of memory (decided)
**Price, read on the order form (2026-12-04, VAT 20 % included):** CPX22 19.79 EUR + IPv4 0.60 EUR + Germany 1.20
EUR = **21.59 EUR a month**. The memory checked by the operator (the form's server name: "…-4gb-…" for CPX22).
The plan first recommended (Cost-Optimized CX22/CX23, about 5 to 7 EUR a month) was "temporarily unavailable"; the
first price announced (5 to 7 EUR) was wrong for the plan available.

| Need (measured above) | Given | Margin |
|---|---|---|
| Memory: 1.1 GB for the bot, about 0.3 GB for Debian | 4 GB | about 2.5 GB, and room for more coins |
| Processor: one core at 100 % for the 17 min warm-up, then about 2 s an hour | at least 2 cores, newer hardware | the warm-up shortened; the host usable during it |
| Disk: Debian about 3 GB, the venv 0.55 GB, the code 21 MB, 31 MB per start, under 1 MB a day | 40 GB or more | over 30 GB |

| Option | Per month | Why not |
|---|---|---|
| CPX12, 2 GB, with swap | 13.19 EUR | 1.1 GB plus Debian in 2 GB: out of memory, the system kills the bot (a hard stop; in `live` the positions stay open) |
| Wait for Cost-Optimized (4 GB, about 5 to 7 EUR) | | no date; it holds stage 4. Hetzner bills by the hour: moving later costs an evening |
| CPX32 and above | 35.99 EUR and more | the warm-up uses one core; nothing else uses more |

Measured again on the host in the connectivity run: the warm-up time, the memory at its peak, the disk per day.

## Decisions
| Date | Decision | By | Why |
|---|---|---|---|
| 2026-12-04 | D1: Hetzner Cloud, Germany | the operator | "Yes, Hetzner Germany, go to D2" (OVHcloud's European stock out; a known but 4 to 5 times dearer name not needed) |
| 2026-12-04 | D2: 2 vCPU, 4 GB, 40 GB | the operator | "Ok." |
| 2026-12-04 | D2 reopened on the real prices: CPX22, 4 GB, Nuremberg, 21.59 EUR a month (Cost-Optimized unavailable) | the operator | "Yes ubuntu-4gb-hel1-1 with 22" (CPX22's memory checked on the form) |
