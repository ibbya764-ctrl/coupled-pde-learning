# E241–244 | Transfer from point motion to wave dynamics

Use Python 3, NumPy, SciPy and Matplotlib. Frozen wave encoders and cached data are included. To regenerate from scratch in the extracted directory use the following POSIX commands. Imported modules from the earlier wave project have other entry points which are unnecessary.

    export OPENBLAS_NUM_THREADS=1
    python paired.py
    python transport.py
    python stats.py
    python delay.py
    python delay_stats.py
    python sample_efficiency.py
    mkdir -p stress
    cp model*.npz stress/
    (cd stress && export PYTHONPATH=.. && python ../patches.py && python ../stress_test.py && python ../delay_stats.py && python ../robust.py)
    python overview.py
    python audit.py

## What is learned

A new controlled benchmark with the project's existing coupled wave encoder. It isolates a map between representations and does not include the previous memory allocation system. Each of 256 sites receives source transformations A inferred by 48 local error updates on eight noisy point movements per transformation. The physical wave parameters are speed offset and drift. Their hidden transformation is Q A Q⁻¹, where Q varies by region and is unavailable to the learner. A frozen encoder infers two wave coordinates from three noisy frames. One training pair is one source transformation and a wave input-output demonstration using a separate vector. Spatial neighbours get different examples. Counts are per site. Training alternates rotations and reflections. Four tests per site use new rotations composed with upper triangular shear and scaling. These cover a restricted family. The input state and point movements are given for each test. No new target outcome is needed for the initial transfer prediction.

The learner supplies a 4 by 4 linear operator on flattened two-dimensional maps. It predicts a target vector using products of the four source entries and the two wave input coordinates. Thus bilinearity, channel dimensions and the type of relationship are designed. No explicit formula for the coordinate change is used in training. The gradient update uses mean prediction error plus four-neighbour diffusion on a 16 by 16 torus. There are 100 numerical relaxation steps. Fixed diffusion uses coefficient .045. Adaptive uses the same coefficient initially, then from step 15 divides each edge weight by 1 + (squared Frobenius distance between neighbouring coefficient fields / .5)². This is a supplied nonlinear graph diffusion law.

## Assessments

The initial 16 runs use two eight-row bands with different hidden coordinate systems. The second set uses fresh examples in 16 patches of 4 by 4 sites with separately drawn coordinate frames. Encoders are reused. State errors are relative Euclidean norms against noisy target encodings. Wave errors are relative joint norms after the predicted parameters drive the wave solver from clean initial states. Results are averaged over 16 seeds per layout. Raw CSV errors are fractions, summaries are percentages. Paired intervals resample worlds 5000 times. Comparing within each simulator cohort is preferable.

transfer.csv compares base models, input shuffling across sites, swapping learned regions, a shared fit and direct reuse. Its subsequent adaptation uses one correction per new target example. samples.csv instead uses 100 correction passes at each sample count, separately per new transformation. The scratch model has no cross-domain training. The transfer model has already seen 16 paired examples per site plus the source movements. This is a comparison of target-specific sample requirements, not equal total experience.

For timing experiments the 16 training transformations are permuted. Thirteen wave demonstrations follow with unknown lag 0–3. The learner fits each candidate lag on nine demonstrations and ranks it using four more. The local version selects at each site. The field version adds spatial diffusion in the candidate fits and three diffusion steps on validation errors. Both refit the adaptive map on all 13 examples and then score untouched test transformations. Timing is chosen by an explicit minimum, not spontaneously discovered. In delay.csv, accuracy −1 means no lag search was needed. In summaries this appears as −100. Paired adaptive rows use ordered prefixes, separately from the lag test.

stress/robust.csv is exploratory after inspecting the smaller-patch results. The original lag choices are preserved. After warmup each residual in the refit is divided by 1 + squared normalized residual / .09. No fresh validation of this correction is claimed. audit.py checks per-seed agreement in delay accuracy. Reported outcomes apply only to these simulated relationships. They do not show general mathematical discovery or transfer to real physical systems.
