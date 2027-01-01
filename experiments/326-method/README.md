# E326 | The test that failed, again: does living with A help with C?

## Protocol, committed before seeds 3201–3232

**Why.** In E317 a medium lived with A, then a conflicting B, then C, which has A's method in unfamiliar places. Having known A gave nothing. E321 to E325 moved lessons into the medium itself. This asks whether that fixed the problem.

**First answer, before any run.** Putting the lesson in the links cannot fix it. A link belongs to its two places, and C is somewhere else. A lesson that travels has to sit one layer deeper, in *how links form*.

**Life.** Four seasons of 40 problems on the sheet of E324 (`links.py` is a copy). Each season brings four layouts of walls, one after another. Half the places are touched in each problem, so evidence about links is scarce.

| Season | Style of its layouts |
|---|---|
| A | Regions drawn out along the sheet |
| B, the conflict | Drawn out across it |
| C | A's style, with walls in places A never had them |
| O, for a sheet that never met A | No direction |

Lives are A B C A, O B C A, and A A C A, which has no conflict.

**The deeper layer.** A *law* says how to judge a link from its own quick and slow evidence and from that of the links beside, before and across it. Places learn it by predicting whether their ends will move together next time. Copies of the law even out between neighbours, which is what lets it travel.

| Arm | |
|---|---|
| links | No law (E324) |
| law | One law from the whole life |
| recent | One law from about the last 20 problems |
| laws | Old laws stop learning while doubt builds up, and enough doubt puts a new law away |
| album | Every 15 problems a copy of the recent law is put away. Copies are heeded by how well they have lately predicted |
| recalled | The same copies, each with a faint impression of how alike neighbours were along and across the sheet. They are heeded by resemblance to the last few problems |
| kept_A | A cheat that shows what there is to win. It is handed the law it had after season 1 whenever A's style is met |

**This is the same plan of life as E317, not the same world.** That one had journeys, attention, dreams and limited room. This one has walls and links only, and the sheet does not choose anything.

**Design history.** Six designs, all in `early/`. The law first learned too slowly. Then three laws competed and one always won. Then a new law was to be stored when surprise was high, and the old law absorbed B before that happened. Then came album and recalled. `early/ceiling*.py` measured what the best law could gain before the mechanism was fixed. Scarce touches and strongly drawn-out regions were chosen partly because the method matters more there. No seventh design will be tried.

**Predictions from pilot seeds 1601–1608.** Main measure: error over the first ten problems of C, never met A minus met A.
1. **The failure repeats for a single law.** law and recent gain less than 0.01. What was learned from A is blended with B or replaced by it.
2. kept_A gains more than 0.015. So the lesson exists and is worth something, and the trouble is keeping and finding it.
3. laws and album gain less than 0.01. Having old laws in store is not enough, because telling which one applies takes about as long as learning it again.
4. recalled gains a little, between 0 and 0.02, and less than kept_A. The pilot interval included zero.
5. With no conflict (A A C), law gains more than 0.025. Most of that is not a lesson: links gain too, having no leftovers of B to clear. Beyond links, law gains 0.005 to 0.03.
6. Within season 1, law beats links by more than 0.06.

One held-out run, no changes to method.py or run.py.

## Results, seeds 3201–3232

`python run.py results.csv 3201 3232` took 91 s (stored compressed, `python report.py results.csv.gz`). Full tables in summary.txt. All six predictions held.

Gain from having met A, over the first ten problems of C (errors run from about 0.7 to 0.8 here):

| | After A, then the conflict B | After A, with no conflict | The second, beyond what links gain |
|---|---:|---:|---:|
| links | 0.007 [0.005, 0.009] | 0.027 | – |
| law | **0.001 [-0.000, 0.002]** | 0.050 | **0.023 [0.018, 0.028]** |
| recent | -0.001 [-0.001, 0.000] | 0.043 | 0.016 |
| laws | 0.001 [-0.000, 0.002] | 0.046 | 0.019 |
| album | 0.006 [0.003, 0.009] | 0.046 | 0.018 |
| recalled | 0.008 [0.005, 0.011] | 0.054 | 0.026 |
| kept_A (cheat) | **0.029 [0.025, 0.034]** | 0.041 | 0.014 |

1. **The test fails again.** After a conflicting B, no sheet that had to manage by itself used A to learn C in any way worth the name. album and recalled gained 0.006 and 0.008, which is no more than links gained (0.007). Links gain because traces of A are left in them.
2. **A method can now travel to new places.** This is what changed since E317. With no conflict in between, the law learned from A helped with layouts in places A never had, by 0.023 more than links did. A law also beat plain links by 0.108 within the first season.
3. **Conflict destroys it by blending.** A sheet that went through A and then B ends with a law that is the average of two opposite methods. That is no better for C than never having met A.
4. **Keeping the lesson is not the hard part. Finding it is.** A check made after the held-out run handed the sheet its own stored copy from season 1 whenever A's style was met. That brought back 0.022 [0.015, 0.028] of the 0.031 missing, in sixteen worlds. The other 0.009 is the copy being poorer than the full law. Left to find the copy for themselves, by how well it predicts or by how things look, the sheets needed about as many problems as it takes to learn the method afresh.

**What I would not conclude.** That a resemblance cue cannot work. Mine was two numbers, and one simple kind of recall was tried. Nor that E317 failed for this same reason. It was another world, and there the lesson was found to fade (E319).

**Checks.** `robust.py`, run afterwards, varied the number of touches, how strong the styles are, how many layouts a season holds and how often copies are made. In every case kept_A gained more than recalled, and law gained 0.008 or less. A rerun of two worlds from committed code matched exactly.

**Limits.** The law's form, which neighbouring links it may look at, and the two styles are supplied. Gains are small in absolute size, and the world was chosen so that the method matters. Nothing here acts or chooses. Not independently reviewed.

**What this points to.** A lesson needs a handle as well as a place to live. The sheet should learn which signs announce that an old method applies. That means learning *when* alongside *how*, and treating a wrong recall as a surprise about its own memory.
