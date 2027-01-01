# E281–284 | Local learning of shared coordinates

This is a new branch of the wave experiment. The previous phase generator is adapted. The separate polynomial composition module, internal sequence rehearsal and original operator decomposition are removed. These results measure coordination of local frames. They do not demonstrate composing two arbitrary operations on demand.

## Reproduce

Use Linux with GCC, Python 3, NumPy and Matplotlib. Run from this folder. The supplied results can be replotted after compiling without rerunning the simulations.

    export OPENBLAS_NUM_THREADS=1
    gcc -shared -fPIC -O3 -march=native -ffast-math step.c -o step.so
    python trial.py
    python bridge.py
    python verify.py
    python report.py

The C update is checked against the NumPy implementation on 100 steps. Eight paired seeds 1001–1008 are fresh relative to pilot seeds 1–2. Pilot code and partial sweeps are included. Use flux.py for the pilot comparing coupling strengths. W arrays are final local matrices, one per site. CSV values are relative L2 error percentages. Zero output scores 100%. See summary.txt for means and the min/max across seeds at distance eight.

## Physical task

Each of 64 sites on an 8 by 8 periodic lattice observes two single-frequency waves in its own fixed randomly shifted and possibly reflected frame. Eight samples from each sum and difference are mixed through a common orthogonal matrix. Independent third-harmonic interference and sensor noise are added. Each training step selects one of four disjoint nearest-neighbour matchings. Each matched pair sees the same underlying random phases through its two different frames. Other pairs see independent phases. No angle, frame, distant pairing or composite transformation is supplied to learning. Shared local events, reciprocity and globally consistent frames are strong assumptions.

## Learning dynamics

The field at site i is a 16 by 8 matrix W. Local noisy input x gives activity h = W^T x. A single explicit edge diffusion step gives u = h + alpha (h_neighbor - h). With e = x - W u, update

    W += eta [(e u^T + gamma x (u-h)^T)/(1 + u^T u) - leak W].

The first term learns to reconstruct the site's observation. The second makes incoming activity change the local encoder. This is an explicitly supplied alignment bias. The weights themselves stay local. This is a discrete coupled field model, with diffusion on switching edges and prescribed plasticity. No continuum convergence is claimed. The main condition uses alpha 0.5, gamma 2 and zero leak. Exchange only sets gamma to zero. Decay adds leak 0.04 to exchange only. Isolated sets alpha to zero. Initialization has independent Gaussian entries with SD 0.1. Each of 2400 training steps uses eta 0.08 for the first 75% and 0.012 thereafter.

## Evaluation and reconnection

For each of 16 fresh underlying events, only one site is driven at a time. Clamp its encoded noisy activity and let ordinary heat diffusion spread it over the full lattice, starting with zero elsewhere. Every site reconstructs through its own W. trial.py batches the linear response using the same diffusion kernel for all conditions. After 1200 steps the largest departure of the transport factor from 1 is about 0.000075. Doubling the steps reduces it below 1e-7. At equilibrium the test is effectively a broadcast. The key evidence concerns local sharing during learning, not a learned routing mechanism. Scores use clean target waves. Distances are shortest periodic grid distances, 0–8. All sites are familiar. Test observations and distant pairings are new.

Cut replaces cross-half activation exchanges with self exchanges during training. Test propagation is always fully restored, including at step zero of bridge.csv. Within compares pairs in the same half at distance two or more. Across compares all opposite-half pairs. Further learning restores one link (27,28) or all 16 on the periodic grid. Each checkpoint interval restarts the same learning-rate schedule. Thus the bridge comparison changes the amount of shared evidence as well as connectivity. The report plots means across seeds. The right panel shows across-half error.
