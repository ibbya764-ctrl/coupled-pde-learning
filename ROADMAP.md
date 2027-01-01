# Roadmap after E300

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
