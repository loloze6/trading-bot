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
| D1 | Where | **decided**: netcup, Europe (Germany or Austria) |
| D2 | The host's size | **decided**: netcup VPS 500 G12.5, 4 GB, 9.58 EUR a month |
| D3 | The system and the install | in discussion |
| D4 | Restart after a crash or a reboot | to discuss |
| D5 | The key | to discuss |
| D6 | Access to the host | to discuss |
| D7 | Alerts | to discuss |
| D8 | Seeing the state | to discuss |
| D9 | Updates | to discuss |
| D10 | The connectivity run's portfolio | to discuss |
| D11 | The connectivity run's checks and pass condition | to discuss |

### D1. Where: netcup, Europe (decided, ordered 2026-12-04)
A rented virtual server (VPS) at netcup GmbH (Karlsruhe, since 2008), location "No preference Europe" (netcup's data
centres in Germany or Austria, both in the EU), monthly, no commitment beyond a month.

Chosen after four hosts were checked on their own order pages by the operator (2026-12-04), and their customer reviews
and independent tests read:

| Host | 4 GB, VAT included | Why not |
|---|---|---|
| OVHcloud, France | about 4.60 to 8.65 EUR | the small plan sold out; no European location available |
| Hetzner, Germany | 21.59 EUR (CPX22; the cheap Cost-Optimized plans "temporarily unavailable": Hetzner limits new servers for new customers, a hardware shortage) | 2.3 times netcup for the same size |
| IONOS, France | 14.40 EUR + 10 EUR set-up | 1.5 times netcup |
| Contabo, Germany | 6.60 EUR + 2.40 EUR set-up (4 vCPU, 8 GB) | the cheapest, but independent tests rate its processor and memory weak (2.3/10, Experte 2026) and one measured 99.91 % uptime; the bot's outages are restarts from flat |
| Small hosts found on a comparison site (3.50 to 12 EUR) | | little known; the host will hold a trading key at stage 6 (two of them, AlexHost and Aeza, to avoid) |

**netcup's terms (read 2026-12-04, `https://www.netcup.com/en/terms-and-conditions`):** a contract with no end date,
cancelled with one month's notice to the end of a month (so up to about two months paid after a decision to stop);
no automatic renewal for a consumer; price changes with six weeks' notice and the right to cancel; crypto **mining**
forbidden, trading bots not mentioned; an availability of 99.6 % a year promised (about 35 h); **no backups by
netcup** (the host holds nothing that is not in git or rebuilt by the install); paid monthly in advance.

**Distance to Kraken does not matter:** the bot decides 3 s after each hour; Kraken publishes the hour's candle within
2 s. **The country:** Kraken ties the account to where the operator lives (France); the host is in the EU. The first
command on the host is the read-only check (`python main.py live_check`), without then with the key.

### D2. The host's size: netcup VPS 500 G12.5 (decided, ordered 2026-12-04)
2 vCore, 4 GB of memory, 64 GB disk; **9.58 EUR a month** VAT included (the server 8.98 + its IPv4 address 0.60),
no set-up fee; the first month 3.58 EUR (a one-off discount).

| Need (measured above) | Given | Margin |
|---|---|---|
| Memory: 1.1 GB for the bot, about 0.3 GB for Debian | 4 GB | about 2.5 GB, and room for more coins |
| Processor: one core at 100 % for the 17 min warm-up, then about 2 s an hour | 2 cores | the second keeps the host usable during a warm-up |
| Disk: Debian about 3 GB, the venv 0.55 GB, the code 21 MB, 31 MB per start, under 1 MB a day | 64 GB | about 60 GB |

| Option | Why not |
|---|---|
| 2 GB of memory | 1.1 GB plus Debian leaves too little; out of memory, the system kills the bot (a hard stop; in `live` the positions stay open) |
| More cores or memory | the warm-up uses one core; nothing else uses more |

Measured again on the host in the connectivity run: the warm-up time, the memory at its peak, the disk per day.

## Decisions
| Date | Decision | By | Why |
|---|---|---|---|
| 2026-12-04 | D1: Hetzner Cloud, Germany | the operator | "Yes, Hetzner Germany, go to D2" (OVHcloud's European stock out; a known but 4 to 5 times dearer name not needed) |
| 2026-12-04 | D2: 2 vCPU, 4 GB, 40 GB | the operator | "Ok." |
| 2026-12-04 | D2 reopened on the real prices: CPX22, 4 GB, Nuremberg, 21.59 EUR a month (Cost-Optimized unavailable) | the operator | "Yes ubuntu-4gb-hel1-1 with 22" (CPX22's memory checked on the form) |
| 2026-12-04 | D1 and D2 changed: netcup, Europe, VPS 500 G12.5 (4 GB), 9.58 EUR a month; ordered | the operator | the reviews and terms read; Hetzner's price (21.59 EUR) "4 times what we planned"; the order placed |
