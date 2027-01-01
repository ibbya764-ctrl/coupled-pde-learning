# E324 | A lesson in the links, kept alive by the sheet's own stirring

## Protocol, committed before seeds 3001–3024

**Why.** The project has two halves that never met. In E265–300 a lesson changes how a place passes signals on, but the medium cannot stir by itself. From E301 the medium is active alone, but its general lessons sit in a table. E323 put the lesson into paths, yet any place could join any other. Here both halves meet in the simplest sheet I could make: a lesson that exists only in links between neighbours, and a sheet that stirs itself.

**Two questions.**
1. Can short links hold a way of learning, as the long paths of E323 did?
2. Links fade. With no contact with the world, can the sheet's own activity keep the lesson? And does it matter what kind of activity it is?

**World.** 256 places on a 16 x 16 torus, divided by lasting walls into eight regions the sheet is not told about. Each problem gives every region a new level. In *flipped* lives, half the places feel it upside down.

**The sheet.** What it expects settles by a local equation. Expectation flows through links, leaks away, and is held in place where there has been a touch:

    dx/dt = sum over neighbours c (sign * x_neighbour - x) - leak x + (touch mean - x) / noise

How easily a link passes things on, and with what sign, comes from two slow averages inside it: how its ends have moved together, and how much they have moved. Links begin closed.

**Quiet season.** No touches. Links fade by 2% a step towards closed. They learn from the sheet's own activity by the same rule as from touches.

| Kind of activity | |
|---|---|
| none | Links only fade |
| still | Every place stirs separately |
| stir | Graded. Random stirrings spread through the links by the equation above |
| waves | All or nothing. A random place fires, up or down, and firing passes whole through any link stronger than a fixed level. Each place fires once |
| waves_own | The same, but each place compares a link with its own strongest one (four fifths of it) |

| Control | |
|---|---|
| kept | No fading. The lesson as it was |
| by_itself | Nothing travels. Each link applies the waves_own rule to itself |
| louder | The lesson as it was, with every link turned up equally to the strength waves_own reached |
| rearranged | The learned links in the wrong places |
| anywhere | Paths between any two places, as in E323 |
| unsigned, even, alone, told | Links without signs, equal links, no links, the truth |

The quiet season follows lessons of 60, 20 or 8 problems.

**Design history.** Design 1 measured likeness badly and links learned little. Design 2 had only graded stirring, which joined regions that should be apart. Design 3 added waves with a fixed level, which worked or failed depending on that level. Two scans followed, then waves_own (`early/`). Occasional contact with the world during quiet was also scanned and not taken further. This is design 4, and its level, 0.8, was chosen from three values on seeds 1601–1604.

**Predictions from pilot seeds 1601–1606.** Error on new problems after 32 touches on 256 places.
1. By problems 41–60, links beat alone by more than 0.3, and rearranged by more than 0.15. Anywhere is better than links, by 0.03 to 0.15. In flipped lives signs are needed: unsigned is worse by more than 0.15.
2. With no activity the lesson is gone (error above 0.8 after 200 steps). Separate stirring loses it faster.
3. Graded stirring keeps the joins and loses the walls. More than 70% of walls are breached after 200 steps.
4. waves_own keeps both. After 200 and 600 steps its error is within 0.07 of the lesson as it was, and it beats graded stirring by more than 0.05 for every length of lesson.
5. waves with a fixed level does well for a long lesson and fails for a short one (worse than waves_own by more than 0.1 at 8 problems).
6. After a short lesson, waves_own ends *better* than before the quiet season. **This is not new knowledge.** louder does as well (within 0.05), so the gain comes from a hesitant lesson being used more firmly.
7. Travelling matters for young lessons only. by_itself is worse than waves_own by more than 0.03 at 8 problems, and no worse at 60.

One held-out run, no changes to links.py or run.py.
