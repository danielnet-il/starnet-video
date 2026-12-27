# EXPERIMENT: openings trial + direction review (both channels)

Approved by Leo on 2026-12-26. While this file says ACTIVE it wins over any other rule in this repo about scene 1, hook type, or pivots.
STATUS: ACTIVE, 2026-12-27 to 2027-01-09.

## 1. Which opening to write today (date in Asia/Jerusalem, same for both channels)
| variant | dates |
|---|---|
| `new` | Dec 27, 29, 31, Jan 2, 4, 6, 8 |
| `current` | Dec 28, 30, Jan 1, 3, 5, 7, 9 |

After Jan 9 write `current` until the review below records a decision here.
Only scene 1 and the first sentence of scene 2 differ between variants. Voice, speed, colours, length, topic selection, title and caption rules stay the same.

### `current`
Write scene 1 exactly as before this trial: the claim or the number itself (AUTOPILOT.md / AUTOPILOT_MONEY.md / STYLE.md).

### `new`
Scene 1 shows a contradiction or a question that needs an answer. The FIRST sentence of scene 2 resolves it.
- Do not give the answer or the final total in scene 1. The video's one big number may come in scene 2; a small everyday number in scene 1 is fine.
- Speak to the viewer ("you", "your") where it fits. Never start with "Example:".
- Must fit the screen: at most 4 lines of 13 characters (words are not split), at most 12 spoken words. Narration of scene 1 = the same words as on screen, in the same order. If an assumption is needed, put it in `sub`.
- The tease must be true and be resolved in the video. No price predictions, no buy/sell advice, no get-rich promise. Companies: only confirmed facts.

Real Cost models (scene 1 -> first sentence of scene 2):
- YOUR $6 COFFEE IS NOT $6 -> Five days a week, it is fifteen hundred sixty dollars a year.
- YOU PAID $50. DEBT FELL $13 -> On two thousand dollars at twenty two percent, about thirty seven was interest.
- THE $5 FEE YOU STOPPED NOTICING -> Three orders a week makes it seven hundred eighty dollars a year.
- THIS GYM VISIT COST $25. WHY? -> You pay fifty dollars a month, and you went twice.
- YOU SAVED $0. YOU SPENT $40 -> The jacket was never on your list.
- 3 APPS YOU FORGOT STILL BILL YOU -> At twelve dollars a month each, that is four hundred thirty two dollars a year.

NaTsU models:
- WORDS ALREADY FILLED IN? STOP -> Whoever wrote that recovery phrase can empty the wallet.
- COINBASE WAS EXPLOITED. WHOSE MONEY? -> Company cash, not customer funds, Coinbase says.
- $900M LEFT. NO CLEAR REASON -> It left U S bitcoin E T Fs in one week, on net.
- 6 OUT OF 100. IS THAT BAD? -> It is the crypto fear index, and six means extreme fear.
- SENT. BUT IT NEVER ARRIVED -> The address was right. The network was wrong.
- WHY DID YOU PAY MORE THAN THE PRICE? -> It is called slippage.

These are models. Do not reuse them word for word on a new topic, and keep the no-repeat rules.

## 2. Log it
In trends/LOG.csv fill the last column `variant` with `new` or `current` for every video made during the trial.

## 3. Measuring
`python3 -I trends/trial.py <dir with tt_raw.txt and tt_raw_natsu.txt>` (values of the same-named records in Make datastore 230376, collected on Sundays). Main measure: share of TikTok viewers still watching at second 3. Only videos at least 48 hours old at collection, with at least 50 views, count. Videos under 50 views are listed as left out and must be mentioned in the report.
- `new` is ahead by 6 points or more: `new` becomes the rule.
- ahead by less than 6: extend the trial 14 days.
- not ahead: back to `current`.

## 4. Direction review: is this TYPE of video working at all?
Checked after the trial (first decision 2027-01-10), then after every further 14 days, for each channel separately, on that period's videos with at least 10 measured.
NOT WORKING = the better variant is under 30% at second 3 AND the median is under 500 TikTok views per video. (Before the trial: Real Cost 22% and a median of 240, 11 videos; NaTsU 17% and a median of 210, 6 videos.)
If NOT WORKING, prepare a new direction that may change everything: topic, format, look, language, audience, platform.
**Nothing switches by itself.** The review prepares up to 3 directions with samples and one recommendation, and Leo chooses. Until Leo chooses, publishing continues unchanged. This replaces every older "pivot without asking" permission in this repo.
An approved direction is written here as a new 14-day trial and judged by the same rules.

## Decisions
(none yet)
