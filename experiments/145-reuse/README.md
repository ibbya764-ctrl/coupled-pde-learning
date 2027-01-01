# E145–148 | Cross-dimensional reuse

Use Python 3, NumPy, pandas and Matplotlib. In a copy run

```bash
export OPENBLAS_NUM_THREADS=1
for stage in reuse pairing exchange stress audit plot
do
  python "$stage.py" || exit 1
done
```

Input coeff.csv is copied unchanged from E141–144. Only unrounded practised coefficients in the original matrix coordinate basis are used. This decoded basis is privileged information. Each of 32 independent 2D fields is paired with one independent 3D field by seed index. The data generator uses standard normal entries scaled by the inverse square root of matrix size. Tests use numerical determinants for scoring only. Per-seed relative L2 error divides the norm of the prediction error vector by the norm of the true determinant vector. Sign is the proportion with the correct orientation. Checks include paired seed counts and exploratory bootstrap intervals over seed means.

## E145 | reuse.py

An 8 by 8 field learns nine coefficients from 2048 random matrices using old 3D scores as targets. Each feature multiplies a matrix entry by the learned 2D score on the complementary minor. Train with normalised local updates and periodic diffusion. A single step multiplier q is estimated by predicting the next column weight from the preceding one. The analyst supplies a recursive program with row deletion, base case the old 2D score, and factors 1,q,q²,... across remaining columns. Cache shared smaller problems. This is strong prior knowledge of the determinant expansion. The 3D fit_error column checks direct fit on fresh teacher scores. The other error column checks recursion against true determinants on 512 fresh matrices per size. Swap controls estimate change of score on exchanging two rows. Fixed supplies q = -1. Shuffled learns from permuted targets, clipping the multiplier to [-1.2,1.2] to limit instability.

## E146 | pairing.py

Broaden training to 81 features, each of nine entries times each of nine possible minor scores. The correct pairing is withheld, but the nine minor candidates are still supplied. For every entry take the largest absolute local-mean weight. Matches scores its location. Fraction measures diagonal share of squared weights. Error is direct held-out error against the older 3D teacher. Stress tests use this field's estimated q with the supplied recursive wiring after verifying the pairing. They do not evaluate a 4D learner reselecting the wiring.

## E147 | exchange.py

Rather than expanding minors, start with independent random coefficients on all n^n monomials using one entry per row. A graph connects coefficients related by swapping two row slots. Each update adds q times the mean over swapped neighbours and divides by 1+abs(q). Here q is estimated from 2D exchange examples. Normalize at the identity matrix only at readout. Repeated is the fraction of squared coefficient mass on assignments with repeated columns. The learner is never given this mask. Full uses all transpositions, adjacent only consecutive ones. The prescribed signed averaging already favours alternation for negative q. In exact arithmetic q=-1 preserves every alternating tensor and suppresses nonalternating components in the limit. In this supplied multilinear space all alternating forms are scalar multiples of the determinant. The dimension cost n^n is prohibitive. The test is capped at six. Positive is an ordinary averaging control.

## E148 | stress.py

Fresh matrices in sizes 4, 6 and 8 (256 of each per seed). Thin replaces the last row by the first plus 0.001 times the original last row. Recur uses E146's estimated q. Cycle averages over all cyclic row orders and supplies the exact sign correction. Exchange controls include fixed -1, learned q from E146, fixed -0.5, and adjacent-only updates with 384 steps instead of 64. All use the same initial random coefficients within a test condition. Near-zero determinants can give large relative error. No integer rounding is applied.
