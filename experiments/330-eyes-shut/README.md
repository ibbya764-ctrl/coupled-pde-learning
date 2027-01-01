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

## Results, seeds 3601–3632

`python run.py results.csv 3601 3632` took 442 s, then `python watch.py watch.csv 3601 3632`. Tables in summary.txt (`python report.py results.csv.gz`). Two worlds rerun from committed code matched exactly.

How wrong the picture is, where order matters. 1 is an empty picture, and told is the floor.

| Each change shown for | 4 | 8 | 20 | 8, imagined for 15 |
|---|---:|---:|---:|---:|
| **its own way (twice)** | 0.74 | 0.57 | 0.46 | 0.94 |
| course relived once | 0.87 | 0.62 | 0.47 | 1.19 |
| copies, swapped by us | 0.79 | 0.71 | 0.66 | 1.85 |
| wrong order | 1.06 | 1.07 | 1.11 | 1.10 |
| average of its laws | 0.96 | 0.85 | 0.83 | 1.01 |
| own way, no past (quick) | 0.82 | 0.61 | 0.46 | 1.03 |
| told, averaged | 0.77 | 0.77 | 0.77 | 0.96 |
| told, in order | 0.33 | 0.33 | 0.33 | 0.33 |

| Prediction | Result |
|---|---|
| 1. Beats the wrong order, the average and copies | Held: by 0.490 [0.466, 0.515], 0.292 [0.277, 0.306] and 0.127 [0.109, 0.147], each in 32 of 32 worlds. Where order is nothing, swapping cost 0.039 |
| 2. Beats being told both laws averaged, after 8 and 20 shown | Held: by 0.198 and 0.313 |
| 3. Its past closes at least 15% | **Failed, narrowly**: 14% [10, 19]. Shuffled was worse than quick, as predicted |
| 4. Twice beats once | Held: by 0.063 [0.055, 0.072], and 0.210 [0.169, 0.255] in long dreams |
| 5. It knows something of when it is lost | **Held in part.** Rank correlation 0.57 over all lengths. Within one length it was 0.40, 0.27 and 0.24, but only 0.16 in long dreams, below the 0.2 predicted. Copies were worse than empty in 76% of long dreams, and its own way in 20% |
| 6. The ordinary estimate is better by 0 to 0.02 | Held: 0.006 |
| 7. In its own dreams, ways of no real kind grow | Held: by 0.055, where the world shrank them by 0.011 |

1. **It can put two changes in order that it never met in order, with no rule for it.** Running one law after another is what the medium does anyway. Order showed up exactly where the world makes it matter.
2. **Reliving how its law went beats using a tidy copy of where its law ended.** One copy carries the errors of one moment. A course passes through many, and they partly cancel. Nobody tells the sheet where one change stopped and the next began.
3. **Imagining twice is a cheap sense of doubt.** It stops most wild pictures. It says little about which of two dreams of the same length is the worse, and least of all when it has gone far.
4. **A whole life helped little here.** It was worth 0.076 after four moments shown, 0.040 after eight and nothing clear after twenty. Most of the skill comes from what it has just been shown.
5. **Long dreams fail.** After fifteen moments of each change its picture is barely better than none.

**Just watching: shut in with its own dreams.** After 2400 moments its usual law had drifted well away from where life left it (size 0.33 to 0.54), and ways that belong to no real kind had nearly doubled (0.065 to 0.120). The same time in the world trimmed them (to 0.054). It became slightly worse at everything measured, by 0.003 to 0.008. Practising only on itself deepened its own accidents. It did so slowly, and did not break it.

**Checks.** `robust.py`, run afterwards on twelve of the same worlds with one law for the sheet.
- Three changes in a row, which was not in the protocol, also came out in the right order: 0.59, against 0.88 when relived backwards.
- On these twelve worlds the help from a past was not clear at all (0.009 [−0.007, 0.024]), and it was largest when life had also held pairs (0.025).
- Second thoughts two moments later were better than none (0.544) or four (0.559). Fading mattered little in short dreams.

**Jobs handed back.** The rule for combining (E217), and saying when one change ends and the next begins. New jobs taken on: how long a course it remembers, how fast to relive it, how much later its second thoughts come, when to shut its eyes, and what picture to start from.

**Limits.** To relive a course each place has to remember its last 8 to 40 laws of twenty numbers, which is a lot for a simple place. It imagines only when asked, and nothing depends on the picture. All changes are the same over the whole sheet. Running known laws in order is what any simulator does. What is new here is only that the laws were learned by living and the order came from its own memory. Not independently reviewed.
