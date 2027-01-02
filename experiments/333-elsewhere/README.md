# E333 | The same law somewhere else

## Protocol, committed before seeds 3901–3932

**The question.** The owner asked for connections across domains: if the sheet knows an underlying pattern from somewhere else, it should apply it to what it meets here. Does a pattern of change lived in one sense help in another sense that shares nothing with it but time? And how often does the sheet see a match that is not there?

**Two senses** (senses.py).

| | Wind | Sound |
|---|---|---|
| Places | 256 on a sheet | 64 pitches on a ring |
| Each holds | an arrow | how loud it is in the left and in the right ear |
| Law | drift along, drift across, turn | glide in pitch, swing from ear to ear |
| Touched each moment | 16 | 8 |

The law itself changes all the time, one step every 4 moments. In some stretches the steps follow a relation: *next = a · now + b · before*. Here that is a swing with a period of 7 to 16 steps. In others there is no relation.

**One level up** (relate.py). Each sense learns its own law and the ways its laws change, as before. The level above sees only how far the law now is from its usual one, along those ways. It is a small sheet of its own: every place stands for one relation (a, b), runs it ahead, compares, and is believed by how it has been serving. What it believed sinks slowly into habit, spreading to like relations. What it expects next comes down as the starting point for the sense's next law. A relation says nothing about the sense, so the same habit fits both.

**Lives, 40 stretches.** In one sense. 7 of 10 stretches follow the world's relation. Then tests in the *other* sense, both ways round.

| Arm | |
|---|---|
| alone | The sense, no level above |
| no past | A level above that has lived nothing |
| **other sense** | It lived the relation in the other sense only |
| this sense | It lived the relation in this sense |
| other sense, another relation | It lived a clearly different swing there |
| other sense, no relations | It lived changes without any relation there |
| shuffled | The habit's places mixed |
| … + trust | Trust (E331) between the sense alone and the sense guided from above |

**Tests**, ten of each: *same* relation, *another* relation, *none*. Error in steps 3 to 7.

**Pilots, seeds 1653–1664** (early/README.md). Two designs: with and without trust.

**Predictions**, each both ways round, without trust unless said.
1. **Same: a past in the other sense beats no past by more than 0.015.**
2. **It is worth nearly as much as a past in this sense**: at least 0.7 of that gain.
3. It is the relation that carries over: another relation lived there helps less, by more than 0.004, and a shuffled habit does not help.
4. With trust, what reaches the picture is small: 0.002 to 0.01 over no past, and never worse than the sense alone by more than 0.003 in any test.
5. False matches: where there is no relation, after 14 steps it is less than 5% sure of one, and its past costs less than 0.008 against no past.
6. Where another relation holds than the one it lived, its past does no harm (not worse than no past).

**What is supplied.** That there is a level above, the language of relations (a, b), which is the same for every sense, when a step and a stretch begins, and the length of a step. So the sheet does not find out by itself that two senses can be compared. What is tested is whether a relation survives being learned through one noisy sense and used through another.

One held-out run, with no changes to world.py, medium.py, senses.py, relate.py or run.py.

## Results, seeds 3901–3932

`python run.py results.csv 3901 3932` took 341 s. Tables in summary.txt. Two worlds rerun from committed code matched exactly.

Error in steps 3 to 7, on the relation lived before.

| Level above | wind to sound | sound to wind |
|---|---:|---:|
| none (the sense alone) | 0.608 | 0.676 |
| no past | 0.657 | 0.720 |
| **lived it in the other sense** | **0.617** | **0.687** |
| lived it in this sense | 0.619 | 0.687 |
| lived another relation in the other sense | 0.637 | 0.701 |
| lived no relations in the other sense | 0.673 | 0.734 |
| shuffled | 0.660 | 0.725 |
| no past + trust | 0.607 | 0.674 |
| **lived it in the other sense + trust** | **0.594** | **0.665** |

| Prediction | Result |
|---|---|
| 1. Beats no past by more than 0.015 | Held: 0.040 [0.035, 0.044] and 0.033 [0.029, 0.036], in 32 of 32 worlds both ways |
| 2. At least 0.7 of what a past in this sense gives | Held: 1.04 and 0.99. It makes no difference in which sense it was lived |
| 3. It is the relation that carries over | Held: another relation lived there is worse by 0.020 and 0.014. A shuffled habit does not help |
| 4. With trust the gain is small, 0.002 to 0.01, and never worse than the sense alone | **Failed in part, on the good side**: 0.013 [0.010, 0.015] from wind to sound, 0.009 the other way. Never worse than the sense alone |
| 5. False matches | Held: less than 1% sure after 14 steps, and the cost is 0.003 and 0.002 |
| 6. No harm where another relation holds | Held: it even helps, by 0.023 and 0.017 |

1. **A pattern of change lived in one sense helps in another that shares nothing with it but time**, as much as if it had been lived there.
2. Part of the gain is general. Having lived any swing teaches it to expect swings. About half of it belongs to the very relation it lived.
3. It is not quick to see things that are not there. After 4 steps a past made it *less* sure of a false relation (0.11 against 0.20, and 0.06 against 0.10), because it had also lived changes without one.
4. **Guidance from above alone is not enough.** Early on it does worse than the sense by itself. Only with trust between the two is it better in every test. Against the sense alone, the whole then gains 0.014 and 0.011 on the same relation.
5. Where there is no relation, the level above gains 0.06, with or without a past. That comes from being told when a step begins, so it is not a finding about connections.

**Jobs handed back: none. New jobs taken on:** that there is a level above, the language of relations, the beginning of steps and stretches, and the length of a step.

**What this does not show.** The sheet did not discover that wind and sound can be compared. We gave both senses the same language one level up, and that is why habit fits both so exactly. What had to be shown, and was, is that a relation survives being learned through one noisy sense and used through another, and that it pays. Finding such a language by itself is the next hard step. Only one family of relations (swings) was lived, and the senses are made up. Not independently reviewed.
