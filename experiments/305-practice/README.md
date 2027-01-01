# E305 | Does living alone strengthen what was practised?

Replaces the uncontrolled pilot in `early/`, which learned from sub-threshold jitter and diverged at high rates. Here only real firing teaches and incoming links always sum to 0.1.

## Protocol, committed before seeds 1701–1716

**Laws.** Delta moves incoming links towards whichever neighbours were just active (the E301 law). Habit multiplies each link by exp(rate × rise × recent neighbour activity) and renormalises, so an established link gains more from the same event. Both are supplied. Neither stores a sequence or knows whether activity came from outside or from itself.

**Schedule.** 0, 2, 8 or 24 passes along a random 24-site journey, 3000 units alone with learning on, then 8 passes of the reversed journey. Zero passes is the naive control.

**Measures.** `lean` is +1 when path sites listen only to the site before, -1 only to the site after. `longest` is the longest in-order replay of 24 with learning off. `sharpness` is the mean share of the strongest incoming link over the whole sheet (0.25 is uniform), which shows habits formed anywhere, lived or not.

**Predictions from pilot seeds 1601–1604.**
1. Habit: lean rises while alone after 2 and 8 passes at both rates, and longest after 2 passes at least doubles at rate 0.5.
2. Delta: lean falls while alone after 8 and 24 passes at both rates.
3. Naive habit media become sharp (above 0.45) with lean near zero. They invent habits nobody gave them.
4. Habit media that practised 8 or more times stay above 0.5 lean after the reversed practice. This is entrenchment and counts as a defect.

One held-out run, no changes to medium.py or habit.py. The world is the unit. Seeds 1701–1704 repeat at half the time step.
