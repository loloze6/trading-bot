# News coverage of a coin, and its tone

(A data card, `../data_card.md`. Filled 2026-12-21 by session D; each measure dated, its rule written before it was
measured: `runs/d1221_data_cards/c27_gdelt_lastupdate.txt` (this card's), session C's GDELT sample (2026-12-18).)

| Element | What is known | How it was measured |
|---|---|---|
| **Business information** | How many news articles worldwide mention a coin (or crypto) in a period, and how positive or negative their tone is. | the source's reading of every online news article it finds, every 15 minutes (GDELT 2: each article's themes, names and tone) |
| **Why it could matter** | A burst of coverage brings new buyers (attention) or marks the end of a move; a turn to negative tone can lead selling. | (the reasoning; no measure) |
| **Scope** | Per coin (articles naming it) or market-wide (crypto as a theme). | |
| **Coin coverage** | **Not measured per coin.** Few articles name our coins: 0 to 10 articles a quarter hour name bitcoin, out of about 900 to 1,300 (5 files sampled, C); fewer for the others. | C (2026-12-18) |
| **Time coverage** | **From 2015-02-18**, every 15 minutes, to now. Choose years whole. | the source's file list (session D, 2026-12-18) |
| **History source** | **GDELT 2's 15-minute files** (`data.gdeltproject.org/gdeltv2/masterfilelist.txt`; free, no key): about 400,000 files of 2 to 10 MB to scan for the whole history (a day's work or more). Its ready timelines (the DOC API) allow one call every 5 s and **failed at this host's proxy** (the connection was reset, twice). | C; session D (2026-12-18) |
| **Live source** | The same files, every 15 minutes (`lastupdate.txt`). | |
| **Frequency** | Every 15 minutes. | |
| **Refresh time** | **A file is listed before the time in its name:** at 03:21:55 UTC on 2026-12-21 the newest file was named 03:30:00 (the server's clock agreeing with ours); C saw the file of 06:15 listed at 06:16. So a file can be read at the time in its name, within minutes of its articles. | c27 (rule: the newest file's name against the clock at the listing) |
| **Revisions** | **Not measured** (files are published once; whether a past file is ever replaced: not checked). | |
| **Stand-in** | Not used. Social media (another measure of attention) is a separate information. | |
| **Quality** | The count depends on how many sources the publisher reads, which grows and changes over time (its own coverage, not measured): a share of all articles is more stable than a count. | (the reasoning) |
| **Why it can't leak** | A file is read only from the time in its name (at which it is already listed); never a file with a later name. | from the refresh time above |
