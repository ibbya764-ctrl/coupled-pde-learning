# E261–264 | Fast and slow fields in a changing wave task

Use Python 3.10+, NumPy and Matplotlib. Run from the extracted directory. The supplied tables let you skip the simulations.

    export OPENBLAS_NUM_THREADS=1
    python fields.py pilot 31 2 patches,curved direct,error,slow,both,fast,linear
    python fields.py pilot2 31 2 patches,curved signed,mix,trace,split
    python fields.py pilot3 31 2 patches,curved align,average,soft
    python fields.py test 101 12 patches,curved,bands,uniform direct,error,both,fast,slow,signed,soft
    python fields.py matched 201 8 matched_patches,matched_curved direct,error,both,fast,signed,soft
    python analyse.py > summary.txt

## Task and score

The wave generator and discrete spatial diffusion are carried over from geometry_feedback.zip. Each of 256 sites learns a separate 16 by 16 predictor F on a periodic square lattice. At each update the site observes one new pair of noisy snapshots of two counterpropagating waves on its own circle. Equivalently u_t = -c v_x and v_t = -c u_x. Modes 1 and 2 carry the signal, mode 3 carries independent interference, and a random orthogonal sensor mix is common within a run. Speed c takes values 0.5 or 1.75. At update 80 bands and curved maps rotate 90 degrees, a 4 by 4 tile checkerboard shifts two columns, and uniform stays unchanged. The curved map thresholds a sum of two sinusoids. No map labels enter training. Sites are tasks, not mesh points on one physical wave.

At each checkpoint a phase-specific independent panel of 32 examples per site is scored against clean targets using ||prediction-target|| / ||target|| over all sites and channels. CSV units are fractions. The summary and figure use percentages. Phase 1 is the second phase. Step zero uses the new test panel before any new training. A seed is the unit of replication, paired across methods. Summary intervals are 95% percentile intervals over 10,000 paired seed resamples, descriptive without multiplicity adjustment. Wins count lower errors for the first method in each comparison. Within and across are mean conductances for final edges connecting equal and different speeds. Undefined means are NaN.

## Dynamics

F first receives 0.85 x^T(y-xF)/(1+||x||²), then a weighted graph Laplacian step of size 0.14 with conductances computed before the sample. M follows F after diffusion by M += 0.12(F-M). H tracks the excess squared loss when each endpoint tries the other's predictor on its own current observation. Sum both swapped losses, subtract both own losses, divide by 12 to obtain h. Update H with 0.84 H + 0.16 h. The original rule clips negative H after each update. The signed variant clips only when reading it. Thus helpful evidence can cancel harmful evidence over time. Conductance never exceeds 1. The two averaging rates are quite close. This is one test of differing time scales, not a search for optimal separation.

Let D(A) be squared Frobenius distance across an edge and P = max(H,0)/0.025. Main rules use exp(-cost).

| Code | Cost or conductance |
|---|---|
| direct | D(F) |
| error | P |
| both | P + D(M) |
| slow | D(M) |
| fast | D(M) + D(F-M) |
| signed | P with signed storage |
| soft | Conductance 1/(1+D(F)^2) |

Fast uses deviations from a running average, without swapping predictions. Soft has no persistent edge state. Extra exploratory settings are implemented in fields.py. Pilot seeds informed which variants to retain. In the matched control, all methods use direct diffusion in phase zero while accumulating their own auxiliary states in the background. The evaluator turns on their respective rules at the switch. This deliberate intervention tests adaptation from common predictors, not autonomous detection. The main test never switches the learner's rule. The grid, adaptation laws, prediction objective and time constants are supplied. These discrete field experiments do not demonstrate autonomous discovery of geometry or continuum convergence.

Time means are trapezoidal estimates over the nine checkpoints from step 0 through 80. They give equal weight to each unit of elapsed time. Individual updates between checkpoints are unobserved.

## Interpretation

Retaining the sign of the error history reduced final relative error versus clipping the history by 0.87 to 1.06 percentage points across four main environments, with all 12 seeds improving in each. Adding the slow predictor difference to the clipped error cost raised time-averaged error in all four. That combination can only suppress sharing further for a given state, so the result could reflect over-restriction. The matched tests favour signed history on time mean for both geometries and direct over signed at step 80. Soft gives the best mean on bands and uniform in the main test. No universal winner is established.
