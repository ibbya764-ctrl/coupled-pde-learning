# E312 | What is worth its time?

## Protocol, committed before seeds 2001–2024

**Question.** Time spent on one thing could have gone to another. Does a medium that weighs this understand its world better than one that does not, and does limited room make it matter more?

**World.** Nine things go on at once, each a journey of 8 touches: three new and learnable, three known at birth, and three that are pure noise (a fresh random journey every time). Life is 72 moments. In each moment the medium attends one thing and misses the rest. After moment 36 one new and one known thing change for good.

**Room.** Free, or limited: habit strength over the whole sheet shares a budget of 32, where holding all six real things fully takes 42. Over budget, every habit gives way in proportion.

**Supplied.** The E306 habit and release laws. The list of things, the memory of how well each was last expected, and the choice of the highest value are all supplied outside the sheet. The medium weighs its options because we wrote the rule. It has not discovered the idea.

| Arm | How it uses its time |
|---|---|
| turns, random | Fair shares, or chance |
| stay_until_done | Keeps at a thing until it is understood |
| biggest_surprise | Goes where it was last most surprised |
| equal_pull | Recent progress, plus an equal pull towards anything left alone |
| opportunity | Recent progress, plus a pull in proportion to how well a thing came to be understood |
| opportunity+clock | Each site's own time runs up to 2x faster when surprised, 0.3x when things are as expected. This scales learning and giving way |
| opportunity+mortal | Pull towards things left alone fades as life runs out |
| opportunity+rest | Every fourth moment is spent alone, as in E305 |
| told | Ceiling. Knows which things are noise |

**Measure.** Understanding: each real thing is met once with learning off, (prepared - false)/7, after 12, 24, 36, 48 and 72 moments. The main outcome is the mean of these five over the whole life, paired by world.

**Predictions from pilot seeds 1601–1604.** The first rule (equal_pull) was revised once on these worlds, see `early/`.
1. stay_until_done and biggest_surprise spend over 70% of life on noise and do worse than taking turns.
2. In limited room, opportunity beats turns.
3. Opportunity spends less time on noise than equal_pull. Any gain in understanding will be small.
4. In free room, any advantage of opportunity over turns shows at moment 24 and is gone by 72.
5. The inner clock helps after the world changes (moment 48), in both rooms.
6. Rest hurts in both rooms. Alone, the medium invents habits that crowd out real ones.
7. Knowing that life is finite does not help.
8. Told stays clearly ahead of opportunity.

One held-out run, no changes to life.py or medium.py. Seeds 2001–2004 repeat at half the time step.

## Results, seeds 2001–2024

`python life.py results.csv 2001 2024` took 339 s. Full tables in summary.txt. Understanding averaged over the whole life:

| Arm | Free room | Limited room | Life spent on noise (limited) |
|---|---:|---:|---:|
| turns | 0.79 | 0.50 | 33% |
| random | 0.76 | 0.53 | 32% |
| stay_until_done | 0.49 | 0.36 | 92% |
| biggest_surprise | 0.54 | 0.21 | 79% |
| equal_pull | 0.83 | 0.50 | 31% |
| opportunity | 0.83 | 0.63 | 23% |
| opportunity+clock | 0.90 | 0.70 | 22% |
| opportunity+mortal | 0.86 | 0.52 | 24% |
| opportunity+rest | -0.22 | 0.04 | 20% |
| told (ceiling) | 1.00 | 1.00 | 0% |

| Prediction | Outcome |
|---|---|
| 1. Persistence and chasing surprise get trapped | Held |
| 2. Opportunity beats turns in limited room | Held. +0.13 [0.11, 0.16], 24 of 24 worlds |
| 3. Less noise than equal_pull, small gain | Less noise in both rooms. No gain in free room, but +0.13 [0.11, 0.14] in limited room, more than expected |
| 4. Free-room advantage is early and gone by 72 | Held. +0.19 at 24, none at 72 |
| 5. Clock helps at moment 48 in both rooms | Held in free room. Not established in limited room, +0.05 [-0.00, 0.11]. Over the whole life it was +0.07 in both |
| 6. Rest hurts | Held, severely |
| 7. Knowing life is finite does not help | Wrong in free room (+0.03). In limited room it hurt (-0.11) |
| 8. Told stays clearly ahead | Held |

**Is the clock only faster learning?** `fast.py` compares it with learning faster everywhere (post hoc, seeds 2001–2016, fast.txt). In free room it is no better than always learning 1.5 or 2 times faster. In limited room it beats them by 0.09 [0.06, 0.12] and 0.12 [0.08, 0.16]. Speed has no cost when room is free. When room is short, learning fast everywhere also writes noise over what was known.

**Reading.** Limits are what make the weighing matter. With free room, sharing time out equally gets there in the end. With limited room, time on noise also takes ground from real understanding.

Half-step results on 2001–2004 (half_step.txt) agree on every comparison above in direction, except that clock against plain at moment 48 in limited room stays uncertain. Rest in free room is far less harmful there (0.06 against -0.22), so its size should not be trusted.

**Limits.** The weighing is a bookkeeping rule outside the sheet with a list of nine things. Noise here is complete and never becomes learnable. Mortal is one arbitrary rule, as is rest on a fixed schedule. Opportunity still wasted over a fifth of life on noise. The budget and the constants were set by hand and not scanned. Not independently reviewed.
