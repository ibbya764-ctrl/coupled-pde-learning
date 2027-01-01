# E301–304 | What does a medium do when it is left alone?

## Protocol, committed before the confirmation run

This departs from the E301–304 sketch in ROADMAP.md, which proposed a linear trace fed back into the learned-frame wave. That recurrence is homogeneous, so anything after a reset would be a filter we attached. Here the medium itself gets a threshold and a store of energy. This is a new branch built on the excitable sheet of E8–13. It does not include the learned frames of E281–300.

**Question.** If a medium lives through something and is then left with no structured input, does what it does by itself carry its own past?

### Supplied
- A 16 by 16 periodic sheet. Each site has activity v, recovery w, a short trace r and stored energy e.
  `dv = sum_d C_d (v_d - v) + 4v(1-v)(v-0.16) - w + gain e`, `dw = 0.04(v-w)`, `dr = (v-r)/6`, `de = (1-e)/150 - 0.1 v^3 e`
- Four directed couplings into every site, from its neighbours, always summing to 0.1.
- One plasticity law. While a site rises, its incoming couplings move towards whichever neighbours were active just before: `dC_d = rate * rise * (0.1 r_d - C_d sum r)`. The law favours earlier-to-later links by design. It contains no stored sequence, replay step, route, target or reward.
- Experience is eight passes of a touch moving along a random 24-site path. Energy is off during experience.
- Left alone means v, w, r cleared, energy reset at random, and independent Gaussian jitter at every site (SD 0.03 per root time). Jitter has no direction or spatial structure. Only the couplings carry the past.

The recovery term in E8 was `v-2w`. With it a uniformly active site has a second stable state and never returns to rest (the old runs ended at time 32). It is `v-w` here.

### Arms
- **E301** no energy or jitter; energy alone at a strength that makes sites fire by themselves (gain 0.16); energy 0.05 with jitter.
- **E302** same wiped state and jitter with lived, naive, reversed-history, undirected (each link averaged with its reverse), scrambled (directions permuted per site) and swapped (another world's) couplings. Passive removes the threshold.
- **E303** learning stays on while alone for 6000 time units at rates 1, 0.1, 0.03, 0.01 of the original. Scrambled couplings have equal strengths and cannot replay, so lived minus scrambled measures protection by replay.
- **E304** two 15-site journeys lived alternately and sharing only their middle site. Count passages through that site which join the start of one to the end of the other. No stimulus ever does this.

### Measures
`own` is the cosine between signed link flow (neighbour fired within 12 units before, minus the reverse) when alone and during that world's experience. `other` is the mean against other worlds in the batch. `longest` is the longest unbroken in-order run along the 24-site path, `journeys` counts runs of 12 or more. `back_` versions use the reversed path. `reach8` asks whether activity at a path site foretells activity eight sites ahead more than eight behind. It needs no threshold, so it is the fair comparison for the passive arm, whose firing counts are zero by construction. `sync` is the share of firings in the busiest 5% of time. `kept` is the cosine of coupling changes with those at the start of the quiet period.

### Predictions, after a pilot on seeds 1401–1403
1. Energy alone gives a synchronous beat (sync above 0.9) with own flow near zero.
2. Lived minus other and lived minus naive own flow are both above 0.4. Median longest run is at least 20 of 24 lived and at most 8 naive. Reversed history gives negative own flow.
3. Undirected and scrambled couplings lose it. Passive reach8 is below 0.1.
4. Learning at rate 1 while alone erases the memory. Slower learning delays this. Protection by replay is small or absent, and I expect no reliable protection at rate 0.01.
5. Novel joined passages exceed those of a medium that lived only journey A.

**Seeds and stopping.** Confirmation uses 1501–1524 once, with no changes to medium.py or run.py. The world is the unit. Intervals are 5000 paired bootstrap draws, without multiplicity correction. A half time-step run on 1501–1506 checks the numerics.

**What would count against the idea.** Own flow no better than another world's, or scrambled couplings doing as well.

## Results on seeds 1501–1524

Run `python run.py results.csv 1501 1524 && python report.py results.csv > summary.txt`, with Python 3.13 and NumPy. It took 142 s on four cores. Every arm is in summary.txt and every per-world score in results.csv.

| Couplings, same jitter | Own flow | Other worlds' flow | Mean longest run of 24 |
|---|---:|---:|---:|
| Lived | 0.577 | -0.007 | 22.67 |
| Naive | -0.020 | 0.006 | 4.13 |
| Reversed history | -0.560 | 0.011 | 3.17 |
| Undirected | -0.030 | 0.007 | 9.17 |
| Scrambled | 0.007 | 0.000 | 3.71 |

- **E301.** Energy alone gave a synchronous beat (sync 0.974) with own flow 0.039.
- **E302.** Lived beat naive, scrambled and swapped couplings on own flow in all 24 worlds. Passive reach8 was -0.001.
- **E303.** At rates 1 and 0.1 the memory was gone by 6000 units. At 0.01 own flow fell from 0.482 to 0.334. Replay gave no dependable protection: lived minus scrambled `kept` was +0.019 at rate 0.03 and -0.009 at rate 0.01.
- **E304.** Novel joined passages averaged 2.79 per world against 0.63 after journey A alone. They already occurred during experience (8.38), made by the medium's own spread and not by any stimulus. The couplings hold no record of which journey is under way, so joining is blind branching.

**Limits.** The plasticity law favours earlier-to-later links, so directed replay is a consequence of a supplied law with a threshold. It is not a discovered memory mechanism. The half time-step check below corrects part of E303. Nobody has reviewed this independently. HISTORY, EVIDENCE and HANDOFF are not updated yet.

## Half time-step check, and a correction to E303

`python run.py half_step.csv 1501 1506 .05` took 291 s. Both columns use the same six worlds. Jitter draws differ between steps.

| Measure | Step 0.1 | Step 0.05 |
|---|---:|---:|
| E302 lived own flow | 0.600 | 0.580 |
| E302 lived longest run | 22.3 | 22.0 |
| E302 reversed own flow | -0.552 | -0.559 |
| E303 kept, rate 1 | 0.013 | 0.008 |
| E303 kept, rate 0.03 | 0.703 | **0.468** |
| E303 own flow, rate 0.01 | 0.349 | 0.247 |
| E304 novel joins, both journeys | 2.83 | 1.67 |

E301 and E302 hold. **The speed of forgetting in E303 does not converge.** The law learns from every rise in activity, including each sub-threshold upward step of the jitter, and the total of those steps grows as the time step shrinks. The novel-join count also fell, from few events, and should be read as present or absent only.

`gate.py` repeats 3000 units alone while learning only above activity 0.2 (gate.txt, post hoc, same six worlds).

| Rate | Learning from | Longest run, step 0.1 | Longest run, step 0.05 |
|---:|---|---:|---:|
| 1 | all rises | 3.7 | 4.7 |
| 1 | firing only | 4.2 | 4.0 |
| 0.03 | all rises | 9.5 | 7.0 |
| 0.03 | firing only | 23.3 | 21.8 |

Fast learning while alone still erases the memory. Much of the loss at slow rates came from learning on background jitter, so the E303 rates above should not be used as forgetting times. Later work should use the firing-only rule.
