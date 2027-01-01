# E329 | A world that moves

## Protocol, committed before seeds 3501–3532

**The question.** A sheet of simple places lives through changes that nobody announces. Does having lived make it quicker with a mixture of changes it has never met?

**World** (world.py). Every place of a 16×16 torus holds an arrow, as wind does. The pattern drifts along, drifts across, or its arrows turn. Life is 45 stretches of 30 to 70 moments. In each, one or two of these are on, forwards, at random strengths. 3% of the pattern is new every moment. The sheet feels 16 of 256 places per moment, with noise (8 in a harder version).

**Sheet** (medium.py). One rule at two speeds: run ahead, compare, adjust. A law is twenty weights at each place, on what the place reads from itself and four neighbours. The quick law follows the change going on now. The slow part keeps two things: the law it has mostly had, and the ways in which its weights have had to differ from that. The quick law may then shift in those ways, and hardly in others.

Each place also keeps a *trace*: how its expectation would differ now, had its law been a little different. Without one, a place only learns from what it read in the last moment. In ordinary terms this is joint estimation of state and law with a learned prior. None of these parts is new to science.

| Arm | |
|---|---|
| sheet | Every place has its own law, quick and slow part |
| quick | No past: the same life, but the law may shift in every way alike. Its two settings were tuned as carefully as the sheet's |
| shuffled | The slow part's ways, just as strong, turned at random |
| reset | No past, but told of every switch |
| whole | An ordinary estimate: one law for all places, from all touches at once, same life |
| told | Given the true law. The best these touches allow |

**Tests.** After life, one more stretch, four of each: *usual* (as in life), *three* (all three together, never met), *back* (one of them backwards), *fast* (faster than ever met), *new* (the two halves of every arrow drift opposite ways). The main measure is the error at moments 5 to 15 after the switch. An error of 1 is knowing nothing.

**Just watching** (watch.py). Input is cut and random places stir. How many ways of changing stand out? Do the stirrings move as the world did? Thirty further stretches then include the new kind. Does a fourth way appear?

**Pilots, seeds 1601–1616.** Two designs, of the three the plan allows. The first had no traces (early/medium_no_trace.py). Tuning corrected the plan's own figures: the 0.80 for a sheet without a past came from poor settings, and properly tuned it reaches about 0.65 or better. So the gain is smaller than the plan said. Ways of letting go faster (`agree`, `yields`, a wider floor) helped little and are not used. Full figures in early/pilot_report.txt and early/outputs.txt. `test.py` holds the checks made before any result, and all pass.

**Predictions.** Moments 5 to 15 unless said otherwise.
1. **On *three*, with 16 touches, its past closes at least a quarter of the distance from quick to told.** The pilot gave 29% [18, 41], so this could fail. Shuffled closes none. This is the plan's condition for building on it.
2. The same with 8 touches: 20 to 35%.
3. Sheet beats quick on *usual* by more than 0.03 and on *fast* by more than 0.025 (16 touches).
4. On *back* its past is worth nothing: within 0.015 of quick.
5. **With a new kind its past gets in the way**: worse than quick by more than 0.015. By moments 31 to 45 it is ahead by more than 0.02.
6. The ordinary estimate and the sheet are within 0.008 of each other on every test.
7. Three ways stand out in at least 24 of 32 sheets. With eyes shut, more of the sheet's change is drift or turn than quick's, by more than 0.2. After thirty stretches with the new kind, a fourth way stands out in at least 20 of 32.

One held-out run, with no changes to world.py, medium.py, run.py or watch.py.
