# Research vision

The central question is how much structure can arise from a small set of local laws. A successful system would use the same evolving medium to perceive an event, anticipate its consequences, change its response and preserve what it learned. The test of an abstraction is whether the system can use it in a new situation.

## Where this is going

One sheet of simple places that only talk to their neighbours, living one life. What it learns is **laws of change**: how what is here now becomes what is here next. Those laws are its shape, so everything new passes through them.

The same equations turn up in quantum physics, fluids and economies. If the sheet's lessons are laws, it could meet a law it knows inside something that looks completely different, and already know what comes next. That would be a real connection between unrelated things. This is a hope and has not been shown.

- **Imagination** is running its laws with nothing coming in, including ones it has never met together.
- **A connection** is the same law met somewhere else.
- **A habit** is a law it has run so often that it starts there.
- **The deepest patterns** are whatever has never changed in its life. It could not notice those, because they do the looking.

We would know we are getting there when

1. it learns something new faster because of something seemingly unrelated it lived through
2. with nothing coming in, it runs a change it has never seen, gets it right, and knows when it is lost
3. it chooses what to spend its limited time on, and choosing pays
4. we can take away what we built for it, piece by piece, and it still manages.

**The big things, in order.** A world that moves. Running changes with eyes shut. The same law somewhere else. One whole life, where stirring, quiet time, limits and choice come back. Then real pictures and sound. [ROADMAP.md](ROADMAP.md) says what each has to show.

Three rules run through all of them. Every study hands back at least one job we do for the sheet, or says why it cannot (the list is below). Every study lets some sheets just live, with no task and no score, and reports what forms. And an ordinary method gets the same life.

## What we are looking for

Simple local laws produce very different things depending on how matter is arranged and what flows through it. The working bet is that the interesting capacities live in a loop. Experience shapes the medium, the medium's own activity reshapes it again, and it meets the world differently next time. This is a bet, and a small simulation may never show it.

Ten ideas guide the next experiments. Each is a hypothesis. The last four came out of the conversation after E320, mostly from the owner. E321 to E328 are first tests of them in small models.

1. **A system becomes what it practises.** What repeats should sink in, and a one-off event should leave a shallower mark. Structure should outlast the activity that made it. Practice includes the system's own replay as well as outside experience. Repetition alone ties a memory to its place. Variety or quiet replay frees what is general in it (E314).
2. **Habit needs a release.** Persistence lets learning build on itself. The same persistence can entrench something obsolete. Resistance to change is a cost to keep low, not a goal. A habit that serves should be kept and refined. One that stops serving should loosen, without being erased. Serving means it prepares the medium for what actually arrives, compared with not preparing.
3. **Surprise shows where understanding ends.** A failed expectation marks a place, a context and a direction in which the system is wrong. That should guide where it looks and practises next, as well as how much it changes. Pure noise is always surprising and teaches nothing. Surprise that shrinks with practice marks something learnable. Surprise that never shrinks should lose its pull. Left to habit alone, attention settled on noise (E313), because noise never stops offering a little change.
4. **The same pattern should be recognised in unfamiliar clothing.** A method learned in one place should shorten learning in another that shares its structure and not its appearance. Memories tied to fixed sites cannot do this, so what changes must become separable from where it happened. Parts must also mean the same thing by what they say, which they can learn from events they share (E316).
5. **Recall must earn its place.** Replay counts as useful when it improves a later prediction or reduces relearning. Imagination with no limits and no world to answer it turns into false expectation (E314, E317).
6. **Limits give things worth.** With endless room and time nothing has to matter. With limited room, holding one habit means not holding another. With limited time, attending here means missing something elsewhere. The medium should come to register that cost itself. Scarcity makes connections pay, since one pattern that covers several situations takes less room than several memories. It did not create them (E314).
7. **A memory is part of the medium, not something it has.** A lesson should change the shape that everything new passes through. An event can fade while the way of understanding it stays. The patterns of E314 to E320 were closer to a table that places consulted, which is one reading of why they competed for room and faded. Once a lesson was moved into the paths (E323) and then into short links between neighbours (E324), it sped up the learning of problems that shared no answer. Links fade too. All-or-nothing waves kept the lesson alive, while graded stirring slowly joined things that do not belong together.
8. **It should learn how it learns.** How fast to change, when to let go and what to revisit are still set by hand. They should become slow properties of the medium, shaped by whether earlier changes lasted and helped. Surprise alone is a poor guide, because noise always surprises. A medium can judge its way of learning without seeing it, by comparing how things go with it and without it (E323). Inner activity has to stay in proportion to contact with the world. Too much of it and early guesses become their own evidence (E325).
9. **Depth is slowness, and the deepest layer is the one looking.** The same rule may run at many speeds, each layer taking in only what persists in the faster one. Deep things change slowly and are never locked. A slow layer can watch a fast one, and nothing watches the slowest, so its faults look like facts about the world. It might glimpse them when unlike situations go wrong in the same way, or where parts that differ disagree. What all parts share stays invisible from inside. E321 found both halves of this. A narrow and a wide field together could tell a local fault from a change in the world, and a fault shared by all could not be seen. The medium should earn the right to change a deep part by first predicting what a small change would do.
10. **Lessons may travel as relations.** "Twice as long as before", "the reverse of that" and "back where it began" hold whatever units or sense of direction a part uses. Parts could then share a lesson without first becoming alike, and the same relation could be caught in a different domain. What a relation leaves out cannot be said in it, so parts also need to compare directly. A relation loose enough to fit everything explains nothing. It counts only when it improves a prediction in the new place. In E322 no single level of abstraction was right. The best lesson was the most literal one that still held.

