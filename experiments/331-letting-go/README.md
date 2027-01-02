# E331 | Letting go

## Protocol, committed before seeds 3701–3732

**The question.** In E329 a sheet's past slowed it down when a truly new kind of change came. The owner put the wish this way: if a habit serves, keep it and get better at it, and if not, be able to move away from it. Can the sheet do that by itself?

**The idea.** Every place holds two laws side by side. One leans on its past (E329's sheet), and one looks afresh (E329's quick). Each makes its own picture. Each place believes more in the one that has lately met the touches around it with less surprise (trust.py). Old surprises fade from the account by a fifth each moment. Nobody says when the world switches, or that something is new.

This is an old idea in statistics, where it is called averaging over models. It is new to this sheet.

**World and tests.** Those of E329, unchanged. 16 touches, and 8 in a harder version.

| Arm | |
|---|---|
| habit, fresh | Each alone |
| trust | Both, believed by how they have served. Each place hears the surprise around it |
| half and half | Both, always believed equally |
| bad habit | The past turned at random, alone |
| trust, bad habit | The same bad past beside a fresh look |
| trust, one for all | One trust for the whole sheet |
| told | Given the true law |

**Pilots, seeds 1633–1640.** One design. How fast surprises fade and how sharply they count hardly mattered (early/outputs.txt).

**Predictions.** Error at moments 5 to 15.
1. **With a new kind, trust beats habit by more than 0.03 and comes within 0.01 of fresh.**
2. **On usual, three and fast, letting go costs less than 0.006** against habit.
3. A bad habit becomes harmless: with a fresh look beside it, it comes within 0.01 of fresh on all five tests.
4. Believing both equally is nearly as good. Trust beats it by more than 0.005 only on fast and new.
5. With a new kind less than 0.3 of the trust goes to the habit, and on usual more than 0.6.
6. With 8 touches, trust still beats habit on a new kind, by more than 0.02.

One held-out run, with no changes to world.py, medium.py, trust.py or run.py.

## Results, seeds 3701–3732

`python run.py results16.csv 3701 3732 16` took 579 s and the same with `8` 373 s, while other work was running. Tables in summary.txt. Two worlds rerun from committed code matched exactly.

Error at moments 5 to 15, 16 touches.

| | usual | three | back | fast | new |
|---|---:|---:|---:|---:|---:|
| habit | 0.569 | 0.578 | 0.614 | 0.601 | 0.641 |
| fresh | 0.605 | 0.610 | 0.626 | 0.642 | 0.610 |
| **trust** | **0.572** | **0.580** | **0.608** | **0.604** | **0.607** |
| half and half | 0.577 | 0.584 | 0.606 | 0.610 | 0.606 |
| bad habit | 0.639 | 0.651 | 0.733 | 0.726 | 0.667 |
| trust, bad habit | 0.597 | 0.607 | 0.625 | 0.641 | 0.609 |
| told | 0.530 | 0.526 | 0.524 | 0.525 | 0.527 |

| Prediction | Result |
|---|---|
| 1. New kind: beats habit by more than 0.03, within 0.01 of fresh | Held: 0.034 [0.028, 0.039], 32 of 32 worlds. Slightly better than fresh |
| 2. Costs less than 0.006 on what it knows | Held: 0.002 to 0.004 |
| 3. A bad habit becomes harmless | Held. It even ended a little better than fresh |
| 4. Better than half and half by more than 0.005 only on fast and new | **Failed.** On fast by 0.005, and on new by nothing (−0.001) |
| 5. Trust moves | Held: 0.27 in the habit on a new kind, 0.78 on usual |
| 6. 8 touches | Held: 0.027 [0.020, 0.035] |

1. **The sheet can keep a habit that serves and set aside one that does not.** The cost E329 found with new kinds of change is gone.
2. **Most of this comes from holding two views at once.** Believing them equally did nearly as well. Trust adds up to 0.007.
3. Hearing surprise only from nearby was as good as hearing the whole sheet.

**Jobs handed back.** Saying when a habit has stopped serving. New jobs taken on: that there are two views, and how fast old surprises fade from the account.

**Limits.** It costs twice the work. With backwards changes and new kinds it does as well as a fresh look, not better. Averaging over models is a known method. Not independently reviewed.
