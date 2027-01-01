# E277–280 | Combining transformations using internal examples

Python 3 and NumPy. Run inside the extracted folder. The included CSVs allow skipping the first two simulations.

    export OPENBLAS_NUM_THREADS=1
    python replay.py
    python direct.py
    python verify.py
    python summarize.py > summary.txt

## Common setup

This extends the 8 by 8 periodic lattice from periodic_fields.zip. Each site learns an operator F(z)=G+sum_i z_i B_i on 16 mixed wave sensors. G and the four B fields update by local normalized prediction error and diffuse on the grid. Four local scalars adapt by error alignment with the response of each B, with cubic damping and clipping. The matrices freeze after 320 samples per site. The two wave components have random initial phases p and q. The simulator maps them to s p - c and s q + c. The first family uses shifts only (s=1). The second also includes phase reflections (s=-1). c and s are never supplied to the learning fields.

Training uses 16 evenly spaced shifts. At each site three new operations A, C and D are represented by separately adapting fresh coefficients on 80 noisy examples each. Their offsets from the training grid in units of one grid step are 0.25, 0.5 and 0.625. We use 48 independent examples per site per evaluation, noise on inputs, clean targets. The varying panel samples each component amplitude independently from 0.35 to 1.65 instead of unit amplitude. Models are never shown the true outcomes of sequences for learning. The sensor basis stays fixed per seed. Test tasks are new within the same transformation family.

## Two ways of combining

Replay (results.csv, seeds 901–912) draws 80 independent Gaussian probes u per site for each combination. It runs the learned operations in sequence and uses the existing scalar update on pairs (u, C(A(u))) to find one code. Inverse rehearsal instead uses pairs (A(u),u). Identity uses (u,u). These tasks are specified by the experimenter. The system does not choose whether to invert. The reversed order uses independent probes. A small difference on commuting cases is expected.

Direct (direct.csv, seeds 921–932) adds a spatial field W of 45 by 4 coefficients per site, initially zero. For random independent four-vectors l,r and a random sensor probe x the model itself supplies the target x F(l) F(r), using row vectors. Let phi contain all constant, linear and degree-two monomials of the eight inputs. Predict z=phi W. With residual e between the internal target and x F(z), update W by the outer product of phi and local residual correlations with x B_i, normalized by squared feature and response energies, then diffuse W with step 0.1. After 800 updates freeze W. The random rehearsal stream is independent of the test operands and environment targets. A combined code now takes one polynomial evaluation with no sequence replay or test-wave fitting. The supplied quadratic family can express bilinear multiplication, a strong prior. Linear keeps just the constant and eight linear features. Local skips W diffusion only. Both use identical random rehearsal streams. Shuffle reverses site order for the second operand. Both scripts retain G and B diffusion during initial learning.

## Reading the tables

All error columns are 100 times global relative L2 error. 100% equals a zero prediction. Single is evaluated on a separate fresh panel. Sequential applies the two learned operators directly. Merged uses a single combined operator. Reversed compares swapped operands to the forward target. OrderGap compares forward and swapped predictions relative to the latter. Noncommuting gives the true fraction of pairs where order matters. MeanCode averages the two operand codes. Cancel applies A then its rehearsed inverse to recover the clean starting signal. Left and right evaluate two bracketings of three operations against the true outcome. Associativity measures disagreement between bracketings relative to the right prediction. Small disagreement can coexist with large prediction error.

Summary gives seed means, followed by comparator minus merged in percentage points, a descriptive 95% paired percentile interval over 5000 resamples and count of positive differences. Pairing holds within each script. Different scripts use independent seeds. These finite noisy tests do not prove algebraic laws. The direct mechanism and target-generation procedure are hand designed. No external symbolic learner or batch regression is used.
