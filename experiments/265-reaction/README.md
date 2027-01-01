# E265–268 | A local scalar and two diffusing matrix fields

Reproduce with Python 3.10+, NumPy and Matplotlib. Run in this directory. Simulation outputs are included so only the last two commands are needed for analysis.

    export OPENBLAS_NUM_THREADS=1
    python sim.py
    python -c "from sim import *;execute('try2',[(301,k,m,.16,g) for k in ['patches','bands','curved'] for m in ['coherent','coherentwide','wide'] for g in [.35,.7]])"
    python experiment.py
    python transfer.py
    python report.py > summary.txt
    python draw.py

## Design

Wave generator inherited from field_timescales.zip. Each of 256 sites on a periodic square grid observes its own independent short examples of u_t=-c v_x and v_t=-c u_x on a circle. Modes 1 and 2 have random phases. There are 8 samples per field, mixed by a common orthogonal matrix within each run. Independent mode-3 interference and small Gaussian noise affect observations at 0 and 0.83. A phase contains 80 noisy input-target pairs per site. Evaluation uses 32 independent noisy inputs and clean targets per site held fixed within phase. Error is the global relative L2 norm over sites, samples and channels. CSV values are fractions. Summary errors are percentages, read in the printed step order. Phase 1 is after change. Step 0 precedes new observations.

Bands, curved regions, a random binary map and a three-speed tiled layout rotate by 90 degrees. Binary patches shift two columns. Speeds are 0.5 and 1.75, with 1.125 added for three speeds. Uniform stays at 0.5. Each layout uses eight paired seeds 401–408, separate from pilot seeds 301–302. The same seeds recur across layouts. No labels enter learning. The absolute spatial Pearson correlation (alignment) uses speed or its affine coding, zero by convention for constant maps. Summary intervals resample eight paired seed differences 10,000 times, descriptive without selection correction. Rounding follows aggregation.

## Learners

Fixed is a normalized local error update and diffusion 0.16. Inhibit adds 0.01 a G before diffusion. Its scalar activator responds to squared predictor norm divided by eight with linear decay and inhibition by b. The inhibitor follows a. Their diffusion steps are 0.05 and 0.16. Excite drops inhibition. These are single settings. Signed is the previous signed error memory with 0.14 diffusion and edge-specific conductance.

The alternative supplies F = G + a B per site. G starts at zero, B has independent normal entries of SD 0.02, and a starts at zero. Let e=y-xF. Add S=0.85 x^T e/[(1+||x||²)(1+a²)] to G and a S to B. Both take one nearest-neighbour Laplacian step of 0.16. Wide variants add four steps of 0.2 to B. The scalar changes by 0.7 times the dot product of e with x B_old divided by (1+||x B_updated||²), minus 0.015 a³. Clip to [-2,2]. Wide adds 0.01 Laplacian diffusion to a before clipping. Localwide removes that term. Narrow uses only one B step and retains scalar diffusion. Zero removes random initialization of B and reproduces fixed. In pilots factor uses stronger cubic damping, coherent gives each site the same starting B. The learner is a discrete reaction–diffusion scheme with a local ODE in localwide. It has extra storage and diffusion work relative to signed. No claim of compute matching, continuum convergence or discovery of the architecture.

## Transfer

Seeds 501–508 start on binary patches. At step 80 remix permutes the labels, ramp substitutes 16 evenly spaced interior speeds from 0.55 to 1.70 randomly distributed. The sensor basis and underlying wave family stay fixed. Freeze holds both matrices at each site, resets a to zero and adapts only a from observed pairs. Scramble additionally permutes B output columns with one permutation across sites. Localwide continues full learning without reset. Its comparison includes both differences. The figure shows seed 501 maps and scatter with sign oriented for display using final correlation, and averages over eight seeds for the curves. This sign choice never affects training or prediction.

## Interpretation

The tested activator and inhibitor did little. With scalar diffusion retained, faster B diffusion improved binary patch performance relative to narrow. Localwide achieved 7.60% final error on patches versus 16.11% for signed, but 15.26% versus 14.95% on three speeds. In frozen transfer the scalar recovered an ordering of unseen speeds (mean absolute correlation 0.9971), yet error remained 27.15%. A one-dimensional affine family of operators is a strong built-in assumption. The true wave phase depends nonlinearly on speed. The scalar can track a physical parameter without recovering its full effect.
