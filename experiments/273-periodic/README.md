# E273–276 | Periodic coordinates

Run in order with Python 3, NumPy and Matplotlib. Saved coefficient arrays allow rerunning analysis.py, topology.py, surface.py and draw.py without retraining.

    export OPENBLAS_NUM_THREADS=1
    python period.py
    python analysis.py > summary.txt
    python dense.py
    python topology.py > counts.txt
    python surface.py
    python draw.py

## What the system sees

Two independent random-phase single-harmonic waves move in opposite directions by hidden shifts. Eight samples of the sum and difference on a circle are mixed by one random orthogonal sensor matrix per seed. Inputs and targets include independent third-harmonic and Gaussian interference. The period is in the generated data. No angle, sine, cosine or adjacency between parameter values is passed as a label to the learner. The learning grid is a separate periodic 8 by 8 lattice. Each site has one randomly assigned task. Training uses 320 noisy input-target pairs per site. The matrix fields then freeze and local coefficients reset. Adaptation uses 80 new labelled-by-outcome examples per site. Relative L2 errors compare predictions to clean targets on 32 separate examples per site. These are within-family adaptation experiments.

The arc and loop tasks use 16 tied shifts on half or all of a turn. Test shifts are offset half a sample interval. Isolated disables all spatial diffusion on the full-turn task, leaving sites trained on only their own shift. The pair condition uses independent shift combinations on an 8 by 8 parameter grid, randomly permuted over sites. A separate dense probe repeats each frozen predictor at four new combinations, 256 points on a 16 by 16 grid. These are repeated measurements, not extra training runs. Twelve seeds 801–812 are shared across conditions.

## Learning and measurement

The learning rule comes from the previous wave-coordinate experiment. Each local predictor is G plus the sum of four scalar coefficients times four matrix fields B. G and B learn from local prediction residuals. Both diffuse by an explicit periodic Laplacian step of 0.16, then B takes four additional steps of 0.2. The local scalar update uses residual alignment with each field response, cubic damping and clipping. This is a discrete coupled field system. Its four channels, affine readout, update rule and spatial topology are supplied. Rank 1 and 2 constrain adaptations to the top training principal directions after each update. Rank 4 is unrestricted. Projections are external diagnostics. The figure draws unconnected points from one run with no averaging in the two leading training axes.

Metrics file columns train1–3 and test1–3 are the three longest first-homology persistence lifetimes divided by cloud diameter. Analysis uses all 64 four-dimensional vectors without labels or PCA. Each edge enters at its Euclidean length. Triangles enter with their last edge. Binary boundary reduction pairs birth edges with death triangles. The code checks a line and a square. Angle columns report mean absolute wrapped errors in degrees from a separate linear probe fitted to training codes and sine/cosine targets and evaluated on adapted codes. Only this measurement and plot colours use phase labels. Error columns are percentages. Summary prints mean, min and max across seeds in metrics column order after seed.

The dense analysis builds Vietoris–Rips complexes over the binary field using distances divided by each cloud diameter. topology.py scans connected components and independent loops. surface.py independently reduces boundary matrices through tetrahedra to compute Betti numbers 0–2, checked on an octahedral sphere. The three scales were selected after examining a preliminary scan. They are correlated checks. Homology at sampled scales does not prove the underlying manifold is a torus. Two independent single harmonics have a natural four-component sine and cosine description, so this deliberately favourable setup tests whether the learner recovers that structure.

## Timing correction

Preliminary runs inherited time 0.83 in the main generator while the dense probe used 1. All reported results and arrays use time 1 throughout. The preliminary runs are excluded. For an explicit generator check, run verify.py.
