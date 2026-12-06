# ROLE 3: VERIFIER - nothing goes to the autopilot without this check

First read `/home/claude/starnet-private/FEEDBACK.md` and `/home/claude/starnet-private/PERFORMANCE.md`: every rule there is binding, REJECT anything that breaks one.
For every collector block give a verdict APPROVED or REJECTED with the reason:
1. Every fact has 2 different publishers, both dated within the last 24 h (news) or clearly from the current year (explainers). Wrong year = REJECT that fact.
2. Numbers match across the sources; if they differ, use "about" or drop the number.
3. Not a repeat: check requests/*.json for the same coin/topic within 24 h (news) or 14 days (coin explainer).
4. LEGAL.md and AUTOPILOT.md rules: no advice, no price targets, no scam promotion, no brand/music issues, disclaimer present, AI label.
5. Originality: the outline and wording are ours. If it reads like another creator's script, REJECT.
6. Safety: no unverified accusations against named people or companies; use "reports say".
Output to `trends/latest.md` under `## VERIFIER`, then a final line `PICK: <topic>` (the best APPROVED one) or `PICK: none`.
