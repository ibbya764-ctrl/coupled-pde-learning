# E229–232 | Memory for returning transformations

Python 3, NumPy, SciPy, Matplotlib. Set OPENBLAS_NUM_THREADS=1. Run these scripts in order, waiting for each to finish. Large intermediates are regenerated. Only run the listed entry points, as the earlier wave modules include unrelated programs.

    python world.py
    python predict.py
    python recall.py
    python consolidate.py
    python lesion.py
    python lesion2.py
    python physical_test.py
    python stats.py > report.txt
    python audit_recall.py > comparisons.txt
    python figure.py

## Simulation

16 seeds. Two independently scheduled regions in a periodic 16 by 16 array each draw six initial orthogonal transformations, each applied repeatedly for 6 to 10 transitions. Subsequent episodes introduce a fresh transformation with probability .32 or randomly revisit an initial rule absent from the three previous episodes. Runs end at transition 192. At each site a hidden map updates speed offset and drift of two coupled travelling waves. Phases carry through. A frozen wave encoder uses three noisy frames per interval. The observation clock, spatial neighbours, two coordinates and linear transition model are designed. Rules and schedules remain unavailable to the predictor.

## Models

The inherited graph field uses local prediction error and nearest-neighbour diffusion to infer a 2 by 2 map at each site. All stored fields are based on observations already received. At time t+1 the recent transition x to y tests the predictive fit of each archived field. Its local squared error divided by .14² diffuses for four discrete steps. The readout averages predictions on y with weights exp(−diffused error/.052) and unit weight on the current estimate. This supplied retrieval rule is causal. Independent times in the batch relation solver never diffuse into one another.

E229 recall.py stores single-transition estimates. Passive ignores match, local removes spatial smoothing from retrieval, quarter keeps one in four, and compressed combines blocks of four by proximity to their centroid. Results in memory.csv. The competitive multiscale field and the fast and fresh estimates use the prior algorithms rerun on these streams.

E230 consolidate.py stores persistent maps updated by fitting a diffused correction to each prediction error. A continuous function of surprise blends fresh and persistent predictions for the current estimate. Growing uses the full past, limited the last 12 maps, sparse every fourth, no_history only the current blend. Sparse and limited are evaluated by restricting access to the archive, not a measured reduction in peak program memory. E230 was developed after E229 on the same seeds.

E231 lesion scripts recompute the prediction after one observation of each returning episode. Evaluator-only labels exclude earlier records captured while the same rule was active in that region. Controls exclude the same number of randomly selected unrelated records older than 12 transitions, averaged over 10 draws. These records are count-matched, not age-matched. The current state remains unchanged. Recomputed full predictions must match the original. 399 eligible returns. Lesion2 uses persistent maps. Their information can carry into subsequent records, so the intervention does not erase all historical influence.

E232 physical_test.py regenerates wave phases and checks the underlying state trajectory. Starting from the last noisy observed frame it advances one quarter-step with current encoded parameters and two with predicted parameters. The target is the clean last frame of the next interval. Only predictions after the first observation of returning episodes are scored.

## Interpretation

Errors are relative joint Euclidean norms within each seed, averaged over seeds. CSV values are fractions except lesion files, which contain sums of squared errors and target power. age 0 is the unannounced switch, 1 follows one observed transition and −1 pools all available ages except the first stream transition. Initial denotes first appearances of recurrent rules, novel later introductions, repeat all returns, second first returns and long returns after six or more intervening episodes. Groups overlap. Intervals use 5000 paired seed bootstrap draws, in percentage points. The chart begins after one observation. The full-history model still has 138.05% error at an unannounced return. Stored examples and a programmed matching rule explain the observed recall. These tests do not establish spontaneous formation of memory, scale invariance or abstraction independent of the simulator.
