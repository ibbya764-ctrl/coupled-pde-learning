# E76–80 | Coupled fields on travelling waves

This is a new benchmark extending the local_fields.zip motion and diffusion ideas. It does not retrain or modify the old dye model. Python 3 with NumPy and Matplotlib. Run from the extracted directory in order.

    export OPENBLAS_NUM_THREADS=1
    python experiment.py
    python shared.py
    python predict.py
    python stable.py
    python radial.py
    python route.py
    python check.py
    python plot.py

CSV files are the underlying results. Some scripts also have stdout captured in .log files. Errors are relative Euclidean norms over test instances, grid and relevant frames within a seed, averaged equally across 12 seeds. For route comparisons each condition has equal weight. The illustrated first movie of seed 0 is not the average. It shows two poor selections, with errors about 38% in the first two rows and 1.5% in the third. The selector chose the wavelength method in all three shown examples.

## E76. Local operator fields

Synthetic superpositions of seven plane waves on a 16×16 torus of side 2π. With wavevector k the angular frequency is c times its length. Training c=1, lengths 1–3.4. Each training interval supplies two 44-frame movies per seed. Fields of local input/target second moments diffuse for 100 nearest-neighbour steps (0.2 Laplacian), then each site solves a regularised linear system. This replaces E75's iterative weight rule. Zero diffusion is a control. The sensors for velocity, spatial derivatives and the Laplacian are supplied analytically during training. Integration learns one-step displacement from velocity readings and accumulates it externally. A forecast output uses past height to estimate next height. Temporal taps use ages 0,1,2,3,4,6,8,12,16, spatial taps use 25 offsets. Sparse variant greedily selects 4 temporal or 9 spatial taps at the centre site. No future frame enters causal predictions once the warm-up period is excluded. Array rolls wrap during feature generation but the wrapped values are discarded. Time indices 32 through 51 inclusive are tested on 53-frame movies. Divergence is learned x differentiation applied to the learned x gradient plus the analogous y composition. Wave disagreement compares estimated second time derivative to estimated Laplacian, initially assuming unit speed. Acceleration error uses the analytic reference at actual speed.

## E77. Clock scaling and cancellation

results.csv compares stored filters at dt=.1,.15,.225,.3 with fixed, nearest and interpolated coefficients, and an approximate log-norm rule. summary.txt is in percent. shared.csv uses a different prior. Assume W(dt)=dt^p W0 and select p separately per output by leaving one of four training intervals out in turn. Score 81 exponents from -2 to 2 at .05 intervals on spatially pooled moments. Then fit W0 on all training intervals using spatially diffused moments. The blind control always applies the shared weights at clock .15. The spatial learner now also pools all four sets of training movies. Thus its improvement cannot be attributed to the clock alone. This is a supplied scale family and supplied timestamps. There is no automatic estimation of an unknown physical clock. The .05 and .4 tests extrapolate. Wave speeds, phase and frequency changes can be confounded. Finer waves have lengths 3.5–5.5 in wavevector space. Noisy height has Gaussian noise with SD .02, clean velocity still used for standalone integration. The first stage tests include phase-matched cases.

## E78. Uncertainty and unstable predictions

predict.py uses two sensors with equal marginal noise. Three additional 70-frame movies of the current condition are available for calibration. Estimate variance by half the mean squared difference. This assumes independent noise. The paired regression uses cross-products between cameras. The ratio column estimates the coefficient linking the second time derivative to the Laplacian with cross-products. In this simulator it should equal speed squared when filters are accurate. The rate filter can be regularised by estimated sensor variance. The next stage is a separate fitted second-order recurrence in present height, previous height and the learned Laplacian. This structure is supplied. It forecasts frame 13 using only frames 0 and 1 from a new sequence. Direct application is unstable in many noisy cases. The single-camera, fixed and paired results, including failures, are in forecast.csv. Different test movies from E76.

## E79. Stability and wavelength controls

stable.py spatially averages the Laplacian kernel, retains the real Fourier multiplier, bounds the previous-state coefficient and clips the present multiplier so each modal recurrence has roots of magnitude at most one. This is an imposed safeguard. The band variant also masks final frequencies above the highest reliably excited radius inferred from calibration sensor power and the estimated noise floor. That uses a supplied global Fourier representation, not a learned local PDE mechanism. radial.py uses a separate supplied reversible recurrence per frequency, fixing the previous coefficient to -1. Pooling modes of equal wavenumber assumes isotropy. Unsupported frequencies are dropped. Independent mode control has no pooling. Neither option discovers the Fourier transform.

## E80. Choosing procedures

route.py chooses among bound, band and wavelength pooling by holding out each calibration movie in turn, testing 12-step forecasts on five segments per held-out movie and picking the lowest mean relative error against noisy observations. The frozen choice is then refit on all three calibration movies and scored against clean targets on both the earlier test and fresh independent initial patterns. Choice numbers are 0,1,2 in that order. Same seeds across conditions allow paired comparisons. All cases are exploratory. Fresh movies are extra simulation draws, not confirmation on a different simulator. Noise correlation .9 makes the two-sensor variance estimate systematically too small. The selector sometimes performs worse than the best fixed method. Check.py (lowercase filename) validates row counts, finiteness, reproduced candidate scores and a temporal causality perturbation.
