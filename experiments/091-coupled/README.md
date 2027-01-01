# E91–94 | Interactions, reuse, rehearsal and hidden regions

Reproduction needs Python 3, NumPy, SciPy and Matplotlib. Keep the files together and run in order.

    export OPENBLAS_NUM_THREADS=1
    python lab.py
    python summary.py
    python prepare.py
    python prepare.py limited
    python regions.py
    python refine.py
    python joint.py
    python checks.py
    python plot.py

This branch reuses the earlier wave generator and two-frame dynamics. It replaces the previous local memory bank with factored storage. The earlier growing archive, sensor-based noise estimation and age field are not included. These are exploratory synthetic experiments on 16×16 periodic scalar movies with noisy height observations. The learner receives full-movie training boundaries. The simulator's initial-state generator computes other channels, and only its initial two height frames enter the simulator. The target is 12 steps beyond the last observed frame. Relative error is Euclidean prediction error divided by the norm of clean target height. Means weight each of 24 seeds equally. Errors above one are possible, especially on strongly decaying movies. Workflow parameters were developed on these task families. The repeated scenes are not independent samples for inference.

## E91 and E92

lab.py supplies seven possible contributions to the increment of height. These are previous change, horizontal and vertical second differences, feedback from a slow, pooled field, linear and saturating restoring forces, and a diagonal stencil. Training uses global regularised least squares with iterative elimination below .022. In the main simulator momentum is .94 or .77, directional couplings are (.19,.19), (.31,.085) or the reverse, and slow feedback is absent or .15. Coarse states retain .65 of their previous value and .35 of mean current height on a block. Their effect is proportional to the difference between this trace and the local height. The pooling rule and trace timescale are supplied. Each training scene has three 24-frame movies. All 12 combinations occur in testing but only six even-parity combinations are given in training. operators.csv uses fresh movies from training combinations and variants with a displaced feedback partition and changed timescale, or an extra saturating interaction. The latter two variants are evaluated without refitting. Fine drops slow feedback, instant removes its historical trace and shift misaligns its location.

Three supplied functional groups of coefficients are clustered separately at distance .065. The groups store 16 numeric values rather than 42 dense whole-scene coefficients. This excludes group indices, processing and working memory. procedures.npz includes the expanded 12 candidates. memory.csv uses five visible frames to select by replay or fit a new sparse model. Whole only permits six trained combinations. Parts tries the Cartesian product, so the supplied partition and extra search both matter.

## E93

prepare.py uses the E92 bank in sequences of 96 episodes. The first 48 train the transition counts. The last 48 are scored, with updates between episodes. Regular moves along a hidden cyclic sequence with .85 probability and otherwise draws at random. Reversal changes the direction at episode 48. Random uses unrelated scenes. Given two noisy frames, roll all 12 candidates to produce provisional third frames. Estimate a distribution from transition counts. Third frame gets additional Gaussian noise SD .15. Limited uses 12 random observed sites out of 256. Probability correction uses squared mismatch with supplied noise scale and effective counts of 32 or 12. Only the 12 observed sites are blended in limited trials. Missing sites use the proposal. Corrected and equal_soft compare transition-weighted and uniform priors. Forced always takes the expected operator. Prelive uses the expected state before likelihood correction but chooses the operator after correction. Flat uses raw third frame and a data-only choice. Flat_blend combines the winning proposal with the observation. Prior changes operator selection only. Retrospective labels for later transition updates are inferred by replay of noisy frames through frame 9. The CSV expected, selected and confidence columns are common diagnostics for the transition-weighted posterior, not method-specific scores.

## E94 and linked test

regions.py simulates 64 hidden irregular regions from a jittered periodic grid. The initial method thresholds connections between estimated local predictors and takes connected components. It over-connects the grid. refine.py uses fresh seeds and four iterations of shared regression, residual correlation and average-link clustering. Differences within inferred regions help remove common latent forcing when updating the coefficients. The learner is given a clustering algorithm, threshold and the possibility of shared slow feedback. It is not given the boundaries or target region count. F1 compares the set of pairs of cells assigned to a common region. A zero F1 in the no-coarse case with no pairs is a convention. Inspect pair counts there. Test forecasts use four visible frames. Regions do not arise autonomously from a local differential equation.

joint.py reruns the pipeline on fresh irregular maps. First train on six conditions, ten 24-frame movies each. Pick the region estimate with strongest mean best residual correlations. Refit the seven-term law with that partition, refactor, then prepare as above using 12 observed third-frame sites. All methods share the candidate forecast bank. Flat is equal prior with blending, habit uses learned transitions with evidence correction, forced commits to the prior, gated tempers the prior using entropy. Feedback chooses among flat, habit and gated according to discounted noisy frame-9 errors in preceding episodes. The retrospective ID produced by apply_bank is only used for later updates and post-hoc diagnostic columns. No episode receives an environment ID. Precomputation and post-observation evaluation of identical proposals are mathematically equivalent here. No advantage of subjective experience or of prior wall-clock timing is established.

checks.py checks row counts, finite outputs, sensitivity to future observations and a perturbed retrospective ID. It also reports paired seed-level bootstrap intervals for mean differences. The figure shows seed 0 of the linked test, excluding periodic wrap boundaries for readability. CSV files and saved arrays contain the individual measurements and first maps.
