# What people post about a coin (social media)

(A data card, `../data_card.md`. Filled 2026-12-21 by session D; each measure dated, its rule written before it was
measured: `runs/d1221_data_cards/c28_social.json` (this card's: for 4 communities, the oldest and newest post served
and the posts of 3 sample days, capped at 100 a call), session D's probes (2026-12-18, 2026-12-21).)

| Element | What is known | How it was measured |
|---|---|---|
| **Business information** | How much people write about a coin on social media in a period (posts, comments), and in what mood. | the posts themselves, counted per community (for Reddit: a coin's own forum, "subreddit") |
| **Why it could matter** | A crowd talking more about a coin is attention arriving (late buyers), often near a top; silence after a crash is interest gone. | (the reasoning; no measure) |
| **Scope** | Per coin (its own community) or market-wide (general crypto communities). | |
| **Coin coverage** | **Not measured per coin.** Communities checked: r/Bitcoin, r/CryptoCurrency, r/dogecoin, r/cardano. | c28 |
| **Time coverage** | In a free archive of Reddit (PullPush): r/Bitcoin from **2010-09-10**, r/CryptoCurrency 2013-03, r/dogecoin 2013-12, r/cardano 2017-04, **to 2026-10-13 only** (the archive's newest post at 03:23 UTC on 2026-12-21: about two months behind). A sample day held 100 posts or more (the call's cap) in r/Bitcoin and r/CryptoCurrency on 2017-12-01 and 2021-05-01: a day's count needs several calls. | c28 (rule: the oldest and newest post served; the posts of a day, capped at 100) |
| **History source** | **PullPush** (`api.pullpush.io/reddit/search/submission/`, a community archive of Reddit; free, no key; its terms of use not checked). **Reddit itself refused this host (403)**; Bluesky's search refused (401, 403); StockTwits gives only its latest 30 messages; X (Twitter): no free access. | probes 2026-12-18 and 2026-12-21 |
| **Live source** | **None free from here:** Reddit refused (403); the archive is about two months behind. | c28 |
| **Frequency** | Each post (any period). | |
| **Refresh time** | The archive: about two months late (not a live source). | c28 |
| **Revisions** | Not measured (posts are deleted or edited later; an archive keeps what it captured, when it captured it: not checked). | |
| **Stand-in** | Not used. | |
| **Quality** | Not measured (the archive's completeness against Reddit cannot be checked: Reddit refused this host). | |
| **Why it can't leak** | A post is known from its creation time; the bot could read only posts created before its bar's close. **Without a live source, no strategy on it could trade**: not usable now. | from the live source above |
