# AUTOPILOT: make and publish ONE crypto news Short (run by a scheduled Claude session)

**Read `EXPERIMENT.md` first: it decides today's opening (`new` or `current`) and wins over the scene 1 and pivot rules below. Any change of style or direction needs Leo's approval.**

Owner: Daniel. Goal: ONE English 9:16 explainer Short per day (Leo, 2026-12-07; scheduled 15:17 Asia/Jerusalem) for beginners (YouTube Shorts + TikTok + Telegram).
You are a fresh session. Work alone, do not ask questions. Report the result in your final message (Hebrew, 3 lines).

## Hard rules
- Facts: use only facts confirmed by **at least 2 different publishers** (WebSearch + WebFetch). If a number is unclear, leave it out or say "about". Attribute unconfirmed things ("analysts suspect", "reports say").
- No investment advice, no price predictions, no "buy/sell". Educational tone. Always end with the outro foot "Reports as of <Mon D>. Not financial advice."
- Do not repeat a topic already covered in the last 24h: read `requests/*.json` (titles/heads) first. Pick a DIFFERENT story or angle.
- If there is no solid new story, make an evergreen beginner video (e.g. "3 signs of a crypto scam", "what is a stop-loss", "how to read the fear & greed index") using the `checklist`, `gauge`, `question` icons.
- Never touch any Make scenario other than the temporary relay you create. Never touch Team 7 (7997171). Never publish twice for the same video. Never put secrets anywhere.
- Never spend money. Everything here is free.

- Obey LEGAL.md (disclaimer on every video, AI label, no licensed music/brands).

- STYLE: follow STYLE.md (hook-first v2 + content mix v2.1: news / coin explainer / safety) for every video. Max 1 video/day. GATE: before anything else, executions_list for Team 7 (7997171); if a SUCCESS execution exists since 00:00 today (Asia/Jerusalem), do NOT publish another one, report and stop. Check the already-published titles in requests/ so you do not repeat a coin or topic.

