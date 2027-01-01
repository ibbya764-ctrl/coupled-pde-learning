# E319 | What makes a lesson fade, and what keeps it?

## Protocol, committed before seeds 2601–2632

**Question.** In the E317 life, A leaves a partial understanding of its shape that is mostly gone a season later, just before it would be useful. What in between removes it?

**Method.** Season 1 is always lived the same way (A, D, noise, choice, dreams, room 24). The medium is then copied and season 2 is lived in eight ways, each changing one thing. The lesson is the score on C1 and C2, which have A's shape in unused places and have not been met. Run with a learned and a given language, averaged within each world.

| Season 2 | Change |
|---|---|
| as_E317 | B, which begins like A and then departs, with D and noise |
| no_conflict | An unrelated journey in place of B |
| no_dreams | Quiet moments are idle |
| no_squeeze | No limit on room |
| no_noise | Nothing unlearnable on offer |
| no_pattern_loss | False expectations do not weaken patterns (room still does) |
| patterns_held_still | Patterns are restored after each moment, before room is shared out |
| dreams_only | No new experience, only replay |

**Predictions from pilot seeds 1601–1608.**
1. Without dreams the lesson fades more than in as_E317.
2. A season of dreams alone keeps the lesson better than as_E317.
3. Conflict is **not** what removes it. With an unrelated journey in place of B, both the lesson and A itself fade more, because B rehearses A's beginning.
4. Without a limit on room the lesson is worse, through more false expectations.
5. no_pattern_loss makes no clear difference to the lesson.

One held-out run, no changes to the code. Seeds 2601–2604 repeat at half the time step.

## Results, seeds 2601–2632

`python lost.py results.csv 2601 2632` took 58 s. Full tables in summary.txt. Scores average both languages.

| Season 2 compared with as_E317 | Lesson (C) | A itself |
|---|---:|---:|
| as_E317, change since season 1 | -0.18 [-0.24, -0.11] | -0.39 [-0.49, -0.29] |
| no_conflict | -0.23 [-0.30, -0.15] | -0.32 [-0.41, -0.24] |
| no_squeeze | -0.31 [-0.42, -0.21] | -0.16 [-0.29, -0.03] |
| no_dreams | -0.04 [-0.10, 0.02] | 0.08 [-0.02, 0.17] |
| no_noise | 0.07 [-0.00, 0.15] | 0.22 [0.12, 0.33] |
| no_pattern_loss | 0.06 [-0.01, 0.12] | 0.03 [-0.06, 0.12] |
| patterns_held_still | 0.02 [-0.05, 0.10] | -0.01 [-0.14, 0.13] |
| **dreams_only** | **0.22 [0.13, 0.31]** | 0.19 [0.06, 0.31] |

1. **A rival that shares something with the old habit protects it.** B begins as A did, and that kept A and its lesson better than an unrelated journey did. What fades fastest is what nothing in the present touches.
2. **New experience is what wears a lesson away.** A season of dreams alone, with nothing new, kept it whole. No single ingredient removed from ordinary life did that.
3. **Without limits it gets worse, not better.** More was remembered and many more false expectations came with it (3.9 more per test).
4. **Prediction 1 failed.** Dreaming during a busy season did not protect the lesson. A likely reason, not measured, is that dreams follow what is understood now, and by then that is mostly the new things.

Predictions 2 to 5 held. Half-step results on 2601–2604 are in half_step.txt.

**A proposal this points to.** A medium that, in quiet time, goes back to what it has understood and not met for a while, rather than to whatever is freshest. That would be opportunity cost applied to dreaming. Untested.
