# E233–236 | Fixed memory for recurring wave transformations

## Reproduction

Use Python 3 with NumPy, SciPy and Matplotlib. The supplied frozen model files are shared between the initial exploration and the fresh evaluation. Run from the extracted folder, in order. The POSIX commands below generate intermediate files.

    export OPENBLAS_NUM_THREADS=1
    mkdir -p fresh
    cp model*.npz fresh/
    (cd fresh && PYTHONPATH=.. python ../fresh_world.py && PYTHONPATH=.. python ../validate.py)
    python fresh_report.py
    python draw.py

For the earlier exploratory runs, use the following commands. Other imported modules include older standalone entry points that are unnecessary here.

    for module in world predict consolidate physical_test cache medium control extra factor physical_check final_wave; do python "$module.py" || exit 1; done
    python report.py sheet control extra factor
    python checks.py

## Evaluation design

The earlier 16 worlds were reused to explore competing variants. A further 16 simulator seeds (237001–237016) were used after selecting the spatially smoothed model. Same distribution, shared frozen encoders, fresh actions, schedules, phases, initial states and noise. No further learning of hyperparameters in the fresh run. Its main comparison is recall after one observed transition. The other endpoints are diagnostics.

Each of two spatial bands undergoes an independent sequence of 6–10 step regimes. Each of the first six rules can return after three or more intervening episodes. Other rules are new draws. The learner uses three noisy frames per observation at each of 256 sites to infer speed offset and drift of a coupled wave pair. It has a known observation clock and a supplied two-dimensional representation. Rule identity and boundaries are used only to simulate and score. State error is the joint relative Euclidean norm against noisy encoded targets, aggregated over the relevant sites and times in each world before averaging across worlds. Wave error uses the clean target after three numerical quarter-steps from a noisy frame, one under the current estimate and two under the forecast. The two percentages have different denominators.

## Dynamics and memory accounting

The fast relation learner uses a prediction-error reaction plus four-neighbour diffusion on the 16 by 16 torus. A persistent map F integrates fitted residuals. A surprise-dependent mixture of a fresh estimate and the persistent map supplies the shared current prediction. For each memory location i, historical mass m and prototype W are fields over physical sites. Each W is a 2 by 2 transformation. An observation x to y generates a diffused prediction error e_i. Readout predicts the next state from y with weights m_i exp(−e_i/.052) plus a unit weight on the current prediction. The bank is read before updating it.

The write cost combines a spatially smoothed distance from F to W with a fixed random bias for unused capacity. Competition at temperature .012 yields a normalized write distribution u. The selected variant applies three steps of physical diffusion u ← u + .16 Δu. Each site then updates m ← m+u and W ← W+(u/m)(F−W), with a small denominator floor. Independent omits those three steps. Ring additionally spreads 12% of each write to each adjacent memory index. All retain the same other spatial interactions. Thus the experiment isolates the effect of diffusing write activity. Geometry, discretization, competition and retrieval are supplied assumptions.

The fixed bank has 16 × (4 matrix entries + 1 mass) = 80 persistent values per site plus 16 biases shared across the grid. The random baseline uses reservoir sampling of 20 × 4 entries per site, with a shared random state. The growing baseline retains up to 191 matrices after the last write, of which 190 can influence the final forecast. These counts exclude the common predictor, temporary buffers and evaluation data. The experiment batches trajectories and retains intermediates to replay comparisons. It is not a peak RAM benchmark. The mass accumulates, so adaptation can slow on much longer streams.

## Files

fresh/heldout.csv contains the new per-world scores as fractions. fresh_results.txt reports mean percentages, paired differences and 95% percentile intervals resampling whole worlds 10,000 times. Long means at least six intervening episodes. Novel is measured after one observation of a later new rule. Overall includes the unannounced switches and excludes the initial transition. A prefix check on the first world verifies the selected readout is unchanged when later data are truncated. Each raw-wave replay checks equality of regenerated physical state trajectories.

The root CSV files, summary.txt and checks.txt describe development runs only. Their limited archive retains 12 snapshots and their reservoir retains 16. Their 399 return events are separate from the fresh evaluation. The fixed memory is a designed graph field with competitive prototypes. The experiments do not demonstrate autonomous creation of a memory space, continuous internal transport, indefinite retention or discovery of mathematical laws.
