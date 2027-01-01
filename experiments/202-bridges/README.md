# E202–205 | Learning routes and choosing missing observations

Run in a copy using Python 3.12, NumPy and Matplotlib. Frozen E163 wave models and E198–201 training arrays are included. To regenerate arrays run generate.py, flat.py and rough.py in order.

```sh
export OPENBLAS_NUM_THREADS=1
python cache.py
python bridges.py
python audit.py > checks.txt
python active.py
python -c "from audit import *; summarize(read('active'))" > active.txt
python verify.py
python draw.py
```

## E202 | Discovering routes without a map

The two coupled wave fields obey u_t = -d u_x - c v_x and v_t = -d v_x - c u_x. Three noisy observations give two estimated coordinates. On a separate 256-site network there are two labelled moves. The simulator has a hidden periodic square grid. Each receiver gets one source for each move with a hidden rotation. Site axes vary. Flat uses changes of axes alone, curved adds smooth rotations and rough adds independent random rotations. Each seed uses 24 training examples per available link. Site identities are stable but randomly scrambled.

links.py implements the E181 learner. Each receiver and move scores all 256 possible sources by predictive performance while learning a two by two transformation per candidate. Only the best source per visible link is retained. The full cache is computed once for simulation efficiency. Each fit is independent and receives no other target. The learner that discovers routes sees sources and transformations only for exposed links. The test harness verifies all cached winning source IDs against the known map. This is a benchmark check, never used to correct them. verify.py retrains on masked targets for curved scattered cases on all 16 seeds, checks visible fits, then tests relabelling invariance. Null graphs use two unrelated random permutations.

The search enumerates three-step words on the two moves and their inverses, excluding immediate cancellations. It accepts a word if its source matches the one-step source in over 98% of at least 32 visible comparisons. This is a supplied search procedure, not a learned language. Words trace from receiver back to source. Digits 0 and 1 denote the two predecessor lookups and 2, 3 their inverses. All models recovered four words, two detours per move. The null graphs produced none. The search assumes injective moves and would need revision for conflicts. An assertion checks agreement when two detours are available.

## E203 | Filling gaps

A missing receiver and move are identified as missing, but the source ID and matrix are unknown. Around 15% of links are masked independently, or both incoming links in a 6 by 6 block (72 links). The block mask is defined over receivers. Mask layouts and random draws differ from E199. The simulator uses the grid to generate masks and assess results. The repair routine uses only the scrambled graph. It composes transformations along visible detours and averages alternatives. A reversed link uses a transpose, an approximation given noisy nearly orthogonal maps. Iterate in parallel until no new link is resolved. Unknown matrices stay zero. Map difference compares reconstructed matrices to fully trained matrices, not physical ground truth.

Forecast a fresh condition grid after eight moves on three routes (four then four in either order and alternating). All methods receive one clean initial wave state at the resulting condition. Error is relative Euclidean norm across both physical fields after 3.25 time units. Average equally over routes then models. checks.txt and active.txt report wave error %, percentage of initially missing source IDs located including purchases, and relative map difference % over the initially hidden links. Wrong counts exclude still unresolved links. Bootstrap intervals over 16 seeds are descriptive. All three geometries reuse the same source inputs and site permutations.

## E204–205 | Choosing which links to observe

One query exposes the source estimate and map from all 24 training pairs for one receiver and move. It does not buy one wave frame. Every policy uses 12 queries. In bridges.csv random uses random tie scores. Disagree ranks Frobenius differences of two available detour maps, giving zero to gaps without two proposals. Coverage prioritises fewer immediately available detours. Combined favours no proposal first, then larger differences. The latter policies are hand-designed proxies for uncertainty, not probabilities.

In active.csv the follow-up policies recompute completion before every query. Unsupported first targets still unresolved links. Boundary breaks ties toward receivers with the most incident known or inferred edges. Interior favours the least connected. These scores do not use grid positions. Random uses 12 links chosen together with an independent tie draw. The active follow-up was designed after inspecting the first results. Do not compare random values across files as paired controls. The figure uses model 1, smooth curvature, and a separate reproducible tie draw (600). Each triangle is one input to a receiver, with true spatial layout restored only for display. It shows link locations and not transformation accuracy.

## Interpretation

Scattered gaps gave 99.63% source recovery before any queries. Patch recovery was 16.67%. Under the adaptive boundary rule 51.68% of initially missing patch links were located, counting the 12 purchased observations. Random gave 33.97%. Wave error was 23.77% versus 26.16% for random. The improvement is exploratory and specific to this generator. The two-channel assumption, complete candidate bank, search depth, inversion and query policies are all supplied. The original encoder stays frozen. No claim of autonomous discovery of a general mathematical rule follows.
