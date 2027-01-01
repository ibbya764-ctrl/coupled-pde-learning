# E321 | Can a medium find a fault in itself?

The plan below was read and approved by the owner before anything was built. The protocol and predictions that follow it were committed before seeds 2701–2724.

## The question

The deepest and slowest parts of a medium shape everything it perceives, so a fault there should look like a fact about the world. Can the medium notice that many separate errors share one cause, correct that cause once, and place it correctly in itself or in the world?

## Why clocks

Each part has its own clock. That is the deep thing everything else is judged by. Things in the world have rhythms, such as short, long, short. If a part's clock starts to run fast, every familiar thing seems to have slowed by the same proportion. Nothing local looks broken. This puts four ideas in one setting: memory on several time scales, the blind spot, changing oneself, and lessons passed as relations.

A clock that has always been fast is only a different unit, and nothing is wrong with it. So the fault has to be a *change*, or show up where two parts compare.

## The medium

| Layer | Holds | Changes |
|---|---|---|
| Fast | When the next beat of this thing is due | Within a few beats |
| Middle | How fast things in this region are going lately | Over several things |
| Deep | The part's own clock | Very slowly |

All layers follow one rule and differ only in speed. Each passes upward only the error that persists. A lesson lives in the clock and the expectations that run on it, with no table to look things up in.

**Supplied.** The three layers and their speeds, that clocks can be adjusted, and what messages may contain. **Not supplied.** That a fault exists, when it happens, where it is, or that separate errors are connected.

## What goes wrong, halfway through life

| Change | Right answer |
|---|---|
| One thing changes its rhythm | Relearn that thing and nothing else |
| The whole world slows | Expect slower. Leave the clock alone |
| One region's clock drifts | Correct that clock |
| Several regions' clocks drift together (25, 50, 75, 100%) | Correct them if anything can reveal it |
| Nothing | Change nothing deep |

The second and last rows matter most. To a single part, a slowed world and its own fast clock give identical input. If a medium "finds its fault" when the world was to blame, it has found nothing.

## What is compared

1. **Same make or mixed.** Drift strikes parts of one make together. A medium of one make drifts as a whole. In a mixed medium only some parts do.
2. **What parts tell each other.** Nothing, raw times ("it took 12"), relations ("twice as long as the one before"), or both.
3. **How freely it may change its own clock.** Never, freely, or only as far as it has *earned*. To earn it, a part predicts what a small nudge of its clock would do to its errors, makes the nudge, and keeps it if the prediction held. Otherwise it undoes the nudge.
4. **Simpler rivals.** Relearning each thing separately, one faster learning rate everywhere, and plain averaging with neighbours. Plus a medium that is told the answer, as a ceiling.

## What is measured

- **Found as one thing.** After meeting only some familiar things since the change, are the others already right?
- **Blamed correctly.** How far the clock moved, against how far it should have.
- **Damage.** What changing itself spoiled when nothing deep was wrong.
- **Lessons passed.** How well a part handles a rhythm that only another part has met.

## What I expect, and what is nearly certain

*Nearly certain from the design, so not discoveries:*
- When every part drifts together, no medium can tell that from a slower world. It can still gain by making one deep correction.
- When parts disagree, comparing reveals a difference, and that alone does not say who is right.

*Open:*
1. The layers find a shared cause by themselves, so unmet things are corrected before they are met again. Relearning separately cannot do this.
2. A mixed medium corrects the right parts while the drifted ones are a minority, and is led the wrong way once they are a majority.
3. **Relations carry lessons and hide the fault.** "Twice as long" is true on any clock, so lessons pass between parts that never agreed on a unit. For the same reason a drifted clock cannot be seen in it. Raw times do the opposite. Only a medium that uses both should manage both.
4. Earning change is slower than changing freely, and does less damage when one thing or nothing has changed.

**Where the idea would fail.** If plain averaging with neighbours does as well, the layers add nothing. If a single faster learning rate does as well, depth adds nothing. If the medium of one make does as well when a minority-sized drift strikes it, difference adds nothing.

## Stages and stopping

1. **Bare version.** Places with clocks and rhythms, no waves. Cheap, and it shows whether the logic holds.
2. **In the sheet.** The clock becomes how quickly a place recovers after firing, which is part of the medium. Only if stage 1 supports expectations 1 and 3.

