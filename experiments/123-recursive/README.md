# E123–126 | Repeated expansion, selective reuse and gaps in geometry

Reproduce in a copy with Python 3, NumPy, scipy, pandas and matplotlib.

```bash
export OPENBLAS_NUM_THREADS=1
for f in grow metric holes missing gaps audit plot
do
  python "$f.py" || exit 1
done
```

Other scripts are inherited dependencies or summary utilities. Five independent cohorts each contain 32 seeds. Tables in checks.txt use ratios, with paired exploratory 95% bootstrap intervals for mean differences in percentage points resampled across layouts. The audit checks row counts, uniqueness and finite values.

## E123 | grow.py

The synthetic periodic 16 by 16 world extends E119 with a difference of diagonal couplings and a change in damping. Training starts with 12 movies each for two endpoint laws. The initial one-dimensional representation is the line between their estimated 12-coefficient operators. Shared regions are learned from the first endpoint. Each new batch supplies six training and four validation movies. For a new candidate compare one-step mean squared error with that of its projection onto the existing space. A gain above 10% appends the normalised residual to the basis. All earlier basis vectors stay fixed. The series contains familiar behaviour, axial anisotropy, extra measurement noise, diagonal anisotropy, recombination, altered damping, extra noise and another recombination. Gain rows record validation gain and resulting size. The environment supplies batch boundaries and the presentation order is fixed. The learner has predefined neighbourhood and memory features.

For each test use the first four noisy frames to estimate a local coordinate field by 24 reaction and edge-sensitive diffusion updates. Forecast frame 15. Error is the Euclidean norm of height error divided by the clean target norm pooled over eight movies per case and layout. Stage 0 is the initial line, stages 1–3 follow the three novel effects, stage 4 follows all batches. Test mixtures vary smoothly in space except the uniform control. Tests use identical movies for every stage. These tests measure reuse within a designed linear family.

## E124 | metric.py

Fresh layouts. Local sensitivity is the Gram matrix of changes in predicted height along the basis axes. Point uses local evidence alone. Pooled diffuses this matrix and the residual correlations three times on the grid. Scaled additionally normalises each axis by the square root of its local sensitivity plus a small regulariser inside the square root. Each uses 24 damped iterations. Old runs E123's update on this cohort. Choose estimates each saved stage from the first visible transition, compares its predictions on the second visible transition, and refits the winning stage on both. The choice is per movie. Size for choose is the mean stage dimension. Compare choose to scaled for the effect of selection alone. This is an engineered sensitivity measure, not a general learned metric.

## E125–126 | holes.py, missing.py, gaps.py

Separate diagnostic experiment. Synthetic samples are randomly embedded in 12 coordinates and observed with Gaussian noise. At each multiple of the median nearest-neighbour distance, link close pairs and fill every triangle. Count connected components and independent loops. The latter is edges minus vertices plus components minus the rank of triangle boundaries over the binary field. The code tests a filled tetrahedron and a square. This procedure is explicitly supplied and does not recover the complete topology. The initial samples are regular rings, a Fibonacci sphere, two separated rings, and a product of two cycles. Missing removes observations without replacement. Gaps compares a full ring with arcs created by omitting four or twelve consecutive sample sites before random deletion. The nominal open or closed structure refers to the underlying shape. The target is one component and either zero or one loop. The scale sweep is exploratory with no learned choice of scale.
