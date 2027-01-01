# E169–172 | Trust and observed transitions

Python 3.12, NumPy, SciPy, Matplotlib. Use a copy to preserve saved results.

```bash
export OPENBLAS_NUM_THREADS=1
python field.py
python links.py
python winding.py
python audit.py > checks.txt
python draw.py
```

The archive includes the 16 frozen E163 longer-wait models reused in E168. Each model infers two coordinates from three noisy frames of coupled waves u_t = -d u_x - c v_x and v_t = -d v_x - c u_x. Waves in different horizontal rows are physically independent. Across experiments the varying inputs are the row wave speed c, drift d and initial phases. There is no training on test targets.

## E169–170 | Confidence

Each seed has 3 remembered paths (ellipse, parabola, arc), 4 conditions and 24 fresh 16-row episodes per condition, giving 4608 paired forecasts. The reference path uses 384 inferred points at noise standard deviation .003. Evaluation uses .035. Stay draws from the path, leave draws from the filled ellipse, halves splits the rows with a random periodic offset, mixed draws independently by row with equal probability.

As in E168, direct uses row-pooled observations. Memory projects the result to the local tangent fitted to 28 neighbours. Each predicts the fourth frame at time .5 using times -.25, 0, .25. Let e and f be their respective mean squared joint errors per row at .5. Global chooses the lower error averaged across rows, hard chooses per row.

A new one-dimensional confidence field starts each episode at 0.5. It evolves for 16 steps of internal time. First apply periodic conservative nearest-neighbour diffusion with edge weight g. Then apply the exact unit-time logistic reaction with rate 2(e-f)/(e+f+.00001). Reaction uses g=0, diffuse uses .15, adaptive uses .15 divided by 1 plus the squared difference of neighbouring half-rates in units of .15. Confidence blends local rule coefficients before a 12-step forecast from times .25 and .5 to 3.5. All methods share these observations. This field does not retain confidence across episodes. Tangent fitting and row pooling are still supplied operations.

CSV errors are relative joint Euclidean norms averaged over episodes. checks.txt shows percent errors and paired bootstrap intervals for percentage point differences across 16 seeds, 5000 resamples. These intervals describe this benchmark only. They do not address generalisation to other wave families.

## E171 | Transition weights

Each model sees 64 uniformly spaced phase settings repeated 8 times, covering a full ellipse or the first 98% of its phase range. The latter has a missing 2% beyond ordinary spacing. The same 512 inferred points appear in each ordering. Loop crosses the seam, reflect retraces the points with repeated endpoints, shuffle scrambles order. Each point comes from fresh waves, not continuous integration across changing regimes.

Forty farthest-point centres get soft Gaussian activations with width .25, .5 or 1 times median nearest-centre distance. Accumulate outer products of consecutive activations as transition weights, then symmetrise. The external diagnostic labels a graph closed when the second nonzero normalised Laplacian eigenvalue divided by the first is below 2. Static uses the previous E164 proximity graph. See checks.txt for counts across all widths. This criterion also calls shuffles closed, so it cannot establish a cycle alone. Saved graph examples use seed 1, width .5, noise .003 and gap .02.

## E172 | Angular travel

A separate diagnostic uses new waves. Estimate the centre from coordinate extrema, unwrap polar angle and reject paths with 95th percentile absolute angular step above .8 radians. Report a cycle only when the range of unwrapped angles exceeds 1.25 turns. This supplied test assumes approximately planar, centre-enclosing paths. Reversal immediately after a full circuit is a deliberate counterexample. The two random walks take unit steps on 64 states with wrap or reflection. No positive result means insufficient evidence. The figure uses seed 1, noise .035 and gap .02, with the initial direction plotted positive. Each mode has 64 cases from 16 seeds, two noise levels and two gap settings. Graph weights and angular travel are external analyses of the field coordinates. Neither is fed back into the learner.
