# E190–193 | Local control of replay in a coupled-wave experiment

Python 3.12, NumPy, SciPy and Matplotlib. Run in a copy. The 16 frozen encoders and cached E185 observations are included. The E186–188 pathways.csv table is included for regression checks.

```sh
export OPENBLAS_NUM_THREADS=1
python run.py
python bad.py
python robust.py
python audit.py > checks.txt
python chart.py
```

To regenerate caches run generate.py and pathway.py first. Timings vary with hardware and load.

## Model and task

Inner wave fields follow u_t = -d u_x - c v_x and v_t = -d v_x - c u_x. Three noisy frames per condition are encoded into two coordinates by the previously trained model. A separate network of 256 scrambled sites learns links between two layers with these coordinates. Each site receives one of two hidden transformed neighbours or an equal mixture scaled by 1/√2. Neither source identity nor source count enters replay. Sites have stable IDs. Every possible incoming link has a 2 by 2 matrix and a sigmoid gate. Learning adjusts each link against what remains unexplained by the others. As in E186, gate mass is capped at two during learning. The benchmark is designed around one or two signals. Dense memory and all 24 paired examples remain available.

After 24 training frames each site can independently replay stored frames. Each update changes all 256 incoming candidate links of one site. Replay continues the existing learning-rate schedule. The wave test uses a held-out input and a clean initial wave state at the new condition. Error is the relative joint Euclidean norm after 3.25 physical time units. The test target is never used to schedule replay. CSV errors are fractions. Double measures exact recovery of both links among two-input sites at a matrix norm threshold of .35. There are 16 model seeds, each with 256 sites, one held-out frame and multiple correlated comparisons. Intervals in checks.txt resample 16 paired seed means 5000 times.

## E190–191 | Selection versus allocation

Each site's score for frame i is the squared difference between its predicted and observed two-component signal. Adaptive stops when the total of these 24 scores is at most .012 times the total observed squared signal, or after 24 replay updates. Otherwise it replays the highest-scoring unused frame. The stop test includes previously replayed frames. The scores are recalculated at every step. No frame is replayed twice at a site. The rule, threshold, storage and start of the replay phase are programmed. Only site-level choices depend on the learned state.

Clean uses E188 mixtures and wave samples. The audit verifies that no replay and ordered full replay reproduce E186 and E188. Matched uses random ordering with exactly the adaptive count per site. Spread uses the same total number of updates distributed nearly evenly. Random and ordered replay all examples. Priority ranks by error but also uses all 24. Equal updates do not imply equal CPU time. In checks.txt the columns are wave error %, double %, mean replay updates, updates for one and two sources, percent skipped, percent at limit.

## E192–193 | Corruption and sensitivity

Bad replaces one training target per site with a neighbouring scrambled site's target at a random frame. Initial stress tests use the original assignments. Robust repeats with newly sampled assignments, test wave phases and corruptions on the same underlying 16 encoder datasets. It is a follow-up comparison after viewing the initial result. Trim omits the two largest errors from the stopping numerator. Defer also puts errors above 25 times the median at the back of the ranking. Chunk uses the trimmed rule with four updates between score checks. No rule receives corruption labels. These tests cannot distinguish anomalies from rare valid transitions in general.

Robust columns in checks.txt are error %, double %, updates, percent at limit, and mean CPU milliseconds. time.process_time measures the replay phase alone including scheduling, indexing, model copies and materialising the prediction matrix, excluding initial training and final scoring. The ordered baseline is vectorised. Timing is a single measurement per seed and condition with randomised method order, not a hardware-independent speed comparison.

## Main results

On the original data, adaptive achieved 10.38% wave error at 7.92 updates per site, compared with 11.62% for the same per-site counts in random order, 14.73% for the same total spread evenly, 10.85% for full ordered replay and 10.05% for full priority replay. With fresh mixtures and corrupted training, adaptive took 22.47 updates (12.52% error). Deferring extreme errors took 9.97 (12.62%). Ordered replay took 24 (13.90%). Rescoring made both adaptive methods slower in CPU time than full ordered replay on this corrupted set.
