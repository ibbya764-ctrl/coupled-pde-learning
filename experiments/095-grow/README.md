# Coupled fields, experiments 95–99

## Reproduction

Run from this directory with Python 3, NumPy, SciPy and Matplotlib. Run in a copy to preserve original outputs.

```bash
export OPENBLAS_NUM_THREADS=1
for stage in local hierarchy tune validation second finaltest anticipate audit plot
do
  python "$stage.py" || exit 1
done
```

The CSV files are individual runs. Logs contain the original console summaries. audit.txt records paired bootstrap comparisons across layouts and numerical checks. The original supporting modules from interacting_fields are included. No downloaded data are needed.

## Local structure (local.py)

On the earlier 16 by 16 periodic wave benchmark, local regression statistics diffuse across the grid. Correlated errors on neighbouring pixels strengthen links. Repeated diffusion along links defines the pooling operator. No region count is required. Dense arrays implement these calculations. Downstream coefficient fitting still uses global least squares.

With ten noisy training movies (noise 0.012), mean twelve-step relative error fell from 11.34% with the earlier clustering to 7.32%. With three movies it fell from 32.56% to 18.46%. At noise 0.04 local link recovery collapsed. F1 compares predicted and true same-region pixel pairs using a diffusion weight cutoff of 0.02. The plot only shows internal horizontal and vertical neighbour boundaries, so its counts differ from the all-pair metric.

## Hierarchy and operator search (hierarchy.py through finaltest.py)

The simulator adds feedback through 64 small regions nested within 16 larger ones. A second memory filters the first. The initial two-level attempt scored 26.73% versus 26.51% for one level. Differencing observations improved small-region recovery. The revised method estimates larger connections after accounting for the small-region trace with supplied retention 0.65. Development sweeps used true region scores on six layouts. The final 24 fresh layouts start at seed 735000. Each layout gets its own training movies, so this measures learning anew on fresh layouts.

Training uses 12 movies of 24 frames each. Ten fit candidate coefficients and two guide forward selection before refitting on all twelve. The base terms include momentum, directional spatial differences and a restoring term. Up to three additional terms combine spatial pooling with zero, one or two memory filters. The allowed retentions 0.35, 0.65 and 0.85 include the generating values. This is a restricted numerical search outside the field dynamics. Two spatial levels are explicitly provided as an option.

Four test movies per layout supply frames 0–3 for forecasting frame 15. Error is the Euclidean norm of the height error divided by the clean target norm. Standard noise is 0.006. Mean small and large pair F1 were 0.971 and 0.900. Mean errors were 26.31% with one level, 20.93% with displaced larger regions, 7.46% with two learned levels, 7.39% with two levels and at most one filter per term, and 1.22% with true regions. The paired one-to-two gain was 18.85 percentage points (exploratory 95% bootstrap interval 15.30–22.24). Error rose to 33.22% at noise 0.012. With larger-region feedback disabled the search still used that level on 16 of 24 layouts. Parent F1 there only measures agreement with an inactive template.

The clock experiment changes memory retention alone to r raised to the supplied interval. Wave dynamics and sampling stay fixed. Retiming reduced two-level error from 23.28% to 8.04% at half interval and from 32.10% to 8.49% at double interval. This tests adaptation with known timing. It does not establish scale invariance.

## Predictive trust (anticipate.py)

Separate single-level experiment with recombined dynamics. Each decision gets two full frames and twelve noisy pixels of a third. A mixture weighs uniform expectations and four transition predictors with different forgetting rates. Later noisy observations through frame 9 identify the likely law for retrospective scoring. These observations are unavailable at decision time. Results average the final 48 of 96 episodes over 24 seeds.

| Sequence | Uniform | Persistent | Adaptive |
|---|---:|---:|---:|
| Regular | 66.25% | 27.05% | 27.70% |
| Random | 65.95% | 84.46% | 66.15% |
| Reversal | 66.66% | 56.55% | 51.28% |

The adaptive rule protects against misleading history and loses a little on stable sequences. It has yet to be tested inside the two-level learner. A useful next control is to gate additional spatial levels by repeated out-of-sample forecast gains and measure false activation on independent single-level worlds.
