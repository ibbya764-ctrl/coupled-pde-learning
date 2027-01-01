# E149–152 | Which component learned the rule?

Run in a copy with Python 3, NumPy, SciPy, pandas and Matplotlib. The original wave learner is in direct.py. The other imported modules and coeff.csv are inherited from earlier runs.

```bash
export OPENBLAS_NUM_THREADS=1
for stage in baseline waves_test bridge selective
do
  python "$stage.py" || exit 1
done
python compare.py > checks.txt
python plot.py
```

All four studies use 32 seeds. Relative errors are Euclidean ratios, with 1 representing 100%. Checks include counts, uniqueness, finite outputs and exploratory paired bootstrap intervals over seed means. The plotted panels have independent seeds and different diffusion schedules.

## E149 | Original wave benchmark
baseline.py repeats the E112 wave simulation, learned geometry, memory channels and local coefficient updates. Each world uses 12 training and 12 held-out movies. The model sees frames 0 to 3 and forecasts frame 15. Diagonal and axial worlds alternate across seeds. Only the diffusion of the 12 prediction coefficients is toggled. Both arms preserve the spatial neighbourhood inputs and the earlier region-learning mechanism. Averaged uses a single spatial mean weight vector after training. Isolated refers to the coefficient updates only.

## E150 | New coupled PDE
waves_test.py generates analytic solutions of u_t = -c(y) v_x and v_t = -c(y) u_x. Characteristic waves travel horizontally at different row speeds. Rows are physically independent. The learning field can communicate in both directions. Grid spacing 1, time interval 0.25, periodic 16 by 16 lattice. Forty-eight noisy examples train the unchanged E112 plastic function with 12 passes at step 0.65 and two at 0.06. A target time derivative is approximated from centred time samples. Inputs are five horizontal offsets of both fields and two vertical neighbours of v. The equal reciprocal law is supplied by swapping u and v when predicting the second equation. No learned coupling between the equations is claimed.

Rate error compares with the analytic time derivative on 24 fresh wave pairs. Forecast error compares the u field after 12 leapfrog updates from two clean frames. Initial and final times are 0, 0.25 and 3.25. Familiar means fresh phases at Fourier modes 1–4. Short means held-out modes 5–6. Central uses a textbook two-neighbour stencil with true speed. Scramble permutes training sites after input windows are constructed and undoes that permutation for prediction. Average uses a single spatial mean of isolated coefficients. The npy files show learned coefficients for the first layout.

## E151 | Determinant pairing
bridge.py adapts the E112 local update to 81 features on a 16 by 16 lattice. Its output is tested for exact equality with the original routine on the first 12 inputs at seed 0. Each site sees 16 different training examples replayed 24 times. The inputs are nine matrix entries times nine minor scores from an earlier mathematical field. The target is the earlier unrounded 3D score. These are externally decoded coefficients. Error averages over site-specific predictions or evaluates the spatial mean on 512 held-out examples. Matches is the fraction of strongest pairings that match the complementary minor. This test stops at 3 by 3. No recursive algorithm is learned.

## E152 | Delayed and selective sharing
selective.py uses new random seeds and trains all sites with diffusion off. Then compare no sharing, 12 rounds of uniform diffusion and 12 rounds with fixed edge conductance 1/(1+(distance/0.08)^6), where distance is the Euclidean difference between neighbouring fitted coefficient vectors. The threshold and schedule are supplied. This isolates the effect of selective sharing at fixed timing. No short-wave training is included.
