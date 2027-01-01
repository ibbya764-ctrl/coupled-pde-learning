# E249–252 | Learning coordinates from coupled waves

Python 3, NumPy, SciPy, Matplotlib. Use the following from this folder. The archived CSV files can be inspected without rerunning training.

    export OPENBLAS_NUM_THREADS=1
    python bench.py
    python report.py
    python probe.py
    python local_dimension.py
    python diagnostics.py
    python compete.py
    python validation.py
    python validation_report.py
    python shapes.py
    python plot.py

Only the listed entry points are required. Older wave modules are included for imports. This experiment uses the previous coupled wave equations and graph Laplacian with a new linear predictive field. It bypasses the earlier trained two-coordinate encoder, memory and composition components.

## Experiment

Each site on a periodic 16 by 16 grid receives 96 independent pairs of snapshots, 0.83 time units apart, from the exact characteristic solutions of u_t = −v_x and v_t = −u_x. They are not one long rollout. One snapshot comprises both fields at eight positions. A shared random orthogonal sensor mix hides channel identities. Four large unpredictable Fourier noise components and small independent sensor noise are added at both times. Evaluation uses 128 new inputs and clean future signals. Training has no clean targets or family labels.

Six simulated families are a fixed-phase amplitude line, a travelling wave with free phase, variable amplitude and phase filling a disc, a phase-locked second harmonic, two independent counterpropagating phases and three independent phases. Their clean linear spans have dimensions 1, 2, 2, 4, 4 and 6. Their continuous degrees of freedom are 1, 1, 2, 1, 2 and 3. Family labels are used to generate data and evaluate. The PCA oracle alone receives the true span to set its output width.

A site learns two 16 by 16 maps A and B. Its hidden state is xA and the prediction is xAB. The two parameter fields relax by negative squared-error gradients, linear decay and four-neighbour graph diffusion. Initial weights are shared across sites. There is no dimension label in the update. This is a linear factorized predictor with discrete spatial learning dynamics, not an unrestricted mathematical discovery system.

## What counts as a dimension

Initial runs 1–16 group families into bands. Runs 17–32 shuffle them among sites. Scores are equal-weight family means per world. The first diagnostic counts singular directions covering 95% of uncentred hidden activity energy. The 90% and 99% columns test sensitivity. Rank on a common isotropic probe counts directions in A itself, equivalent to testing an identity input. Output rank uses AB. The input distribution can alone make a shared full-width encoder appear to have the right dimension. Pooled ridge uses one global covariance fit and does not require a learned per-site dimension.

The neighbourhood diagnostic uses 128 query points in 1,024 new observations, 16 or 48 nearest neighbours, and a centred 95% energy rule in the entire hidden space at three sites per family. This test is sensitive to noise and scale. Clean inputs are an evaluation-only diagnostic. A visually recognizable ring does not prove the model estimates the dimension of a manifold.

## Active coordinates and prediction

After a pilot on world 1 with three suppression strengths, the 0.16 setting was selected. Fresh worlds 33–48 were evaluated in both layouts. For updates 41–240 the channel power is the sum of squared norms of the associated encoder column and decoder row. Both are multiplied by max(0, 1 − 0.17 × 0.16 / (0.01 + power)). This is a designed sparsity pressure. The shrink model also changes diffusion, linear decay and duration relative to the original baseline, so the comparison concerns the full variant. Refinement fixes the resulting active set and runs 60 lighter regularized updates. A channel is counted when power exceeds 1e−6. Checks at 1e−4 and 1e−8 agree. This count is basis dependent and distinct from rank or intrinsic dimension.

Validation.csv contains fractions. Hit is the proportion of sites matching the true clean linear span count within each family. Rank compares A's 95% energy dimension with the same reference. Error is relative Frobenius error on clean future signals evaluated from noisy inputs. The report averages families equally within worlds. Intervals resample whole worlds 5000 times. The pooled ridge baseline solves one regression from all sites. The common underlying wave equation and sensor mixing favour a shared predictor.

The figure uses banded world 33. Principal axes are applied only for display. A separate exploratory check in shapes.py uses the leading two uncentred singular directions and counts points inside half the root-mean-square radius. This tests centre occupancy, not topology or an internal shape classifier. These signals already have line, ring and disc structure in the simulator. The clean-input controls make this explicit. The experiment concerns preservation under noise and selective channel use, not invention of these shapes.