Pilot seeds 1601–1612. Held-out 2701–2724, opened once. At most three pilot designs, all kept. If the third shows nothing, it is written up as a failure.

## Protocol for stage 1, after the pilot

`clocks.py`, 16 parts on a 4 x 4 torus, 9 things with 3 beats each, 800 events before the change and 2400 after. An event reaches one part and its four neighbours. Everything is in log time, where "twice as long" is a difference. Changes are a factor of 1.5 either way. The world's pace also wanders by 15% throughout. Times are noisy by 4%.

**How blame is assigned (`compare`).** A part holds itself at fault only as far as two witnesses agree: its own past (everything familiar now seems off by the same amount) and its neighbours (they read the same event differently from before). Off from my past but in step with my neighbours means the world changed. Out of step with a neighbour while nothing seems off to me means the neighbour changed. This rule is supplied.

| Arm | What it does |
|---|---|
| separate, separate_fast | Relearns each thing on its own, at two speeds |
| no_deep | Adds the middle layer and never touches its clock |
| persist | Passes whatever lasts in the middle layer to the clock, asking nobody |
| average | Moves its clock towards its neighbours |
| compare | As above |
| ..._earned | Nudges, waits for six events, keeps the nudge only if it did what was predicted, and learns from it how its clock responds |
| told | Knows the answer |
| compare (relations), (silent) | Neighbours say only how beats compare with one another, or nothing |
| compare_used_to_it, compare_bends | Gets used to neighbours faster. Familiar expectations bend faster |

Two additions to the plan. In `relay` every part drifts once, a quarter at a time and each quarter its own way. In the `unknown` half, parts do not know how their clock responds to adjustment, and for some it responds backwards.

**How this design came about.** Three pilot designs on seeds 1601–1608, the limit set above. All are in `early/`, where 2b is design 2 with a longer life and the relay. In the first, parts got used to their neighbours' drift before they could act on it. In the second, familiar expectations bent to fit the fault and hid it. This is the third.

**Predictions.**
1. With a middle layer, unmet things are largely right already. Relearning separately leaves an error about five times as large at either speed. A lesson not met since before the change also stays valid.
2. Moving the clock does **not** improve a part's own predictions. no_deep predicts as well as compare. Correct blame matters only between parts: after the relay, lessons passed in translated raw times are worse under no_deep.
3. Persist blames itself for a slower world. Compare and average do not.
4. Compare spoils healthy parts less than average does, at every share up to 75%, and corrects drifted parts better at 50 and 75%. This replaces the plan's guess that a majority would lead it the wrong way.
5. When every part drifts together, nobody corrects anything except persist, which cannot tell that case from a slower world.
6. In relay, compare keeps most parts near their original clocks, though every one of them has failed.
7. Relations pass lessons with no translation as well as translated raw times do or better, and a medium that hears only relations corrects nothing.
8. When a part does not know how its clock responds, changing freely runs away. Earning change stays stable and corrects part of the fault. When it does know, earning is slower than changing freely.

## Protocol for stage 2, the sheet

`sheet.py`. 256 places on a 16 x 16 torus, each with a thing of its own that returns at its own interval. A place keeps time by a trace that fades at its own rate. That rate is its clock and part of the medium. **No rule says what a fault is.** Two fields gather the same surprise. One is narrow (surprise reaches about 2 places) and one is as wide as the sheet. The clock slowly takes over whatever stays in the narrow field. This is the bank of fields from section 2 of the owner's research design, with width and slowness together.

**Changes.** Nothing, one in 32 things, the whole world, or the clocks in 1, 4, 8, 12 or 16 of 16 blocks. Also the same number of places scattered singly.

**Arms.** whole. no_wide, no_narrow, no_deep (clock never moves), separate (each place alone). same_width (both fields narrow). own_past adds a rule to whole: move the clock only where things are really off here, given both fields.

Widths and strengths come from one scan on seeds 1601–1602 (`early/scan.csv`), where width mattered most and slowness hardly at all.

