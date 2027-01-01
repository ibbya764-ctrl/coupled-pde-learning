# E86–90 | Field memory and changing dynamics

Reproduction requires Python 3, NumPy and Matplotlib. Extract in a clean directory and run in this order. All experiments are exploratory and use matched paired random seeds across arms. The prior field system is included as dependencies (source.py, system.py, test.py, edges.py, confirm.py, distributed.py). Only the commands below are needed.

    export OPENBLAS_NUM_THREADS=1
    python bench.py
    python report.py
    python growing.py
    python consolidate.py
    python paired.py
    python pack.py
    python damping.py
    python transfer.py
    python checks.py
    python visual.py

Each trial sees the first 10 noisy height frames of a periodic 16 by 16 wave movie and predicts 12 steps ahead. Relative error is the Euclidean norm of the final error divided by the norm of the clean final frame. CSV values are fractions. Means are over 24 runs, equally weighted, within each condition. Very small final fields inflate relative errors. transfer.csv also supplies absolute RMSE. The test boundaries are known. Only the outcome arm receives a noisy observation of the final frame after making its forecast. The source generator computes additional channels but supplies only heights. No global optimiser or spectral predictor is used. Thresholds, replay horizon, five-point Laplacian, learning rules and form of the simulator are provided. The fixed control is the earlier distributed Trace with four heat steps. Growth does not mean continuous creation of spatial locations or neurons.

## E86

bench.py compares fixed memory to moving age cells under unit ageing per episode. Each new field enters at age zero. If three cells have equal width, merge the two oldest by summing, doubling their width. This gives logarithmic growth. The mean version stores accumulated propagation maps. Density stores 32-bin linearly deposited histograms per site, retaining multimodal information. Local kernel retrieval around the current map uses bandwidth .028 and age weights (1+midpoint age)^(-p), p=.5 or 1.5 for fast. Gated uses four-step replay on visible frames. Flat is one accumulated histogram, all stores unmerged maps and recent retains six recent episodes. This is a discrete age-transport approximation, not an exact continuous dilation operator or proof of scale invariance. No optimisation of the kernel width. The fixed system uses a different retrieval algorithm, so these comparisons cannot isolate age compression.

## E87–88

growing.py uses the E86 seed streams plus long. Each cell matches stored coefficients by locally diffused four-step replay error. If stored error is below 1.7 times current error it may reuse a value. The cell adds another layer when no match is found. A layer is allocated across the whole sheet when any site needs it. The new fixed and growing arms store 8-bit coefficients and 8-bit counts. Vacant positions use the live estimate during replay. The previous six-slot control uses float64 and zero fill. Age reduces trust by inverse square root of elapsed episodes since use. Feedback also tracks relative replay success. Hybrid requires neighbourhood support. Internal feedback sees only the prefix.

confirm_age.csv uses fresh seeds (455000 onward). consolidate.py tries merging entries within .024 at each cell. The outcome variant additionally updates a byte of local confidence by comparing post-forecast squared error with a live no-memory forecast. Sixcompact limits merged storage to six. Paired log reports percentage-point differences with exploratory paired seed bootstrap intervals. No multiplicity adjustments. pack.py takes the unconstrained growing arm and packs the valid bytes and per-site uint16 lengths between episodes. Restoration must reproduce all counts, coefficients and test errors exactly. Byte totals exclude temporary simulation buffers and interpreter overhead. Packed age-free memory omits the unused clock. Counts saturate at 255, and this pack format only accommodates lengths up to 65535. No run approaches either limit. The restored runtime still needs dense working arrays.

Matched uses stencil-generated waves, flux uses variable face conductivities with four substeps, analytic uses superposed plane waves. These three streams each use four conditions in 16 episodes. Drift varies propagation smoothly across 40 episodes. For these four streams scores start at episode 4 (zero-based). Return scores only episodes 36–39 after a 30-episode gap. Long shuffles 12 recurring uniform propagation settings across 96 episodes, scoring the last 16. Maps are not environment labels. See report.py for exact masks. Bench and growing use the same initial 5 streams. Results in the last cohort should be compared only to controls in that cohort.

## E89–90

damping.py generalises velocity evolution to v_next = rho v + D Laplacian(u), then u_next = u + v_next. Estimate one rho in [.5,1] and a spatial D from the visible frames by coupled sensitivity fields and five damped residual corrections. D sensitivity is for a uniform additive perturbation and used as a local heuristic. Shared rho uses a spatial sum. Each episode re-estimates rho, retaining the D memories. The fixed control does the same propagation fitting but keeps rho=1. Both use the same growing memory and post-episode packing. Runs mix three persistence values with two conductivity layouts over 36 episodes. Score episodes 6 onward. The learner receives the model family, not the persistence value.

transfer.py retests with conservative flux, four substeps and exponential damping. Each condition has 24 episodes per seed, scoring episodes 6 onward. Uniform has constant damping within an episode. Spatial varies damping across the grid. Switch changes damping immediately after the last visible frame and is deliberately unpredictable from the visible physics alone. These are simulations with similar inductive assumptions, not physical measurements. There is no general stability or convergence guarantee.
