# E173–176 | Local transformations of wave representations

Run with Python 3.12, NumPy, SciPy and Matplotlib in a copy of the archive.

```bash
export OPENBLAS_NUM_THREADS=1
python flow.py
python turn.py
python physical.py
python audit.py > checks.txt
python chart.py
```

All 16 frozen two-coordinate E163 models used in E172 are included. Their physical waves obey u_t = -d u_x - c v_x and v_t = -d v_x - c u_x. Rows are independent. Each point is inferred from three noisy frames with time step 0.25, eight horizontal diffusion steps and a spatial mean of local coordinates. The new transformation module is separate from the frozen learner. No E169 confidence field is used here. These are simulations on synthetic data, not biological evidence.

## E173–174 | Local maps, composition and return

Wave speed c = 1 + .33 cos(s) and drift d = .23 sin(s) with s = t + warp sin(t). Here t is a condition parameter, separate from wave time. Warp is zero or .65. Draw 768 independent start parameters uniform on [-π,π] and pair them with t+π/8. The model sees inferred coordinate pairs, without t or physical labels. Each observation has fresh wave phases and .003 noise. Reuse the same pairs in reverse order for a separate backward map. Both directed maps are fitted, so this does not establish autonomous discovery of an inverse.

For source z let a=(z1,z2,1), and let f be its observed destination. Deposit outer products of a with (a,f) on a 65 by 65 coordinate grid with spacing .02. Each of 12 heat steps retains .2 and receives .2 from each axial neighbour with periodic boundaries. The simulator samples these smoothed moments by bilinear interpolation. Local solves a regularised affine least-squares fit from the moments at each query, using the global fit as a fallback. Displace adds just the smoothed mean local displacement. Affine uses one global least-squares map. The grid, affine rule family, heat process and regularisation are designed. The coefficients come from experience. This is a local discrete transport model, not a learned differential-geometric connection.

Evaluate at 192 fresh starts. Coordinate error is the joint Euclidean norm of prediction minus fresh inferred target divided by the norm of centred targets. Back means four steps forward then four backward. Identity leaves the start untouched at 16 steps, where it is a strong baseline by construction. checks.txt gives seed means in percent and paired bootstrap intervals in percentage points across 16 models. Chart shows the first test point of model 1.

## E175 | Physical forecast after changing conditions

Use 768 pairs in both arms, with matched random draws. Covered samples the whole parameter interval. Missing maps starts uniformly into the complement of [-π/4,π/4]. Only source locations are excluded, so some destinations can enter the interval. Test 192 new starts inside that interval. After 1, 4 or 8 map applications, predict the evolution of fresh waves under the resulting condition. Each candidate receives only one exact initial wave state at time zero, with a midpoint first step and 12 leapfrog steps to time 3.25. The privileged comparison receives three noiseless frames to infer the actual destination rule. The unchanged arm reuses the original inferred rule. Errors are joint relative norms over both physical fields, averaged across seeds. This is a forecast after changing the environment, not a continuous wave simulation during the transformation.

## E176 | Distinguishing reversal after closure from an early turn

Use a separate external time-symmetry test. Generate a 64-step outward journey along a full ellipse or an arc missing 0.5%, 2% or 5% of its phase. Reverse for 64 steps with no repeated endpoint. Randomise the phase and observation offset. Supply period 128. Average corresponding inferred positions over 1, 2, 4 or 8 periods. Estimate the reversal index by minimising disagreement between forward and backward observations around each candidate. Declare closure if opposite reversal points differ by less than .65 times the mean step length estimated from four-step chords. No angular unwrapping or true reversal labels enter the decision.

Each condition has 8 trials per model across 16 models. Columns are 1, 2, 4, 8 repeats. First row counts closed decisions and second row counts correct reversal alignment. The test assumes periodic retracing and cannot establish the topology of a general path. Cases with errors below the distance threshold are inherently hard to separate. This is a different test from E172.
