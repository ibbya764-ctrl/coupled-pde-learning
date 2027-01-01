# E289–292 | Waves on frozen learned frames

Run from the extracted directory in Python 3 with NumPy and Matplotlib.

    export OPENBLAS_NUM_THREADS=1
    python pilots.py
    python study.py
    python analysis.py > summary.txt
    python timing.py
    python width.py
    python figure.py > width.txt
    python verify.py

To regenerate only the plot use figure.py. All required eight-channel W files come from twisted_fields.zip. The earlier field learner is unchanged. Seed 1101 informed the choices. Seeds 1102–1112 supply 11 paired replications, previously examined for geometry. These are exploratory comparisons. Each uses 64 fresh noisy events per site. The medium reuses the earlier generator, with a different random stream from the original evaluation. Each source is a separate experiment, batched by linearity. Only horizontal interactions are enabled, so the eight rows are independent periodic rings of eight sites. No route search or full 2D propagation is tested.

## Transport

W_i is a frozen 16 by 8 matrix. In column notation, C_ij = W_i W_j^T maps neighbouring activity from j to i. The code stores right-facing matrices and uses their transposes for the opposite direction. For n=0,1,2 perform n local updates C <- C + 0.5(C-C C^T C) before launch. This polynomial gain correction is a designed Newton–Schulz step toward unit nonzero singular values. It uses neither phase labels nor a fitted operator. It is not learned. Optional input filtering applies W_i W_i^T once at the source. No global gain adjustment is made after return.

Write S h for the sum of both mapped neighbours. The undamped wave uses the explicit second-order difference rule

    h_next = 2(1-v²) h + v² S h - h_previous
    h_first = (1-v²) h_initial + 0.5 v² S h_initial

This is a discrete wave-like recurrence with fixed links and zero initial velocity. It is not a convergence demonstration for a continuum PDE. The nominal Courant number v is one in study.csv. Hop uses just one mapped neighbour, heat uses 0.5 h + 0.25 S h, and memory is a pilot alternative replacing the subtracted previous state at v=1 by Q h_previous where Q averages local C C^T across both neighbours. Heat has no lap time. Its numbers are source samples at the same times. Uncorrected links can amplify waves at long times. The corrected spectral calculations check the eigenvalues of S stay in [-2,2] up to roundoff.

## Measurements and controls

At the source, the target is the clean original after even nominal laps. For odd laps in the single-twist field, the sine component of the first wave reverses. Kind 0 and double are controls with no net reversal. If Y and R denote clean original and reflected signals, write a=(Y+R)/2 and b=(Y-R)/2. Signed is the projection of output minus a onto b divided by squared norm of b, ideally -1 for a reversal and +1 for identity. Invariant measures the projection on a. Error is global relative L2 in percent against the full target. This is a measurement of the return at the origin, not total field energy. All aggregation averages seed scores. In analysis.py, the hop-minus-wave comparison uses identical filtering and two correction steps.

Timing varies v, measuring the nominal first return at round(8/v) without choosing the best peak. Width applies 0–3 heat steps before wave launch, then scales by 1, 2, 8/3 or 3.2 to equalize the initial central peak for an ideal scalar ring. Width 3 spans seven sites. This adds preparation and increases input energy. The spectral calculation is equivalent to the local recurrence, checked independently in verify.py. The extra lag columns record one and two ticks later. Width was investigated after seeing sensitivity to timing.

## Takeaway

With filtering and two correction rounds, mean twisted return error at v=1 was 6.63% at step 8 and 10.71% at step 64. The matching relay gave 7.99% and 22.24%. Without either addition the raw wave gave 69.85% at step 8. The narrow pulse is highly sensitive to timing. At v=0.5 error was 72.13% versus 8.83% after broadening. The correction law, initial filter, directional restriction and second-order dynamics are supplied. The geometry determining which component changes sign comes from the learned local fields.
