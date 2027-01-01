# E325 | How much inner life can a learner afford?

## Protocol, committed before seeds 3101–3132

**Why.** In E324 a sheet kept its lesson alive by its own waves, and also kept its early mistakes. That raises the obvious worry. A system that keeps confirming itself may stop listening. The owner's view of habits is that one which serves should be kept and one that stops serving should loosen.

**Question.** Between one contact with the world and the next, how much inner activity helps, and when does it close the sheet to a world that has changed?

**Life.** 120 problems on the sheet of E324, unchanged (`links.py` is a copy). After problem 60 all walls move and the signs are drawn anew, with no warning. After each problem come four quiet steps, in which links fade by 0.5% or 2% a step. Arms differ only in how many waves those steps hold on average.

| Arm | |
|---|---|
| none | No inner activity |
| waves_own 0.2, 0.5, 1, 2, 4 | That many all-or-nothing waves per problem |
| stir 1, 4 | Graded stirrings |
| by_itself 1, 4 | Control: links judge themselves and nothing travels |
| louder | Control: as none, with links turned up equally to the strength they have in waves_own 1 |
| listens 1, 2, 4 | Waves, but none while its own surprise is clearly above what has lately been usual for it |

**Supplied.** The learning rule, the waves, and the rule in listens (recent surprise more than 5% above a slow average). A wave changes links as much as a real problem does, so the number of waves per problem is also the weight of inner against outer experience.

**Predictions from pilot seeds 1601–1608** (one earlier sketch is in `early/`).
1. Some inner activity helps and much of it harms. In the settled first life (problems 41–60), one wave per problem beats none by more than 0.02 and beats four by more than 0.04, at both speeds of fading.
2. Inner activity makes a changed world harder to take in. In problems 61–80, one wave is worse than none by more than 0.01, and four by more than 0.05.
3. Travelling matters: one wave beats by_itself 1 in the settled life by more than 0.03.
4. Most of the gain over none is links being stronger. louder comes within 0.03 of one wave, and is slightly worse.
5. Listening makes the change cheaper without losing the gain. In problems 61–80, listens 1 beats waves_own 1 by a small margin (0.005 to 0.03).

One held-out run, no changes to life.py or run.py.

## Results, seeds 3101–3132

`python run.py results.csv 3101 3132` took 41 s (stored compressed, `python report.py results.csv.gz`). Full tables in summary.txt. All five predictions held. Error on each new problem, links fading 0.5% a step:

| Waves per problem | Settled, problems 41–60 | Just after the change, 61–70 | 71–80 | 101–120 |
|---|---:|---:|---:|---:|
| 0 | 0.622 | 0.906 | 0.732 | 0.623 |
| 0.5 | 0.585 | 0.921 | 0.744 | 0.603 |
| 1 | **0.583** | 0.927 | 0.759 | 0.621 |
| 2 | 0.617 | 0.936 | 0.792 | 0.682 |
| 4 | 0.685 | 0.954 | 0.847 | 0.763 |
| 1, and it listens | **0.581** | 0.921 | 0.742 | 0.604 |

1. **Some inner life helps, too much closes the sheet.** About one wave per real problem was best, and four did worse than none even in a world that never changed. The sheet then learns mostly from itself, so its early guesses count as evidence.
2. **Inner life always made change harder.** Every amount was behind having none in the twenty problems after the walls moved. With four waves per problem the sheet was still well behind forty problems later.
3. **Listening to its own surprise made change cheaper.** Going quiet inside while more surprised than usual gave back about half of that cost (0.011 of 0.024, and 0.013 of 0.023 with faster fading), and lost little or nothing when settled. The effect is small. It was larger for sheets that were too busy inside (0.026), though it did not rescue them.
4. **Travelling matters, and most of the gain is strength.** Waves beat links that judge themselves by 0.070 [0.065, 0.074]. Links simply turned up equally came within 0.01 of waves. As in E324, inner activity mostly lets the sheet use what it has more firmly.

With faster fading the best settled amount was still one wave, and two did nearly as well. What fades faster needs more upkeep.

**Limits.** One wave changes links as much as one real problem, so "one per problem" depends on that choice of weight. The gains are a few hundredths on a scale where knowing nothing is 1. The listening rule and its 5% are supplied. The walls moved all at once, which is the easiest kind of change to notice. Not independently reviewed.
