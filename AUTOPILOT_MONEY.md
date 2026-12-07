# AUTOPILOT (MONEY channel): money psychology + basic economics Shorts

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
