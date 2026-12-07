# Swim Session Generator: methodology

Swim sessions as paces per 100 m from a critical swim speed (CSS), with a CSS test calculator. Added 2026-12-07. Built to the author's brief (a swimming workouts page in the cross-training section, with a swim option in Cross-Training TSS); modelled on the Rowing Session Generator.

## What is standard and what is a choice

| Item | Status |
|---|---|
| CSS = (400 m distance − 200 m distance) / (400 m time − 200 m time), so pace per 100 m = (T400 − T200) / 2 | Standard critical speed method, as described in the TrainingPeaks article "Calculating Swimming TSS Score" (distance difference divided by time difference of a longer and a shorter test swim) |
| CSS is close to a 60-minute test pace | TrainingPeaks' statement in the same article; used for the checks in Cross-Training TSS |
| TSS = hours x (CSS pace / session pace)^3 x 100, per block at the middle of its pace range | TrainingPeaks suggests cubing the swim intensity factor, because swim stress rises faster with speed than running stress. Other tools use the square. I have not checked the cube against swim data |
| Rests score zero TSS but count in the total time | My choice |
| Offsets from CSS in seconds per 100 m: CSS sets 0 to +1 (100 and 200 m reps), +1 to +3 (400 m); steady aerobic +6 to +9; easy aerobic +10 to +14; descending -1 to +8 (reps at about +8, +5, +2, -1, scored at the middle of the range); pyramids +3 to +5; fast 50s -3 to -1, fast 100s -2 to 0 | My choice, placeholders; not from a specific programme and not checked against a source |
| Set sizes: CSS sets 10 x 100, 5 x 200, 3 x 400; steady 800, 1500, 2000 m; easy 8 x 200, 6 x 300; descending 4 x (4 x 100); pyramids 50-100-200-300-200-100-50 and 100-200-300-400-300-200-100; fast 16 x 50, 8 x 100 | My selection of common swim sets (general coaching staples) |
| Rests: CSS sets 10 s (100 m), 15 s (200 m), 30 s (400 m); easy aerobic 20 s; descending 15 s between reps and 60 s between rounds; pyramids 15 s (first) and 20 s (second); fast 50s 20 s, fast 100s 30 s | My placeholders |
| Warm-up default 400 m at CSS +12 to +16 s, cool-down default 200 m at CSS +18 to +22 s | My choice; both can be changed |
| Counted towards CTL: 80% of TSS | Placeholder for all non-running activities, as in Cross-Training TSS. Copeland gives a figure only for cycling |

CSS must be 0:55 to 3:00 per 100 m. The CSS test calculator wants a 400 m time of 3:30 to 12:00 and a 200 m time of 1:40 to 6:00, and rejects a 400 m time that is not more than twice the 200 m time. The test protocol on the page (warm-up, 400 m, 5 to 10 minutes recovery, 200 m, 35 to 40 minutes in total) is the common 400/200 form; the recovery length varies between coaches and is my choice. Pool length, turns, stroke type and open-water conditions are not modelled. The CSS and the inputs are saved in this browser only (key `ssg`).
