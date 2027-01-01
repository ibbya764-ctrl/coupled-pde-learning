# E13 and temporal context controls

From this folder on Linux with GCC, Python 3, NumPy and Matplotlib run

    gcc -O3 -fPIC -shared wave.c -o wave.so
    python bank.py
    python experiment.py
    python controls.py

Bank files are included so GCC and the first two commands are optional. base contains the 12 conductivity inputs and previous cycle schedules. All seeds are reused; extra schedules test new event histories on existing geometries. Exploratory, synthetic, no anatomical change.

## Physics
Same periodic 64x64 reaction diffusion solver as prior work. Input 0 east, 1 south, 2 west, 3 north. Reaction at the central detector is mean voltage crossing .5. Recompute four calibration traces after 32 units on the base geometry. Each seed has 23 possible actions: broad mean of four traces, eleven convex combinations of south and north traces or eleven combinations of two hand-specified straight corridors (Gaussian width 4 around source to detector line segments). Index increases with north weight. D times (1+1.5G) rescaled to same spatial mean; peak, spatial concentration and physical preparation cost not matched. Calculate all 46 latencies and cache. Halved step on seeds 0 and 1 only. Planning minimizes predicted expected time using a perfect response table, without actual outcome access at selection. Computational cost excluded.

## Temporal experiment
Sequence inputs are three calibration trace images, no live propagation between them. Normalize centered images u. Transition feature is sum of outer products u1 u2^T + u2 u3^T, normalized as a whole. Code evaluates exact inner products via Gram matrices. Positions use concatenation. Online normalized delta learning predicts the target sign, then updates with its true sign. This is supervised online prediction. f is converted to a clipped probability (1+f)/2, no independent calibration. .45 fast, .07 slow, fixed mean, adaptive exponential weights on discounted squared error, discount .85 inverse temperature 6. order_given directly supplies the old symmetry class. Ties count half. Sequence indices are lexicographic permutations of 012. y=1 north.
Original uses prior 64 steps/seed. Variable uses twelve 96-step streams/seed with 4% independent reversal hazard, 15% noise. Random has fair independent outcomes. Held_out tests the final trial only after 95 draws excluding its sequence, two repeats per omitted order/geometry, fixed mapping per stream. Only rotations of the same three inputs are involved. means.csv contains geometry averages; events.csv has full original results. hard means all-in except ties; mix rounds predicted probability to nearest tenth; plan minimizes expected time. report.txt columns follow means.csv through route_plan.
## Additional feedback experiment
controls.py runs fresh sequences in 24 repetitions per seed with 3 blocks of 64. First 85% predictable, then random, then reversed with 85% reliability. No phase input. Compare spatial transition features with one-hot transition features. After seeing the target, compute equal minus planned time from the bank even for unused actions. Discount with .9 and divide the moving average by .25, clipping to [0,1]. Next trial interpolate equal and planned actions by this weight then round. The gate is programmed and gets counterfactual feedback. controls.csv aggregates each block. check.txt columns accuracy, equal, planned, gated, weight for spatial then one-hot in each block. No claim of a learned physical world model.
