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

## Results, seeds 3501–3532

`python run.py results16.csv 3501 3532 16` and the same with `8` took 748 and 720 s with other work running, and `python watch.py watch.csv 3501 3532` some minutes more. Tables in summary.txt (`python report.py results16.csv.gz results8.csv.gz watch.csv`). All predictions held. Two worlds rerun from committed code matched exactly.

Error at moments 5 to 15 after an unannounced switch, 16 touches. Lower is better, and told is the floor.

| | no past (quick) minus sheet | Share of the distance from quick to told that is closed | Same, 8 touches |
|---|---:|---:|---:|
| usual | 0.036 [0.033, 0.039] | 45% [42, 50] | 31% [26, 36] |
| **three together, never met** | **0.029 [0.026, 0.033]**, 32 of 32 worlds | **34% [30, 38]** | 24% [20, 28] |
| one backwards | 0.009 [0.000, 0.018] | 9% [0, 17] | −5% [−12, 2] |
| faster than ever | 0.047 [0.043, 0.051] | 39% [35, 42] | 24% [19, 28] |
| a new kind | −0.043 [−0.052, −0.034] | −49% [−61, −38] | −18% [−24, −12] |

1. **Having lived helps with a mixture it has never met.** The plan asked for a quarter of the distance, and it closed a third. The gain is modest in size: errors of about 0.58 against 0.61, where told reaches 0.53.
2. **It is what it knows that helps.** The same knowledge turned at random made things worse than no past at all (−55%).
3. **Its past gets in the way of something truly new.** With a new kind of change it did worse than a sheet with no past in 30 of 32 worlds, for about fifteen moments. After that it was ahead. This is the cost of a habit, and nothing here releases it sooner.
4. **Places working with their neighbours did as well as one estimate for the whole sheet**, within 0.006 on every test. That also means this is no better than an ordinary method.

**Just watching.** Nobody scored these, and the count and the match are made from outside.
- Three ways of changing stood out in all 32 sheets, and there were three. Turned so that each way rests as often as it can, they matched the real kinds better than a random turn does (0.89 against 0.78). Sheets without a working slow part gave laws that matched as well, so the kinds are there to be found in the quick laws. The slow part keeps them.
- With nothing coming in, 93% of the change in the sheet's own stirrings was drift or turning, against 67% without a past. Its stirrings also ran all three kinds at once more often.
- After thirty more stretches in which the new kind took part, a fourth way stood out in 28 of 32. The new kind became easier (0.080) and the old three together a little harder (0.021, worse in 26 of 32). Room for the new was paid for by the old.

**Checks.** `robust.py`, run afterwards on twelve of the same worlds with one law for the sheet.
- *It must have lived mixtures.* **A sheet that had only ever met one kind at a time did worse on all three together than a sheet with no past (−23%).** So it stretches what it has practised. It does not put together things it has only met apart.
- Without the trace the gain fell to 9%. With a slower shift it fell to 10%.
- With 4 touches it closed 12%, and with 32 touches 41%. Twice the life gave little more.

**Jobs handed back.** The eleven signs, the slots for lessons and the threshold for a new one are gone. Nothing took their place, because the sheet no longer keeps lessons in a list. The strength of habit is handed back in part: how far each way may shift is learned, and how fast is still ours. New jobs taken on: the trace, and how fast a law may shift.

**Limits.** The whole world changes in the same way everywhere, so one law for all is the right answer here, and sharing between places is supplied. The three kinds are smooth and simple, and a place reads exactly what is needed to express them. Estimating a state and its law together, and learning a prior over laws, are known methods. Not independently reviewed.

`window/` holds a page for watching a sheet live (`node window/check.js` compares its sums with medium.py). It is for looking and is no evidence.
