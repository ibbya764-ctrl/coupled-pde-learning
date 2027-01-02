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
