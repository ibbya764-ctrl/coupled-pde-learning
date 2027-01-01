# Active experiments with coupled fields | E127–132

Run in a copy on Linux with Python 3, NumPy, SciPy, pandas and Matplotlib. The multiprocessing scripts use fork to share read-only arrays. Use a fork-based environment (tested with Python 3.12). The following commands recreate the data, summaries and first chart.

```bash
export OPENBLAS_NUM_THREADS=1
for f in ring alternatives active_wave continuous challenge dipole
do
  python "$f.py" || exit 1
done
python check.py > checks.txt
python verify.py > challenge.txt
python verify_dipole.py > dipole.txt
python figure.py
python compare.py
```

Other files support the inherited wave model. There are 32 independent seeds per experiment, with paired trials within seed. Scripts report proportions and fractional errors. Confidence intervals in text summaries resample paired seed means. These are exploratory synthetic tests. Selection of experiments uses designed Bayesian updates outside the field equations.

## E127 | ring.py
A periodic diffusion field has 196 sites and 49 hidden positions. Candidate breaks are restricted to edges whose endpoints are both hidden. This supplies the ordering and possible cut locations. A unit impulse at a visible site gives a noisy return amplitude after 16 steps. The known diffusion step is 0.23. Noise standard deviation is 0.006. Adaptive sensing chooses the unused site with largest posterior variance in predicted readings, then weights each explanation by Gaussian likelihood. Static fixes variance priorities before reading anything. Near favours sites closest to possible cuts. Random samples without replacement. Each of 24 layouts per seed is tested intact and with one cut. Initial class probabilities are equal. Weak and double are additional stress cases outside the initial model. The located field is only intended for the single-cut test.

## E128 | alternatives.py
Four supplied classes have equal prior mass. Labels 0, 1, 2, 3 correspond to intact, one cut, one link at 25% conductance, and two cuts. Case 4 is a held-out half-strength link. The instrument can sample returns at 8, 16 or 48 steps. Multi chooses the time and site, one_time only the site at step 16. A time-site combination is used at most once. Classification accuracy excludes case 4 because no answer in the list is correct there. Confidence means the model's largest class probability conditional on the supplied list.

## E129–130 | active_wave.py and continuous.py
Same seeds and synthetic movies for both approaches. The 16 by 16 wave learner estimates local operators from training movies and uses four supplied calibration contrasts (axial versus diagonal, two directional changes and damping). Two full noisy frames are available. Choose individual noisy sites of frame 2, then forecast frame 15 from the first two frames with the updated model. The complete third frame is generated for evaluation convenience, but only queried responses enter inference. Budgets count additional readings. Relative error divides the height error norm by the clean target norm. Each seed has eight test movies per condition.

Discrete inference predicts all 81 combinations on a 3 by 3 by 3 by 3 grid and averages forecasts with updated probability weights. Continuous inference starts with a Gaussian matching the grid mean and covariance, uses rank-one updates and forecasts with the resulting mean operator. Differences therefore include the forecast averaging rule. Both assume measurement uncertainty 0.015 for inference. Adaptive chooses high predictive variance, amplitude prioritises strong initial activity, static freezes the initial variance ordering. Grid uses combinations on the list. Between samples intermediate values. Outside sets damping coordinate to 1.6 beyond the grid maximum 0.9, retaining the same linear family. No inference of the four directions from scratch is claimed here.

## E131–132 | challenge.py and dipole.py
Eight layouts per seed, six cases each. Classes 0–3 are unchanged. Cases 4 and 5 have a single link with uniform conductance 0.37–0.63 and 0.75–0.90 respectively. A new fifth class contains nine supplied conductance candidates. The prior is uniform across the five classes and uniform within each. Flag when posterior mass of the new family exceeds 0.5. No autonomous invention of a new family is assumed.

Each probe starts from a reset field with fresh independent noise. Repeated readings are allowed. Return probes measure the impulse response at the source. Cross adds the option of measuring transmission across a hidden run. Dipole instead adds a unit-norm opposite-sign pair at the two visible ends of the run and measures along that same unit vector. Probe times are 8, 16 or 48. The held-out prediction target is clean transmission across hidden runs at step 64, averaged over candidate-edge entries, including repeated entries for long runs. Old and expanded use identical readings chosen by the expanded family. Old renormalises the four original class probabilities. Gated uses the expanded prediction only when flagged. The RMSE is absolute. The old model is deliberately misspecified on the two new cases. Comparisons of probe types are paired within a script. E131 and E132 use fresh seeds.
