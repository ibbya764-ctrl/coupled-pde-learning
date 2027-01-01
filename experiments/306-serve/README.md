# E306 | Keep a habit that serves, leave one that does not

## Protocol, committed before seeds 1801–1816

**Question.** Can each site use its own failed expectations to release a habit the world has stopped rewarding, without erasing it?

**Serving.** A habit serves when activity reaches a site before the world does. The touch moves slowly (15 units per site), so a learned route runs ahead of it. Each touch is prepared (the site had already fired because of its neighbours within 170 units) or unprepared. An expectation with no touch within 170 units is false. `net` is prepared minus false per pass. It weighs the two equally, which is a choice.

**World.** Journey A for 10 passes, B for 10, then A for 5. They share their first 8 sites and then part. In the unreliable world a pass stops halfway with probability 0.25, so a single failure need not mean change.

**Supplied.** The E305 habit law. Each site can tell a touch from activity driven by neighbours, holds a timer for its open expectation, and remembers which link caused it. Each link holds a failure memory that adds 1 per false expectation and halves when confirmed. Once failures exceed a tolerance, that site's links move halfway back to uniform. No site is told that the world changed, and no route, phase or other site's error is available. There is no jitter or stored energy here.

**Arms.** habit_no_release learns from every firing. served_no_release learns from touches only. release_first_failure has tolerance 0, release_repeated tolerance 1. delta_0.1 and delta_0.3 are single-rate learners without expectations or release, the simple baseline.

**Predictions from pilot seeds 1601–1604.**
1. Without release, habits still raise about 8 false expectations per pass at the end of B. With repeated-failure release this is below 1 in the reliable world.
2. Release_repeated has higher net after the change than every arm without release, in both worlds.
3. Returning to A needs fewer passes than learning it did.
4. Tolerance helps little. I do not expect a clear gain over release_first_failure in the reliable world, and only a small one in the unreliable world.

One held-out run, no changes to medium.py or serve.py. The world is the unit. Seeds 1801–1804 repeat at half the time step.

## Results, seeds 1801–1816

`python serve.py results.csv 1801 1816` took 66 s. Full output in summary.txt.

| Arm | Net after the change, B then A, reliable | Same, unreliable | False per pass, last 5 of B (reliable) |
|---|---|---|---:|
| Habit, no release | 4.11, 6.80 | 1.87, 6.72 | 8.15 |
| Single rate 0.3 | 3.79, 6.55 | 1.21, 6.45 | 8.28 |
| Single rate 0.1 | 2.57, 11.19 | 6.46, 8.49 | 6.70 |
| Release after repeated failure | 10.50, 9.62 | 8.63, 8.78 | 0.00 |
| Release from the first failure | 11.30, 11.22 | 9.28, 9.78 | 0.00 |

- **Predictions 1 and 2 held.** Release beat every arm without it on net after the change. The narrowest margin was over single rate 0.1 in the unreliable world, 1.54 [1.00, 2.12], better in 14 of 16 worlds.
- **Prediction 3 held.** In the reliable world preparing 14 of 16 sites took 4 passes at first and 2 on return. Release acts on sites that fire in vain. Once the first links on the abandoned branch weaken, activity stops reaching the rest, which is left partly intact. In the unreliable world savings were 2.31 [1.31, 3.38] passes, but that count also depends on which passes stopped early and is capped by the 5-pass phase. Half-step savings there were 0.50 [-1.50, 2.50], so it is unsettled.
- **Prediction 4 was wrong in direction.** Tolerance did not help a little in the unreliable world. It cost 0.77 [0.48, 1.04] net per pass there and 1.07 in the reliable world. Each release moves links only halfway, so acting on every failure is already gradual, and waiting only delays it.

Half-step results on 1801–1804 (half_step.txt) agree on every ordering of release_repeated against the other arms.

**Limits.** The sites are told which firings are touches. The timer, the failure memory, the release rule and equal weighting of hits and misses are supplied. Serving is counted, and no downstream benefit or energy cost of preparing has been measured. Unpredictable input that never settles has not been tested. Not independently reviewed.
