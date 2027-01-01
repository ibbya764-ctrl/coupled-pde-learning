# E257–260 | Geometry feeds back into learning

Run in this directory with Python, NumPy and Matplotlib.

    export OPENBLAS_NUM_THREADS=1
    python evaluate.py
    python variants.py
    python verify.py
    python report.py > results.txt
    python draw.py

The supplied CSVs let you skip both simulation scripts. The NPYs hold edge conductances for seed 11. Only err from common.py is used.

## Setup

Each point in a periodic 16 by 16 learning grid receives its own independent short wave examples. Each example solves u_t = -c v_x and v_t = -c u_x on a separate circle by characteristics. Two directions, modes 1 and 2, random phases, eight spatial samples per field, and a common random orthogonal mixing of all 16 channels. Input at time zero and target at 0.83 have independent third-mode interference and small Gaussian noise. Each phase has 80 online updates and a separate panel of 32 examples per site scored against clean targets. The site grid indexes related tasks, not one wave travelling across a material interface.

Speeds 0.5 and 1.75 occupy bands that rotate 90 degrees or a checkerboard of 4 by 4 patches that shifts two columns. Uniform speed 0.5 is a control. No change signal or speed labels enter the adaptive rule. The layout changes once. Seeds 11 through 26 are paired across methods within each condition. Seed 1 was used for a band pilot.

## Learning dynamics

At site i the matrix F predicts x F. A local update adds 0.85 x^T (y - x F)/(1 + ||x||²). The updated matrices diffuse with a symmetric weighted nearest-neighbour graph Laplacian and step 0.14. There is no separate output filter. Each edge starts fully open. Its next resistance state is max(0, 0.84 old + 0.16 harm), where harm is the sum of squared losses when endpoints swap predictors minus their own summed squared losses, divided by 12, evaluated before updating. Conductance is exp(-state/0.025). New evidence affects diffusion starting with the next example. This discrete reaction and diffusion model has a designed local error law and fixed grid. It does not learn the law, invent coordinates or implement general parallel transport.

## Reading results

CSV error is the global relative L2 norm of prediction residuals. results.txt reports mean percentages at the end of phase one and after 8, 16, 32 and 80 more steps. The last bracket gives final comparator minus adaptive in percentage points, paired bootstrap 95% limits (5000 seed resamples) and adaptive wins. These are descriptive, without sweep or multiple comparison correction. Edge and interior scores use separate denominators. Missing subgroups are NaN. Link means are percentages. The boundary series uses steps 0, 4, 8, 16, 32, 48, 80.

Fixed sweeps six rates for heterogeneous cases. Oracle uses true boundaries. Frozen retains the old conductances while predictors continue adapting. Shuffle permutes edge weights consistently in space and mean uses uniform weights, each with its own evolving feedback. Distance directly uses exp(-squared Frobenius distance / temperature) before each update. Its sweep was expanded after inspecting the first three values. Best settings selected separately on reported seeds are exploratory. Uniform only tests fixed rate 0.14 alongside adaptive, mean and distance.

## Findings

With one shared distance temperature of 1 chosen after inspection, distance beats the error-memory rule in every paired final score. Band, patch and uniform errors are 12.10%, 15.59% and 11.02% versus 13.73%, 17.22% and 12.59%. Temperature 2 improves bands but raises patch error to 46.36%. Adaptive error memory beats the fixed sweep on both heterogeneous layouts and loses on uniform. Freezing at the switch raises final band and patch errors to 28.43% and 41.50%. The map in the illustration is for the error-memory rule alone. This does not establish which rule generalises to fresh layouts or differently scaled sensors.
