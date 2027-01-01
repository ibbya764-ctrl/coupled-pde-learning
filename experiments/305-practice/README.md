# E305 | Practice, habit and release (pilot only)

**Status.** Exploratory. Three worlds (seeds 1601–1603), no naive, scrambled or swapped controls, no fixed predictions, no held-out run. Do not cite these numbers as findings.

This copies the E301 sheet and adds two optional laws to medium.py.
- **Slow layer.** Working couplings lean back towards a slow copy, which follows them. Relapse after a short reversal is largely built in by that leak.
- **Habit.** Each incoming link changes in proportion to its present strength, `dC_d = eta * rise * C_d * (r_d - sum(C r)/0.1)`. The total stays fixed in exact arithmetic.

`lean` is +1 when path sites listen only to the site before them and -1 when only to the site after. Each medium practised a 24-site journey, lived alone for 3000 units with learning on, and then practised the reversed journey eight times.

| Habit rate | Passes | After practice | After living alone | After 8 reversed passes |
|---:|---:|---:|---:|---:|
| 0.5 | 2 | 0.09 | 0.30 | -0.02 |
| 0.5 | 8 | 0.46 | 0.82 | 0.62 |
| 0.5 | 32 | 0.98 | 1.00 | 0.99 |
| 1 | 8 | 0.85 | 0.91 | 0.89 |
| 2 | 8 | 0.99 | 0.84 | 0.85 |

**Reading it.** At rates 0.5 and 1 the memory strengthened while the medium was alone, where the E301 law at rate 1 erased it. At rate 2 eight passes weakened from 0.99 to 0.84. Well-practised media hardly changed when the journey reversed, so this law also entrenches. Rate 4 diverged to NaN, and couplings left their allowed range (lean above 1). An unlived medium may strengthen arbitrary patterns in the same way, which has not been tested.

**Known flaw.** This pilot inherits the E301 rule that also learns from sub-threshold jitter, which made forgetting depend on the time step (see the correction in ../301-alone/README.md). The changes while alone may be affected and must be repeated with firing-only learning.

**Run.** `python pilot.py 0` to `3`, one habit rate each, output in pilot_habit.txt. Slow-layer settings were tried earlier and their output was not kept here.

**Next.** Bound the update, add the missing controls, then add release through repeated local failure and compare with a single learning rate.
