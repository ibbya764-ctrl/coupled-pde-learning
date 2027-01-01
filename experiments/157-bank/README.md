# E157–159 | Learning and recombining wave rules

Run in a fresh directory with Python 3.12, NumPy 2, pandas and matplotlib.

```bash
export OPENBLAS_NUM_THREADS=1
python experiment.py
python dictionary.py
python audit.py > checks.txt
python plot.py
```

## Common design

The earlier E153 implementation is included in stream.py and common.py. Only run the commands above. Waves satisfy u_t = -c(y) v_x and v_t = -c(y) u_x on 16 periodic horizontal samples in each of 16 independent rows. A has speeds 0.65 and 1.35 on adjacent halves with random offset, B swaps them. Episodes start with independent random waves, modes 1 to 4. Three observed frames at times -0.25, 0 and 0.25 have independent noise of standard deviation 0.003. Local features X at zero predict the observed centred difference Y. The same 12 coefficients predict both fields with exchanged channels. The prediction uses 12 leapfrog steps from the latest observed frame. Error is the joint Euclidean error divided by the joint clean target norm at time 3.25. CSV errors are fractions. No forecast targets enter learning or retrieval. The observations already give evidence about the current dynamics.

## E157 | results.csv blocks 0–3

24 paired seeds (1–24, pilot 0 excluded). A for 280 episodes, B for 80, A for 80, B for 80. Compare the earlier protected trace with a bank of separate adaptive fields, each using the same error update and adaptive diffusion with slow recall disabled. An external controller updates the best matching field if global mean derivative squared error is below 0.04. Otherwise it trains a fresh candidate, promoted after five consecutive errors below 0.025. A match discards any unfinished candidate. No schedule or regime label reaches the controller. This changes routing and memory budget together. It does not isolate the effect of storage alone. The count column for expand records promoted fields after each episode. learned.npz holds the first run's final weights and speed profiles.

## E158 | results.csv blocks 4–10

Freeze stored rules. Test A, B, alternating rows, permuted A, constant 1, uniform random speeds in [0.65,1.35], then random choices of 0.45 or 1.55. Each seed has one profile per condition with 32 new waves. Global, pixel and row choose the lowest observed derivative error at their respective scales. Constant averages the maps. Compact uses two-means clustering on the learned stencils and retains assignments. Blend fits a bounded interpolation per row between maps. CompactBlend uses the clustered maps.

## E159 | dictionary.csv blocks 0–2

Recreate the same training with fresh test streams of 24 waves per profile. Test permuted A, continuous in-range speeds and out-of-range speeds, respectively. Discard assignments. Keep two 12-coefficient cluster centres p and q. Given the current observations, fit one scalar t per row by least squares to Y ≈ Xp + t X(q-p). Hard rounds to an endpoint, bounded clips to [0,1], free permits extrapolation. Ridge fits 12 coefficients from the same 32 scalar observations per row with penalties 0.01 (ridge), 0.1 (ridge01), 1 (ridge1). The smallest penalty performed best of these three overall. Checks show descriptive paired 95% bootstrap intervals over seeds in percentage points, without multiple comparison correction.

Two clusters, row pooling, linear combination and least squares are supplied. Only the two templates are learned. 6144 to 24 counts persistent forecast coefficients only, excluding training state and temporary fitted values. The synthetic family varies along a single physical parameter and is especially suitable for this test. Results cannot establish general mathematical discovery, retention across arbitrary environments or an advantage over all direct estimators.
