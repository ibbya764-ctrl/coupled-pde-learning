# Roadmap after E320

**Where things stand.** Each part of the loop now works alone, and they cooperate in one life. The joining test does not pass. A lesson from A exists soon after A, and is gone by the time C needs it (E317). New experience wears it away (E319), and sending dreams back to old things cost more than it saved (E320).

**What this suggests.** A lesson was treated here as one more memory competing for room. Perhaps it has to become part of how the medium learns, so that new experience passes through it and keeps it in use. These are proposals to weigh, in the order I would take them.

1. **Lessons that shape learning.** Let a pattern that has worked in several places change how quickly new places are learned, instead of only predicting in them. Everything new would then exercise it. Compare with a medium whose general learning rate is simply higher.
2. **Price room as well as time.** Learned hope (E315) counts what a moment could bring and ignores what it will push out. Charge each new thing for the room it takes from what is already understood. The limited-room result says this is where the gain should be.
3. **Worlds where connections are needed.** Place memory wins while journeys return to exactly the same sites and a few meetings suffice. Offer a world that rarely repeats a place. If patterns still do not pay there, the idea is wrong.
4. **Order of two changes** (from the earlier E311). Waits until a lesson survives long enough to be combined with another.
5. **An independent review** of E301–320, before building further on them.

---

# Roadmap after E313

**New centre, from the owner.** The medium has limited room and limited time, and should register that time spent here could have gone elsewhere. What it gives its time to gains room, and what has room shapes what it notices next.

[E312](experiments/312-its-own-time/README.md) supports this as a direction. Weighing alternatives helped most when room was limited. It also covers the curiosity test planned as E310 below.

[E313](experiments/313-own-choice/README.md) moved the choice into the sheet with no loss. Two things it left open shape the next steps. A fixed price did as well as comparing alternatives, and about 40% of life turned out to be spare.

1. **E314, do limits and spare time lead to connections?** Offer several journeys with a common shape and several without, at different amounts of room. Let the medium use its quiet moments to spread strong movement patterns (E308) and drop place habits that a shared pattern already covers. If limits favour abstraction, media with less room should come to rely on one shared memory where a roomier one keeps separate habits. The alternative is that they simply forget.
2. **E315, when is comparing worth it?** Let the world turn richer and poorer. A price tuned to one world should fail in the other, while comparing alternatives should adapt. If it does not, the simpler price wins.
3. **E316, a common language.** Remove the shared meaning of left and right from E308. Let neighbours learn to translate for each other, as in E265–300.

The plan below is kept as a record. E307, E309 and E311 stay open.

---

# Roadmap after E306

E301–306 departed from the sketch kept below. See [alone](experiments/301-alone/README.md), [practice](experiments/305-practice/README.md) and [serving](experiments/306-serve/README.md). A wider research design was then used to revise the plan. This is what it changed.

## What the recent studies do and do not cover

| Idea | Now in the sheet | Still missing |
|---|---|---|
| Separate histories | Experience in the links, an open expectation with its cause, a memory of failure | A memory of how the medium's own preparing helped or cost it |
| Prediction acts on the medium | Learned activity physically runs ahead of the touch | Evidence that preparing improves anything beyond being early, and its energy cost |
| Retention while changing | An abandoned branch goes quiet and is partly kept | A new task that needs the old method |
| Memory over many durations | Failure memory with no clock | Old and recent failures count alike. Test a fading bank only if that causes errors |
| Choosing a question | Failure memory marks where expectations break | Using that map to choose where to look |
| Geometric abstraction | Nothing. Every memory belongs to fixed sites | Separating what changes from where it happened |

## Next, in order

1. **E307, does preparing serve?** From a copied state, switch off only the medium's own run-ahead and give both copies the same future. Compare recovery time, missed or late touches and activity spent. Then swap only the failure memories of two media with identical experience. Willingness to prepare should follow the swapped memory. If a plain running error does as well, keep that.
2. **E308, the same pattern elsewhere.** Practise a journey, then meet the same shape moved or turned, an unrelated shape of equal length, and the same shape with no prior practice. The present sheet should show no advantage, and recording that gives a baseline. Then let activity carry its recent change of direction and let links learn in that space as well as in place. This supplies a shared rule across sites, so label it and compare with a directly shared table.
3. **E309, A, B, C, then A.** C needs A's turns in unfamiliar places. Fixed storage, matched learners without A, and the cost of returning.
4. **E310, curiosity without static.** Offer a learnable region, a mastered one and pure noise. Let the change in local failure choose the next place to look. Compare with random choice, most recent error and largest error. Largest error should be trapped by noise.
5. **E311, order of two changes.** Cue two changes in sequence with the input removed and score unseen ordered pairs. This starts the route to mathematical imagination and depends on E308 succeeding.

**Differences from the research design.** It lists five histories. We keep three until a held-out test needs another. It puts replay and preparation before transfer, and so do we, but a transfer failure is recorded early because it decides whether this sheet can ever reach abstraction. Patience with failure, which seemed wise, was worse than gradual release in E306.

**For every addition**, name the job it does for the medium, and say what removing it would take.

---

# Earlier roadmap, after E300

These are proposed experiments. Record changes before looking at held-out outcomes.

## E301–304 · Can memory restart an experience?

**Hypothesis.** A slow field driven by local experience can seed activity specific to the remembered event after a complete wave reset. The existing homogeneous recurrence cannot do this.

- **E301, baseline.** Copy E297 into a new folder. Reproduce the silent reset at tick 128. Measure decay without reset and verify that changing a snapshot cannot affect the live run.
- **E302, minimal coupling.** Let a slow local trace feed back into the fast field. Begin with a linear leaky trace. Check whether its response is completely predicted by a passive linear filter. Label direct feedback as supplied.
- **E303, specificity.** Expose the grid to two independent histories. Clear both wave states, retain or swap memories, and measure which history predicts subsequent activity. Include zero memory, shuffled memory, equal-norm noise and an explicit replay positive control. Distinguish a sustained oscillation from reactivation of a particular event.
- **E304, utility.** Test whether this activity improves prediction on fresh examples of the same rule and reduces interference when a previous rule returns. Report energy, peak amplitude and computational cost.

Use pilot seeds 1401–1403 and reserve 1501–1524 for confirmation after freezing configuration. Use a fresh geometry for each replicate, with E293 training as the starting procedure. Keep a disjoint evaluation stream. Record any seed reuse. Validate first on ordinary and twisted fields. Vary the clock and resolution before claiming a general mechanism.

**Decision.** Report similarity to the correct history minus similarity to a matched distractor over a fixed post-reset window. Compare against the strongest passive control with paired uncertainty across seeds. Check fresh-pulse error separately. If similarity improves but transfer does not, record recall only. If results depend on a chosen restart tick, label the trigger external. Nonzero output alone is not replay.

## Later work

- Separate numerical dispersion from learned transport by grid refinement and independent solvers.
- Replace hand-chosen horizontal paths with two-dimensional spreading. Measure energy outside the intended route and include local defects.
- Compare multi-rate, log-time and ordinary memory at matched storage. Test delay scaling and catastrophic interference.
- Revisit geometry using signals outside the original harmonic family. Remove fixed coordinate counts and compare against simpler linear and nearest-neighbour controls.
- Test whether internally generated transformations can be reused across sensor bases without supplying a polynomial composition module.

Each line is a hypothesis until a versioned experiment and independent check support it.
