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

## Results, seeds 3001–3024

`python run.py results 3001 3024` took 95 s. Full tables in summary.txt. All seven predictions held.

**Short links can hold a way of learning.** Error on a new problem after 32 touches, problems 41–60:

| | Alone | Equal links | Learned links without signs | **Learned links** | Same links, wrong places | Paths between any two places | Told |
|---|---:|---:|---:|---:|---:|---:|---:|
| Walls only | 0.92 | 0.74 | 0.51 | **0.55** | 0.77 | 0.47 | 0.40 |
| Half the places upside down | 0.91 | 0.95 | 0.76 | **0.54** | 0.94 | 0.47 | 0.39 |

**Its own activity can keep the lesson, and the kind of activity decides.** After 200 quiet steps with fading links:

| Activity | Error after a lesson of 60 | After 20 | After 8 | True links lost (60) | Walls breached (60) |
|---|---:|---:|---:|---:|---:|
| The lesson as it was | 0.54 | 0.65 | 0.74 | 0% | 4% |
| None | 0.91 | 0.91 | 0.92 | 100% | 0% |
| Each place stirs separately | 0.95 | 0.95 | 0.95 | 100% | 0% |
| Graded stirring | 0.75 | 0.76 | 0.79 | 7% | 92% |
| All or nothing, fixed level | 0.65 | 0.66 | 0.91 | 0% | 32% |
| **All or nothing, own level** | **0.59** | **0.60** | **0.68** | 0% | 2% |
| Control: links judge themselves | 0.56 | 0.61 | 0.73 | 10% | 0% |
| Control: the lesson turned up | 0.59 | 0.61 | 0.65 | 0% | 1% |

1. **Silence forgets everything. Graded stirring forgets the differences.** It kept what belongs together and slowly joined what does not, until the sheet had nearly one region. A little leaks through each wall, the two sides then move together a little, and that is taken as evidence that they belong together.
2. **Firing that is all or nothing keeps both.** A front crosses a link or it does not, so small leaks are not rewarded. The lesson was as good after 600 steps as after 50. This is why an excitable sheet, the kind used since E301, may matter: graded spreading and firing fronts have different memories.
3. **The level has to be the sheet's own.** One fixed level for everyone slowly let walls fall and wiped out young lessons. Comparing each link with the strongest one nearby needs no fixed level.
4. **A young lesson got better in the quiet. It did not learn anything new.** Error fell from 0.74 to 0.68 after eight problems, and from 0.65 to 0.60 after twenty. Turning up the lesson as it was did as well. The sheet stopped holding back.
5. **It also became sure of things that are not so.** After only eight problems, 29% of walls were breached and stayed that way.

**What did not come out.** For a mature lesson, quiet cost a little (0.05), because the lesson became too strong. There the simpler rule, with nothing travelling, did better (0.56). Travelling activity helped clearly only for the youngest lessons, where it recovered true links that a link judging itself lost (7% lost against 44%). Short links were worse than paths between any two places by 0.08.

**Checks.** Stepping the local equation in small steps reaches the solved state used in the code, with a difference below 0.00001. `robust.py` varied fading, the level, jitter and the number of regions on eight held-out worlds. waves_own beat graded stirring and silence in every setting. With a level of 0.9 it did slightly worse than the lesson it started from (0.68 against 0.64).

**Limits.** The learning rule, the two kinds of activity and the four fifths are supplied. Waves are idealised: each place fires once per step and passes the signal on perfectly. The world has clean walls that never move. Whether a sheet that maintains itself can still take in a changed world is not tested here. Not independently reviewed.
