# E332 | Several things moving at once

## Protocol, committed before seeds 3801–3832

**The question.** In E329 to E331 the whole world changed alike, and one ordinary estimate for the whole sheet did as well as a sheet of places. What if different places change differently at the same moment? This is where a sheet of places should earn its keep. If it cannot win here, that is a serious warning.

**World** (world.py). A thing lies on top of a ground. It is an irregular patch over about 40% of the sheet, with its own pattern and its own law. When its pattern drifts, its shape drifts too, covering and uncovering the ground. The ground has another law. Nobody says that there are two, where the border is, or when a law changes. 32 of 256 places are touched each moment. Life is 30 stretches of 30 to 60 moments.

**Sheet.** Places learn as in E329. What changes is how widely they share what they know. The sheet holds two views of itself: in one, places share widely, in the other, only with about twenty neighbours. Each place believes the view that has lately met less surprise around it. This is E331's rule, used for another purpose.

| Arm | |
|---|---|
| sheet | Wide and narrow view, each with its past, and trust |
| one law | The ordinary estimate that did as well until now |
| two laws | An ordinary rival that knows there are two: two whole pictures, each with one law, and each place believes one of them (`Layers` in medium.py) |
| wide, narrow | One view only |
| sheet, no past | The same two views without a slow part |
| sheet and a fresh look | A third view that leans on no past |
| told | Both laws, and where the thing is at every moment. The best these touches allow |

**Tests**, four of each: *apart* (the two laws share no kind), *alike* (one law for both), *new* (the thing moves in a way never met). Error at moments 5 to 15, and 16 to 45.

**Just watching.** Do places that move together come to act as one? After each test the places are split in two by their laws alone. How many fall on the right side, against a shape from another world?

**Pilots, seeds 1641–1652** (early/README.md). Three designs: sharing at one width, sharing less where neighbours' laws differ, and trust between two widths. The second broke down or was no better. The rival that knows there are two was given nine settings, and keeps the best.

**Predictions.**
1. **Apart, moments 5 to 15: the sheet beats one law by more than 0.025, and two laws by more than 0.01.**
2. Later (16 to 45) it beats one law by more than 0.035, and is not worse than two laws.
3. Alike: it is within 0.006 of one law, and beats the narrow view by more than 0.025.
4. Apart, its past is worth more than 0.008.
5. New: with a fresh look as well, it does better than without by 0.002 to 0.012.
6. Told stays far ahead: by more than 0.12 on apart.
7. On apart, more places fall on the right side than for a borrowed shape, by 3 to 12 in 100. On alike the difference is nothing (within 2).

One held-out run, with no changes to world.py, medium.py, trust.py or run.py.

## Results, seeds 3801–3832

`python run.py results32.csv 3801 3832 32` took 522 s, and the same with `16` 418 s, while other work was running. Tables in summary.txt. Two worlds rerun from committed code matched exactly.

Error, 32 touches, moments 5 to 15 (16 to 45).

| | apart | alike | new |
|---|---:|---:|---:|
| one law | 0.722 (0.714) | 0.585 (0.566) | 0.707 (0.696) |
| two laws | 0.710 (0.686) | 0.592 (0.564) | 0.694 (0.662) |
| wide | 0.709 (0.700) | 0.583 (0.562) | 0.695 (0.684) |
| narrow | 0.691 (0.661) | 0.630 (0.571) | 0.689 (0.652) |
| **sheet** | **0.686 (0.664)** | **0.585 (0.557)** | **0.678 (0.653)** |
| sheet, no past | 0.699 (0.684) | 0.605 (0.586) | 0.683 (0.668) |
| sheet and a fresh look | 0.686 (0.665) | 0.592 (0.562) | 0.674 (0.649) |
| told | 0.492 (0.486) | 0.469 (0.470) | 0.508 (0.501) |

| Prediction | Result |
|---|---|
| 1. Apart: beats one law by more than 0.025, two laws by more than 0.01 | Held: 0.036 [0.032, 0.040] in 32 of 32 worlds, and 0.024 [0.018, 0.030] in 29 |
| 2. Later: by more than 0.035, and not worse than two laws | Held: 0.050 [0.047, 0.054], and 0.022 better than two laws |
| 3. Alike: within 0.006 of one law, better than narrow | Held: equal (−0.001), and 0.044 better than narrow |
| 4. Its past is worth more than 0.008 | Held: 0.013 [0.011, 0.015] |
| 5. A fresh look helps on new | Held, just: 0.004 [0.003, 0.006] |
| 6. Told stays far ahead | Held: 0.194 |
| 7. Places sort themselves by their laws | Held: 68 in 100 on the right side against 61 for a borrowed shape, 0.063 [0.042, 0.084]. On alike nothing (−0.008) |

1. **For the first time a sheet of places beats one ordinary estimate for the whole sheet**, and where the world is one it loses nothing with 32 touches.
2. It also beat a rival that knows there are two things. That rival must decide for every place which of the two it belongs to, and often gets it wrong. Nine settings were tried. A better one may exist.
3. Much of the gain is from sharing narrowly. Later on, the narrow view alone is as good or slightly better on apart. What trust adds is that the sheet need not know beforehand which width suits.
4. **The sheet does not find the thing.** Places that move together are only a little more alike than chance, and trust in the narrow view is no higher at the border. It copes with two things, and does not see two things.
5. With 16 touches it beat one law by 0.027 and two laws by 0.035 on apart, but lost 0.006 to one law on alike.

**Why told is so far ahead.** It knows the border and remembers what is covered. Most of what is left to gain is there.

**Jobs handed back.** How widely places share what they know, in part: the two widths are ours, the choice is the sheet's. New job taken on: none beyond that.

**Limits.** One thing on one ground. The thing's law and the ground's switch together. Not independently reviewed.
