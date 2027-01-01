# E177–180 | What the fields learn

Run in a copy of this directory with Python 3.12, NumPy, SciPy and Matplotlib. These CPU experiments use multiprocessing. The coupled runs may take several minutes.

```sh
export OPENBLAS_NUM_THREADS=1
python reaction.py
python feedback.py
python control.py
python ablate_stats.py > fresh.txt
python axis_test.py
python connection.py
python coupled.py
python scaled.py
python validate.py > tests.txt
python report.py > initial.txt
python report_scaled.py > results.txt
python picture.py
```

The 16 wave checkpoints are the E163 longer-wait models, reused through E176. baseline.csv is the prior E175 physical forecast table. Recreate it separately by calling physical.py, which writes waves.csv. The new methods import earlier simulation functions. They do not call the old Transport estimator. No symbolic learner is involved.

## E177–178 | Replace the external transport fit

The physical fields satisfy u_t = -d u_x - c v_x and v_t = -d v_x - c u_x. From three noisy frames the frozen encoder estimates two coordinates with eight diffusion steps, local relaxation and spatial averaging. In the old benchmark a separate local regression took each source coordinate to the next inferred coordinate.

The new state F has two components on a 41 by 41 coordinate grid. It is initialised at zero. The following wave provides a centred derivative observation Y and local inputs X. With frozen base w and basis B define H = X Bᵀ. The reaction at a source location is the sum of Hᵀ(Y-Xw-HF), divided by a stabilised local sum of squared sensitivities and multiplied by 0.85. The spatial term is the grid Laplacian times D. Time is relaxation time. This is still a designed quadratic error objective. There is no matrix solve, fitted fallback or next-coordinate label in this branch. Batch statistics are accumulated before relaxation. Pairing, coordinates, loss, grid and iteration count are provided by design.

reaction.py uses nearest-cell feedback for 120 steps at D=.09. It includes zero diffusion and shuffled-pair controls. feedback.py uses 160 steps with D=.012 or .001. It interpolates predictions from four cells and distributes their error back with the same weights. It also changes the stabiliser from 1 to .1. These differences mean that the gain cannot be attributed to interpolation alone. The feedback variants were developed after seeing the first errors and evaluated on the same seeds. They need fresh validation.

Every seed uses 768 source episodes, step π/8 and parameter warp s=t+.65 sin(t). Wave speed is 1+.33 cos(s), drift is .23 sin(s). Covered draws starting t from the full circle. Missing excludes [-π/4,π/4] only for sources. Test 192 fresh starts inside this interval. After 1, 4 or 8 internal transitions, predict fresh waves at the changed conditions from one exact initial state for 3.25 physical time units. Scores are relative joint Euclidean norm errors across both fields, averaged over 16 seeds. Intervention controls in reaction.csv apply to the first scheme only.

## E179 | A separate lattice connection benchmark

At every site of a periodic 16 by 16 base grid a two-component vector can travel to a neighbour along either positive axis. The true links are rotations. In the flat case start with identity links. In the curved case add a vertical rotation of .42 sin(2π i/16 + phase) radians varying with horizontal position i. Change every site's axes independently by a random rotation Q. A link from i to j transforms as Q_j M_ji Q_iᵀ. Synthetic labels are noisy transported vectors. This intentionally supplies a bundle, adjacency, direction and linear map family. It is not a claim of discovering that structure from waves.

Starting at zero the learner updates each 2 by 2 matrix W by the local outer product (target - W source) sourceᵀ with rate 2/(k+5), k starting at zero. It does not receive rotation angles or matrices, and orthogonality is not enforced. This is local online error correction, not a space-time PDE for the entire architecture. E179 (connection.py) uses 128 noisy unit-variance vector fields. Test vectors are fresh. The two 8-edge paths are xxxx yyyy and yyyy xxxx. The split error is normalised by the input norm. The transpose return is an approximate diagnostic only. The frame residual compares retraining after a second random frame change with transforming the original learned links. The equivariance follows from the designed update. Frame error is the same learned-model diagnostic repeated in all three control rows.

## E180 | Transport the wave learner's coordinates

Here a base-grid site represents one wave condition with physical vector (c-1,d) inside a disk of radius .21. This base grid is separate from the physical wave grid. The experimenter changes those conditions by the same hidden links as in E179. A source and its neighbours are observed only through freshly sampled waves. Infer their two coordinates, average over the horizontal row and subtract a centre measured using 128 waves at c=1, d=0. The use of a known neutral condition is extra structure. For each direction, the local field sees one edge at a time in parallel. Training never uses a multi-edge example.

coupled.py uses the E179 learning rate. scaled.py uses the adaptive local rate min(.85,4/(k+1))/(.001 + squared input length). Both final runs use 24 matched training grids per model and setting. This comparison was added after an initial 64-example pilot showed small-signal underlearning. A preliminary forecast used a misaligned broadcast. Only the corrected runs (*_fixed.csv) are included. Each physical rule now varies by batch and row, and is broadcast over horizontal sites. axis_test.py tests the privileged control on a separate sample. Independent variable rotations preserve local lengths. In both cases the identity comparison moves vectors with no changes to their components. Shuffling permutes destination examples. The privileged method receives three noiseless destination frames. All methods use one exact initial wave state to simulate at the destination. The predictor receives the original noisy source observation and a route. The 8-edge paths are four horizontal then four vertical, the reverse order, and alternating. Errors are relative wave norms averaged equally across models and paths, not errors on the transformation coordinates.

The learned links are general matrices. With invertible matrices and inverse links assigned on reverse edges they define a discrete GL(2) connection. We verify the minimum determinant on the sampled grid. No claim of a smooth continuum limit or a learned choice of bundle follows. Holonomy around a square is the product of the first two forward links followed by the inverses of the other route. Inverses are a diagnostic convention, not required by the forward predictor. The final column in both CSVs compares traces, invariant under a common change of basis. Trace alone misses direction and is insensitive near identity. For model 1 only, verify_scaled.py uses a separate finite-difference calibration of the encoder to express the reference map in the learned basis. Calibration is not used for training or predictions. The plot extracts the polar rotation angle of the resulting matrices. This first-seed visualisation is illustrative.

## Additional checks

Run python control.py and python ablate_stats.py for a fresh covered-path comparison using the same frozen encoders but new waves. In this test the matched variant of E178 uses D=.012. The other variants set D=0 or randomly permute origins while preserving destinations. Uncertainty intervals use paired bootstrap resampling of 16 model means, not individual waves.

## Main outcomes

At eight transitions with coverage the feedback field gave 5.20% wave error versus 5.03% with the earlier local fit. Without coverage it gave 102.23% versus 58.50%. On fresh covered examples, removing diffusion slightly improved the feedback field (5.12% versus 5.21%). Shuffling pairings gave 102.97%. The evidence supports the error-driven update but does not establish a benefit from diffusion.

In the separate designed connection task the input-normalised local update gave 8.81% after eight edges averaged over both settings and three paths. The matched unnormalised update shrank the signals towards zero and gave 50.76%, similar to shuffled training. Privileged input gave 7.81%. These results concern supplied transformation types and known paths. They do not demonstrate self-generated mathematics.
