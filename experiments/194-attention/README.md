# E194–197 | Replay timing and compressed memories

Run with Python 3.12, NumPy, SciPy and Matplotlib in a copy of this folder. All 16 wave model checkpoints and cached observations are included. Regenerate the cached wave inputs with generate.py if desired.

```sh
export OPENBLAS_NUM_THREADS=1
python online.py
python compress.py
python pause.py
python audit.py > checks.txt
python plot.py
```

## Common design

This continues E190–193. The frozen coupled-wave encoder estimates two coordinates from three noisy frames. The inner simulator obeys u_t = -d u_x - c v_x and v_t = -d v_x - c u_x. A second system learns 2 by 2 transformations between scrambled sites. Each of 256 receivers gets one hidden transformed neighbour or a sum of two divided by sqrt(2). Local learning updates all candidate links against what other links do not yet explain. Each seed has 24 training frames and one held-out frame. Test forecasts evolve a clean starting wave through 3.25 time units at the estimated destination conditions. The learner has no access to the forecast target. The relative joint wave norm error is averaged over the 16 models. Bad replaces one training target per site with a target from a neighbouring scrambled site. Base uses ordinary sensor noise. New mixtures and evaluation phases use 1940000 + seed for streaming and compression, and 1970000 + seed for the pause follow-up. The underlying encoded observations remain shared. Compare within experiments.

CSV error and double are fractions. Double measures exact recovery of both incoming links at two-source sites using a .35 norm threshold only for scoring. Count measures replay updates per site, excluding original observations, score calculation and storage. It is not CPU cost. The last CSV column counts fractions at 23 or more replays for stream, exactly 24 for other tables. Checks report percent errors, per-site counts and paired bootstrap intervals in percentage points over 16 seeds. Exploratory comparisons have no multiplicity adjustment.

## E194 | Progress during ongoing input

After each arrival a site can replay at most one earlier example, never twice. R is the squared residual on earlier observations divided by their summed target power. A slow baseline starts at 1. Progress is the positive part of baseline minus R. The baseline moves 25% toward min(1,R) each tick. Attention starts at zero and moves 55% toward progress. Replay the worst unused observation if R exceeds .012 and attention exceeds .04. This local temporal reaction has no spatial diffusion. The random control uses the very same site schedule but samples an unused frame randomly. Budget allocates the same number of sites each tick to highest R. Error uses only R above .012. Adaptive waits for all data and then revisits the largest remaining error at each site until the same R threshold or exhaustion. Ordered replays all frames in original order.

Progress gave 15.87% versus 16.86% for random, but delayed adaptive replay gave 10.25%. Replay during input used 16.20 updates on average versus 7.65 delayed. Timing, order and learning-rate history all differ. A causal claim about timing alone would require further controls.

## E195–196 | Memory and self-generated examples

A shared first pass uses the original signals. Each alternative memory is then used for delayed adaptive replay. Subset retains 6 or 12 paired frames. Mix stores orthogonal random linear combinations of all 24 pairs, using the same transform on both layers. Quantisation clips normalised values to ±3 and rounds to signed levels with 7 or 127 positive steps. compress.py simulates quantisation in floats. pause.py actually buffers int8 arrays, then decodes for computation. The payload of 24 pairs of 256 sites with two coordinates in each layer is 24 KiB at 8 bits versus 192 KiB at float64, excluding masks, working arrays, encoder and weights. Four-bit packing was not implemented.

Self generates random standard normal inputs and uses the unchanged first-pass map for targets. By construction these have zero initial prediction error, so no adaptive update fires. Forced self uses all 24 synthetic pairs in order. These controls do not test imagination with independent feedback. They show a limitation of training a predictor on its own unchanged outputs.

## E197 | Replay during quiet periods

Both variants buffer 8-bit observations and attempt at most one replay per site per idle tick. Instant allows replay immediately. Quiet maintains a scalar activity trace starting at zero with A updated to .6A + .4 on arrivals and .6A on idle ticks. Only A at most .1 permits replay. Local normalised risk and unused frames still control selection. There is no end marker. The short schedule inserts five 2-tick pauses, one per four observations. The long schedule puts the same ten idle ticks after observation 12. Both end with 28 quiet ticks. The trace suppresses all short gaps, so the short result closely matches deliberately delayed replay. The long gap remains a failure case. This gate, the pauses, thresholds and replay mechanism are supplied. Only the decisions within those rules depend on experience. Neither an autonomous sleep mechanism nor compression of general mathematical methods has been demonstrated.
