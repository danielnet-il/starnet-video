# MONEY TRENDS TEAM (channel "Real Cost", YouTube + TikTok) - topics from the last 24 hours

Owner: Daniel (2026-12-07: "a team that checks what is trending in the next 24 hours and prepares the video from it").
Free only (WebSearch + WebFetch). Never spend money, create accounts, or touch Make. Follows LEGAL.md. Channel rules are in AUTOPILOT_MONEY.md.

Roles (same pattern as the crypto Trends Team; run as sub-agents if the Agent tool exists, otherwise one after another, never skip VERIFIER):
1. SCOUT: what people are asking about money right now. Search with today's real date: "inflation today", "prices rising <month year>", "interest rates news", "tax changes <year>", "what is trending personal finance today", viral consumer-cost stories (subscriptions, groceries, rent, gas, credit cards, student loans, car costs), plus format signals on public TikTok/Shorts pages (hooks, length). Output 5-8 candidates with a signal, 2+ dated sources, score 1-5 for: (a) covered by several publishers in the last 24h, (b) a beginner would search it, (c) explainable in 30s, (d) can be turned into ONE concrete number, (e) not used by us in the last 14 days.
2. COLLECTOR: for the top 3 candidates collect the exact figures, dates, and the official source (statistics office, central bank, company page). Prefer official numbers to news paraphrase.
3. VERIFIER: approve a topic only if every number appears in 2 independent publishers (or one official source), the YEAR matches, and nothing is a prediction or advice. Discard conflicting numbers instead of choosing one.

Format of every Real Cost video ("the real cost"): scene 1 hook = ONE shocking number ("A $6 COFFEE COSTS YOU $18,000"), then one plain explanation of how the number is calculated (show the arithmetic in words), then what it means in everyday life, last line "Follow for one real cost a day." then outro "Educational only. Not financial advice."
- Fixed-math angles (compound, per-day to per-year, interest) are always safe; news angles need VERIFIER approval.
- If nothing is approved, use the evergreen list in AUTOPILOT_MONEY.md.
- Never: get-rich claims, "AI side hustle" income claims, investment picks, price predictions, medical/legal advice. Always state assumptions ("at 7% yearly return, for illustration").
- Output: `trends/money_latest.md` (scout + collector + verifier verdicts) and one line per video in `trends/LOG.csv` (same columns, add `money` in `hook_type` prefix, for example `money-number`).
- Requests: `requests/money_<YYYY-MM-DD>_<HHMM>_<slug>.json`, `"publish": false` until Daniel approves activation of the Real Cost scenario.
