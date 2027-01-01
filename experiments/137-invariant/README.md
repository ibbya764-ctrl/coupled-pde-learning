# E137–140 | From unsuccessful inversions to a scalar law

Use Python 3, NumPy, pandas, Matplotlib and SymPy. In a copy, run

```bash
export OPENBLAS_NUM_THREADS=1
for f in discover explore refine verify plot
do
  python "$f.py" || exit 1
done
```

The first three scripts each train 32 fresh fields. The last two evaluate the saved runs. CSV errors are fractions. Checks include finite values, unique trial keys, paired bootstrap intervals over 32 seeds and symbolic checks. The experiment is a constrained prototype of the earlier mathematical field. It is separate from the physical wave simulator.

## Shared setup

The included experiment.py and rich.py supply the previous 8 by 8 lattice, its noisy scrambled four-channel representation of real 2 by 2 matrices, and its bilinear composition learner. Each field trains on 4096 pairs of rotations, shears and stretches with local prediction updates and diffusion for 1350 steps. A relaxation search estimates an identity. A second search tries to undo 8192 random transformations of Frobenius norm sqrt(2). Each candidate has 160 steps to find an inverse using the average learned composition map. A failure in finite time is not a mathematical singularity. The new score learner is given no determinant values, singular-value labels or exact inverse formula. The simulator uses matrix multiplication for composition demonstrations. Evaluators know the scrambling map and use the original coordinates.

## E137 | discover.py

Fit a scalar response that tends toward zero on the hardest eighth of attempts. Each site reduces squared response on its subset, shares weights with four neighbours and renormalises. The output is the normalised spatial mean. The quadratic features are all pair products. A common symmetric initial weight avoids antisymmetric zero functions. Identity response sets the scale. Evaluate on 2048 fresh examples. Compare linear features, shuffled difficulty, isolated sites and externally scored failures. The hard column measures the fraction of the lowest-scoring tenth by absolute value with observed undo error above 0.35.

## E138 | explore.py

The first 6144 attempts provide candidates. Compare linear and quadratic scores by their mean squared response on difficult versus easy held-out examples. Generate 128 new near-zero examples by bisection between opposite-score codes. Compare against uniform samples and choosing the smallest absolute scores from 1024 codes. Nearly means a smallest-to-largest singular value ratio below 0.05. The observed and internal columns count undo residual above 0.35. Generated failures are counterexamples to reliable numerical inversion, not proof of noninvertibility.

Test seven scalar composition patterns in order: sum, the two differences, product, average, first argument and second argument. Choose by agreement with internally composed codes. Evaluate against true products of the same inputs. The formula coefficients are recovered from evaluations on coordinate axes and sums in the original matrix basis. No score is fitted to determinant labels.

## E139 | refine.py

Following the selected quadratic and product hypotheses, refine the readout on a new cohort. Each site reduces the residual q(BA) minus q(A)q(B) and normalises at the estimated identity. Internal practice uses 2048 imagined pairs. Repaired first adds 16 observed pair outcomes selected by low exposure from 512 random possibilities, then imagines 2048 pairs. Measured cycles through 64 observed pairs, shuffled mismatches those responses. All use 180 field steps. Report relative L2 error against determinants of 2048 clean inputs per seed and composition error on products. The singular column is mean absolute score on a separate rank-one set. Approaches differ in both data and replay. The probe counts are additional to the initial training.

## E140 | verify.py

As an external interpretation step, round each of the ten decoded polynomial coefficients to the nearest integer. Compare with the determinant and expand the multiplicative identity symbolically. The proof applies only to the rounded formula. The initial quadratic already rounds correctly on this cohort. The subsequent learning improves unrounded precision. Integer rounding in the privileged physical basis was an analyst choice.

Stress test unrounded scores on shared sets of 4096 rotated diagonal matrices for each ratio, with singular values 1 and the indicated nonnegative ratio. A score magnitude below 0.01 is counted as near zero. No near-zero threshold can certify exact singularity. The code does not establish discovery of general determinants, generalisation to other matrix sizes or autonomous symbolic reasoning.
