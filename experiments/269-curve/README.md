# E269–272 | Wave coordinates

Run from the extracted directory with Python 3, NumPy and Matplotlib.

    export OPENBLAS_NUM_THREADS=1
    python learn.py
    python test.py
    python analyse.py

Only the last command is needed for the supplied results. The pilot used seed 600. The main table pairs seeds 701–712. Codes contain training coefficients a, adapted coefficients z, site parameters tr and te, and training principal axes Q. In results.csv the speeds column -5 denotes the five-value linear comparison, and error is a fraction. Summary values are percentages. Differences are paired mean percentage points followed by 95% percentile bootstrap bounds from 10,000 seed resamples and count of positive differences. These are exploratory intervals.

## Task

This extends scalar_fields.zip with 1, 2 or 4 coexisting fields. For cost and local coverage the grid changes from 16 by 16 to 8 by 8 and training increases from 80 to 320 updates per site. Compare only within this study. Each site receives independent noisy pairs of observations separated by 0.83 time units. The two counterpropagating waves on a circle have modes 1 and 2. Independent third-mode noise and Gaussian noise contaminate snapshots. Each seed uses one shared orthogonal sensor mix. Source code implements analytic wave trajectories, with discrete reaction and diffusion on a separate learning lattice.

The binary condition trains on 0.5 and 1.75. The five-speed condition uses five evenly spaced values over that interval. In the linear control, target snapshots interpolate the two endpoint responses at the same phases, replacing the nonlinear dependence on speed. Each site has one fixed training parameter assigned in random order. After freezing all matrices and resetting the coefficients, each site adapts on 80 new supervised observations from one of 16 interior values from 0.55 to 1.70, four sites per value. An assertion checks disjointness. Each step's reported relative L2 error uses a separate fixed panel of 32 noisy inputs per site against clean outputs. This evaluates adaptation inside the range, not extrapolation or zero-shot prediction.

## Dynamics and tests

The predictor F = G + sum_i a_i B_i is supplied. G and B are 16 by 16 matrix fields. G and the scalar fields start at zero and B starts as independent normal noise with SD 0.02. For row input x, residual e = y - xF. Add S = 0.85 outer(x,e)/[(1+||x||²)(1+||a||²)] to G and a_i S to each B_i. Diffuse each by a periodic nearest-neighbour Laplacian step of 0.16 and B by four more steps of 0.2. Each coefficient adds 0.7 times dot(x B_i_old,e) divided by (1 + sum_j ||x B_j_updated||²), minus 0.015 a_i cubed, then clips to [-2,2]. No speed labels or PCA enter unrestricted learning.

Rank-constrained tests reuse the same trained matrices. After each adaptation step project the coefficient vector onto the top r principal directions around the mean of the training codes. The full model skips projection. This is an external intervention. The figure uses seed 701 and its training axes. Lines connect test averages in true parameter order for display only. The summary's test centroid variance fits fresh axes to the 16 mean adapted vectors in four dimensions, solely to measure departure from a straight line. This quantity depends on coordinate scaling. It is not intrinsic dimension or differential-geometric curvature.

## Findings

After five-speed training the four-channel model scored 12.03%, 6.80% and 6.76% with one, two and all directions. The linear comparison scored 8.37%, 8.37% and 8.39%. The unrestricted two-channel wave model also beat a separately trained one-channel model in all 12 seeds. A single physical variable can trace a curved path in several coordinates. The design supplies the number of fields and the affine readout, so these results do not establish autonomous dimension selection. More training values helped despite equal sample budgets. The two-endpoint condition still improved during adaptation with additional channels, so a curved test plot alone cannot establish that the shape was learned during training.
