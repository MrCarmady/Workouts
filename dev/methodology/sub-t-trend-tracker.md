# Sub-Threshold Trend Tracker: methodology

Logs classic sub-threshold sessions and turns each into an implied threshold pace. It is a prototype. Every numeric choice below is marked.

| Item | Status |
|---|---|
| Rep length to race-pace table (3 min race(14–16) … 20 min race(40–42.195)) | Same as the Sub-Threshold Session Generator, run backwards |
| Race model (Riegel 1.06) with the short-race adjustment and the marathon slow-down at the 70-mile value (2.10 times the half marathon). Same as the Sub-Threshold Session Generator with its weekly distance left blank, so the table runs backwards consistently. Weekly distance is not an input | Author's judgement |
| Threshold = race(16) | Author's definition |
| Sessions ending above RPE 7 are excluded, with the reason shown in the table (changed 2026-11-04; before, the page only asked the user to log RPE 7 or lower and counted every session). Sessions ending below RPE 6 are excluded as too easy for sub-threshold work (added 2026-12-01). RPE is otherwise logged for reference and does not change the result. Rep length is not a filter: any rep length run at RPE 6 or 7 counts | Author's limits |
| Excluded if peak HR (last minute or two of the last rep) is above 90% of max | Author's limit |
| Excluded if whole-session average HR (warm-up and cool-down included) is above 82% of max | Author said about 81–82%; 82 is my placeholder |
| Implied threshold range: fast to slow end of the table for that rep length | Follows from the table |
| Estimate = recency-weighted average of the counted sessions within the past 6 weeks (42 days); a session's weight halves every 14 days (changed 2026-12-01; before, the median of the last 6 counted sessions in that window). With fewer than 3 in that window it uses the last 6 counted sessions regardless of age, weighted the same way, and is marked stale | Window and minimum of 3 are my placeholders; 6 weeks is the author's; the 14-day half-life is my choice, not validated |
| Confidence from counted sessions in the last 6 weeks: <3 stale, 3–5 low, 6–9 moderate, 10+ good | My placeholders, not validated. Author to set n |
| Trend: straight-line fit to counted sessions within the past 12 weeks (84 days), shown from 4 sessions spanning 14 days, in s/km per 4 weeks. Older sessions stay in the table and chart, faded | 12 weeks is the author's; the rest is my choice |

Not corrected for: heat, hills, wind, fatigue, pacing errors. Data is stored in the browser only (key `stt`). "Clear all sessions" deletes every logged session after a second confirmation click; the backup text box can be copied first.

## Race results (added 2026-10-29)

| Item | Status |
|---|---|
| A race time (1500 m, mile, 3 km, 5 km, 10 km, half, marathon) is converted to a 5km pace by solving the same race model; races under 5km get the same short-race slowing. Threshold = race(16) at that 5km pace | Author's model, applied to a real result |
| Comparison: the recency-weighted average (same weights, counted from the race date) of the counted sessions in the 6 weeks up to the race date gives the sub-T threshold and a predicted race time. Gap = race minus predicted (positive = slower than predicted) | My construction; same window as the estimate |
| Races are shown as diamonds on the trend chart and do not change the estimate, the trend or the confidence | Author's decision: tighten the model against reality first |
| Races are stored with the sessions (key `stt`, field `races`) and included in the backup text. "Clear all sessions" does not delete races | My choice |

The race is assumed to be an all-out effort in normal conditions. Heat, hills, wind and tactics are not corrected for.

## Heat (2026-11-18)

Optional temperature and dew point (°C) per session. A pace run in heat is counted as faster by Copeland's Table 2.2 percentage (hot pace × (1 − percentage)) before the implied threshold is worked out; for distance reps the rep time is scaled the same way. The pace shown in the table is the pace actually run, with the percentage beneath it. Sessions logged without conditions are not adjusted. The rule is the shared `heatPct` function: the larger of the temperature band and the dew point band (1, 2 or 4%); above 28°C stays at 4%; dew point above temperature is rejected. Example: 4 × 10 min at 3:55 gives a threshold of 3:47 in cool weather and 3:38 at 27°C with a 19°C dew point. Not validated.

## Recency weighting (2026-12-01)

The estimate was the median of the last 6 counted sessions, while confidence counted every counted session in the 6 weeks, so with 13 sessions in the window only 6 fed the number. The cap of 6 was a placeholder. The estimate now weights every counted session in the window by recency (half-life 14 days).

A backtest on the author's 17 sessions and 3 races did not separate the methods. Predicting each session's implied threshold from the earlier sessions in the previous 6 weeks (14 predictions), the average miss was 5.3 s/km for the last 6 (median), 5.2 for the median of all, 5.0 for the mean of all and 5.0 for the weighted average (half-life 14 days; 7 and 21 days gave 5.0 as well). The races (3) were too few to tell methods apart. The weighted average sits between the old estimate and the plain average of the window (4:06.7 against 4:05.2 and 4:08.5 on 1 Dec 2026). The half-life of 14 days is a placeholder.

## Lower RPE gate (2026-12-01)

Sessions logged below RPE 6 no longer count. In the author's data, three sessions at RPE 4 or 5 implied thresholds of 4:09 to 4:27/km, which the author judged clearly easier than threshold effort. On 1 Dec 2026 this removed those three of 13 sessions in the window and moved the implied 5km from 19:10 to 19:04. Races that were not all-out should be deleted from the race log, because the comparison assumes an all-out effort. The cutoff of 6 is the author's judgement, not validated.
