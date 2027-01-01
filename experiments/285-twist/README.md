# E285–288 | Twisted local experience

The learning law is unchanged from local_field_learning.zip. Run on Linux with Python 3, GCC, NumPy and Matplotlib.

    export OPENBLAS_NUM_THREADS=1
    gcc -shared -fPIC -O3 -march=native -ffast-math step.c -o step.so
    python twist.py
    python -c 'from twist import batch;batch("results",range(1101,1113),[4,5,8])'
    python diagnose.py > summary.txt
    python defects.py
    python plot.py > detail.txt
    python verify.py

The archive includes all final matrices. The supplied arrays and tables let you skip simulation steps twist.py, batch and defects.py. In filenames 0 is ordinary, 1 is one reversal per row, double has two per row and point has one in the entire grid. Seeds 1 and 2 were pilots. Twelve paired seeds 1101–1112 are the replication units. Rows on a grid are dependent.

## Environment and learner

Each of 64 sites has a fixed random frame for two noisy single-frequency waves. A common orthogonal sensor mixing follows each frame. At each of 2400 steps the periodic grid activates a disjoint nearest-neighbour matching. Each pair shares independent random phases a,b. On designated links one end experiences -a,b before its local frame. Only the generator knows this. The seam joins columns 7 and 0. The double case adds links from 3 to 4. The point case keeps only the seam link in row 0.

At site i an input x produces activity h=W_i^T x in k channels. Activity after one diffusion step is u=(h+h_neighbour)/2. The local matrix update is eta times [(x-W_i u)u^T + 2x(u-h)^T]/(1+||u||²). Eta falls from 0.08 to 0.012 after 1800 steps. No routes, loop outcomes, twist indicators, frame labels, topology loss or learned edge matrices are supplied. This is a discrete field model with a designed alignment rule.

## Measurements

The old broadcast test discards routes. Here we additionally choose a path and at each hop apply W_next W_current^T to the current signal. This diagnostic repeatedly uses the frozen local encoders and decoders. Route choice and repeated decoding are external. The model has not learned routing. No post-hoc projection or amplitude correction enters the prediction test. Evaluation uses fresh noisy inputs and clean targets over 64 events and all 64 starting sites. Relative L2 errors are percentages. The target for one winding reverses the sine component of wave one if an odd number of seam reflections was crossed. A vertical winding, square and double horizontal winding return to the original orientation for the main cases. Coeff measures the projection of output minus the flip-invariant signal onto the true flip-sensitive component, relative to its original squared norm. Ideal is -1 for a twisted loop, +1 for an ordinary loop. Broadcast is same-site encode/decode without relaying, the equilibrium limit of ordinary clamped scalar diffusion. Columns 0–7 give mean per-link error by starting column.

For the geometry diagnostic only, take each W's top four right singular vectors as an orthonormal frame, reflecting the known four clean wave components. Across an edge the largest principal angle is arccos of the smallest singular value of the frame overlap. Products of the determinant signs of the overlaps measure orientation parity around loops. Signs of individual bases cancel. With k=4 the subspace is the whole ambient space, so this diagnostic is necessarily trivial. The extra channels were supplied. Summed largest angles are a path-length diagnostic, not a signed rotation angle or a proof of continuum curvature.

## Interpretation

At k=8 all 96 horizontal row loops in the single-seam runs had odd parity, all vertical loops had even parity. The mean largest horizontal angle was 22.56 degrees and the mean sum along a row was 180.45 degrees. The mean returned coefficient was -0.437. Correct sign coexists with substantial attenuation. The two-seam control had even parity and 5.75% mean winding error. The point control failed to reproduce the two odd elementary squares expected next to its isolated reversed edge. This distinguishes a globally twisted, locally consistent example from local frustration. No general mathematical reasoning or autonomous discovery of a connection is established.
