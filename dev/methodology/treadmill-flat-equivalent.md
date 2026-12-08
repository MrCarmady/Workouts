# Treadmill Flat Equivalent: methodology

Takes a treadmill belt speed and incline and returns the flat-ground pace with the same estimated oxygen cost. The calculation is one multiplication, so the page is mainly a unit converter.

## What is standard and what is a choice

| Item | Status |
|---|---|
| ACSM running equation | Published |
| Flat equivalent from setting the oxygen costs equal | Derived here from the equation |
| Larger vertical coefficient above 6% incline (0.9 rising to 1.1 at 15%) | Chosen here, fitted by hand to two of the author's observations (2026-12-08) |
| No wind or treadmill offset | Chosen here |
| Display error default of 1.7% | One measurement, my treadmill against a Stryd footpod |
| Input limits (5 to 25km/h, 0 to 20% incline) | Chosen here, not taken from ACSM |

## The equation

The ACSM running equation estimates oxygen cost from speed and grade. `S` is speed in m/min and `G` is grade as a fraction (0.06 for 6%):

```
VO2 = 0.2 * S + 0.9 * S * G + 3.5      (ml/kg/min)
```

On the flat (`G = 0`), the cost of running at speed `S_flat` is `0.2 * S_flat + 3.5`. Setting the two costs equal and solving for `S_flat`:

```
0.2 * S_flat = 0.2 * S + 0.9 * S * G
S_flat = S * (1 + 4.5 * G)
```

So each 1% of incline adds 4.5% to the flat-equivalent speed, independent of speed. In pace terms:

```
flat pace = belt pace / (1 + 4.5 * G)
```

## Larger incline term above 6% (P, 2026-12-08)

The page raises the ACSM vertical coefficient from 0.9 to 1.1 between 6% and 15% incline, linearly, and holds it at 1.1 above 15%. Below 6% the result is the ACSM equation unchanged. The factor is:

```
k(G) = 0.9 + 0.2 * clamp((G - 0.06) / 0.09, 0, 1)
flat speed = belt speed * (1 + 5 * k(G) * G)
```

At or below 6% this is `1 + 4.5 * G`. At 15% it is `1 + 5.5 * G`.

Why:

- P could hold 4:19/km on the flat with no trouble, but found 8.3km/h at 15%, which the ACSM equation scores as 4:19/km, a hard effort.
- Minetti et al. (2002) cost of running on slopes, as a polynomial in gradient, gives 2.06 times the flat cost at 15%. The ACSM equation gives 1.675 times. This comparison was calculated by the author and is not taken from a table in the paper.
- A flat coefficient of 1.1 at all inclines was tried first and rejected. P ran 3 x 10 min at 6% (belt 11.2 to 11.6km/h, 5:19, 5:15 and 5:11/km, HR 163, 168 and 172 against an LTHR of about 184) and found it comfortable. The ACSM equation scores those reps as 4:11, 4:08 and 4:05/km flat, slower than his 4:03 threshold. A flat 1.1 would score them as 4:00, 3:57 and 3:54, faster than threshold.
- The 6% knee and the 1.1 value at 15% are the author's choice to fit those two observations. They are not published values, and one session and one impression do not validate them. The Minetti comparison suggests a larger correction at 6 to 8% than this ramp applies; P's 6% session did not support that.
- Above 15% the coefficient is held, not extrapolated, which errs on the easy side.

Effect on the flat equivalent (belt speed unchanged), from the same calculation:

| Setting | ACSM | Ramped |
|---|---|---|
| 12km/h at 4% | 4:14 | 4:14 |
| 11km/h at 6% | 4:18 | 4:18 |
| 10km/h at 8.5% | 4:20 | 4:16 |
| 10km/h at 10% | 4:08 | 4:01 |
| 9km/h at 12% | 4:20 | 4:07 |
| 8.3km/h at 15% | 4:19 | 3:58 |

For a given flat target the belt speed is lower than under ACSM by 1.7% at 8.5%, 3.0% at 10%, 4.9% at 12% and 8.2% at 15%.

The walking equation is unchanged.

## Conversions

- Speed in mph is converted to km/h by multiplying by 1.609344.
- Pace in seconds per km is `3600 / speed in km/h`.
- Pace per mile is the per-km pace multiplied by 1.609344.

## Worked example: 10.9km/h at 6%