**Test that joins them.** Learn A, then a conflicting B, then a new C that needs A's method with unfamiliar inputs, then return to A. Measure what was kept, how quickly B was learned, whether C was faster than for a matched learner without A, and the cost of returning. Begin with two separate histories, what happened and where expectation failed, and add another only when it improves held-out results. A first version of this test did not pass (E317), and neither did a second (E326). The second showed more. A method can travel to new places if it lives in how links form. A conflicting experience then blends it away. If copies are kept, the hard part is knowing that an old one applies. A lesson needs a sign that calls it back. In E327 the way an experience spreads through the sheet served as that sign, and the test passed by a small margin. In E328 it passed again with every lesson held by the places themselves, and two halves of a sheet used different old lessons at once.

## The mechanism of E297–300

Each site stores a local matrix W mapping eight internal channels to sixteen sensors. Neighbours exchange activity. A local update changes W using reconstruction error and incoming activity. The later experiments freeze this initial geometry and adapt a transport copy V. Neighbouring sites interact through Cᵢⱼ = Vᵢ Vⱼᵀ.

The wave state follows a second-order discrete recurrence with a local mass matrix M. Each step sums mapped neighbour activity, applies the inverse mass and subtracts the preceding wave state. A slow trace can integrate the mismatch between a local signal and its short echo. In E300 neither the geometry nor the trace can generate a wave from exact rest. That makes a silent reset a strong negative control.

The current topology, channel count, update rule, numerical clock and mass stabilisation were designed. Shared coordinates and their observed response to twisted experiences are candidate emergent properties. A continuum interpretation still needs resolution and time-step tests.

## What we still do for the sheet

Each of these is a job that a system organising itself would do on its own. A study should cross one off, or say why it could not. This starts from the sheet of E324 to E328.

| Job we do | Since | State |
|---|---|---|
| Say who is joined to whom (four neighbours each) | E324 | ours |
| Say how touches settle and how neighbours even out | E324 | ours |
| Choose what a place reads from around it | E326 | ours |
| Choose the eleven signs that call a lesson back | E327 | handed back in E329 |
| Provide a fixed number of slots for lessons | E328 | handed back in E329 |
| Say when something is new enough for a new lesson | E326 | handed back in E329 |
| Set how strongly habit carries over | E327 | in part. How far each way may shift is learned, how fast is ours |
| Say that a place keeps a trace of how its law shaped its expectation | E329 | ours |
| Say how widely places share what they know | E324 | in part, E332. Two widths are ours, the choice is the sheet's |
| Say when a habit has stopped serving | E329 | handed back in E331 |
| Say how two lessons combine | E217 | handed back in E330, for changes that follow each other |
| Say how long a course it remembers, how fast it relives it, and when it shuts its eyes | E330 | ours |
| Say that there is a level above, and when a step and a happening begin | E333 | ours |
| Give the senses a common language | E333 | handed back in E335, if they share moments. In part if they do not |
| Say how long a word is, and how much room there is for words | E335 | ours |
| Say where one thing ends and another begins | E332 | in part, E334. That there are things, two pictures and a shape, is ours |
| Say where to look, and when to rest | E317 | ours since E321 |
| Make the worlds, and decide what counts as an error | always | ours |

## Long-term aims

1. **Predictive preparation.** Let an anticipated state influence the actual medium. Score the benefit on arrival and the cost of a wrong prediction. Compare against an equally expensive predictor with no feedback.
2. **Memory across scales.** Test whether multiple relaxation times or log-time storage improve delayed recall. Require performance over rescaled time intervals. Preserve old procedures while learning new ones and measure interference.
3. **Geometric abstraction.** Begin with minimal local interactions and ask whether equivalence, periodicity, transport, composition and eventually new representations become useful to the learner. Keep symbolic solvers and fitted probes outside the learner unless explicitly labelled as controls.
4. **Self-organisation.** Explore the emergence of pathways, specialised regions and changing effective dimension. Compare fixed and changing connectivity at equal parameter and energy budgets.
5. **Autonomous experimentation.** Ask whether internal activity generates useful tests, measures their consequences and selects what to revisit. Novel activity alone is insufficient evidence.

Each milestone should remove one supplied mechanism or identify why it is still needed. Connections to predictive representation learning, biological memory and geometry motivate hypotheses. They carry no independent evidential weight.
