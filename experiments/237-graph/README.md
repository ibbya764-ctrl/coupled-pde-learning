# E237–240 | Predictive links between memory fields

Use Python 3 with NumPy, SciPy and Matplotlib. From this directory run in sequence

    export OPENBLAS_NUM_THREADS=1
    python prepare.py
    python evaluate.py
    python wave_check.py
    python inspect_graph.py
    python report.py
    python graph_plot.py

Intermediate caches are regenerated. Frozen encoders are included. Only run these entry points. The inherited modules contain earlier benchmarks. The table in results.txt comes from report.py. Summaries are percentages and paired differences are percentage points. Confidence intervals resample 16 paired worlds 10,000 times. They are exploratory and unadjusted for multiple comparisons.

## Design

Four older streams were used for a pilot. The reported 16 fresh simulator seeds are 241001 through 241016 with the existing encoders. Two independently changing bands in a periodic 16 by 16 lattice follow rotations and reflections in the space of wave parameters. Each hidden rule lasts 6 to 10 transitions. Six initial rules can recur with three or more intervening episodes. New rules can also appear. Schedules, parameters and phases are regenerated. A frozen encoder converts three noisy wave frames into two estimated coordinates. The predictor knows the clock and physical grid and does not see the rule labels.

Each site keeps 16 mass-weighted 2 by 2 maps. The base predictor fits a fast and persistent field by local reaction and spatial diffusion. Historical maps compete to explain each observed transition. Their prediction errors diffuse in physical space before retrieval, and write activity diffuses for three steps over physical neighbours. This baseline was selected in the earlier project. See factor.py and network.py. The graph only adds interaction between the 16 memories within each site.

## Graph experiment

Memory i receives score v_i equal to exp(−e_i/.052) times min(1,mass_i), where e_i is spatially smoothed squared prediction error in normalized units. For i distinct from j the symmetric link evolves as

    G_ij ← max(0, .99 G_ij + .12 (1.4 v_i v_j − .2(v_i + v_j)))

This is a designed co-success rule. It does not directly measure whether two memories do better together than alone. The diagonal is zero. Normalize the matrix by the larger of .15 and its maximum row sum. For activation a, the extra diffusion step adds .24 times the sum over j of H_ij(a_j − a_i). The learned graph used at a step depends on previous observations only. Both reading and writing occur after observing a transition, before the next target.

History diffuses read activity and history_write diffuses write activity in a separate trajectory. Permuted variants randomly relabel graph vertices each step before applying the same dynamics. Ring distributes .12 to each adjacent memory index when reading. Instant uses the current co-success product without memory. The .24 is a maximum mixing rate. A sparse learned graph may mix far less than a ring. For that reason the ring comparison is not an equal-strength test. The graph stores 120 distinct link values per site plus 80 prototype and mass entries. Wide uses 40 memories with no internal links for 200 such entries. Counts exclude shared biases, transient dense work arrays, cached observations and the common predictor. This is a persistent-state comparison, not a RAM measurement.

## Interpretation and checks

Evaluation.csv (lowercase filename) gives per-world relative errors as fractions. Repeat is the first prediction after observing one transition of a returning rule. Novel is the analogous prediction after a new rule introduced later. Overall includes unannounced switches and skips the initial transition. Displacement measures how much predictions move relative to the base predictions on returns. Errors use a joint Euclidean norm per world and equal weighting across worlds. Comparisons in results.txt use repeat or wave error. The final integer counts worlds where the second method scored lower than the first.

The raw-wave check takes one quarter-step using current estimates and two using predicted parameters, and scores against the clean wave after those three steps. It checks regenerated trajectories. The base variant matches the earlier solver in all worlds and a truncated prefix of world 1 checks the absence of later information in the forecasts. Traces.csv (lowercase filename) replays the graph and logs average numbers of positive edges and edges above .001 per site. For each world the map distance is Frobenius distance between occupied pairs (both masses above 1) averaged uniformly or weighted by raw link strength. The plot starts at tick 16 to omit initial empty banks. This post hoc diagnostic cannot establish why a link formed.

The primary recall result favours the simpler 40-location bank over the 16-location bank plus learned links. Links connecting similar maps were less disruptive than shuffled links, but did not improve on no internal links. This is evidence against the tested averaging rule, not against all learned geometries.