**Predictions from seeds 1601–1604.**
1. **Breadth tells self from world.** When the world slows, whole leaves its clocks nearly alone (below 0.15), while no_wide moves them by about the full amount. When a quarter of the sheet drifts, whole corrects more than half of it.
2. Whole follows the majority. At 75% it moves healthy clocks by more than 0.4. own_past reduces that and does not correct the drifted ones much better.
3. no_wide corrects any drift best, and cannot tell it from a slower world.
4. Places not yet touched since the change are partly corrected already, more so the larger the drifted patch. Scattered faults gain least from their neighbours.
5. no_deep predicts as well as whole. As in stage 1, moving the clock gives nothing to prediction by itself.

Held-out seeds 2725–2748, one run, no changes to sheet.py.

## Results

Stage 1 ran once on seeds 2701–2724 (`run.py results_2701.csv 2701 2708`, then 2709–2716 and 2717–2724). Stage 2 ran once on seeds 2725–2748 (`sheet.py sheet_results.csv 2725 2748 2`). Full tables are in summary.txt and sheet_summary.txt. All predictions of both stages held, though 6 in stage 1 turned out not to be special to `compare`.

**Separate parts.** Share of the fault left, and how far healthy clocks were moved, both out of 1:

| Who drifted | Averaging: fault left | Averaging: healthy moved | Comparing: fault left | Comparing: healthy moved |
|---|---:|---:|---:|---:|
| A quarter | 0.32 | 0.24 | 0.30 | 0.09 |
| Half | 0.55 | 0.47 | 0.44 | 0.17 |
| Three quarters | 0.77 | 0.70 | 0.65 | 0.25 |
| Everyone | 1.00 | – | 1.00 | – |
| Nobody, the world slowed | – | 0.03 | – | 0.00 |

**The sheet, with no rule for blame.** Two fields gather the same surprise, one narrow and one wide, and the clock follows the narrow one:

| | Fault left, a quarter drifted | Clocks wrongly moved when the world slowed |
|---|---:|---:|
| Narrow and wide fields | 0.33 | 0.07 |
| Narrow only | 0.13 | 0.96 |
| Wide only, or no slow layer | 1.00 | 0.00 |

1. **Breadth can tell self from world.** With only its own surprise to go on, a place cannot know whether it has changed or the world has. A surprise shared by the whole sheet fills the wide field and leaves the clocks alone. A local one stays in the narrow field and corrects them. The clocks then sort out the blame with no rule that names a fault.
2. **A shared cause should be found once.** With a layer for "how everything here is going lately", error on familiar things not yet met since the change was 0.07, against 0.43 when each was relearned separately.
3. **What everyone shares cannot be seen.** When every part drifted together nothing was corrected, in either stage. Only a medium that blames itself for everything moved, and it moved just as far when the world was what had changed. This is a matter of logic. It fits the owner's remark that the deepest patterns may escape notice because they do the observing.
4. **The past is a second witness.** A part that weighs its own history as well as its neighbours was not simply overruled by a faulty majority, as my plan expected. The sheet has no such witness and follows the majority: at three quarters drifted it moved healthy clocks by 0.60. Adding one brought that to 0.33.
5. **When you do not know how you work, test small changes.** In the other half of the worlds, parts did not know how their clock responds to adjustment. Every way of changing freely ran away. Parts that nudged, waited and kept only what worked stayed stable and removed 44% [36%, 53%] of the fault.

**What did not come out.** Blaming correctly did not improve a part's own predictions at all. A wrong clock and a slower world have the same effect on them. It mattered only for lessons passed between parts, and there simple averaging did slightly better than comparing (0.02 against 0.04 after everyone had drifted in turn), and so nearly did a medium that blames itself for everything (0.04). A medium that never adjusts had 0.21. So the benefit shown is from staying in step. I have not shown a benefit from knowing who is at fault.

**Relations.** A lesson told as how beats compare with one another needed no agreed clock at all (0.02 in every case). That is by construction. The price is that a medium told only relations never learned that its clocks had drifted.

**Checks.** After the held-out run, `robust.py` varied field widths, strengths and the speed of the clock on eight held-out worlds. Fault left stayed between 0.31 and 0.40, and clocks wrongly moved between 0.07 and 0.12.

**Limits.** The fields, widths and learning rules are supplied. A place meets a single thing, and the sheet is scored on its clocks and not on any task. Fields settle instantly. Numbers capped at 9 in the tables mean a runaway. Not independently reviewed.