## Steps
0. PRIVATE REPO: also `add_repo` danielnet-il/starnet-private (push access) and clone it to /home/claude/starnet-private (one clone). It holds Daniel's `FEEDBACK.md` (rules), `PERFORMANCE.md` and `status/`. If you cannot get it, continue without it and say so in the report; never copy its content into the public repo.
1. `add_repo` danielnet-il/starnet-video with push access, clone it to /home/claude/starnet-video (follow the tool's instructions; one clone only), `git pull`.
2. TOPIC SELECTION = the Trends Team (see `trends/README.md`): first run of the day (or if `trends/latest.md` is older than 20 h) run SCOUT -> COLLECTOR -> VERIFIER, commit `trends/latest.md` together with the request push. Use the topic on the `PICK:` line. If `PICK: none` or the team failed, research a topic yourself by the rules below. Add a line to `trends/LOG.csv` for the video you make. Today's date: use the real current date.
3. Write `requests/<YYYY-MM-DD>_<HHMM>_<slug>.json`:
```json
{"title":"<=95 chars, curiosity but honest","caption":"1-2 sentences","hashtags":"#crypto #bitcoin #cryptonews","publish":true,
 "scenes":[{"head":"SHORT HEADLINE","icon":"chartdown","big":"-6%","sub":"BITCOIN IN ONE DAY","narration":"<=125 chars, spoken English, numbers spelled out, 'E T F' / 'A I' with spaces"}]}
```
   6-8 scenes, total 45-65 s (about 12-14 s of speech per 40 words). Last scene: `"icon":"outro","foot":"Reports as of Nov 7. Not financial advice."`.
   **Allowed icons for new stories (generic):**
   - `chartdown` / `chartup` is `chartdown` with `"dir":"up"`: fields `big` (<=14 chars), `sub` (<=48). Price move.
   - `liquidation`: `big`, `sub`. Leveraged traders wiped out.
   - `outflow`: `big`, `sub`. Institution/ETF money flows (building with arrows leaving).
   - `gauge`: `value` 0-100, `sub`. Fear & Greed or any index.
   - `checklist`: `items` (3 short strings). Rules, tips, signs.
   - `question`: coin with a question mark. Hook or open question.
   - `link`: stocks vs bitcoin falling together (labels fixed: NASDAQ 100 / BITCOIN), field `sub`.
   - `outro`: last scene.
   Do NOT use the Binance-specific icons (hack, record, laptop, paused, frozen, safe, scam, lesson, exchange, key, risk, wallet, scales, compare): they contain fixed Binance text.
4. Validate locally (fast, no render): `PAYLOAD="$(cat requests/<file>.json)" EXAMPLE=x python3 prepare.py` must pass. Do NOT build locally anymore (the sandbox only has the weak Piper voice).
5. Render happens on GitHub with the neural voice (Brian Multilingual, set in build.py): commit and `git push origin main` ONLY the new `requests/<name>.json` (end the commit message with the attribution lines). Workflow `render-on-push` renders (~5-6 min) and commits `videos/<same name>.mp4`. Poll every 30 s (max 15 min): `curl -sfI https://raw.githubusercontent.com/danielnet-il/starnet-video/main/videos/<name>.mp4` until 200, then `git pull`. If the video never appears, check `gh run list -R danielnet-il/starnet-video -L 3`, report, and stop (no publish). Check duration 40-75 s with ffprobe.
6. Hand to Team 7 through a temporary Make relay (team 3182763; Make MCP tools):
   - `scenarios_create` with `scheduling {"type":"on-demand"}` and this blueprint (build the `data` string with `json.dumps` of `{"video_url":RAW_URL,"viral_title":title,"caption":caption,"hashtags":hashtags}`, then embed it as a JSON string):
```json
{"name":"TEMP relay: publish","flow":[{"id":1,"module":"http:ActionSendData","version":3,"parameters":{"handleErrors":false,"useNewZLibDeCompress":true},"mapper":{"url":"https://hook.eu1.make.com/18ce45i5wqaow7sm5u7fuytpj1ehvui4","serializeUrl":false,"method":"post","headers":[],"qs":[],"bodyType":"raw","contentType":"application/json","data":"<json string>","parseResponse":false,"timeout":30,"shareCookies":false,"rejectUnauthorized":true,"followRedirect":true,"useQuerystring":false,"gzip":true,"useMtls":false,"followAllRedirects":false}}],"metadata":{"version":1,"scenario":{"roundtrips":1,"maxErrors":3,"autoCommit":true,"autoCommitTriggerLast":true,"sequential":false,"confidential":false,"dataloss":false,"dlq":false,"freshVariables":false},"designer":{"orphans":[]},"zone":"eu1.make.com"}}
```
   - If `scenarios_create` fails validation, `scenarios_update` it with the same blueprint (the numeric `timeout` and `serializeUrl:false` matter), then `scenarios_activate`, then `scenarios_run` ONCE (status 1 = relay posted).
   - Check Team 7: `executions_list` scenarioId 7997171, newest entry should become `SUCCESS` (about 5 operations since the Telegram video copy was removed 2026-12-07) within about a minute. If it ERRORs, do not retry the publish; report it.
   - ALWAYS (even on failure): `scenarios_deactivate` then `scenarios_delete` the relay.
7. Final message (Hebrew): the title, the topic, Team 7 result, the raw URL. If the org is paused (`organizations_get` 9290516 isPaused true) say so and stop; do not spend.

## Performance tracking and style pivot (authorised by Daniel, 2026-11-18: "if after a while it does not work, create a new style you think will succeed, whatever it is, and upload")

1. First run of each day (Asia/Jerusalem): read Make datastore 230376 record `stats_prev` (format `subscribers|totalViews|telegramMembers`), `videoCount` is not stored, so count files in `videos/`. Append one line to `STATS.csv` (`date,subscribers,views,videos_in_repo`) if today's date is not there yet; commit with the request push.
2. Review every 7 days (Sundays) using STATS.csv: views gained per video and subscriber growth over the last 14 days. If, over 14+ days of autopilot at >=4 videos/day, subscribers gained < 5 AND views gained per video < 5, the current style is failing: PIVOT.
3. SUSPENDED since 2026-12-26: do not pivot on your own, see EXPERIMENT.md section 4 (Leo approves every change of style or direction). Old text, for reference only: PIVOT = invent a new style yourself, without asking (no spending, LEGAL.md still applies): a fresh format such as a hook-first 20-30 s "myth vs fact" or "1 number that shocks" series with a bolder opening line in the first second, shorter narration, different topic mix (trending questions beginners search for), new title pattern (question/number/warning). Add any new scene icons to engine.html if needed. Record the new style and the date in `STYLE.md` (what changed and why), then continue with it for the next 14 days before judging again. Never delete past videos or touch other channels/scenarios.
4. Mention any pivot in the 3-line Hebrew report.

## Standing mandate to adapt (Daniel, 2026-11-23: "if something is not working, change it")
- If something does not work (a run fails, a render breaks, a format gets no views), diagnose it and FIX it in this repo (engine, prepare.py, build.py, workflows, these rules) and keep going, then mention the change in the report and in STYLE.md.
- You may change on your own: topics, and fixes to things that break. Since 2026-12-26 style, visuals, hook rules, format, length and frequency change only through EXPERIMENT.md with Leo's approval.
- You may NOT change without Daniel: anything that costs money, credentials/tokens/keys, creating accounts, legal items in LEGAL.md (only make them stricter), other Make scenarios or Team 7 itself.

## Shared status (Daniel's STARNET app reads this)
At the end of every run (files live in the PRIVATE repo `/home/claude/starnet-private`, not here): update `status/agents.json` (`updated`, state of anything you changed), set matching items in `status/tasks.json` (status + `by`), and append ONE line to `status/log.md`. Only these three files; no secrets in them. Commit and push in the private repo (`git push origin main`).

## Weekly performance report (Sundays, first run; Daniel approved 2026-12-06)
1. With the Make MCP read datastore 230376 records `yt_videos` and `tt_raw` (`data-store-records_list`; the output is big and gets saved to a file: extract each record's `value` with python; `yt_videos` value is JSON, `tt_raw` is text) and save them as /tmp/yt.json and /tmp/tt.txt.
2. `python3 -I trends/perf.py /tmp/yt.json /tmp/tt.txt /home/claude/starnet-private/PERFORMANCE.md`; commit and push it in the private repo. SCOUT and VERIFIER read it first (it is advice, not a hard rule; below 15 matched videos it is only an indication).
3. If the data is older than 7 days (the collectors 8209583 / 8662188 are inactive), say so in the report and do NOT activate them (costs Make credits, needs Daniel).
