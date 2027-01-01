# E10–12 | Shared memory, sequence context and reversal

Run from this directory on Linux with GCC, Python 3, NumPy and Matplotlib.

    gcc -O3 -fPIC -shared wave.c -o wave.so
    python order.py
    python cycle.py
    python analyse.py
    python benchmark.py

The last two commands use the included results. The 12 geometry files, wave.c and prior/simulation.py are from pathways.zip. No changes to the C integrator. Medium is a periodic 64 by 64 lattice, forward Euler step 0.04, repeated at 0.02 on seeds 0 and 1. Time is dimensionless. Mean voltage in central disk radius 2 must exceed 0.5. Reported latencies interpolate first crossing. Each event uses a radius 3 source at distance 16 in one cardinal direction. IDs 0 east, 1 south, 2 west, 3 north. Recompute isolated response m_i for each cardinal input on the original medium. These are trace snapshots at time 32. Baseline B is their arithmetic mean.

## Protocol
One 64-trial schedule per geometry per task. Every trial has an order, a common decision point and a target. The target depends on order, a seed-specific flip, reversal after trial 32, and 15% label noise. Targets are south or north. Each model gets the same schedule and predicts before observing the event. Training continues throughout, so these are online measurements. The common marker is represented by a 0.8 attenuation of the order feature, not a simulated intervening pulse. The input sequence is assembled from cached isolated traces. The task tests retaining a mapping from an encoded order to a response. It does not test autonomous sequence parsing.

Order.py uses east and west traces in either order. A single position suffices. Cycle.py uses east, south and west in one of six orders. Cyclic rotations preserve class, swaps invert it. Random rotations make individual positions uninformative in expectation. The feature is a pointwise antisymmetric product of three trace differences, passed through tanh. It deliberately supplies the symmetry of the task. Trial records are seed*_0.04.csv and cycle*_0.04.csv. Step counts start at zero.

Each model predicts G = clip(B + xW,0,1) from a signed feature x. Multiply original conductivity by 1+1.5G and rescale to conserve its spatial mean. Run fresh response PDE with true source, reset fast fields, integrate trace m. Update shared W at each site by rate times x times (m-B-xW). Each rate has a single map for all sequences. Mixed prediction averages two maps. Scripts calculate both rates for convenience but single-rate predictions read just one. Fast rate .45, slow .07. Blind uses constant x=.8. Scrambled randomly changes the sign of x. No order-keyed storage. Only maps persist. Accuracy uses closest of two target templates to G, ties half credit. Labels never used to update W. Timing includes target propagation only. It excludes encoding and preparation costs.

Results.csv reports online averages by period and paired differences versus the blind rule, with descriptive 95% bootstrap intervals over geometry/schedule pairs. Stable pools trials 13–32 and 45–64. Switch is trials 33–40. No multiple comparison adjustment. Classification.csv gives additional diagnostic-only baselines for cycle.py, with online exponential smoothing at .3. Last baseline has access to signed order class and uses one scalar to learn polarity. No PDE timings are attributed to it. Field snapshots are example unclipped predictions for one fixed order after 32 and 64 trials. No anatomical regrowth, learned encoder, or claims of biological fidelity.

Additional post hoc comparison: run python scalar.py. This supplies the signed class directly, updates one scalar using true target IDs, and deploys the full matching calibration trace (broad on initial tie). It uses two stored target templates and the same conductivity budget. Latencies recomputed for every possible target/template pair per geometry. This is a privileged baseline, not a single-scalar replacement for the entire simulator.
