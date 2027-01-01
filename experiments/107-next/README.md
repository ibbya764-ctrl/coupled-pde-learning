# Spatial operators and recall, E107–110

Run in a copy with Python 3, NumPy, SciPy, pandas and Matplotlib.

```bash
export OPENBLAS_NUM_THREADS=1
for f in geometry_test outside stencil online blind archive audit
do
    python "$f.py" || exit 1
done
```

Other modules are inherited dependencies. CSV errors are fractions. Each script uses 32 fresh seeded 16 by 16 periodic environments with per-layout fitting. Four noisy frames 0–3 are available to predict frame 15. Error is the Euclidean norm of prediction error divided by the norm of the clean target. It can exceed 100%. Geometry and stencil tests pool movies within layout before taking ratios. Streaming tests score one movie at a time. checks.txt contains tabulations plus a paired layout bootstrap. All experiments are exploratory.

## E107 | geometry_test and outside
The E106 simulator and endpoint model fitting remain in use. Eight prior movies produce a binary link map. Each of eight new movies independently estimates local feedback from two observed increments. To retrieve a map, maximise correlation between observed absolute neighbour differences and transformed closed edges. The library contains 256 periodic translations times four quarter turns times two scales (identity or central 8 by 8 crop doubled). The transformed values are also reversed. Scale changes concern feedback patterns only. True region geometry stays fixed. Exact match is the generating index. Negative one indicates no such index. With a novel map the old unaligned map and forced alignment can both mislead.

Outside tests a fresh cohort with a correlation cutoff of 0.5, falling back to current-only links below threshold. Unlisted transformations are 0.47 radians and 1.5 times magnification, nearest-neighbour sampling. Veto intersects aligned links with the current mask. An explicit global search supplies the allowed transformations. There is no learned symmetry group.

## E108 | stencil and blind
The preliminary stencil test retained axial second differences in region inference. Blind replaces those with eight independent neighbouring samples there as well. Each layout uses 12 training and 12 test movies. Even seeds use axial couplings and odd seeds diagonal couplings. Both use magnitudes 0.21 and 0.14. Free predicts next height with nine current samples in a 3 by 3 square, previous central height, and two pooled traces with supplied retention 0.65 and 0.85. Regression moments diffuse across adjacent sites for 32 rounds, then each site solves a regularised linear system. Given uses the two axial second differences even when the true generator is diagonal. True_regions supplies exact pooling as a control. Free weights w0–w8 are row-major roll offsets, w9 is previous height, w10 and w11 are traces. Given uses two axial differences, central value, previous value and traces with zero padding. The expected centre coefficient is 0.905. The image averages spatial and layout means. The spatial family and memory mechanism are engineered.

## E109–110 | online and archive
These isolate operator memory with true pooling regions supplied. After eight axial examples, 40 independent movies follow in blocks of ten alternating axial, diagonal, axial, diagonal. No change cue is supplied. Local regression moments diffuse for eight rounds. Three memories keep the last movie, exponentially blend with 75% retention, or preserve initial training. For each forecast the two visible transitions select a memory by total squared error. Completed noisy movies update memories only after prediction. Archive adds a frozen snapshot of the current movie's local regression moments when the noisy frame 15 relative error exceeds 25%. The original comparison uses the same first three memories in the same run. Choice 3 denotes the first added snapshot. This stores sufficient statistics, with no demonstrated storage savings. There is no cap or pruning in this short test. The first unexpected switch remains expensive. No single run combines transformation search, blind region inference and archive learning.
