# E141–144 | Testing the scalar field in two and three dimensions

Reproduce in a copy with Python 3, NumPy, pandas, SymPy and Matplotlib.

```bash
export OPENBLAS_NUM_THREADS=1
for f in volume transfer audit plot
do
  python "$f.py" || exit 1
done
```

The included experiment.py and rich.py provide functions inherited from the earlier prototype. This is a numerical field model of a designed mathematical task, separate from the wave simulator. The 2D and 3D models train from scratch. They share the learning procedure but no learned weights. Training uses no determinant, volume or orientation labels. Matrix products generate composition examples. A candidate is evaluated against determinant values only after selection and refinement.

## E141 | degree.csv

Every seed generates an orthogonal scrambling of the n² entries. Random training matrices have Frobenius norm sqrt(n). Train the supplied bilinear composition family on 4096 noisy pairs with a periodic 8 by 8 learning field. Estimate the identity code by relaxation. For each of 8192 other noisy coded matrices try 96 steps of internal inversion. Rank by residual error. These are finite-step failures, not labels for exact singularity.

The second field can choose from homogeneous polynomials of degrees 1, 2 and 3. Each candidate uses all symmetric monomials with multinomial normalisation, including 165 cubic terms for 3 by 3 inputs. Select the hardest 1536 of the first 6144 internal trials. A 4 by 4 field minimises squared candidate response to those cases with local damped updates, diffusion and unit normalisation. Average weights and scale to unit response at the learned identity. Compare hard-to-easy mean square response ratios on the other 2048 attempts. Controls turn off diffusion on the second field or shuffle inversion residuals. Identity scaling can make poor candidates unstable. There are 16 seeds per dimension.

## E142–143 | transfer.csv

New cohort of 32 seeds per dimension. Failure uses the same criterion. Joint adds a composition consistency error. For each candidate use 512 imagined pairs to choose among sum, both differences, product, average, first and second argument, indexed 0 to 6. The criterion adds the smallest relative discrepancy to the inversion ratio. The pattern column always refers to the joint choice. Practised continues local learning only if the product wins. Use 4096 internally composed pairs with 800 reaction and diffusion steps to reduce multiplicative inconsistency. Acceptance of a multiplicative hypothesis is not a proof.

External evaluation uses 2048 fresh tests per condition and seed. Normal is the training scale, unscaled uses Gaussian entries, thin replaces the last row with the first plus 1% of the former last row. Relative is the L2 score error divided by the L2 norm of true determinants. Orientation measures sign agreement. Volume measures relative L2 error predicting transformed triangle area or tetrahedron volume from the original size times the absolute score. Orientation and volume checks are supplied by the evaluator. The composition column always reports the normal-scale pair test and is repeated across conditions. Reported rates are fractions. The audit resamples 32 paired seed means per dimension for exploratory 95% intervals.

## E144 | coeff.csv and rounding.csv

Each variable-length coefficient row gives seed, dimension, method, degree, then coefficients ordered by combinations_with_replacement over zero-based row-major entry indices. The external decoder applies the inverse coordinate change and checks that this polynomial agrees numerically with the scrambled field. An analyst-selected nearest-integer rule rounds coefficients in the original matrix coordinates. SymPy compares the rounded polynomial to the exact determinant and checks multiplicativity for a matching example in each dimension. Only rounded matches have this guarantee. Good rounding does not imply exact singularity detection by the field.
