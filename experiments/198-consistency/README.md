# E198–201 | Can internal consistency repair wave transport?

Python 3.12, NumPy, SciPy and Matplotlib. Work in a copy. The 16 earlier frozen models and training caches are included. To regenerate the caches run generate.py, flat.py and rough.py in that order.

```sh
export OPENBLAS_NUM_THREADS=1
python experiment.py
python audit.py > first.txt
python repair.py
python check.py > checks.txt
python choose.py
python plot.py > selection.txt
```

## Setting

This returns to the E180 connection branch. The grid and missing-edge mask are supplied. The E181 hidden-neighbour learner and the later replay scheduler are not part of this comparison. The physical fields obey u_t = -d u_x - c v_x and v_t = -d v_x - c u_x. At each site the existing encoder infers two coordinates from three noisy wave frames. Each training observation consists of a source and two transported outcomes. There are 24 training observations per seed on a periodic 16 by 16 grid. The normalised local error update in normalized.py fits two directed 2 by 2 matrices per site. Fresh starting waves at the destination are forecast from one exact initial state for 3.25 time units. There are three eight-edge routes, four steps along each axis in either order and alternating axes. Scores average the joint relative Euclidean wave error over routes and seeds. One held-out starting grid per model. CSV errors are fractions, the summaries give percentages. Bootstrap intervals resample 16 paired model means. Results are exploratory on synthetic data.

The flat generator uses rotations of local coordinate frames only. Curved adds a smooth vertical rotation whose angle varies sinusoidally with horizontal location. Rough adds independent angular perturbations of standard deviation .21 radians to both directions. The latter two differ in both magnitude and smoothness. This benchmark does not isolate those effects. The flat and rough arms reuse source observations but sample fresh destination waves. No test forecast is used for updates.

## E198 | When agreement is wrong

Let A and B be horizontal and vertical links at a site and C and D the second links on their respective two-step routes across the same square. R = CA - DB. The update takes local gradient steps of size .10 on half the sum of squared entries of R over the grid. A finite difference check verifies this gradient. The two path products compare the result on every unit basis vector without generating extra waves. The residual law is supplied. It can also be reduced by collapsing all maps to zero, so agreement itself is not the performance criterion.

Full updates all links for zero, two or 80 iterations. Select measures whether residuals from two separately trained halves agree, using twice their inner product divided by the sum of squared norms. It applies two steps only below .5. Missing updates only links with no evidence, initialised at zero. It uses an independent scattered mask from E199. Each edge was fitted independently, so zeroing matrices prior to relaxation is equivalent to withholding their targets. The second experiment checks this explicitly.

## E199–200 | Repair and limits

In repair.py mask about 15% of directed links independently or both outgoing links from each site in a contiguous 6 by 6 patch (14.06%). Keep observed matrices fixed. Empty leaves missing matrices zero. Equal takes 120 gradient steps toward R=0. Aligned takes 80 steps first. It then uses 12 neighbour-averaging steps to extend the measured residuals of intact squares. Each residual maps between different axes at two opposite corners. Neighbouring residuals are transferred with the learned link matrices and their transposes before averaging. It then takes 40 more gradient steps toward those targets. Plain omits the axes transformation. Complete is a reference using all observed links. Check.py reports wave error and error on the missing links alone against separately encoded one-step outcomes, plus a check under independent random rotations of site axes. Global wave error and hidden-link error have different denominators. The number of test paths crossing gaps depends on mask layout.

For the block control, choose.py independently rotates the internal axes at the 25 sites with no incident measured links. This leaves every measured matrix identical, yet changes the hidden matrices by about 130% in relative norm. The alternatives are gauge-equivalent. The demonstration concerns unidentifiable interior coordinates in fixed frames, not different physical curvatures. Behaviour between observed boundary endpoints may still be recoverable. The construction does not account for every source of forecast error.

## E201 | Internal choice of repair rule

For the scattered case only, temporarily hide about 8% of the available edges. Compare equal and aligned on these withheld measured transitions. Take the lower relative one-step discrepancy, then restore those measurements and use the corresponding repaired model for the final test. The missing test links, true generator type and wave forecast scores do not enter the choice. This is an externally designed validation rule on a supplied pair of candidates. It selected equal for all flat and rough models and aligned for all smooth curved models. These are the same benchmark families on which the candidates were developed.
