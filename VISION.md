# Research vision

The central question is how much structure can arise from a small set of local laws. A successful system would use the same evolving medium to perceive an event, anticipate its consequences, change its response and preserve what it learned. The test of an abstraction is whether the system can use it in a new situation.

## What we are looking for

Simple local laws produce very different things depending on how matter is arranged and what flows through it. The working bet is that the interesting capacities live in a loop. Experience shapes the medium, the medium's own activity reshapes it again, and it meets the world differently next time. This is a bet, and a small simulation may never show it.

Ten ideas guide the next experiments. Each is a hypothesis. The last four came out of the conversation after E320, mostly from the owner, and none has been tested.

1. **A system becomes what it practises.** What repeats should sink in, and a one-off event should leave a shallower mark. Structure should outlast the activity that made it. Practice includes the system's own replay as well as outside experience. Repetition alone ties a memory to its place. Variety or quiet replay frees what is general in it (E314).
2. **Habit needs a release.** Persistence lets learning build on itself. The same persistence can entrench something obsolete. Resistance to change is a cost to keep low, not a goal. A habit that serves should be kept and refined. One that stops serving should loosen, without being erased. Serving means it prepares the medium for what actually arrives, compared with not preparing.
3. **Surprise shows where understanding ends.** A failed expectation marks a place, a context and a direction in which the system is wrong. That should guide where it looks and practises next, as well as how much it changes. Pure noise is always surprising and teaches nothing. Surprise that shrinks with practice marks something learnable. Surprise that never shrinks should lose its pull. Left to habit alone, attention settled on noise (E313), because noise never stops offering a little change.
4. **The same pattern should be recognised in unfamiliar clothing.** A method learned in one place should shorten learning in another that shares its structure and not its appearance. Memories tied to fixed sites cannot do this, so what changes must become separable from where it happened. Parts must also mean the same thing by what they say, which they can learn from events they share (E316).
5. **Recall must earn its place.** Replay counts as useful when it improves a later prediction or reduces relearning. Imagination with no limits and no world to answer it turns into false expectation (E314, E317).
6. **Limits give things worth.** With endless room and time nothing has to matter. With limited room, holding one habit means not holding another. With limited time, attending here means missing something elsewhere. The medium should come to register that cost itself. Scarcity makes connections pay, since one pattern that covers several situations takes less room than several memories. It did not create them (E314).
7. **A memory is part of the medium, not something it has.** A lesson should change the shape that everything new passes through. An event can fade while the way of understanding it stays. The patterns of E314 to E320 were closer to a table that places consulted, which is one reading of why they competed for room and faded.
8. **It should learn how it learns.** How fast to change, when to let go and what to revisit are still set by hand. They should become slow properties of the medium, shaped by whether earlier changes lasted and helped. Surprise alone is a poor guide, because noise always surprises.
9. **Depth is slowness, and the deepest layer is the one looking.** The same rule may run at many speeds, each layer taking in only what persists in the faster one. Deep things change slowly and are never locked. A slow layer can watch a fast one, and nothing watches the slowest, so its faults look like facts about the world. It might glimpse them when unlike situations go wrong in the same way, or where parts that differ disagree. What all parts share stays invisible from inside. The medium should earn the right to change a deep part by first predicting what a small change would do.
10. **Lessons may travel as relations.** "Twice as long as before", "the reverse of that" and "back where it began" hold whatever units or sense of direction a part uses. Parts could then share a lesson without first becoming alike, and the same relation could be caught in a different domain. What a relation leaves out cannot be said in it, so parts also need to compare directly. A relation loose enough to fit everything explains nothing. It counts only when it improves a prediction in the new place.

**Test that joins them.** Learn A, then a conflicting B, then a new C that needs A's method with unfamiliar inputs, then return to A. Measure what was kept, how quickly B was learned, whether C was faster than for a matched learner without A, and the cost of returning. Begin with two separate histories, what happened and where expectation failed, and add another only when it improves held-out results. A first version of this test did not pass (E317).

## The current mechanism

Each site stores a local matrix W mapping eight internal channels to sixteen sensors. Neighbours exchange activity. A local update changes W using reconstruction error and incoming activity. The later experiments freeze this initial geometry and adapt a transport copy V. Neighbouring sites interact through Cᵢⱼ = Vᵢ Vⱼᵀ.

The wave state follows a second-order discrete recurrence with a local mass matrix M. Each step sums mapped neighbour activity, applies the inverse mass and subtracts the preceding wave state. A slow trace can integrate the mismatch between a local signal and its short echo. In E300 neither the geometry nor the trace can generate a wave from exact rest. That makes a silent reset a strong negative control.

The current topology, channel count, update rule, numerical clock and mass stabilisation were designed. Shared coordinates and their observed response to twisted experiences are candidate emergent properties. A continuum interpretation still needs resolution and time-step tests.

## Long-term aims

1. **Predictive preparation.** Let an anticipated state influence the actual medium. Score the benefit on arrival and the cost of a wrong prediction. Compare against an equally expensive predictor with no feedback.
2. **Memory across scales.** Test whether multiple relaxation times or log-time storage improve delayed recall. Require performance over rescaled time intervals. Preserve old procedures while learning new ones and measure interference.
3. **Geometric abstraction.** Begin with minimal local interactions and ask whether equivalence, periodicity, transport, composition and eventually new representations become useful to the learner. Keep symbolic solvers and fitted probes outside the learner unless explicitly labelled as controls.
4. **Self-organisation.** Explore the emergence of pathways, specialised regions and changing effective dimension. Compare fixed and changing connectivity at equal parameter and energy budgets.
5. **Autonomous experimentation.** Ask whether internal activity generates useful tests, measures their consequences and selects what to revisit. Novel activity alone is insufficient evidence.

Each milestone should remove one supplied mechanism or identify why it is still needed. Connections to predictive representation learning, biological memory and geometry motivate hypotheses. They carry no independent evidential weight.
