# XT Calculator: methodology

Power, splits and times for other durations and distances from one or two results: bike power by duration, rowing by distance, swimming by distance, and each sport's threshold side by side. Added 2026-12-09. Built to the author's brief (a calculator in the style of VDOT for running and Paul's law for rowing, covering bike, rowing and swimming).

## What is standard and what is a choice

| Item | Status |
|---|---|
| Critical power model, power = CP + W' / time, fitted through two efforts: CP = (P2 t2 - P1 t1) / (t2 - t1), W' = (P1 - CP) t1 | Standard two-parameter model; reviewed in Eur J Appl Physiol 2021;122:301-316 ("Power profiling and the power-duration relationship in cycling: a narrative review") |
| FTP is the power sustainable for about 60 minutes | Standard definition; stated in PMC8136559 |
| FTP is 95% of the 20 minute power | Standard convention; used as the FTP estimate in Frontiers in Physiology 2021;11:613151 (PMC7862708) |
| One-effort bike curve: power = anchor power x (time / anchor time)^(-k), with k = ln(1 / 0.95) / ln 3 = 0.0467, so that 60 minutes is 95% of 20 minutes | My choice. The 95% convention fixes the curve between 20 and 60 minutes; I extend it to 5 to 60 minutes with one exponent. I found no published single-exponent curve. Individuals differ, and a rider with a large W' falls off faster |
| One-effort input must be 5 to 60 minutes; two-effort inputs 2 to 30 minutes, differing by at least a factor of two, with the shorter effort at higher power | My limits |
| Beyond 30 minutes the critical power curve is not trusted: the 40 and 60 minute rows are the lower of the critical power curve and the one-effort curve continued from the fitted 30 minute power | My choice. PMC8136559 says critical power can be held in a steady state for up to about 30 minutes, which is why I stop the model there |
| A fitted W' outside 5 to 40 kJ gets a warning | My limits. One published sample (PMC11381012, table 2) included W' values from 10.5 to 31.4 kJ |
| Rowing: split = reference split + 5 x log2(distance / reference distance) seconds per 500 m (Paul's law) | A rule of thumb with no peer-reviewed validation that I found. It comes from Paul Smith, who described it on the rec.sport.rowing newsgroup in February 2004 as "double the distance and add 5". The formula 5 x log2(distance / 2000) and the table of differences from the 2k split (500 m -10 s, 5k +6.6, 6k +7.9, 10k +11.6, half marathon +17, marathon +22) are quoted on the Concept2 forum. The page lets you change the 5 (2 to 8 seconds) |
| Rowing watts = 2.80 / (split in seconds per metre)^3 | Concept2's published pace-to-watts formula, as on the Rowing Session Generator |
| Rowing 30 and 60 minute rows: the distance at which the law's time equals 30 or 60 minutes, found by bisection | My calculation from the law above |
| Swim: a power law through your two swims, time = shorter time x (distance / shorter distance)^k, with k = ln(longer time / shorter time) / ln(longer distance / shorter distance) | My choice, the same form as the Riegel race model on the run pages, with the exponent fitted to your two swims. I found no published swim exponent, so k comes only from your data. A critical swim speed model was tried first (Wakayoshi et al., Int J Sports Med 1992;13:367-371) and replaced: it has no fade, so it predicted 60 minutes at critical speed and 25 m and 50 m times that were too quick for the author's level |
| Swim 30 minute row: distance = shorter distance x (1800 / shorter time)^(1 / k) | The same law, rearranged |
| Swim rows are 25, 50, 100, 200, 400, 750, 1000, 1500 and 1900 m. Rows marked * are over 30 minutes or shorter than your shorter swim, and are extrapolated from your two swims | My choice, with the same 30 minute limit as the bike. The 25, 50 and 100 m rows were added at the author's request; I have no source for the law below the 200 m swim, and the start, push-off and turns dominate a 25 m or 50 m swim. The law does not model open-water conditions or wetsuits |
| Swim limits: each swim 0:55 to 3:00 per 100 m; k from 1.00 to 1.25 | My sanity limits. k below 1 means the longer swim is quicker per metre; the 1.25 upper limit is my choice |
| Run threshold pace = 16 km race pace from the race model (Riegel exponent 1.06 on the 5k-equivalent) | As on the Run TSS Calculator |
| Run 30 minute effort: the distance covered in 30 minutes from the same Riegel model, D = 5 x (360 / 5k pace in s per km)^(1 / 1.06) km | My calculation from the race model |
| Thresholds tab: bike threshold is 95% of the 20 minute power; rowing threshold is the 2k split plus 15 s (Paul's law at 16 km); swim threshold is the 60 minute pace from the swim power law, so it is slower than the CSS on the Swim Session Generator | As on the Cross-Training TSS and session generator pages |
| Thresholds tab: nothing is converted from one sport to another | My choice. I found no source for converting a result in one sport into a threshold in another, so each row comes only from that sport's own input |
| The 30 minute column is a target for a 30 minute test such as the Friel LTHR test | My use: the 30 minute row of each sport's own model |

## Worked checks

These match the calculator's output.

- Bike, 237 W for 20 minutes: FTP 225 W (237 x 0.95), 30 minute power 233 W (237 x 1.5^(-0.0467)), 5 minute power 253 W.
- Bike, 320 W for 5 minutes and 237 W for 20 minutes: CP = (237 x 1200 - 320 x 300) / 900 = 209 W, W' = (320 - 209) x 300 = 33.2 kJ.
- Rowing, 2k in 7:46.5 (split 1:56.6): 5k split 2:03.2 (+6.6 s), 10k 2:08.2 (+11.6), half marathon 2:13.6 (+17), marathon 2:18.6 (+22), 500 m 1:46.6 (-10). A 2:00.0 split is 202.5 W, which matches Concept2's published figure.
- Swim, 400 m in 7:51 and 200 m in 3:47: k = ln(471 / 227) / ln 2 = 1.053, so pace slows 3.7% per doubling of distance. 750 m in 15:13, 1500 m in 31:35, 30 minutes covers 1,429 m (2:06 per 100 m), 60 minutes covers 2,760 m (2:10 per 100 m). The same law gives 100 m in 1:49, 50 m in 0:53 and 25 m in 0:25, shown with an asterisk as extrapolations.
- Run, 5k in 18:52: threshold 4:03 per km, 30 minute pace 3:52 per km over 7.7 km.

## Limits

- The curve shapes are population averages or conventions, not fits to you. A second effort on the bike fits your own curve, and two swims fit your own exponent; rowing and running have no such step.
- Bike power is average power; variable power in a real ride is not modelled.
- Rowing is Concept2 ergometer only. Paul's law is weakest at the shortest and longest distances.
- The swim exponent comes from two swims only and has not been tested against other distances, so retest and refit when you have new swims. Swim times are for a pool without a wetsuit, with the turns that your two swims already contain. The per-length time is the pace times the length.
- Entries are saved in this browser only (key `xtc`).
