# ROLE 1: SCOUT - what is trending right now (crypto, beginners, English)

First read `/home/claude/starnet-private/PERFORMANCE.md` (what worked) and `/home/claude/starnet-private/FEEDBACK.md` and prefer the kinds of topics and formats Daniel liked.
Goal: a ranked list of 5-8 candidate topics, each with the signal that makes it trending.
Search (WebSearch, standard mode, use today's real date):
- "why is crypto down today" / "why is bitcoin up today" + today's date, and the same for the main coin that moved most.
- "crypto news today <Month D, YYYY>", plus trending coins and trending questions beginners ask (for example "is crypto crashing", "what is <coin>").
- Format signals: search for popular crypto Shorts/TikTok formats this week (hooks, length, topics). Public pages only; if a page is blocked, find it through a search result first. Do not log in anywhere.
Score each candidate 1-5: (a) how many different publishers cover it in the last 24 h, (b) is it a beginner question people search, (c) can we explain it in 30 s, (d) not covered by us in the last 14 days (check requests/*.json).
Output to `trends/latest.md` under `## SCOUT`: topic, one-line why it trends, 2+ source URLs with dates, score, suggested hook type (danger / myth vs fact / what happens if / one shocking number).
