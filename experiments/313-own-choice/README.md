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

## Results, seeds 2101–2124

`python choice.py results.csv 2101 2124` took 358 s. Full tables in summary.txt. All six predictions held.

| Arm | Understanding, free | Understanding, limited | On noise (limited) | Quiet (limited) |
|---|---:|---:|---:|---:|
| turns | 0.89 | 0.57 | 33% | 0% |
| random | 0.84 | 0.59 | 34% | 0% |
| outside_rule | 0.90 | 0.68 | 21% | 0% |
| **weighs** | 0.90 | 0.69 | 21% | 0% |
| weighs_next_step | 0.90 | 0.66 | 25% | 0% |
| weighs_no_handback | 0.89 | 0.60 | 32% | 0% |
| weighs_or_waits | 0.87 | 0.67 | 13% | 40% |
| fixed_price_0.08 | 0.90 | 0.68 | 18% | 17% |
| fixed_price_0.20 | 0.91 | 0.70 | 11% | 47% |
| one_law | 0.47 | 0.40 | 71% | 0% |
| told (ceiling) | 1.00 | 0.98 | 0% | 0% |

1. **The choice can be made inside.** Weighs minus outside_rule was 0.01 [-0.02, 0.04] in limited room and 0.00 in free room.
2. **Handing surprise back is what makes it work.** Without it the gain over chance was gone (weighs ahead by 0.10 [0.07, 0.12] in limited room). Hearing only from the next site gave most of the benefit.
3. **Comparing alternatives was not shown to be necessary.** A single fixed price did as well (-0.01 [-0.05, 0.03]). That price was picked on pilot worlds of exactly this kind. Whether it fails when a world becomes richer or poorer is untested, and that is where comparing should matter.
4. **About 40% of life can be spare.** Waiting when nothing seems worthwhile left understanding about the same in limited room (0.67 against 0.69). It cost 0.03 [0.02, 0.04] in free room, mostly just after the world changed.
5. **Attention as a pure habit becomes an obsession.** In 35 of 48 lives one_law spent over 90% of its second half on a single thing. All 35 times it was noise. Mastered things stop changing, so they lose their pull. Noise never settles, so it always offers a little change.

Half-step results on 2101–2104 (half_step.txt) keep the order of the main comparisons. Differences among weighs, outside_rule, weighs_or_waits and the fixed prices change sign, as expected for arms that are about equal.

**Limits.** The formula for pull is still the one written for E312. It now uses only records kept at each site. The pool's average is shared by all contenders at once, and sites know which of them are being offered something. One_law was tried with one set of constants. Not independently reviewed.
