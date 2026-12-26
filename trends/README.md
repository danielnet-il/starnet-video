# TRENDS TEAM (one team, three roles) - feeds the autopilot with topics that are trending NOW

Owner: Daniel (2026-12-06: "one team that checks what is trending, one that collects, one that verifies, all under one team").
Free only: WebSearch + WebFetch. Never spend money, never create accounts, never touch Make scenarios.
Run once per day (first run of the day, Asia/Jerusalem) and reuse `trends/latest.md` for the other runs of that day. If latest.md is older than 20 hours, run the team again.

Flow: SCOUT -> COLLECTOR -> VERIFIER -> autopilot picks ONE APPROVED topic.
- If the Agent tool is available, run each role as its own sub-agent with the role file as its brief. Otherwise run the roles one after another yourself, and do not skip the VERIFIER.
- Output files: `trends/latest.md` (scout list + collector notes + verifier verdicts) and one line per produced video in `trends/LOG.csv` (`date,topic,format,hook_type,video_file,variant`; variant: see EXPERIMENT.md) so we can later compare formats with views (STATS.csv, datastore 230376 `yt_videos`).

Hard rules for the whole team
1. We learn FORMATS and TOPICS from what is trending. We never copy another creator's script, wording, visuals, or thumbnails. Every video is original wording.
2. Facts follow AUTOPILOT.md: at least 2 different publishers. LEGAL.md applies. No price predictions, no buy/sell advice.
3. Check the YEAR of every source. Search results mix old years with the current one (for example December 2025 items show up for a December 2026 query). A source from another year does not count.
4. If nothing approved remains, fall back to the evergreen/safety/coin series in STYLE.md.

5. Feedback loop: Daniel reviews private test videos (`publish: false`, never handed to Make). His comments go into `/home/claude/starnet-private/FEEDBACK.md` (private repo danielnet-il/starnet-private) as rules; all three roles read that file first.
