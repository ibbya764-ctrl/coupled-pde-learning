# E160–163 | Learning coordinates for coupled wave dynamics

Run from this folder with Python 3.12, NumPy 2 and Matplotlib. A fresh copy preserves the original results.

```sh
export OPENBLAS_NUM_THREADS=1
python evaluate.py
python controls.py
python report.py > checks.txt
python geometry.py
python probe.py
(cd patient && python evaluate.py && python linked.py && python ../report.py > checks.txt)
```

## E160 | Training and recruitment

This branch reuses the E159 input stencil and forecast integrator. It replaces the stored maps and cluster centres with a shared base rule w, a variable list of directions B, and coordinate fields z. It does not include all earlier memory or scale-selection machinery. The 16 by 16 periodic grid contains independent horizontal rows. The two wave fields satisfy

    u_t = -d u_x - c v_x
    v_t = -d v_x - c u_x

The simulator evolves the characteristic waves exactly at speeds d+c and d-c. The learner receives three frames at times -0.25, 0, 0.25 with independent Gaussian noise of standard deviation 0.003. Each row has independent random phases for modes 1 to 4. X contains 12 local inputs per channel at time zero. The target Y is the two-channel centred time difference from these frames. No physical parameter labels enter the updates. For each of 16 seeds, 320 batches of two examples use independently chosen row speeds c = 0.65 or 1.35 at zero drift. The next 320 also draw independent row drifts d = ±0.25. The learner does not receive a switch signal.

The predictor uses W = w + zB. Starting with zero base and no directions, it updates w by the average of local prediction-error gradients. Each direction receives the same gradients weighted by the corresponding coordinate, followed by global QR orthonormalisation. Every 40 updates, if mean derivative error squared over 20 batches exceeds 0.012, it recruits a direction from the first row's mean residual gradient, up to four directions. Growth is an engineered response to error and is sensitive to timing. history in growth.csv records rank before that step's recruitment.

## E161 | Inference and prediction

D = X Bᵀ. Each cell builds G = DᵀD and b = Dᵀ(Y-Xw). These statistics diffuse horizontally for 8 explicit heat steps with coefficient 0.25. Then 24 local iterations from z = 0 approximate the least-squares solution by adding (b-Gz)/(trace(G)+0.0001) in column convention. The geometry and normalisation are supplied. The directions and coordinates are learned or inferred. Slow updates, recruitment and orthogonalisation use global operations. This is a hybrid field model.

From the two latest observations the frozen rule predicts 12 leapfrog steps to 3.25. Error is the joint relative Euclidean norm over both clean fields. CSV values are fractions. Each seed/test has 16 new waves with speeds uniform in [0.65,1.35]. Speed uses zero drift, both uses independent uniform drift in [-0.25,0.25], noisy uses the latter with noise 0.02. Outside uses independent choices c in {0.45,1.55}, d in {-0.4,0.4}. Tests use fresh observations. The learner is estimating dynamics from these before forecasting.

Methods include early (stage one), first (final first direction only), local (zero diffusion), diffuse (eight steps), pooled (exact row average then iterations), ls (direct row least squares in learned basis with 1e-7 regularisation) and ridge (fit 12 coefficients from scratch per row with penalty 0.01). The ls comparator uses E159's fitting principle with the new basis. Bootstrap intervals resample paired seed means 5000 times. The figure uses standard seed 1, averaging 16 rows per condition. Connections and colours use known parameters for display only.

## E162–163 | Controls

The first eight seeds test a one-direction cap and a separate linked case with d = (c-1) × 0.25/0.35 from the beginning. Both linked test batches use this same dependence. The linked training thus contains only two distinct parameter pairs. It tests redundancy on this support, not arbitrary curved relations. Patient repeats all 16 seeds imposing 160 updates between additions. This wait was selected after seeing early overgrowth in the standard runs. Comparisons are exploratory. Neither stage duration nor data family varies in the timing comparison.

## Coordinate readout

probe.py checks linear decodability after training. For each standard seed, average inferred coordinates horizontally per row. Fit a linear map with intercept from coordinates to known speed and drift on 256 new rows, then score R² on another 256 independent rows. This supervised analysis does not affect forecasts or training. High scores show accessible information and allow rotation or mixing of axes. They do not show that the model assigns semantic labels or that each direction has a unique meaning.

The patient folder's linked.py repeats the linked control with the extra waiting period. See linked.csv there. The two linked batches are independent samples of the same linked relation, despite the reused batch identifiers.

## Forecast summary

Mean joint relative error in percent. Each main condition uses 16 independently trained seeds. The timing adjustment is exploratory on the same seeds.

| Test | 8 diffusion steps | Longer wait between additions, 8 diffusion steps | Ridge |
|---|---:|---:|---:|
| Speed only | 6.62 | 6.54 | 6.84 |
| Both | 7.96 | 7.80 | 7.27 |
| Outside | 13.94 | 12.81 | 9.71 |
| Noisy | 11.39 | 10.89 | 16.35 |

On the eight matched seeds the one-direction cap gave 44.53% on both factors, versus 7.93% with standard growth. With both factors, disabling diffusion at test increased the 16-seed error to 28.60%. Direct least squares within the learned subspace gave 8.29% for clean observations and 10.21% for noisy observations. See checks.txt for paired uncertainty and the remaining controls. The simpler ridge baseline wins on clean two-factor data and extrapolation. The strongest advantage over that baseline here was with measurement noise.

Standard growth went from one to two directions in 10/16 runs and from two to three in 6/16. It used two directions unnecessarily on 7/8 linked runs. With the longer wait, 16/16 went from one to two in the independent experiment and 8/8 stayed at one in the linked experiment. A separate linear readout of standard coordinates on held-out rows gave average R² of 0.99960 for speed and 0.99906 for drift. No performance on unseen physical laws or arbitrary changes of dimensionality is established.
