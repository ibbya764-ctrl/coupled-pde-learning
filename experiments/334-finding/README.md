# E334 | Finding things

## Protocol, committed before seeds 4001–4032

**The question.** In E332 the sheet coped with a thing moving over a ground, without seeing that there was a thing. Can it find the thing by itself?

**Where the loss is** (pilot). Told only where the border is, and learning everything else, a sheet has an error of 0.526 where E332's sheet has 0.680 and knowing everything gives 0.493. So nearly all that is missing is the shape.

**The idea.** A thing is what stays together while everything else changes. The sheet (finding.py) holds two whole pictures of the world, each with its own law, and a *shape*: how much every place shows the one or the other.

- **The shape travels** with the law of the picture it belongs to, and has a small movement of its own, corrected where its edge is found in the wrong place.
- **It lasts.** Old evidence fades by 2 in 100 a moment, also when the laws switch. Nobody says when they do.
- **What is covered goes on** in its picture, and is only corrected where it shows.
- **Several guesses compete.** Four guesses at the thing live side by side, believed by how they have been serving (E331). Every five moments the worst becomes a variation of the best: the other picture lies in front, the laws exchanged, the shape moved a little, or the laws opened up.

World, touches and lives are those of E332, 32 touches. All of this is known in the study of moving pictures (layers, tracking by competing guesses). New here is only that it joins this sheet.

| Arm | |
|---|---|
| **sheet and guesses** | E332's wide and narrow views, and the guesses, believed by how they serve |
| sheet (E332) | Without the guesses |
| sheet and shape stays | One guess whose shape does not travel, in their place. This control shows what any extra view gives |
| sheet and two laws | E332's ordinary rival in their place |
| guesses, one guess, shape stays, two laws, one law, wide, narrow | Each alone |
| shape forgotten | The guesses, their shapes wiped just before the test |
| hidden forgotten | The guesses, what is covered wiped just before the test |
| border told | Told where the thing is at every moment, and nothing else |
| told | Told everything but the patterns |

**Tests**, three of each: *apart*, *alike*, *new* as in E332, and *none*: no thing, one world with one law. Error at moments 5 to 15 and 16 to 45, and the share of places on the right side, against a shape from another world. Just watching: the same share through life.

**Pilots, seeds 1641–1650** (early/README.md). Three designs: one shape that travels, several guesses, and a doubt for every place. The last gave nothing.

**Predictions.**
1. **Apart: sheet and guesses beats the sheet of E332 by more than 0.02 at 5 to 15, and more than 0.03 later.**
2. Apart: it beats sheet and shape stays by more than 0.004 at 5 to 15 and 0.01 later. This is the gain from a shape that travels.
3. Apart: more than 75 in 100 places on the right side, more than 12 above a borrowed shape.
4. It has found a lasting thing: wiping the shape costs the guesses more than 0.005 at 5 to 15 on apart.
5. None: no harm. Sheet and guesses is at most 0.005 worse than the sheet of E332.
6. Alike: it beats the sheet of E332, by 0.002 to 0.015.
7. Most of the way remains: it closes 10 to 35 in 100 of the distance from the sheet of E332 to border told at 5 to 15.
8. What is covered matters little: wiping it costs less than 0.012.

One held-out run, with no changes to world.py, medium.py, trust.py, finding.py or run.py.

## Results, seeds 4001–4032

`python run.py results.csv 4001 4032` took 858 s. Tables in summary.txt. Two worlds rerun from committed code matched exactly.

Error at moments 5 to 15 (16 to 45).

| | apart | alike | new | none |
|---|---:|---:|---:|---:|
| sheet (E332) | 0.677 (0.666) | 0.590 (0.560) | 0.677 (0.656) | 0.493 (0.455) |
| sheet and two laws | 0.675 (0.662) | 0.587 (0.557) | 0.672 (0.646) | 0.492 (0.455) |
| sheet and shape stays | 0.663 (0.646) | 0.587 (0.558) | 0.663 (0.632) | 0.490 (0.455) |
| **sheet and guesses** | **0.649 (0.629)** | **0.582 (0.556)** | **0.659 (0.633)** | **0.488 (0.455)** |
| guesses alone | 0.658 (0.635) | 0.593 (0.572) | 0.671 (0.647) | 0.504 (0.478) |
| border told | 0.533 (0.523) | 0.519 (0.506) | 0.569 (0.536) | 0.479 (0.471) |
| told | 0.492 (0.490) | 0.473 (0.472) | 0.513 (0.503) | |

| Prediction | Result |
|---|---|
| 1. Apart: beats the sheet of E332 by more than 0.02, later 0.03 | Held: 0.028 [0.022, 0.034] and 0.038 [0.032, 0.043], in 28 and 32 of 32 worlds |
| 2. Beats sheet and shape stays by more than 0.004, later 0.01 | Held: 0.014 [0.007, 0.020] and 0.017 [0.011, 0.023]. But see below |
| 3. More than 75 in 100 on the right side, 12 above chance | Held: 80 against 61 |
| 4. Wiping the shape costs more than 0.005 | Held: 0.010 [0.002, 0.017] |
| 5. No harm where there is no thing | Held: 0.005 better |
| 6. Alike: 0.002 to 0.015 better | Held: 0.008 |
| 7. Closes 10 to 35 in 100 of the distance to border told | Held: 19, and 26 later |
| 8. Wiping what is covered costs less than 0.012 | Held: 0.004 |

**Asked after the result** (robust.py, 16 of the same worlds). "Shape stays" was one guess and the main arm four, so prediction 2 could not say which of the two helped. Joined to the sheet, at 5 to 15 and later:

| | Error | Right side |
|---|---:|---:|
| four guesses, travelling | 0.663, 0.636 | 0.79 |
| four guesses, staying (best fading) | 0.672, 0.648 | 0.74 |
| one guess, travelling | 0.675, 0.651 | 0.72 |
| one guess, staying | 0.674, 0.649 | 0.72 |
| four, travelling, the worst never replaced | 0.667, 0.640 | 0.78 |

1. **The sheet finds the thing, roughly.** Nobody says there is one. 80 places in 100 end on the right side, where a shape from another world gives 61. In two thirds of the tests it is above 80, and in about one in twelve it has not found it.
2. **It takes both: a shape that travels, and several guesses.** One travelling shape was no better than one that stays, because a wrong guess confirms itself. Replacing the worst guess added little, and may add nothing.
3. Its last idea of the shape helps, but not much. Wiped, it finds the thing again within a few moments.
4. Remembering what is covered hardly mattered.
5. **Most of the gain is still open.** Places near the border are costly: with everything else told, a shape 90 in 100 right still gave 0.60, where the true border gives 0.53 (pilots).

**Jobs handed back.** Where the border is, in part. New jobs taken on: that there are two pictures and one shape, that a shape travels with its picture, and the number of guesses. That is a lot of structure from us, so "a thing forms by itself" would be too much to say. It finds *which* thing, not *that* there can be things.

**Limits.** One thing at a time. About eight times the work of the sheet. Not independently reviewed.
