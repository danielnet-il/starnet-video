**Read `EXPERIMENT.md` first: it decides today's opening (`new` or `current`) and wins over the scene 1 and pivot rules below. Any change of style or direction needs Leo's approval.**

# STYLE v2 "hook-first" (started 2026-11-21, authorised pivot)

Why: Nov 19-21 videos got 0-1 views. Diagnosis: first frame looked like a loading spinner on black, the same Bitcoin icon appeared on unrelated topics, 8 near-identical posts/day, and nothing in the first second told a viewer why to stay.

Rules for every video from now on:
1. Scene 1 is ALWAYS `icon: "hook"` with `hook` (<=60 chars): a shocking/curious claim or question in plain words ("ONE CLICK CAN EMPTY YOUR WALLET", "YOUR EXCHANGE DOES NOT OWN YOUR COINS"). Last line is shown in the accent `color` (red = danger, green = fix, yellow = curiosity, cyan = info). The hook is fully readable from frame 0 (it is the TikTok/Shorts cover). Narration of scene 1 = the same hook said out loud, max 12 words.
2. Total 20-35 seconds: 3-5 scenes, narration 12-25 words each. Cut every filler word.
3. Use `hook` scenes for the key claims (problem, the trick, the fix). Use illustrated icons ONLY when they truly match the topic (question, checklist, gauge, chartdown, key, wallet, scam, safe). Never reuse an icon that shows something unrelated (e.g. bank/Bitcoin on a token-approval topic).
4. Last scene: a hook scene with a concrete action ("CHECK YOUR APPROVALS TODAY", color green), then outro with foot "Educational only. Not financial advice." (outro max 3 s).
5. Titles/captions: curiosity or danger + beginner promise, first 40 chars carry the hook. Ask one question at the end of the caption to invite comments.
6. Frequency: max 3 videos/day, spaced; vary topic type (scam warning / myth vs fact / "what happens if" / 1 number that shocks). Never two similar topics in a row.
7. Review again on 2026-12-05 using STATS.csv and the daily report; if views per video are still < 50 on TikTok, change the topic mix, not just the visuals.

## Content mix v2.1 (Daniel, 2026-11-22: "more crypto news: how each coin works, what it is for, why it dropped now")
Per day (3 videos): 
1. NEWS (one per day, the first run of the morning): what happened in crypto today and why, e.g. "WHY IS <COIN> DROPPING TODAY". Needs >=2 independent publishers from the last 24 h (search the web first). Explain the cause in plain words; never predict prices, never say buy/sell/hold, say "reports say" for unconfirmed causes. Put the date in the caption. If no real news is confirmed, do a COIN video instead.
2. COIN EXPLAINER (rotating series, one coin each, never repeat a coin within 14 days): Bitcoin, Ethereum, Solana, XRP, BNB, Cardano, Dogecoin, Avalanche, Chainlink, Polkadot, Toncoin, Tron, Litecoin, Polygon... Cover: what it is, what problem it solves/what it is used for, how it works in one idea (who validates, how fast, fees), one real limitation. Use sources (project docs/foundation pages + 1 independent). Title pattern "WHAT IS <COIN> (IN 30 SECONDS)".
3. SAFETY/EVERGREEN or MYTH-vs-FACT (as before).
Always keep LEGAL.md: educational only, no investment advice, no price targets.

## Review 2026-12-05
STATS: views 210 (11-22) to 315 (12-05), 0 subscribers. Not judged: nothing has been published since Team 7 was deactivated on 2026-11-30, and per-video TikTok views are not available to the autopilot. No pivot. Next review after 14 days of publishing resumes.

## Data note 2026-12-06 (from TikTok retention curves in Make datastore 230376 `tt_raw`)
About 42% of viewers are still watching at second 1 and only about 15% at second 3 (45 posts). So the first 2 seconds decide everything: say the hook number/claim in the FIRST sentence, no intro words, scene 1 text visible instantly. Question-style titles had a higher median than statement titles in this (thin) sample; keep testing.

## Growth rules added 2026-12-07 (Daniel: "implement improvements")
1. Subscribe nudge: the last narration line before the outro says "Follow for one crypto lesson a day." (keep the legal disclaimer in the outro foot as before). 0 subscribers so far, nothing asked viewers to follow.
2. Hook A/B: tag every video in trends/LOG.csv column `hook_type` with exactly one of: number / question / warning / myth. Alternate them across the day's videos so PERFORMANCE can compare hook types, not only topics.
3. Never open with a greeting or channel name. First spoken words = the claim or the number.
4. Series feel: when a topic fits, title it "<topic> in 30 seconds" or "Crypto Myth #<n>" so viewers recognise the channel.

## Fix note 2026-12-11
Hook text shows at most 4 lines of about 13 characters (engine.html); anything beyond is cut off silently. Count lines before pushing. The first wrong_network render lost "MONEY GONE?"; use the _v2 file.

## Fix note 2026-12-12
Hook words appear only when the narrator says them (word sync). Start each scene's narration with words from its hook, or the screen stays empty for seconds.
