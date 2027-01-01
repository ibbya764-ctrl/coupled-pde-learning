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
