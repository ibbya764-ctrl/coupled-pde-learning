# E206–209 | Can connections grow from field dynamics?

Run with Python, NumPy, SciPy and Matplotlib. The 16 frozen wave encoders, encoded samples and cached links are included. From this directory run

    export OPENBLAS_NUM_THREADS=1
    for f in field control continuous activity pulse sensitivity; do python "$f.py"; done
    python audit.py
    python results.py
    python growth.py

The earlier comparison outputs bridges.csv and active.csv are bundled with their scripts. To rebuild cached data from the frozen models run generate.py, flat.py, rough.py and cache.py in order. The figures in results.txt use percentage points, except wrong counts and raw fractions in controls and sensitivity. Bootstrap intervals resample 16 paired seeds 5,000 times after averaging the three geometries. These are exploratory comparisons on reused benchmarks.

## What the system receives

A learned wave encoder provides two coordinates. Two labelled actions move them around a randomly relabelled periodic 16 by 16 grid with flat, smooth or irregular rotations. The link competition in links.py uses 24 examples per receiver and action. Cached receiver rows are estimated independently. Hidden rows are zeroed before field evolution. All cached source identities match the actual shifts (checked in results.py). Thus visible topology is unusually reliable. Neither the mask shape nor original coordinates are provided as geometry to the diffusion operator. The missing observation flags are available.

## What evolves

E206 uses a graph heat equation on pairs of sites. For each action a pair carries support K and a 2 by 2 matrix F. Observations are clamped. Each endpoint can follow either observed action or its reverse. A supplied global count C_ab measures how often moving both endpoints in directions a,b preserves a visible link of the same type, normalized over 16 possibilities. On these grids all weight lands on matched directions. Imposing this diagonal by hand gives the same 90.02% scattered recovery as counting. Equal mixing gives 37.92%. With two unrelated random permutations the scalar control recovers 0.39% and guesses incorrectly on 90.91%. The regularity assumption is strong.

E207 lets inferred links conduct immediately. For a pair p moving to q via links a,b the scalar flux is C_ab K_a K_b K_p. The matrix gain at q is C_ab F_a^T F_p F_b and the loss at p is C_ab K_a K_b F_p. Reverse links transpose matrices. The local reaction is 0.8 (K_p² F_p − F_p F_p^T F_p). It favours equal singular values near K. Euler step 0.6 repeated 48 times. The sparse implementation assumes partial permutations and unique candidate sources, with an assertion on conflicts. It cannot resolve competing sources. The matrix field directly predicts waves. Source recovery scores populated indices, with an additional strength >0.05 diagnostic for passive runs. No route enumeration or promotion threshold is used in continuous.py. The graph equations are discrete spatial dynamics. No continuum limit is established.

Halving the timestep at fixed duration on seed 1 smooth scattered changed wave error by less than 0.001 percentage points. Halving reaction strength kept all scores finite. Removing the reaction led to nonfinite scores in 96/96 cases. A scalar norm reaction failed in 69/96. These failures concern this integration scheme and duration.

E208 plain heat selection on the fixed graph underperformed random choice. E209 recomputes ten nonlinear steps from observations per query, then evolves heat h for 20 steps on K with source given by measured fraction and decay 0.4. The programmed readout selects the unmeasured receiver-action with greatest (h+0.01)(1−K) plus small random jitter. Each of 12 queries reveals a cached row. Final prediction restarts from the expanded observations. Controls use uniform heat or random selection.

## Interpretation

With 15% scattered omissions continuous feedback recovered 99.63%, equalling explicit route search. Mean relative joint wave error fell from 15.87% to 13.66%. With a 6 by 6 hole both recovered 12/72. After 12 queries heat plus uncertainty recovered 52.78% including the queries, versus 39.41% uncertainty alone and 34.09% random. Wave errors were 23.06%, 25.75% and 26.03%. Scattered queries showed no clear heat advantage. Each score averages three eight-action routes on a held-out input per seed and geometry. The chart shows individual hidden strengths and their means for smooth seed 1.

The field fills gaps in an already structured representation. The action channels, matrix transport, reaction, correlation count, query rule and training environment are supplied. The system has not independently discovered a connection law. A useful next test is to let local direction affinities evolve from prediction error under conflicting paths, measuring abstention on unrelated graphs.
