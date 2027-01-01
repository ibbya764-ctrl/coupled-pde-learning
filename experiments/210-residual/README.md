# E210–212 | Learning transport from route discrepancies

Run python experiment.py, python report.py and python verify.py from this folder with Python 3, NumPy and SciPy. Set OPENBLAS_NUM_THREADS=1 for efficiency. The frozen wave models, original coded samples and link caches are included. Running python stretch.py first regenerates the new environment. Scripts imported from the earlier project include unrelated entry points that are unnecessary for reproduction.

## Protocol

16 paired seeds, 256 relabelled periodic sites, two actions per site, same scattered 15% mask per seed across methods and environments. The wave encoder yields two coordinates from three noisy frames. The earlier row-independent competition estimates visible connections from 24 examples per action. Caches include all rows, but masked rows are removed before growth and matrix learning. All cached source indices were verified against the true shifts. Clean topology is a strong simplification.

Smooth rotations and irregular rotations use earlier data. For the stretch task each smooth transport M from i to j becomes Q_j M Q_i^{-1}, with site-dependent shears and stretches. These transforms preserve area and cancel internally on paths. They test a change of local coordinates, not arbitrary accumulating strain. New output waves were generated and re-encoded for this condition. Each evaluation averages relative joint wave norm errors on one held-out input following three eight-action paths. The comparator is E207 rerun on identical examples. Scores may vary slightly from earlier reports due to new wave phases.

## Dynamics

E210. A local 4 by 4 field C_i scores paired moves of receiver and source on visible edges and their reversals. Each pair predicts the source of an adjacent visible edge. The update is graph diffusion plus hits minus trials times C, 32 steps of 0.12. A winner above 0.55 propagates a source proposal. This discrete readout and the cutoff are supplied. 99.98% of direction winners matched the diagonal. Both methods yielded identical source indices and recovered 99.63% of missing links. No advantage in topology is claimed.

E211. Given those indices, each available elementary square compares two forward products AB and DE. Use gradient flow on one half the sum of squared Frobenius norms of AB minus DE. Only missing matrices move, initialized at zero. Euler step 0.08 for 160 steps. Transposes occur as derivatives, never as assumed inverse maps. No rotation target, inverse formula, matrix norm penalty or hidden-edge labels enter this update. The consistency law, linear maps, squares and graph are supplied. This is a discrete graph field model in stages. It does not establish a continuum PDE limit or derive its own loss. Route disagreement is an internal prediction signal, not observed future wave error.

E212. The adaptive version weights each square by a dynamic confidence c initially one, with derivative 1-c-2c||AB-DE||² and clipping to [0.1,1]. It made average predictions worse in all three environments. The half-step variant checks the unweighted rule at equal duration. verify.py tests directional derivatives against finite differences and checks source identities.

## Reading experiment.csv

wave is relative wave prediction error. matrix is relative error on all missing maps. Evaluation alone estimates the encoder basis A from the first 24 paired physical and encoded inputs and compares against A M A^{-1}. It is an approximate calibration. The oracle replaces reachable missing maps with these calibrated values, retaining visible noise and missing topology. distortion averages ||F^T F-I|| on recovered missing edges and is basis dependent. active tests a norm above 0.05. summary.txt lists columns in CSV order starting at wave. Intervals are paired percentile bootstraps resampling seeds 5000 times. The stored npy files are seed 1 mean squared path residual histories.

The main comparison changes the whole matrix update, so benefits cannot be attributed solely to dropping the earlier penalty. Irregular rotations remain difficult. The new method makes a useful but sometimes false assumption that two paths should agree. A future experiment could learn expected path differences from visible loops and evaluate unseen loops under new geometry.
