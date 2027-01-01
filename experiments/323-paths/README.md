# E323 | Learning how to learn

## Protocol, committed before seeds 2901–2924

**Where this comes from.** Three things the owner said. The system should have its own learning dynamics as something it can learn about and improve. A lesson should change the pattern within the medium, so that memories are part of it and not something it looks up. And the deepest patterns may go unnoticed, because they may be the ones doing the observing.

**Question.** Can a life of small, different problems change *how* a medium learns, so that the twentieth is learned faster than the first, though no answer is ever used twice?

**World.** 64 places. A problem is a pattern of levels, met one noisy touch at a time. Half the places give unreliable touches. A life has 70 problems. In a *shared* life, problems 1–30 mix three hidden patterns in new amounts each time, problems 31–60 mix three others, and the last ten return to the first three. In a life of *nothing*, no two problems have anything in common.

**The medium.** Every problem begins with no expectation at all. Surprise at one place travels along paths and shifts what is expected elsewhere. Between problems only two things change, and both are part of the medium:
- **Paths.** Places whose expectations ended up moving together become joined, with a sign.
- **Trust.** Each place learns how reliable a touch there is, from whether two touches agree.

Nothing in the medium's expectations shows what it has learned. The lesson exists only in how surprise spreads.

| Arm | What it has |
|---|---|
| alone | Neither. Each place learns from its own touches |
| neighbours | Fixed paths to nearby places |
| old_answers | Starts each problem from a blend of old answers, the ordinary kind of memory |
| trust, paths, both | One or both of the slow changes |
| both_fast, both_slow, both_depths | Paths that change quickly, slowly, or at three depths at once |
| notices | both_depths, and it watches whether its paths have lately been a better guide than touches alone, and listens to them that far |
| rearranged | Paths just as strong, joining the wrong places |
| no_tiring | Paths do not tire with use within a problem |
| told | Knows the true patterns and reliabilities, the best possible |

**Supplied.** The rule by which paths form and tire, and the comparison in `notices`. In statistics this is learning a prior from many related problems, and `told` is the exact optimum. Every place can be joined to every other, so this is not yet a sheet with short links. That paths help in a shared life is close to certain by design. What is open is how soon, at what cost when the world changes or shares nothing, and whether that cost can be noticed from inside.

**Design history.** An earlier sketch gave every place the same reliability, and some places pure noise, which left nothing for trust to learn. The second design (`early/design1.csv`) had everything except `notices` and `rearranged`. This is the third.

**Predictions from pilot seeds 1601–1608.** Average error while first meeting the 64 places.
1. In a shared life, both_depths has less than 70% of the error of alone by problems 21–30. Trust by itself gives a small gain (below 0.06).
2. old_answers is no better than alone. Remembering answers does not help when answers never repeat.
3. rearranged is worse than trust. The arrangement carries the lesson.
4. When the patterns change, old habits hurt at first: both is worse than trust at problem 31.
5. On return to the first patterns (61–65), both_depths gains at least four times as much over trust as it did over problems 1–5. both_fast has forgotten.
6. No single speed matters much: both_depths is within 0.02 of the best single depth over the whole life and does not beat it.
7. In a life of nothing, paths do harm (both worse than trust by more than 0.05). notices removes at least 80% of that harm, and costs less than 0.02 in a shared life.

## Results, seeds 2901–2924

`python run.py results.csv 2901 2924 2` took 44 s. Full tables in summary.txt. Average error while first meeting the 64 places:

| | Problem 1 | 2–5 | 6–10 | 21–30 | New patterns, first problem | Back to the first patterns, 2–5 |
|---|---:|---:|---:|---:|---:|---:|
| Alone | 0.78 | 0.77 | 0.84 | 0.80 | 0.80 | 0.77 |
| Keeps old answers | 0.78 | 0.79 | 0.88 | 0.83 | 0.84 | 0.81 |
| Learns trust only | 0.78 | 0.76 | 0.83 | 0.77 | 0.78 | 0.74 |
| **Paths and trust, three depths** | 0.78 | 0.70 | 0.67 | **0.50** | 0.83 | 0.53 |
| The same, and notices when its paths stop helping | 0.78 | 0.71 | 0.68 | 0.51 | 0.81 | 0.54 |
| Same paths, wrong places | 0.78 | 0.77 | 0.85 | 0.81 | 0.82 | 0.79 |
| Told the truth | 0.33 | 0.33 | 0.34 | 0.34 | 0.33 | 0.33 |

All seven predictions held, the fifth only just (a gain of 0.199 against 0.049, where at least four times was predicted).

1. **It learned how to learn.** The twentieth problem was learned with well under two thirds of the error, though every problem began with no expectations and no answer was ever used twice.
2. **Keeping answers did harm. Keeping ways of changing helped.** A medium that carried its old answers forward did worse than one with no past.
3. **The lesson is in the arrangement.** The same paths at the same strengths, joining the wrong places, were worse than no paths.
4. **Habits of learning can be outgrown and can return.** When the patterns changed, the old paths hurt at first. On returning to the first patterns thirty problems later, the gain was four times that of the first five problems. Fast-changing paths had lost it.
5. **It can notice when its way of learning has stopped serving it.** Where problems shared nothing, paths did harm. A medium that kept comparing its paths with plain touch removed about nine tenths of that harm, and lost 0.002 where paths were useful. This is the owner's rule for habits, applied to the habit of learning itself.

**What did not come out.** Three depths at once were no better over the whole life than the best single depth. Their use is that nobody has to choose the depth. Noticing helped only a little straight after a change (0.009). The medium also stayed well short of the best possible (0.50 against 0.34).

**Settings.** `robust.py`, run afterwards on six held-out worlds, varied how much problems share. With one hidden pattern the error at problems 21–30 fell from 0.82 to 0.40, and with twelve only from 0.85 to 0.72. The more there is to have in common, the longer it takes to learn.

**On the deepest patterns.** Nothing the medium expects shows what it has learned, because every problem starts blank. The paths appear only in how it changes. That is by construction. What the last arm adds is that a medium need not see its paths to judge them. It only has to compare how things go with them and without.

**Limits.** Any place can be joined to any other, which a real sheet cannot do. The path rule is supplied and is a known statistical idea, learning a prior from related problems. Problems are still patterns, not activity. Not independently reviewed.
