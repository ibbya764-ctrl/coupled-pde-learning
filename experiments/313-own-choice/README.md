# E313 | Can the medium decide for itself what is worth its time?

## Protocol, committed before seeds 2101–2124

**Question.** E312 used a rule outside the sheet, with a list of nine things, to choose what to attend. Can the choice be made by the sites themselves, from their own records?

**World.** As E312: three new things, three known, three pure noise, 72 moments, a change after moment 36, free or limited room (budget 32). Every arm has the E312 inner clock.

**How the medium chooses.** The world touches nine start sites faintly at once. Each site holds three numbers: how surprising things turned out after it last fired, whether that has been changing, and how long it has been quiet. Surprise is handed back from each site to the one that set it off. The touched sites then compete for one pool of attention. A share grows when its pull beats the pool's average, which plays the part of opportunity cost. Above half the pool, the journey there is attended. Otherwise the moment is lost.

**Supplied.** The handing back, the three records, the formula for pull (the E312 one), the shared pool, and the world's habit of continuing whichever journey was chosen. What is no longer supplied is the list of things, any record kept per thing, and the outside chooser.

| Arm | Difference |
|---|---|
| turns, random, outside_rule, told | From E312. Told is the ceiling |
| weighs | As above, surprise fades by 0.9 per step on its way back |
| weighs_next_step | Hears only from the next site |
| weighs_no_handback | Hears nothing |
| weighs_or_waits | Staying quiet competes for the pool too, with a fixed pull of 0.15 |
| fixed_price_0.08, _0.20 | No comparison between places. Attends any place above a set price, or waits. 0.20 was the best of eight prices on the pilot in limited room, see `early/price.txt` |
| one_law | No formula for pull. Attention is itself a habit: readiness grows with each change in surprise, costs a little per visit and fades |

**Measure.** As E312: understanding averaged over exams at 12, 24, 36, 48 and 72, paired by world.

**Predictions from pilot seeds 1601–1604.** The quiet contender and the 0.20 price were added after a first look, see `early/no_quiet.csv`.
1. Weighs comes within 0.05 of outside_rule in both rooms, either way.
2. In limited room weighs beats turns, random and weighs_no_handback.
3. Weighs does not clearly beat fixed_price_0.20. A well-chosen price can stand in for comparing alternatives in this world.
4. Weighs_or_waits spends over 30% of life quiet in limited room and understands about as much as weighs (within 0.05).
5. One_law does worse than random in both rooms, because it gets stuck on noise.
6. Told stays clearly ahead of all.

One held-out run, no changes to choice.py, life.py or medium.py. Seeds 2101–2104 repeat at half the time step.
