# Marathon Build: methodology

A personal build page for the Enschede marathon on Sun 11 Apr 2027. It has three tabs. The plan data is fixed and typed in; nothing is calculated from inputs on the page.

## Bridge (1 to 27 Dec 2026)

Daily sessions from the start date to the start of week 1 (Mon 28 Dec). Sub-threshold sessions are three a week, never on consecutive days. It includes a Friel 30-minute test on 9 Dec and an optional all-out parkrun on 19 Dec. The ski week (21 to 27 Dec) is counted at 45 TSS a day, which is an estimate. TSS, CTL, ATL and TSB use the standard 42-day and 7-day time constants from a starting CTL of 39 and ATL of 28. Easy and long running is scored at 0.65 TSS per minute, from two intervals.icu long runs (load 80 for 2h01 at a grade-adjusted pace of 6:18/km, and 88 for 2h18 at 6:27/km, which is 0.66 and 0.64 per minute). Both loads match the whole run's average grade-adjusted pace against the threshold pace set in intervals.icu (3:58/km), scored as hours × (threshold pace ÷ pace)² × 100. Sub-threshold sessions with reps up to 12 minutes are modelled from one intervals.icu session, a 3x10 with a load of 53: a 10-minute warm-up at 64% of threshold, reps at 95 to 97%, 90-second recoveries at 41% and a 7-minute cool-down at 53%. Each type is scored as time at intensity squared, with rep intensity 0.96 for reps of 10 minutes or more, 0.97 for 6 to 8 minutes and 0.98 for 3 minutes, then multiplied by 0.93 so the 3x10 matches 53. The rep intensities and the 0.93 are assumptions; only the 3x10 is checked against a real load. Sessions with longer reps and marathon-pace work use the earlier estimate times 0.94 and are not verified.

## 15-week plan

The Copeland marathon add-on (original) next to the adapted plan. Reps are in minutes, converted as in the Marathon Plan Viewer (1000m = 3 min, 1600m = 6, 2000m = 8, 3000m = 10, 3200m = 12, 5000m = 16.5). Changed sessions and long runs are red. The adapted plan caps easy days, lengthens the long runs in steps of about 10%, adds the race calendar and starts sub-threshold sessions at about 30 minutes of reps. Weekly TSS, CTL and TSB are estimates that start from the CTL and ATL at the end of the bridge. Ramp is the change in CTL over the week (week 1 is measured from the CTL at the end of the bridge, and week 15's includes race day scored as 0 TSS). Below the tables, a chart shows daily CTL, ATL and form (CTL minus ATL) from 1 Dec to the morning of the marathon, with the form floor at -20 and the ideal at -10, using the same TSS values and the same 42-day and 7-day constants as the tables; the data is embedded in the page and refreshed whenever the plan changes. Short easy runs in weeks 2 to 5 are 45 minutes and week 1's are 50 minutes, with week 1's Thursday at 6x6 (2026-12-02), to carry the bridge's CTL ramp into the block. The Wednesday easy runs in weeks 6 to 9 (3, 10, 17 and 24 Feb) are also 45 minutes. Week 8 easy runs are 50 minutes, week 10's first three easy runs are 50 minutes, week 11 swaps 10x3 for 6x6 and its Friday easy run is 55 minutes, and week 14's Friday keeps Copeland's 60 minutes (2026-12-02).

## Marking sessions done

Clicking a session turns it green and clicking again clears it. Marks are saved in the browser's local storage, so they stay on one browser and device. Reset clears a tab.

## Fitness estimate

A 5k estimate triangulated from the Race Prediction Calculator (mile, 3k and 10k results), the Sub-Threshold Trend Tracker, the 5k PR and watch predictions (Garmin, Runalyze, Stryd). The central value excludes the Stryd outlier. Marathon figures are calculator outputs at 40 and 50 miles a week.
