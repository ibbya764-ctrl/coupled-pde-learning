# E119–122 | Expanding representations and transferring operations

Run in a copy with Python 3, NumPy, SciPy, pandas and Matplotlib.

```bash
export OPENBLAS_NUM_THREADS=1
for f in expand relations transport select_map audit
do
  python "$f.py" || exit 1
done
```

Other scripts are dependencies inherited from the wave-field work. CSV ratios use 1 for 100%. All four scripts use separate sets of 32 seeds. The audit checks counts, uniqueness and finite values. Its intervals resample paired seed differences 10,000 times and are exploratory.

## E119 | Wave-field expansion

An initial line in 12-dimensional coefficient space joins the estimated axial and diagonal wave rules. The shared region structure is learned from 12 axial movies. Each endpoint uses 12 movies. New observations can additionally change the balance of horizontal and vertical coupling, an independent effect deliberately introduced into the simulator. The learner sees noisy fields. It has a supplied 3 by 3 local neighbourhood, previous height and two pooled memory channels. Local moments diffuse and weights evolve by damped updates. Direct linear solves are disabled.

For each independent challenge, estimate a candidate from six movies. Compare its one-step squared error with that of its projection onto the original line on four separate validation movies. Retain the normalised residual direction if the relative gain exceeds 10%. The old, fourfold noise, full novel and weak novel challenges all start from the same line. The gate rows in expand.csv contain validation gains and binary decisions. Only the full novel decision carries into the forecast tests. This is a single opportunity to expand, with the challenge batches supplied. The experiment does not establish open-ended growth.

At test time, each site estimates coordinates from frames 0–3 using 24 iterations of normalised error updates and edge-dependent diffusion. Forecast frame 15. Other rows contain relative Euclidean forecast error pooled over eight movies per layout and the number of coordinates. Compare original line, learned expansion, random expansion, and all 12 coefficients under the same iteration and radius limits. Return uses original-rule mixtures with zero added effect. The axis was trained on a uniform positive effect, while the new test fields also include negative values.

## E120 | Local dimension and correspondence

Each set has 256 points embedded in 12 channels. For each of 48 locations, find 16 neighbours and alternate them into proposal and validation groups. A second independent reading supplies the validation data. Extract six candidate directions in succession by power iteration and deflation. Count those explaining over 10% of original local validation energy. The median is a local dimension estimate. It uses the source observations only. It does not distinguish global topologies. The matching task uses distances to known pairs of anchors on two shuffled copies. Unrelated permutes the second representation independently of the nominal correspondence. Only non-anchor points are scored.

## E121 | Transfer

On two 16 by 16 phase cycles, an operation is provided as a source lookup that advances by three and five positions. Target codes have a different orthogonal embedding and order. Warped and strong add coordinatewise quadratic distortion of strength 0.6 and 1.0. Noise increases the observation standard deviation from 0.005 to 0.06. Eight correspondences are known. Map each target query to the source, apply the lookup and map the result back. Exclude queries starting or ending at an anchor. Accuracy means exact target index. This tests transfer of an available operation, not learning that operation from examples.

The straight method uses distances to anchors. Heat uses a lazy random walk on symmetrised nearest-neighbour links, beginning with impulses at anchors. The signatures concatenate log normalised responses at steps 4, 12 and 32. The first sweep includes 2, 4, 6, 8 and 12 neighbours.

## E122 | Choice on fresh layouts

Hide each anchor's signature columns in turn and rank its true match using the other seven. Select the method with the smallest summed log rank, favouring straight distance on ties. No target operation outcomes enter selection. The end-to-end test and figure use this fresh cohort. This geometric matching prototype is separate from the wave simulator.
