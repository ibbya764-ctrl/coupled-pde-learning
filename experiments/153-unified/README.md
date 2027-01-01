# E153–156 | Memory, spatial coupling and simulation scale

Run with Python 3, NumPy, SciPy, pandas and Matplotlib. Work in a copy to preserve the saved outputs.

```bash
export OPENBLAS_NUM_THREADS=1
for stage in stream scale choose
do
    python "$stage.py" || exit 1
done
python audit.py > checks.txt
python plot.py
```

## E153–154 | stream.py

This is a new integration of the E150 two-field wave benchmark and the E112 local prediction update, with explicit memory and variable edge conductances. common.py retains the E150 data generator and input stencil. The wave equations are u_t = -c(y) v_x and v_t = -c(y) u_x. Rows are physically independent, and learning can exchange information across rows. Training uses Fourier modes 1 through 4 with independent phases in each row. Row speeds are 0.65 and 1.35 with a random offset. Regime B interchanges those speeds. Each of the 32 runs has 280 A episodes followed by 80 B, 80 A and 80 B episodes. The learner has no change cue. Each episode uses fresh initial waves. Long-lived state persists across episodes.

Three noisy frames at times -0.25, 0 and 0.25 supply a two-channel centred difference observation. Use the current and slow weight fields to predict that observation and diffuse their squared errors one step. Local positive relative improvement times the confidence field sets the fraction recalled. The blend is used to predict the next 12 steps from times 0 and 0.25, and to form the next learning update. The clean target at time 3.25 is for scoring only. The first returning forecast has three observations, so it is not blind anticipation of a switch.

Local learning is normalised prediction-error correction. Edge conductance falls with a running estimate of how much swapping neighbouring coefficients changes local predictions. This coefficient field diffuses with step 0.075. Slow weights track it at a gated rate. Repeated low error gradually protects the slow trace against overwriting when the new rule differs. There is a single protected trace. Its protection is monotone. The 12-input stencil, reciprocal use of the same update for both channels, gates and thresholds are programmed. This is a discrete reaction and diffusion learner, with separate physical and learning time.

The forget control disables recall. Isolated disables coefficient diffusion only. Uniform fixes edge conductance at one. Leaky removes long-term protection. Every other feature is retained. Block numbers 0–3 denote A, B, A, B. Each error is the relative Euclidean norm across both fields, then averaged across episodes and seeds. Saved npz snapshots show the first seed after each block.

## E155 | scale.py

Train the full learner for 280 A episodes. Freeze weights. On 16 new seeds start each simulation from one noisy state, use a midpoint first step and forecast three units of physical time. Grid spacing and time steps both shrink by the same factor. Interpolate the horizontal axis and repeat local weights at new positions. The native grid takes 12 steps. Double and triple resolution take 24 and 36 steps, respectively, and are sampled back at original sites. Compare linear with Fourier interpolation. These are periodic, band-limited synthetic waves, an especially favourable setting for Fourier resampling.

## E156 | choose.py

On a further 16 fresh seeds give each method the same two noisy frames at times 0 and 0.25. Use the first to predict the second on all three candidate grids and choose the lowest joint squared error separately per episode. Forecast from the second frame for three further time units. Method 4 is the selector. Methods 1, 2 and 3 denote fixed refinement factors. The interpolator and test-time search are supplied externally. There is no learning on held-out modes. Eight episodes per seed and band are scored jointly by a relative Euclidean norm. Seen uses modes 1–4, short 5–6, highest 7, and mixed 1, 2, 5, 7. The selection score pools both channels and the full spatial field.

The single-state, two-frame and streaming metrics have different initial data and should only be compared within experiments. Checks include paired seed bootstrap intervals, finite values and row counts. These experiments do not integrate the separate determinant or topology programs.
