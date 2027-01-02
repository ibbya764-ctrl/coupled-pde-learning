# E335 | A common language

## Protocol, committed before seeds 4101–4132

**The question.** In E333 a pattern lived in wind helped in sound, but we had given both senses the same language. Can two senses that share nothing come to understand each other?

**World.** Six kinds of happening: a change that stays, goes there and back, swings fast, middling or slowly, and one without any pattern. A happening lasts 14 steps of 8 moments. They follow each other in the world's own order. Wind and sound are those of E333 (256 arrows with 3 numbers of change, 64 pitches with 2).

**Words** (words.py). Each sense has room for twelve words. A word is what four changes in a row look like together, learned by going together (Hebb) from that sense's own life, in its own numbers. The words that served take in what happened. A word nobody uses goes to what was foreseen worst. Nobody says how many kinds there are, or which is on. A word of wind cannot be compared with a word of sound.

**Links** (find.py), found in two ways.

- **Shared moments.** 60 happenings are felt and heard at once. Words that are on together become linked.
- **Nothing shared.** The two childhoods were lived apart, in the same world. Links start from chance and grow where they agree with the links around them: if this word is that one, then what follows this should be what follows that. 40 guesses compete (E334) and the one that fits best is kept.

**The lesson.** Then the world takes a new order, in which each happening is followed by a certain other 9 times in 10. It is lived in one sense for 120 happenings. The test is in the other sense, 30 happenings of 10 steps, both ways round. Every kind is equally frequent, so only the order helps.

| Arm | |
|---|---|
| no order | The words, and how often each is used |
| lived here | The lesson lived in this same sense |
| **shared moments** | The lesson through links from shared moments |
| **nothing shared** | The lesson through links found without any |
| unrelated lives | Links sought in the same way, but the other childhood was in a world with another order |
| links shuffled | |
| … + trust | Trust (E331) between the lesson and no order, by what has been serving |

**Measures.** *Expects*: how much the sheet expects the right kind before it begins. Which word belongs to which kind is measured from outside. *Next*: the error of the next change it foresees, steps 2 to 4. And the error of the picture.

**Pilots, seeds 1601–1612** (early/README.md). Two designs: a small check without senses, and the senses. The second was changed once: slower happenings, a longer childhood, and a measure where the lesson acts, because the picture hardly moves even for a lesson lived here.

**Predictions.** Both ways round.
1. **Shared moments: expects the right kind more than no order does, by more than 0.12.**
2. **Nothing shared: by more than 0.05**, and more than links between unrelated lives give.
3. Through shared moments, at least 0.45 of what a lesson lived here gives.
4. Next change: shared moments lowers the error by more than 0.02, nothing shared by more than 0.005.
5. Without shared moments the match is sometimes wrong: in 2 to 12 of 32 worlds fewer than 0.3 of the links join the same kind.
6. The misfit that is left says whether two lives belong together: lower for the same world in at least 24 of 32.
7. With trust, wrong links do no harm: never more than 0.01 below no order in what is expected.
8. The picture hardly gains: less than 0.008 even for a lesson lived here.

**What is supplied.** That there are words of four changes, when a happening and a step begin, that links can form, and that what follows what is worth comparing.

One held-out run, with no changes to the .py files used by run.py.

## Results, seeds 4101–4132

`python run.py results.csv 4101 4132` took 1381 s. Tables in summary.txt. Two worlds rerun from committed code matched exactly.

How much the right kind is expected before it begins.

| | wind to sound | sound to wind |
|---|---:|---:|
| no order | 0.167 | 0.167 |
| lived here | 0.467 | 0.490 |
| **shared moments** | **0.358** | **0.363** |
| **nothing shared** | **0.240** | **0.236** |
| unrelated lives | 0.164 | 0.171 |
| links shuffled | 0.173 | 0.168 |

| Prediction | Result |
|---|---|
| 1. Shared moments: more than 0.12 over no order | Held: 0.190 [0.167, 0.213] and 0.196 [0.169, 0.223], in 32 of 32 worlds both ways |
| 2. Nothing shared: more than 0.05, and more than unrelated lives | Held: 0.072 [0.050, 0.096] and 0.069 [0.046, 0.094], in 27 of 32 both ways. Over unrelated lives 0.075 and 0.065 |
| 3. Shared moments give at least 0.45 of a lesson lived here | Held: 0.64 and 0.61 |
| 4. Next change: more than 0.02, and more than 0.005 | Held: 0.047 and 0.030, then 0.016 and 0.006. The last is not clear of zero [−0.001, 0.014] |
| 5. Without shared moments wrong in 2 to 12 worlds | Held: 9 |
| 6. Misfit lower for lives in the same world in at least 24 | Held: 27 |
| 7. Wrong links with trust do no harm | Held: 0.002 at most |
| 8. The picture gains less than 0.008 | Held: 0.003, even for a lesson lived here |

1. **Two senses that share nothing but time come to a common language through 60 shared moments.** 58 in 100 of the links join the same kind, where chance gives 17, and a lesson crosses at about six tenths of its worth.
2. **They can also find each other without one shared moment**, from what tends to follow what. It is much weaker: 39 in 100 of the links, and a quarter to a fifth of a lesson's worth.
3. Without shared moments it is mostly all or little. In 23 worlds the match was found and gave 0.09. In 9 it was not, and gave next to nothing.
4. **It does not know which of the two happened.** The misfit tells whether two lives belong to one world, but not whether the match is right (correlation −0.03).
5. Trust removed the small harm of wrong links, and cost about 0.01 where the links were right.
6. **The picture of the world hardly changed.** The lesson is about what comes next, and the senses see for themselves within a step or two.

**Jobs handed back.** The language of relations (E333): each sense grows its own. New jobs taken on: room for twelve words, words of four changes, that links form, and that the order of happenings is what is compared.

**Limits.** Words are about 83 in 100 pure, and five of six kinds have one of their own. Matching by what follows what is known in statistics as matching of networks. It needs the two lives to be in a world with the same order. "Unrelated lives" reused the second sense's own happenings in another order, and was not lived anew. Not independently reviewed.
