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
| Triathlon tab: each leg is predicted from that sport's own result, with no conversion between sports; swim uses the swim power law, run the Riegel race model (K 1.06) from the 5k, bike the power-speed equation | My choice, consistent with the Thresholds tab. Distances are sprint 750 m / 20 km / 5 km, Olympic 1.5 km / 40 km / 10 km, 70.3 1.9 km / 90 km / 21.1 km |
| Triathlon bike power as a share of FTP, normalised power: sprint 93%, Olympic 88%, 70.3 78% (band for the fast and slow totals: 88 to 98, 85 to 95, 72 to 85) | Coaching guidance, not measured data. TrainingPeaks gives 88 to 98% (sprint) and 85 to 95% (Olympic) at trainingpeaks.com/blog/how-to-pace-a-long-course-triathlon-tactics-for-swim-bike-and-run; its 70.3 and Ironman rows (72 to 85, 60 to 75) I saw only as quoted by third-party pages. Other TrainingPeaks posts give 78 to 85% for amateur 70.3 legs. Roadman gives 85 to 95, 80 to 90, 75 to 82 and 70 to 76 for sprint to Ironman. The single values are my picks near the middle of the overlap. None of these pages cites a dataset of race power files. The page applies them to flat-course average power with no variability adjustment |
| FTP = 95% of the 20 minute power | As on the Thresholds tab |
| Bike speed from power: P x 0.98 = 0.5 x 1.2 x CdA x v^3 + Crr x mass x 9.81 x v, flat, no wind, solved by bisection. Defaults CdA 0.30 m^2, Crr 0.004, bike and kit 9 kg | The equation is the standard power-speed model. The 2% drivetrain loss, air density 1.2 and the defaults are my choices. Quoted CdA is 0.20 to 0.25 for a well-fitted aero position and about 0.28 for a typical triathlete (roadmancycling.com, bestbikesplit.com); quoted Crr is 0.003 to 0.005 on smooth road (enduranceblurb.com). Those pages are retailer or coaching sites, not measurements I could check. The fast and slow totals move CdA by 0.02 and the slow total adds 0.0005 to Crr (my choices) |
| Run slowdown off the bike, default 6%; the slow total uses at least 11% and the fast total 0% | Two studies, both single sessions with self-paced runs: Tew 2005 (J Sports Sci Med 4:342-353; 8 recreational male triathletes, 65 minutes at 70% of maximal power then a 10 km treadmill run; 44:45 isolated against 49:32 after cycling, 10.7% slower by my calculation) and Effects of Cycling on Subsequent Running, Sports 2019 (doi 10.3390/sports7050115; a 12 minute maximal run was 195 m shorter, about 5.8% of 3,345 m by my calculation; not read in full). The 6% default is my pick near the lower result. I found no source that scales it with race distance |
| Open water vs pool swim, default 0%, from -15% to +15% speed. Swim time = pool-model time / (1 + effect / 100) | One signed input for everything that separates a race swim from a fresh pool swim, because the swim law is fitted to your pool swims. Positive is faster: a systematic review reports 3.2 to 12.9% faster swimming with a full-body wetsuit over 25 to 1500 m (researchgate.net/publication/366216769, not read in full), and a 1500 m study reported a 5.4% gain at triathlon pace. Negative is slower: open water without a wetsuit (sighting, no push-offs, chop) and holding back so the bike and run are still possible. I found no source for either size, so the page applies none until you set a value. The two directions offset, so a value near 0 to +5% is plausible with a wetsuit and a negative value without one; these numbers are my suggestion only |
| Transitions: one T1 and one T2 for all three races, defaults T1 3:00 and T2 1:30, both editable | The defaults are my guess for a fast age-grouper; I found no sourced figure for that. The moves are the same in every race, so the page uses one pair of inputs. Reference points: medians over 1,144,555 IRONMAN 70.3 finishers are T1 5:46 and T2 4:14 (Sci 2026, 8(9), 265, doi 10.3390/sci8090265; all athlete records, mostly recreational, large transition areas, read through a fetch summary); elite men at world championships and Olympics average 0:42 T1 and 0:28 T2 (PMC3661898, 537 athletes, 2000 to 2008), a lower bound. Times also depend on transition area size and distance to the exits |

## Worked checks

These match the calculator's output.

