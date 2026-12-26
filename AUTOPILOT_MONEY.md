# AUTOPILOT (MONEY channel): money psychology + basic economics Shorts

**Read `EXPERIMENT.md` first: it decides today's opening (`new` or `current`) and wins over the scene 1 and pivot rules below. Any change of style or direction needs Leo's approval.**

Same procedure as AUTOPILOT.md (steps 1-7), with these differences. Read LEGAL.md first and obey it.

- Niche: behavioural finance / psychology of money / basic economics for beginners. NOT crypto, NOT stocks tips.
- Evergreen angles (rotate, never repeat within 7 days): loss aversion, sunk cost, FOMO, anchoring, lifestyle creep, compound growth, inflation, emergency fund, needs vs wants, opportunity cost, scarcity mindset, why prices end in .99, subscription traps, the latte myth, 50/30/20, paying yourself first. Timely angle only if a real economic news item is confirmed by >=2 publishers (rates, inflation print).
- Allowed icons: hook scenes (text only, always safe), outro. WARNING: `gauge` draws the crypto Fear & Greed meter (EXTREME FEAR / EXTREME GREED) and must NOT be used for money. Any other illustrated icon (brain, compound, inflation, checklist, question, chartdown/chartup) must be checked by rendering one frame before use; if unsure use a hook scene (use "sym":"$" on outro and keep the foot "Educational only. Not financial advice."). Other generic ones allowed too. No Binance icons.
- Write requests to `requests/money_<YYYY-MM-DD>_<HHMM>_<slug>.json` (prefix `money_`).
- Hand-off hook: MONEY_HOOK_URL (separate Make scenario for the money accounts) is NOT created yet. Until Daniel connects the new YouTube/TikTok accounts, set "publish": false, push the request (render runs on GitHub), and do not relay anything. Report that the video is rendered only.
- Cadence: max 3 per day.

## Update 2026-12-07 (Daniel)
- Channel name: Real Cost (YouTube + TikTok, new TikTok account; YouTube = the old channel). Angle: the real cost of everyday money, one number per video.
- Topic source: the MONEY TRENDS TEAM in `trends/MONEY.md` (last 24 hours, VERIFIER approves). The evergreen list above is the fallback.
- Make scenario 9022475 (Team 7B) exists but is INACTIVE. Keep `"publish": false` until Daniel says the money scenario may be activated. The hook URL is in the private repo (status/tasks.json, task channel-split); never write it in this public repo.
- Voice: the channel voice is Brian Multilingual +6% (render workflow no longer forces another voice).

## LIVE since 2026-12-07 (Daniel said yes: one video a day)
- `"publish": true` is now allowed for money videos. Max ONE per day (Asia/Jerusalem date). Before anything else: `executions_list` scenario 9022475; if it has a SUCCESS execution since 00:00 today, do not publish; report and stop. Also stop if `organizations_get` 9290516 `isPaused` is true.
- Hand-off = the temporary relay of AUTOPILOT.md step 6, but the URL is the money hook read from the PRIVATE repo file `status/hooks.json` (`money_publish_hook`; never copy it here). Then check `executions_list` 9022475: newest should be SUCCESS with 5 operations. Always deactivate and delete the relay.
- Never touch scenario 9022475 or Team 7 (7997171) except reading executions.
- Writing rule from the sync feature: the narration of a hook scene must say the same words that are on screen, in the same order (words appear as they are spoken). Scene 1 is shown whole from frame 0.
- First published video: `requests/money_2026-12-07_0320_coffee_real_cost_v4.json`.
- Openings trial (2026-12-27 to 2027-01-09): on `new` days scene 1 follows EXPERIMENT.md, so the one big number may first appear in scene 2. This is approved by Leo and overrides "scene 1 hook with ONE number".
