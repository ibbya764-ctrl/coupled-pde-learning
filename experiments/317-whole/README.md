# E317 | Everything together in one life

## Protocol, committed before seeds 2501–2524

**Question.** E301 to E316 studied habit, release, limited room, choosing what to attend, replay, patterns and a shared language one at a time. Do they still work, and still help, when they share one medium and one life? Which are needed?

**Life.** Four seasons of 60 moments. Two real things and two sources of noise are on offer at each moment.

| Season | Real things |
|---|---|
| 1 | A, one journey always in the same place. D, unrelated |
| 2 | B, which starts as A did and then goes another way. D |
| 3 | C1 and C2, A's shape moved and turned to places never used |
| 4 | A again. C1 |

**Whole.** Language learned from 300 early waves (E316). The sites choose what to attend, with quiet as one option (E313). A quiet moment is spent in vivid replay (E314), starting from things the medium has come to understand. Budget of 24. False expectations are released (E306).

**Arms.** One part changed at a time: given or private language, no patterns, no dreams, dreams of anything, no choice (random, 40% quiet), no release, free room, no noise. `never_met_A` has an unrelated journey in season 1. `no_patterns_free_room` is the simple medium with all the room it wants. `nothing` removes patterns, dreams, choice and language. The `faint_` arms repeat five of these where each meeting leaves a third of the mark (eta 0.5).

**How this design came about.** With 30-moment seasons the parts did not add up: A's pattern did not reach C (`early/short_life.py`). Replay had too few quiet moments for A, because noise took both time and room. Making release of patterns gentler did not help. Seasons were doubled, dreams were made vivid and restricted to what is understood, and room was raised from 16 to 24. No further changes will be made.

**Predictions from pilot seeds 1601–1606.**
1. Over the whole life, whole beats no_dreams, no_choice, no_release, private_language and nothing.
2. Whole does **not** beat no_patterns over the whole life. Where a few meetings suffice to learn a place afresh, connections are not worth their cost.
3. Where meetings leave faint marks, patterns pay: faint_whole beats faint_no_patterns over the life and in season 3.
4. When A returns, whole is far ahead of no_patterns.
5. Free room is worse than limited room for a medium that dreams, though better for one that has no patterns.
6. Earlier life with A gives **no** reliable advantage on C over season 3 (whole against never_met_A, both with full and faint marks). After season 1 itself a partial understanding of C is there (above 0.2). Most of it is lost in season 2.

One held-out run with no changes to core.py, language.py or whole.py. Seeds 2501–2504 repeat at half the time step.

## Results, seeds 2501–2524

`python whole.py results_2501.csv 2501 2508`, `results_2509.csv 2509 2516` and `results_2517.csv 2517 2524` took 69, 75 and 85 s. Then `python report.py` with the three files. An earlier attempt failed before writing any output, because the folder was moved while it ran. Full tables in summary.txt.

| | Whole life | Season 3 (C) | Season 4 (A back) |
|---|---:|---:|---:|
| **whole** | 0.72 | 0.79 | 0.65 |
| given_language | 0.77 | 0.84 | 0.85 |
| private_language | 0.65 | 0.68 | 0.29 |
| no_dreams | 0.67 | 0.64 | 0.50 |
| no_choice | 0.58 | 0.55 | 0.63 |
| no_release | 0.50 | 0.54 | 0.40 |
| free_room | 0.38 | 0.34 | 0.20 |
| nothing | 0.64 | 0.52 | 0.51 |
| **no_patterns** | 0.79 | 0.95 | 0.05 |
| no_patterns_free_room | 0.96 | 1.00 | 0.95 |
| never_met_A | 0.74 | 0.77 | 0.69 |
| *faint_whole* | 0.58 | 0.60 | 0.59 |
| *faint_no_patterns* | 0.26 | 0.03 | 0.31 |
| *faint_never_met_A* | 0.63 | 0.65 | 0.52 |

1. **The parts work together, and the sum is not yet worth it here.** Removing release, choice, language or dreams made the whole worse (by 0.22, 0.14, 0.07 and 0.05, the last with an interval that touches zero). But a simpler medium, with no patterns to dream about, did better over the life by 0.07 [0.03, 0.12]. With all the room it wanted it did better still.
2. **The central test failed.** Having lived with A gave no advantage on C over season 3 (0.02 [-0.03, 0.08]). Something was there straight after season 1 (0.15, predicted above 0.2), and nearly gone when C arrived (0.01).
3. **Patterns paid where each meeting left a faint mark**, by 0.32 [0.28, 0.36] over the life. A's lesson was then visible at the first meeting with C (0.27 [0.14, 0.40] ahead of never_met_A) and gone over the season as a whole. Part of this gain is simply a second memory that the faint marks did not slow down. It was there in season 1 too, where nothing was related.
4. **A medium that dreams needs limits.** With free room it fell from 0.72 to 0.38, because imagined patterns piled up and raised false expectations. Without patterns, free room helped. Here forgetting is what keeps imagination honest.
5. **Noise was not only harm.** With nothing unlearnable on offer the whole did worse by 0.08 [0.03, 0.14]. It spent the time in more dreaming instead. This was not predicted and the reason is not tested.

Predictions 1 to 5 held. Prediction 6 held for season 3, and its guess for the end of season 1 was too high. Half-step results on 2501–2504 (half_step.txt) keep the order of the main arms.

**Limits.** Two parts of this life favour place memory: journeys return to exactly the same sites, and a few meetings suffice. Season length, room and dream rules were set on pilot worlds. Not independently reviewed.
