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