- Bike, 237 W for 20 minutes: FTP 225 W (237 x 0.95), 30 minute power 233 W (237 x 1.5^(-0.0467)), 5 minute power 253 W.
- Bike, 320 W for 5 minutes and 237 W for 20 minutes: CP = (237 x 1200 - 320 x 300) / 900 = 209 W, W' = (320 - 209) x 300 = 33.2 kJ.
- Rowing, 2k in 7:46.5 (split 1:56.6): 5k split 2:03.2 (+6.6 s), 10k 2:08.2 (+11.6), half marathon 2:13.6 (+17), marathon 2:18.6 (+22), 500 m 1:46.6 (-10). A 2:00.0 split is 202.5 W, which matches Concept2's published figure.
- Swim, 400 m in 7:51 and 200 m in 3:47: k = ln(471 / 227) / ln 2 = 1.053, so pace slows 3.7% per doubling of distance. 750 m in 15:13, 1500 m in 31:35, 30 minutes covers 1,429 m (2:06 per 100 m), 60 minutes covers 2,760 m (2:10 per 100 m). The same law gives 100 m in 1:49, 50 m in 0:53 and 25 m in 0:25, shown with an asterisk as extrapolations.
- Run, 5k in 18:52: threshold 4:03 per km, 30 minute pace 3:52 per km over 7.7 km.
- Triathlon, 5k 18:39, 20 minute power 236 W (FTP 224 W), 77 kg, swims 7:51 and 3:47, defaults otherwise: sprint 1:11:53 (swim 15:13, bike 33:54 at 209 W and 35.4 km/h, run 19:46), Olympic 2:25:00, 70.3 5:04:25 (swim 40:30*, bike 2:42:59, run 1:30:56). Fast and slow totals: sprint 1:09:24 to 1:14:30, Olympic 2:19:17 to 2:29:51, 70.3 4:50:43 to 5:18:41.

## Limits

- The curve shapes are population averages or conventions, not fits to you. A second effort on the bike fits your own curve, and two swims fit your own exponent; rowing and running have no such step.
- Bike power is average power; variable power in a real ride is not modelled.
- Rowing is Concept2 ergometer only. Paul's law is weakest at the shortest and longest distances.
- The swim exponent comes from two swims only and has not been tested against other distances, so retest and refit when you have new swims. Swim times are for a pool without a wetsuit, with the turns that your two swims already contain. The per-length time is the pace times the length.
- Entries are saved in this browser only (key `xtc`).

## Triathlon tab: every factor in one place

| Factor | Default | Range allowed | Source status |
|---|---|---|---|
| Bike power, share of FTP (NP) | Sprint 93%, Olympic 88%, 70.3 78% | Fixed in the page; fast and slow totals use 88 to 98, 85 to 95 and 72 to 85 | Coaching guidance (TrainingPeaks, Roadman); defaults are my picks near the middle of the overlap |
| FTP | 95% of the 20 minute power | Fixed | Standard convention, as on the Thresholds tab |
| Rider mass | Entered | 30 to 200 kg | Input |
| Bike and kit mass | 9 kg | 5 to 30 kg | My assumption |
| CdA | 0.30 m^2 | 0.15 to 0.60; fast total uses 0.02 lower, slow total 0.02 higher | Quoted ranges only (retailer and coaching pages); default is my pick |
| Crr | 0.004 | 0.002 to 0.012; slow total adds 0.0005 | Quoted ranges only; default is my pick |
| Drivetrain loss | 2% | Fixed | My assumption |
| Air density | 1.2 kg/m^3 | Fixed | My assumption; course is flat with no wind |
| Run model | Riegel K 1.06 from the 5k | Fixed | As on the other pages |
| Run slowdown off the bike | 6% on every distance | 0 to 20%; fast total uses 0%, slow total at least 11% | Two single-session studies (5.8% and 10.7%); the default is my pick; no source scales it with distance |
| Open water vs pool swim | 0% | -15 to +15% | Wetsuit gain has published ranges; open water and pacing effects have no source |
| Swim model | Power law from the 400 m and 200 m swims; marked * past 30 minutes | Exponent 1.00 to 1.25 | My choice, described above |
| Transitions | T1 3:00, T2 1:30 for every race | 0:00 to 20:00 each | My guess; reference points are the 70.3 medians (5:46, 4:14) and elite averages (0:42, 0:28) |
| Fast and slow totals | Combine the ends of the power band, CdA, Crr and run slowdown | | My construction; the ends are not a statistical interval |
