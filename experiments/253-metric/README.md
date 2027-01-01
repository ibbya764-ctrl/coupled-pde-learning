# E253–256 | A reversible metric on predictive wave fields

Use Python 3, NumPy, SciPy and Matplotlib. Run from this directory in order. The inherited modules are dependencies only.

    export OPENBLAS_NUM_THREADS=1
    python geometry.py
    python switching.py
    python volume.py
    python ablate.py
    python report.py
    python compare.py
    python chart.py

Intermediate caches are regenerated. The CSV outputs contain fractions. Losses in the printed adaptation summaries are percentages. Worlds 49–64 use fresh draws of the prior grouped wave simulation. These are paired exploratory experiments with 16 worlds, not 16 independent observations per site.

## Mechanism

Two fields follow u_t = −v_x and v_t = −u_x. Each of 256 sites receives 96 independent noisy pairs 0.83 time units apart. Two fields at eight positions are mixed by an unknown orthogonal sensor transform. Four high-variance nuisance directions occupy the third spatial Fourier mode. The initial learner fits two 16 by 16 matrices A,B at each site by local prediction errors, linear decay, and diffusion over physical neighbours, retaining every channel.

With F=AB, form a spatially varying sensitivity field by relaxing G toward FFᵀ. Each step adds .25(FFᵀ−G)+.08ΔG using a periodic four-neighbour grid. H=(G+.04I)⁻¹G+.001I gives strictly positive weights. The squared distance between row vectors x and y is ||(x−y)H||², so the metric tensor is HHᵀ. The choice of sensitivity, filter and timescales is supplied. This metric varies by site and training time. It is linear within a site and cannot bend with position on a manifold. It is an added readout of a predictor, not a new learning rule for F.

## Geometry

For each family take three sites and 128 query centres among 1,024 independent observations per site. The six references are line, circle, filled disc, phase-locked harmonic, two independent phases and three independent phases. Their intrinsic dimensions are 1,1,2,1,2,3. First measure the number of local principal components needed for 95% of centred variation. This diagnostic often fails, even on clean three-phase signals. The exploratory second estimator measures log(4)/log(r_4k/r_k), where r_k is distance to the kth other neighbour. Use a site median and then the median across 48 sampled sites per family. The threshold 1.5 is an external diagnostic for circle versus disc only. Neither estimator supplies training feedback. The prediction baseline uses xF directly. Correct local dimension cannot establish topology, such as a torus.

## Adaptation

The same sensor basis and distribution of noisy inputs are used. One travelling component of the formerly independent third-mode noise now predicts the future clean wave. The opposite component stays unpredictable. All variants start from F and use the same online normalized prediction correction with three spatial diffusion steps on each increment. No ground-truth switch times or mode labels enter the updates. Each step supplies one new pair per site. Fixed independent test examples are reused at the reported checkpoints. The clean score separates the new mode by an evaluator-only orthogonal projector. Other modes are scored after its removal.

Ungated reads F directly. Frozen reads H_initial F. Hard applies a fixed subspace projection based on initial eigenvalues above .04, which does not test every possible pruning strategy. Adaptive reads H_t F using one updated metric step per pair. Instant uses FFᵀ immediately, and temporal removes spatial diffusion from the metric only. The three loss columns are total signal, newly predictable component, and remaining signal. The adaptive version initially slows response to the new direction. Its later overall advantage comes from lower error on the rest of the signal. Intervals in results.txt resample world indices 5000 times. Geometry and adaptation are different tests with different targets. No claim of scale invariance or autonomous dimension estimation follows from them.