- Factor: 1 + 4.5 × 0.06 = 1.27.
- Flat speed: 10.9 × 1.27 = 13.84km/h.
- Flat pace: 3600 / 13.84 = 260s/km, which is 4:20/km or about 6:59/mile.
- The belt pace is 3600 / 10.9 = 330s/km, or 5:30/km.

To go the other way, use `belt pace = flat pace × (1 + 4.5 × G)`. For a 4:20/km flat equivalent at 6%, the belt pace is 260 × 1.27 = 330s/km, or 5:30/km. This matches the example above.

## Input limits

The page shows an error and no result when:

- belt speed is outside 5 to 25km/h (3.1 to 15.5 mph), or
- incline is outside 0 to 20%.

These bounds are a sanity check I chose. They are not limits stated by ACSM.

## Choices and limits

- **Wind and treadmill effect:** the equation has no term for air resistance. Some treadmill conversion tables add an offset because treadmill running at 0% is easier than the same pace outdoors. This page does not. The choice is to err on the easy side, which is safer for sub-threshold work.
- **Display error:** the page has a "Display reads fast by (%)" input, default 1.7. That figure is one measurement of my treadmill against a Stryd footpod, not a general value. True belt speed = displayed speed / (1 + error). The flat equivalent uses the true speed. Set it to 0 if your display is accurate. The value is stored in the browser and shared with the Sub-Threshold Session Generator when both pages are on the same site.
- **Incline:** the displayed incline is assumed to be accurate.
- **Steady state:** the equation is for steady-state running. It says nothing about fatigue, heat or the mental load of treadmill running.
- **Accuracy:** this is an estimate for training, not a lab measurement.

## How it compares with other approaches

These comparisons come from calculations I ran over belt speeds of about 5 to 12 mph and inclines of 1 to 10%.

- **Hillrunner treadmill table (hillrunner.com):** an empirical lookup table. Its author says it is built from 1980s and 1990s studies, is not based on a formula, and has thin data at fast speeds and steep inclines. Across 671 cells it was slower than this equation in about 97% of them, by about 24s/mile on average. The gap is roughly constant at about 4% on the flat, and it widens with speed and incline.
- **Mental-maths heuristic (1m of climb per km is worth 1s/km, so 10s/km per 1% of incline):**
  - At 11 to 13km/h and up to about 6% it stays within about 10s/km of this equation, always slower.
  - At slower belt speeds it understates the incline credit by more. The gap reaches about 63s/mile at 5 mph and 10%.
  - At faster speeds and steeper inclines the sign flips and it overstates the credit, for example by 16s/km at 14km/h and 9%.
  - It has no published source. Check results against the equation.

## Hold the flat-equivalent pace

With the box ticked, you enter the flat pace you want. Changing the incline sets the belt speed, and changing the belt speed sets the incline:

```
true belt speed = flat speed / f(grade)
display speed   = true belt speed * (1 + display error)
```

Here `f(grade)` is `1 + 5 * k(G) * G` for running (see the section on the larger incline term) and `0.5 + 9 * G` for walking. The page inverts it for the incline when you edit the belt speed.

Speeds are rounded to 0.1 and inclines to 0.1, so the flat pace shown in the result can differ from the target by a second or two. A belt speed faster than the flat pace, or one needing more than 20% incline, is refused.

## Walking mode and TSS (2026-10-19)

An Activity switch (Running or Walking). Walking uses the ACSM walking equation:

```
VO2 = 0.1 * S + 1.8 * S * G + 3.5      (S in m/min, G as a fraction)
S_flat = S * (0.5 + 9 * G)             (flat-run speed with the same oxygen cost)
```

Worked example: 3 mph (80.5 m/min) at 12% is 28.9 ml/kg/min, equal to running 127 m/min on the flat, which is 7:52/km.

- Speed limits for walking are 2 to 8 km/h (a choice). ACSM states the walking equation for about 3 to 6 km/h; the page warns above 6.4 km/h.
- Handrail holding lowers the real cost and is not modelled.
- The incline limit stays 0 to 20% (a choice, not ACSM's).
- Optional TSS: duration in minutes (1 to 600) and a threshold pace. Blank threshold uses the race result saved by the other pages (race(16), same formula as the Run TSS Calculator). TSS = hours x (threshold pace / flat-equivalent pace)^2 x 100.
- TSS here is an aerobic-load score at the flat-equivalent pace. It does not capture the muscle damage or impact of walking or running.
- Example (author's question): 12/3/30 (12%, 3 mph, 30 min) scores about 13 TSS at a 4:01/km threshold. A 30-minute easy jog at 5:46/km scores about 24.
