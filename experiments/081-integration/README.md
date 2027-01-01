# E81–85 | Integrating local prediction, plasticity and field memory

Python 3, NumPy and Matplotlib. Run from a clean extraction in this order.

    export OPENBLAS_NUM_THREADS=1
    python test.py
    python summary.py
    python edges.py
    python analyze.py
    python confirm.py
    python report.py
    python adaptive.py
    python distributed.py
    python verify.py
    python visual.py

The archive includes CSVs, raw plotting inputs and results. All runs are exploratory. Script names identify separate cohorts. Do not subtract scores from different cohorts as paired differences. Model development used earlier results. Error is L2 norm of final height error divided by true final L2 norm, with lower better. Average scores use equal weight per returning episode and seed. Each sequence has 16 episodes. First four are excluded for return scores. All physical grids are 16 by 16 periodic. No derivative targets, timing labels, camera pairs or Fourier methods enter the learners. source.py uses the previous wave_fields.zip generator. It computes derivative channels for compatibility, and tests only pass channel zero.

## Implemented dynamics

At each tick v is the current minus previous height. The update is v_new = v + D lap(u), then u_new = u + v_new. D is a learned per-cell propagation coefficient incorporating the space/time step ratio. This supplies a second-order wave model, a five-point Laplacian and a [0,.48] bound. It cannot identify speed separately from sampling rate. A sensitivity field follows the same dynamics driven by lap(u). Its derivative is exact for a uniform additive change in D. Multiplying local residual by local sensitivity is a heuristic for changing individual cells, not the exact vector gradient. One-step fitting starts at zero, followed by four relaxation updates with four-step predictions replayed inside the visible prefix. This is discrete PDE-inspired learning using the prefix in batches, not an autonomous continuous PDE. No external gradient optimiser is used.

The edge version first estimates D without pooling. Three more updates exchange sensitivity-weighted evidence between neighbours under a diffusion rule. Conductance is .18 exp(-((D_i-D_j)/.055)^2). Each exchange conserves the spatial sum. Parameters, rule, replay horizon, storage budget and thresholds are engineered. The predictor only sees heights from the first ten frames of each streaming episode, then starts from the last two observations to predict twelve steps with no correction. Episode boundaries are known. Final truth only enters scoring.

## Experiments

E81 test.py. waves.csv uses the same three noisy or clean calibration movies and fresh test movies as E80 for an initial comparison. In sequence.csv noise SD .035, with 10 or 20 visible frames. Simple diffusion blurs boundaries. Memory version uses a single whole-grid selector. Each stored map is replayed against visible frames. Gate uses local residuals. New and slot columns apply to respective active mechanisms. The first sequence is a development set.

E82 edges.py. Edges, memory and local residual-based trust. Reuse compares mean squared four-step replay error against 1.7 times the new map's error. Six maps maximum. The nearest matching memory gets a running average update and trust can favour the new map locally. No replacement when full. Memory size and reuse columns describe the integrated bank, including on control rows. Prior repeats early settings. Fresh has new maps and 12 randomised sequences. Noisy doubles measurement noise. Moving translates each episode independently. In boundaries.png the highlighted diagonal example is the last occurrence of type 2 in fresh seed 0. Oracle gets the true map but noisy initial frames.

E83 confirm.py repeats comparisons on 24 new seeds. Matched uses the supplied stencil, flux uses face-averaged coefficients and four substeps, analytic uses plane waves at two speeds and two frequency bands. Each sequence includes four scene types in permuted blocks. No inputs identify these types. Quantised versions store maps in uint8. 4bit uses 16 levels without packing. 8bit versus float64 saves 87.5 percent of the coefficient bytes only. Fresh maps stay full precision. The equal_steps arm adds the same number of updates with zero exchange. Bootstrap intervals in report.py compare paired seed means, exploratory only.

E84 adaptive.py. A separate cohort compares blends of smooth and edge predictions. Fit on six visible frames and compare predictions to remaining four, then refit using all ten. Soft uses spatially diffused residuals, global_gate uses a scalar, mid uses equal weights. Each has an independent 8-bit bank. 'reused' is a bank diagnostic even on no-memory rows. No single blend was uniformly best.

E85 distributed.py. Independent 24-seed cohort. Each cell has six local coefficient and count slots. Its decision uses local replay error after 0, 4 or 32 heat steps. Slot numbers are allocation order and are not guaranteed to refer to the same type in neighbouring cells. Unallocated slots are zero during replay and excluded from local selection. The full system uses no central selector in this variant. The central comparison uses a global choice plus local error weighting. No-memory uses the same edge predictor. 'reused' is a fraction of sites for distributed variants. Checks include paired bootstrap intervals across seeds, numerical sensitivity, conservative flux and translation equivariance. No continuum convergence study or validation outside synthetic waves. Spatial coupling and memory are tested here. Autonomous clocks, full self-directed exploration and invention of mathematical operators are open.
