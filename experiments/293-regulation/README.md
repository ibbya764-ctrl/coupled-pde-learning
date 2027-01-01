# E293–296 | Local feedback and the returning wave

Run on Linux with GCC, Python 3, NumPy and Matplotlib. The tables, training matrices W, initial study adapted matrices V and checks are included. To inspect the final graph run only draw.py. To reproduce from scratch run the following in order.

    export OPENBLAS_NUM_THREADS=1
    gcc -O3 -fPIC -shared -march=native -ffast-math step.c -o step.so
    python run.py
    python report.py
    python stable.py
    python -c 'from report import report;report("margins")'
    python mass.py
    python summarize.py
    python trajectory.py
    python draw.py
    python verify.py

## Model

This extends the previous wave_transport experiment. Training is the local_field_learning update in step.c. An 8 by 8 periodic grid sees two noisy waves, random sensor frames and random simultaneous neighbouring observations for 2400 steps. Kind 1 reverses one phase across the horizontal seam. Kind 0 is consistent. The resulting eight-channel site matrices W have 16 sensor rows. At evaluation we use independent horizontal rings. One noisy input per source is filtered once by W W^T. All methods share this designed filter, even after gain perturbations. The simulation samples the returning signal at its origin after each eight steps, with one grid step per tick. The clean target has one sine component reversed after odd laps for kind 1. Error is global relative L2 percent per seed. Signed and invariant are projections onto the reversal-sensitive and invariant components. They are evaluated separately from total signal energy.

## Adaptation

The previous link correction uses C_ij = W_i W_j^T followed by two iterations of C <- C + 0.5(C - C C^T C). The new echo rule works on the sites. It starts at V=W, or at V_i=g_i W_i with independent g_i uniform on [0.9,1.1] in the disturbed condition. Perturbations affect the transport stage only. Set P_i = V_i^T V_i. For eight independent normal probes x per site, form h=V_i^T x, return b=P_i P_j h from a neighbour, and let u=P_i h and v=P_i(h-b). The site multiplies V_i on the right by I plus 0.01 times the batch mean of (u v^T + v u^T)/2. Alternate left and right for 500 steps. Freeze V and use C_ij = V_i V_j^T. No loop target, sign, circuit time or evaluation error enters adaptation. The rule explicitly encourages local round-trip consistency. It is an engineered plasticity law. It uses many more updates than the old correction.

Scalar uses only the mean diagonal of the update times identity. Unfiltered omits the P_i factors in u and v. Raw uses W unchanged. Results.csv uses seeds 1201–1212. Margins.csv tests slightly reducing the intended echo by subtracting margin times h from the error, with a different test panel. The pilot used 1101. The initial data informed the design of the final test.

## Local stabilisation

Write S h at i as the sum of C_ij h_j over both neighbours, and Q_i as the mean of C_ij C_ij^T. The designed stabiliser uses a local positive matrix M_i=(I+Q_i)/2. The wave update is

    h_next = M^(-1) S h - h_previous
    h_first = 0.5 M^(-1) S h_initial

For every real vector x, |x^T S x| <= 2 x^T M x by applying twice-the-product <= sum-of-squares to each directed interaction and using reciprocal couplings. Thus the symmetric matrix similar to M^(-1) S has spectrum in [-2,2]. For this zero-velocity start the mode responses are Chebyshev polynomials bounded by one on the half spectrum. This excludes exponential growth in exact arithmetic. It does not guarantee a faithful return, stability for arbitrary starts at limiting eigenvalues, or long-term memory. A Cholesky change of coordinates permits efficient spectral evaluation. verify.py independently iterates the local recurrence for two examples.

## Fresh evaluation

Mass.csv uses seeds 1301–1312 for ordinary and twisted fields. Loading means stabilisation only, both means echo plus stabilisation, direction means echo without stabilisation, and designed is the previous two-step correction. Unstable counts rings whose symmetric spectral radius exceeds 2 by more than 1e-10. Rows in final_stats.txt give errors at 1, 2, 8, 16, 32 and 64 laps. Trajectory.csv uses the same trained fields with a separate evaluation panel of 64 events per source, rather than the 32 used for mass.csv. Draw.py uses equal weights across all 64 laps and averages paired differences across seeds. Intervals resample seeds 5000 times. The different horizons and panels should not be treated as independent replicates.

The combined method's average twisted-field error over 64 returns was 31.72% versus 58.07% for the previous rule. It lost on the first eight undisturbed returns (10.41% versus 8.10%). With disturbed gains the 64-return errors were 32.34% and 63.52%. Results concern the supplied ring topology and clock. Error oscillations and large late errors limit claims about memory.
