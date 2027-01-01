# Coupled PDE Learning · What should the medium learn to do?

**Research design · 1 January 2027**  
[Project](https://github.com/ibbya764-ctrl/coupled-pde-learning) · [Experiment catalogue](https://github.com/ibbya764-ctrl/coupled-pde-learning/blob/main/HISTORY.md) · [Evidence](https://github.com/ibbya764-ctrl/coupled-pde-learning/blob/main/EVIDENCE.md) · [Active replay proposal](https://github.com/ibbya764-ctrl/coupled-pde-learning/pull/1)

## The ambition

Can a medium that learns to anticipate a moving object eventually use the same dynamics to imagine a transformation, notice what stays invariant and reuse that discovery in a different problem?

Imagine watching a ball disappear behind a wall. Activity spreads ahead of the ball and prepares several likely exits. The ball reappears late. Three things are worth remembering separately. Where did it emerge? How was the forecast wrong? Did preparing for the early exit make the eventual correction harder? Weeks later, the useful thing to retain might be a way of estimating motion from sparse observations, even after the particular flight has faded.

Now replace the ball with a pattern changing under an unfamiliar operation. Can the medium continue that change with the input removed, reverse it, combine it with another change and identify cases where the order matters? That is the intended bridge from perception to mathematical imagination.

The project starts from a question about learning in coupled dynamical systems. Spatial fields add locality, propagation, boundaries and the possibility that experience changes the routes available to future activity. The long-term goal is to discover which capacities follow from a small set of such interactions. Every extra mechanism we supply makes one hypothesis easier to test and leaves one more thing to explain.

## Where the code stands

This is a design record. The examples and equations below are proposals unless tied to a named study. The archive contains separate experimental systems. Combining their best features into one stable learner remains an open problem.

| Capability | Existing work on main | Missing demonstration |
|---|---|---|
| Anticipation and pathways | 000-rehearsal, 000-world, E8–13, E81–85 explore rehearsal, interception, conductivity and context | Useful preparation selected by the medium itself under surprise |
| Memory over different durations | E86–90 merge older age cells. E153–156 compare current and slow predictors. E261–264 study signed error history | Time-rescaling tests for separate memories of events, errors and the learner’s own responses |
| Geometric operations | E115–126 explore expansion and reuse. E127–136 explore active and internal tests. E137–152 examine invariants and transfer | Inventing a representation and a useful test without being given the operation family |
| Replay and reuse | E186–197 study pathways and compressed replay. E229–244 study recurring transformations, predictive links and transfer | Reusing a procedure after losing access to the original episodes |
| Learned geometry | E265–288 explore coordinates, periodicity, composition, alignment and twists | General transport and composition without prescribed coordinates, routes or specialised algebra |
| Online adaptation | E289–300 couple wave propagation, echo feedback and local adaptation | Spontaneous, specific and useful recall from a resting state in that system |

**What is actually running in E297–300.** Each site has a learned map W from eight internal channels to sixteen sensor channels. A copy V adapts during propagation. Neighbours exchange signals through products Vᵢ Vⱼᵀ. A designed local mass correction and the preceding wave state enter the next step. The two-state wave update sends exact zero to zero for any finite transport matrix. A surviving trace can change how a later pulse travels while generating no pulse of its own. This is why storing, reactivating and using a memory need separate tests.

**Parallel work under review.** [Pull request 1](https://github.com/ibbya764-ctrl/coupled-pde-learning/pull/1) uses E301–304 for a different experiment from the original roadmap. It introduces an excitable sheet, stored energy, jitter and a rule that favours earlier-to-later links. The authors report a mean longest run of 22.67 of 24 steps versus 4.13 for naive couplings. Continued plasticity can erase the trace. Joined routes can arise through blind branching. Independent review and a smaller time step were outstanding at this snapshot. The result does not resolve the exact-rest question for E300. Reconcile the numbering before assigning more IDs.

## 1. Give experience, prediction and reflection different histories

**Why separate them?** An accurate prediction can cause wasteful preparation. An inaccurate prediction can still help if it puts the medium near a state that is easy to correct. A single running error cannot tell those cases apart.

| History | What gets written locally | What reading it could change |
|---|---|---|
| Experience | Observed signal, context and actual transition | What is likely to happen next in similar conditions |
| Expectation | Forecast, issue time, horizon and strength of preparation | Which earlier prediction should be compared with this arrival |
| Discrepancy | Signed residual and its magnitude once the observation arrives | Direction of correction and uncertainty |
| Self-reflection | Which internal pathway was active, how much it changed the field, subsequent recovery time and cost | Whether to trust, weaken or revisit that way of preparing |
| Procedure | A recurring change in the dynamics that works across different examples | How to solve a related problem using less new experience |

These are experimental distinctions. Initially keep them in separate channels so each can be erased or swapped. Later give a common plastic medium fewer labels and ask whether the distinctions persist. A field that learns separate timescales for the same signal has yet to demonstrate self-reflection.

### A causal comparison

At time t, preserve the forecast for t + h before observing the outcome. At arrival compute the signed difference between observation and that stored forecast in the same coordinates. If coordinates have adapted, retain the original sensor prediction or freeze a reference map for scoring. Never compare an outcome with a prediction revised after seeing it.

On a copy of the pre-forecast state, disable only anticipatory feedback. Supply the same future observations and disturbances to both copies. Measure the benefit as

**benefit = recovery cost without preparation − recovery cost with preparation.**

Report integrated mismatch, settling time and energy separately. Choose any combined weights before evaluation. This paired estimate is available to the experimenter. A learner living through one trajectory sees only one outcome. Start by letting its local traces predict recovery from past internal activity and observed outcomes. Check those predictions against the paired estimate on unseen trials. Giving it the paired answer during training would supply a teacher.

**Decisive test.** Give two systems identical sensory histories but different past preparation costs. Swap only the reflective trace. Does future willingness to prepare follow the swapped trace while the predicted landing point stays similar? Repeat with shuffled traces, matched energy, equal storage, raw error history and no feedback. If an ordinary error average works equally well, retain the simpler explanation.

## 2. Let each history remember across scales

A recent surprise may need precise timing. A rare failure pattern may matter long after individual observations lose value. The question is whether the same principle of temporal compression helps all histories, and where absolute physical time must be preserved.

**First implementation.** For a local signal s, try a bank of relaxation fields

    τₖ ∂ₜmₖ = s − mₖ + ℓₖ² Δmₖ
    τₖ = τ₀ rᵏ,    r > 1

Here τ sets duration and ℓ sets spatial reach. Begin with ℓ = 0 to isolate time. Drive separate banks with observation, signed surprise and local recovery signals. Vary their durations independently before coupling them. Keep a fast physical clock for velocity and collision timing.

**Alternative inspired by dilation.** Store a history indexed by age a. For positive ages, use u = log(a/a₀). Multiplying age by c shifts u by log c. New events need a finite youngest bin. Under ordinary ageing da/dt = 1, the speed in u is 1/a. Uniform motion along u would implement a different clock. Compare this representation with the existing age-cell merger, a single decay, evenly spaced rates and a hybrid with recent high-resolution storage.

**What scale invariance would mean.** Stretch the entire input history, forecast horizons and query times together. Ask whether equivalent decisions survive and whether activity shifts predictably along the scale axis. The latter is equivariance. A finite bank covers a finite range. Log spacing alone proves neither property. Separately change the actual physics while holding the clock fixed. A system that ignores a real speed change has lost useful information.

Test slower and faster histories, irregular sampling, translated start times, long gaps and abrupt reversals. Hold bytes and update cost as close as possible. Compare event memory alone, discrepancy alone, reflection alone, each pair and all three. Report scoring by delay and by history type. E261–264 already warn that adding a slow signal directly to a cost can make the result worse.

**Bounded self-reference.** Let a second slow trace record when reading a first trace helped or hindered recovery. Allow it to adjust the next read strength within bounds. Compare with a fixed gain and an equally sized first-order memory. Stop adding levels when they cease to improve held-out decisions. Measure runaway reinforcement and unjustified confidence after long quiet periods.

## 3. Let a prediction act on the medium

The inspiration from joint-embedding predictive architectures (JEPA) is to forecast useful features of a future state. In this project the extra question is what happens when those features influence the same physical variables that will receive the observation.

1. Let a small disturbance evolve from the current state with sensory drive withheld. Use the resulting local pattern as a candidate future. Begin with a prescribed horizon and record that choice.
2. Let a bounded fraction of this pattern alter excitability or conductivity ahead of arrival. Compare a passive forecast, weak preparation, strong preparation and an equally energetic unrelated pattern.
3. Keep observed and imagined activity distinguishable during evaluation. Test whether repeated imagination can reinforce a false belief when observations disagree. Reduce the explicit separation only once this failure is measurable.
4. When futures diverge, compare one averaged prediction with several competing regions of activity at equal total energy. A ball going either left or right can make a confident central prediction particularly costly.

Use motion with occlusion, unexpected bounces, hidden acceleration and changed gravity. Compare persistence, constant velocity, an externally supplied mechanics solver and the field learner. Give the solver the same observations and declare any privileged physical constants. Test whether learned dynamics transfer to unseen speeds, sensor rotations and force regimes. A fitted trajectory can be useful without establishing that the system discovered mechanics.

A representation that collapses to a constant is easy to forecast. Require it to distinguish futures that demand different responses. Score preparation before the first corrective observation as well as recovery afterwards.

## 4. Grow a geometric medium for mathematical imagination

There are two geometries. The **physical sheet** determines who can interact. The **space of learned states** determines which concepts are nearby, what changes can be continued and which transformations preserve a relationship. A two-dimensional simulation can carry many independent directions of variation. The shape of a researcher’s plot is weak evidence about which directions the learner uses.

A proposed operational meaning of a concept is a family of states that support the same successful transformations. An imagined operation is a reproducible trajectory through those states while relevant input is absent. A learned abstraction earns its name when that trajectory is useful in a new setting.

### Start below the mathematics we hope to recover

Give the sheet local excitation, decay, neighbouring exchange, plasticity and a stream of observations. In the strongest test withhold labels, coordinates of the hidden world, operation names, phase channels, group tables, explicit inverse functions and a symbolic solver. Record every remaining bias, including periodic boundaries. Use open and irregular domains too, since a periodic grid can supply a loop in advance.

| Experience offered | Question for the medium | Evidence that would matter |
|---|---|---|
| Repeated noisy changes to a mark | Can it recognise sameness through a change of appearance? | Predict the continuation across a fresh sensor encoding while separating visually similar distractors |
| A sequence sometimes returns to its start | Can it discover closure and distinguish it from a long open path? | Anticipate returns at unseen rates and reject nearly closed examples |
| Two changes shown individually | Can it imagine both in sequence? | Predict unseen ordered pairs, including pairs whose order changes the result |
| Local stretches and turns | Can it reuse a local rule across a distorted space? | Carry a new perturbation along unseen paths and predict where alternative routes disagree |
| Small steps along curves and accumulated changes | Can it relate local direction to a whole trajectory? | Predict intermediate tangents and endpoints on new curves as sampling changes |
| Different physical systems with a common transformation | Can it recognise the same operation in unfamiliar clothing? | Adapt faster across point motion, waves and a new signal family than matched learners without that history |

These targets draw on geometric approaches to algebra, calculus, complex transformations and symmetry. They are invitations to design experiences. There is no assumption that all mathematics has a convenient low-dimensional picture.

### Worked experiment · Imagine the order of two changes

Show a texture shifting and turning in separate episodes. Randomly mix the sensors in every independent world. The evaluator knows the changes. The learner sees only observations and a repeatable cue for each change. Withhold particular combinations and starting textures.

After a short cue, remove the texture input. Present two cues in sequence. Freeze the resulting forecast before revealing the actual endpoint. Compare shift-then-turn with turn-then-shift, two shifts that commute and a change followed by its reversal. Use unfamiliar textures and longer compositions. Then remove the second cue and ask whether spontaneous activity selects an informative continuation.

If a fitted decoder alone recovers the answer, report decodability. If intervening on the candidate trajectory changes the learner’s own prediction in the expected direction, report a causal role. If the effect survives removal of a supplied composition module and transfers to another domain, the case for learned composition becomes stronger. E277–280 make this distinction particularly important because supplied quadratic interactions carried much of the result.

### What would count as learning a connection?

Different regions may describe the same change in different local coordinates. A connection would specify how to carry a small direction between nearby descriptions. Earlier work includes external local fitting and designed map products. Track those as distinct baselines.

Try adapting neighbouring transmission through local prediction discrepancies. Compare to plain diffusion, externally fitted maps and fixed random maps. Change the coordinate basis independently at each site. Physical predictions should remain consistent after converting back. Test new paths, reversals and shrinking loops under grid refinement. Include worlds with genuine path dependence, where forcing every loop to close destroys information. Check whether discrepancies follow the world or simply grow with attenuation, numerical dispersion and path length. A convincing discrete result would still leave a continuum claim to establish.

## 5. Retain methods while allowing geometry to change

The folding analogy motivates a practical question. Can the medium make room for an incompatible new skill while keeping old routes accessible? Literal folds are optional. The important quantity is the cost of recovering an old ability.

| Level of retention | Store | Main risk |
|---|---|---|
| Episode | Observed trajectory | Memorising particular examples |
| Compressed episode | Coarse old traces with recent detail | Averaging incompatible histories |
| Representation | Recurring states and relations | Grouping by appearance |
| Procedure | Changes that reliably carry one state to another | Hard-coding the family of allowed operations |
| Reflective policy | Conditions under which a procedure helped | Entrenching an obsolete preference |

Train on A, then a conflicting B, then a new task C that uses A’s method with unfamiliar inputs. Finally return to A. Compare fixed capacity, unrestricted growth as a cost reference, local expansion under persistent residuals, and expansion followed by consolidation. Consolidate two pathways only after testing whether they behave alike on discriminating inputs. Keep a reversible copy during the test and count its storage.

Measure immediate retention, trials to relearn, transfer to C, reconstruction of original examples and total memory. Remove direct access to episodes before testing C. If performance survives, perturb the putative reusable pathway and check whether transfer disappears selectively. Failure to reconstruct an episode with one decoder gives limited evidence of forgetting.

## 6. Let useful structure form across space and time

The brain-inspired ambition is to see whether local laws can produce persistent active centres, directed pathways, specialised regions and interactions across scales. Visual resemblance to a neuron is insufficient to identify its function.

A possible first coupling uses fast activity f, a slow regional pattern g and adaptive conductivity D. Average f locally to drive g. Let g change the gain or transport of f. Let recent local activity leave a temporary eligibility trace on a route. When a later observation arrives, compare strengthening based on co-activity alone with strengthening based on subsequent reduction in mismatch. That choice of plasticity law is supplied.

Compare fast dynamics alone, upward averaging alone, downward feedback alone and the full loop. Vary neighbourhood size and update rate separately. Later give a uniform sheet the same resource budget and test whether it develops distinct spatial and temporal scales without explicit regions. Lesion high-use routes and matched random routes, perturb one region and measure remote consequences, recovery and loss of function. Track energy, saturation, mesh dependence and stability throughout.

## 7. From replay to choosing a useful question

A medium may replay common events without learning anything new. The stronger ambition is that competing internal predictions generate a situation where they disagree, and that the system seeks an observation that resolves the disagreement.

For example, two imagined transformations may agree near the centre of a pattern but diverge at its edge. Give the learner one observation. Compare the location selected by its activity with random choice, highest amplitude, highest recent error and an externally calculated information criterion. Score subsequent improvement on unseen cases. Charge for the observation and the internal simulation. Remove the explicit selection rule in a later condition and test whether local competition retains the advantage.

Use precise language for the milestones. Activity during silence, history-specific recall, novel recombination, useful counterfactual prediction and autonomous choice of a test each require separate evidence. “Imagination” and “reflection” here describe measurable functions. These experiments cannot establish subjective experience.

## A sequence for continuing the work

1. **Audit the two replay systems.** Keep the E300 exact-zero control. Independently reproduce the excitable-sheet result and run its pending time-step check. Distinguish jitter, residual activity and genuine rest. Check which seeds have already been used.
2. **Connect recall to preparedness.** Take the simplest reproducible history-dependent effect and test whether it helps on fresh arrivals. Include misleading histories and reversals. Stop at recall if it adds no predictive benefit.
3. **Separate the histories.** Run the reflective-trace swap before adding more memory. Compare ordinary and scale-structured storage within each history. Keep the simplest mechanism that transfers.
4. **Test mathematical imagination.** Use the ordered-change task with held-out compositions and sensor bases. Preserve a conventional fitted baseline. Remove one supplied operation at a time.
5. **Test lasting abstraction.** Run the A–B–C–A sequence with a fixed storage budget. Then test whether internally selected observations improve reuse and reduce interference.

For each study, record what the environment supplies, what the update explicitly computes, what appears only after experience, and what a read-only observer can extract. Freeze metrics and stopping rules before opening new evaluation seeds. Report paired differences across independent worlds, failures, computation and memory. Keep successful simpler explanations in the record.

**The guiding question for every addition** is whether the medium can eventually take over the job we performed for it. A useful hand-designed mechanism can show what is possible. Removing it, while preserving the ability on a genuinely new problem, is the harder experiment.
