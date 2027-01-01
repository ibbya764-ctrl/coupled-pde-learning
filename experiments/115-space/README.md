# Geometric representations and composition, E115–118

Reproduce in a copy with Python 3, NumPy, SciPy, pandas and Matplotlib.

```bash
export OPENBLAS_NUM_THREADS=1
for f in tangent bounded concepts rich cycles audit plot
do
  python "$f.py" || exit 1
done
```

Other modules support the earlier wave model. CSV errors are relative Euclidean norms, expressed as fractions. checks.txt includes exploratory paired bootstrap intervals over 32 seeds. The experiments use separate fresh seeds per script. No external data are required.

## E115 | Adapting the previous coupled wave fields
The E114 model learns two 12-coefficient rules from 12 movies each. Four visible frames provide two prediction errors for adapting the midpoint. Free updates all weights. Direction projects the update onto the line between the learned rules. Random substitutes an unrelated direction. Old uses E114's explicit mixture. Forecast frame 15 from frames 0–3 on eight test movies per layout and condition. The first unbounded version updated one transition at a time and was unstable, particularly for random directions. Bounded uses both errors per update and limits displacement to 0.35. Both use adaptive neighbour diffusion. Projecting onto the learned line still assumes a linear combination. Free is the attempt to remove this constraint altogether. It performed poorly.

## E116 | What operations look like
The remaining tests are a separate prototype. Each planar linear transformation acts on two orthogonal probes. Flattening and an orthogonal change of coordinates give four response channels with Gaussian noise of standard deviation 0.005. These probes fully specify the noiseless matrix. Orthogonal scrambling preserves distances. Each seed resets the code. There is no cross-code transfer claim.

In concepts.py, 64 shuffled rotations are projected onto their first two principal components. Sorting around the centroid and checking adjacent pairs tests cyclic order. Plane uses one demonstrated displacement of seven grid positions to fit a planar rotation with uniform scale. Shift adds the same vector everywhere. Evaluate on 61 other starts, excluding the demonstration endpoints and the start that would land on the first endpoint. The projection and rotation hypothesis are supplied. This analogy test is separate from the field learning below.

## E117 | Composing operations
An 8 by 8 periodic grid learns to predict a response code for applying A then B. Its sites see separate samples. Each site receives all 16 pairwise products of the two four-channel codes. A local weight field updates by normalised output error times the input, then diffuses with step 0.15 across the four nearest neighbours. Each training batch uses 4096 paired demonstrations distributed over the 64 sites, cycled over 640 updates in concepts.py and 1350 in rich.py. The simulator computes targets using matrix multiplication. The model learns coefficients within a supplied bilinear family. Repeated application to four new operations uses predicted intermediate codes. No four-step targets are used for learning.

Train uses rotations and single shears. Their equal diagonals leave a missing dimension. Rich replaces one quarter of examples with diagonal stretches. Isolated removes spatial sharing. Symmetric removes order information. Linear concatenates inputs. Shuffled mismatches input and target batches. New tests use scaled rotations with an extra off-diagonal perturbation. Reflect reverses the first output component of that family. Each seed aggregates 64 test chains per condition. The diagnostic for two-step non-circular cases is relative error on the difference between both orders. A value of one is obtained by always predicting zero difference. Minus one indicates unused. The circle analogy rows use diagnostic for edge recovery instead.

## E118 | Two cycles
Two random phases generate the four responses cosine and sine of each phase, orthogonally mixed and corrupted by noise. Composition targets add the phases. Same field update as E117. Locked trains on identical phases in both cycles. Free varies them independently. Both test independent phases. In a separate graph check on a shuffled 16 by 16 grid of phase pairs, compare the four nearest neighbours in response space with the four true periodic neighbours. This supplies the degree. The drawing uses ground-truth torus coordinates for display only. It does not show recovery of a 3D embedding.

The wave forecast and composition metrics refer to different tasks. The geometric test families, probes, loss, interaction types and evaluation projections were chosen by design. The findings do not demonstrate an autonomous mathematics engine or proof system.
