# E315 | When is comparing alternatives worth it?

## Protocol, committed before seeds 2301–2324

**Question.** In E313 a fixed bar did as well as weighing alternatives. Does weighing win when life turns richer and poorer, so that no single setting fits?

**Life.** Three seasons of 80 moments, each with 18 fresh things on offer. Easy things leave a full mark each time. Hard ones leave half a mark. The rest are noise. A rich season has 4 easy and 4 hard, a poor one only 4 hard. Lives are rich, poor or swinging (rich, poor, rich). Room is 32 or free. The medium is E314's `core.py` with place links only.

**Arms.** All choose through the E313 pool of attention, from records kept by sites.
- `0.03` to `0.3`: a fixed hope for anything untried or seen once. After two looks a thing is worth the gain it has been bringing.
- `mood`: the same, but hope is learned. It follows what second looks have brought lately, starting at 0.3. This is the background rate that an opportunity cost needs.
- `old_formula`: E312 and E313. `random`, and `told` (knows what is learnable) as a ceiling.

**How this design came about.** Three earlier versions on seeds 1601–1612 are kept in `early/`. With equally good things on offer, weighing did no better than a fixed bar. With easy and hard things the old formula was no better than chance. With 30-moment seasons even `told` scored about 0.3, so nothing could be distinguished. Changing worlds until an idea wins would prove little, so this is the last version whatever it shows.

**Predictions from pilot seeds 1601–1608.**
1. Free room: mood is within 0.05 of the best fixed hope on average, and does not clearly beat it.
2. Limited room: mood does worse than the lowest fixed hope, 0.03. Staying with a few things protects them.
3. Mood beats old_formula in free room.
4. Told stays far ahead of everything.

Held-out run in two halves, no changes to seasons.py or core.py. Seeds 2301–2304 repeat at half the time step.

## Results, seeds 2301–2324

`python seasons.py results_a.csv 2301 2312` and `results_b.csv 2313 2324` took 507 s and 438 s. Full tables in summary.txt. Understanding, averaged over rich, poor and swinging lives, all predictions held:

| | Free room | Room 32 |
|---|---:|---:|
| random | 0.35 | 0.02 |
| old_formula | 0.45 | 0.10 |
| **mood (learned hope)** | 0.51 | 0.14 |
| fixed hope 0.03 | 0.41 | 0.24 |
| fixed hope 0.06 | 0.48 | 0.21 |
| fixed hope 0.10 | 0.51 | 0.16 |
| fixed hope 0.15 | 0.51 | 0.17 |
| fixed hope 0.30 | 0.47 | 0.19 |
| told (ceiling) | 0.86 | 0.64 |

1. **With room to spare, a medium can learn what its time is worth.** Learned hope matched the best fixed setting (0.00 [-0.02, 0.01] against 0.10) and beat settings that were too low or too high by 0.03 to 0.10, with nothing set for the world. It did not beat a well-chosen fixed setting, even in lives that swung between rich and poor.
2. **With little room, hoping for less is better.** The lowest hope won in every kind of life. It sends the medium back to what it already has, which keeps it. Learned hope was 0.10 [0.09, 0.11] worse, because it prices time and not the room that each new thing takes from the old ones.
3. **So comparing alternatives earns a modest place.** It spares someone from having to set the right level by hand. It is not shown to do better than a level set well.
4. Half of life still went to noise in poor lives (47% free, 57% limited). Telling noise from something hard needs more than two looks.

Half-step results on 2301–2304 (half_step.txt) keep every sign that matters. Comparisons near zero vary.

**Limits.** This is the fourth design (see above). The three seasons are a narrow kind of change. Not independently reviewed.
