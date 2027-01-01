# E330 | Eyes shut

## Protocol, committed before seeds 3601–3632

**The question.** A sheet has only ever lived one change at a time. It is shown one change, then another. Then it sees a new pattern once, its eyes are shut, and it has to imagine what those two changes, in that order, would do to it. Can it, with no rule for combining them? And does it know when it is lost?

This is the "order of two changes" experiment from the owner's design file.

**World** (world.py). As in E329: every place holds an arrow, and a law moves the whole pattern. There are four kinds: drift along, drift across, turn, and *flatten* (the east-west part of each arrow fades). In life exactly one is on at a time. Turning then flattening gives a different result from flattening then turning. For other pairs the order makes no difference, which serves as a control. The sheet feels 16 of 256 places a moment.

**Sheet** (medium.py, a copy of E329). Its settings are E329's. New here is only how it imagines (dream.py).
- **Course.** While it is shown the two changes, each place's law takes a course. To imagine, every place relives that course on the new picture, faster. Nobody tells it where one change ended and the next began.
- **Twice.** It relives the course a second time, using what it had come to think two moments later. Where the two pictures agree, it trusts them. Where they do not, its picture fades.

**Ways of imagining, compared**

| | |
|---|---|
| twice | The sheet's own way |
| once | The course relived once, no fading |
| copies | We copy its law at the end of each change, and run one and then the other. We hold the copies and say when to swap |
| wrong order | The two halves of its course swapped |
| average | The average of its laws, all the way |
| first only, second only | One change, then nothing |
| told | The true laws, in order. What remains wrong comes from the blurred look |
| told, average | The true laws, averaged |

**Arms.** sheet, quick (same life, no slow part), shuffled, and whole (one law for all places, an ordinary estimate).

**Tests.** Four pairs, three trials each. Each change is shown for 4, 8 or 20 moments and imagined for 5. In a long version it is shown for 8 and imagined for 15. The picture is fixed before the answer. Nothing else disturbs the answer, so it holds no luck. The measure is how wrong the picture is at the end, as a share of the answer's size. 1 is an empty picture.

**Just watching** (watch.py). After its life a sheet is shut in with its own dreams for up to 2400 moments and learns from them as if they were the world. What sinks in?

**Pilots, seeds 1617–1624.** Three designs, all the plan allows. The first ran copies of the laws and judged its own doubt from how unsure it was of its law. The second relived the course, and learned what its doubt was worth by checking short dreams against the world. That doubt said little about which pictures were wrong. The third is the one above. Reliving turned out better than running copies, which I had not expected. `test.py` holds the checks made before any result, and all pass.

**Predictions.** Shown for 4, 8 and 20 together unless said otherwise, and sheet's own way.
1. **Where order matters, its picture beats the wrong order by more than 0.35, the average by more than 0.2, and copies by more than 0.1.** Where order is nothing, the wrong order costs less than 0.1.
2. Where order matters, and after 8 and 20 moments shown, it also beats being told the two true laws averaged.
3. **Its past helps**: it closes at least 15% of the distance from quick to told (the pilot gave 23% [15, 29]). Shuffled is worse than quick.
4. Imagining twice beats once by more than 0.03, and by more than 0.1 in long dreams.
5. **It knows something of when it is lost**: how much its two pictures disagree goes with how wrong it is, with a rank correlation above 0.5 over all lengths and above 0.2 within each. In long dreams, copies are worse than an empty picture more than 75% of the time, and its own way less than 30%.
6. The ordinary estimate does a little better than the sheet, by 0 to 0.02.
7. Shut in with its own dreams, ways that belong to no real kind grow, where more of the world would shrink them.

One held-out run, with no changes to world.py, medium.py, dream.py, run.py or watch.py.
