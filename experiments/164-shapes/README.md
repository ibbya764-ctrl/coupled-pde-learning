# E164–168 | Geometry, feedback and repeated transformations

The archive includes the 16 frozen longer-wait E163 models from field_directions.zip and their original coupled-wave code. Python 3.12 with NumPy, SciPy and Matplotlib. Run in a copy to preserve outputs.

```bash
export OPENBLAS_NUM_THREADS=1
python shapes.py
python validate.py
python compose.py
python mixed.py
python draw.py
python audit.py > checks.txt
python compare.py > comparisons.txt
```

## E164 | Observed shapes

The physical fields satisfy u_t = -d u_x - c v_x and v_t = -d v_x - c u_x. Each row has fixed wave speed c and drift d. The frozen model estimates two coordinates from three noisy frames by diffusing local derivative statistics over eight horizontal heat steps then applying 24 iterative corrections. A row average gives one point. The reference memory for each condition contains 384 points from fresh waves, noise standard deviation .003. Neither parameter labels nor point order go into the geometry routine.

Speed and drift are sampled on a parabola, 80% of an ellipse, a full ellipse, a filled ellipse and 98% of an ellipse. The shape is imposed by the data generator. The upper plot shows inferred points for seed 1. The lower plot uses two nonconstant diffusion eigenvectors, with colour from the first diffusion coordinate. Each panel scales independently.

The external analysis labels a cloud as area if the median fraction of local variance in the shorter principal direction exceeds .15 over 28 neighbours. Otherwise it calls a loop when the ratio of second to first nonzero normalised graph Laplacian eigenvalues is below 2. Gaussian scales use the 14th neighbour. This heuristic can connect across gaps and is not a proof of topology. These five shapes are repeated over 16 models, not 80 distinct shape families.

## E165 | Tangent projection

Project row coordinates to the line fitted through the nearest 28 remembered points. A distance gate accepts changes under .045 only for non-area memories. Each test has 16 episodes per seed. Clean uses noise .003, noise and shift use .035. Shift samples the whole filled ellipse. Errors are mean relative joint Euclidean errors over the two physical fields after 12 leapfrog steps. checks.txt columns are original field, row average, projected average, distance gate and row-pooled derivative statistics. Intervals use paired seed resampling for average minus gate, in percentage points. Tests use distinct samples and observation schemes across experiments.

## E166 | Check a prediction before relying on memory

validate.py uses row-pooled statistics. It compares that rule with its tangent projection. From observations at times -0.25, 0 and 0.25 each predicts time 0.5. The smaller squared error against that fourth noisy frame selects a rule for the episode. All arms restart from observed frames at 0.25 and 0.5 and predict the clean fields at 3.5. Each condition has 24 fresh episodes per model per path, with noise .035. The selector has no access to the later target. Stay uses the reference distribution. Leave samples the filled ellipse. Output rows are loop, parabola and arc, then the average. Columns are pooled, projected, selected, percentage choosing projection.

## E167 | Composition

compose.py fits an external affine map from 256 paired inferred points one eighth-turn apart on the ellipse. It uses no angle labels for fitting. Apply the same map repeatedly on 256 fresh starting points and compare with independently observed targets after 1, 2, 4 and 8 applications. Relative error here is the Frobenius norm of coordinate differences divided by the norm of centred target coordinates. Columns in comparisons.txt are affine, unchanged and mean offset. One full turn makes unchanged a strong control. This experiment evaluates imposed parameter changes, not temporal evolution of a wave.

## E168 | Local versus shared decisions

mixed.py repeats E166 with fresh samples, comparing one decision across the field with separate decisions on each of the 16 independent rows. Mixed draws each row from the filled ellipse with probability .5 and otherwise from the remembered path. Last rows in comparisons.txt show pooled, projected, global selection, local selection and percent of rows choosing projection. Paired 95% bootstrap intervals resample 16 seeds after averaging three paths. These are exploratory tests on synthetic waves. Geometry analysis, tangent fitting, selection and affine composition are supplied externally. No new parameters of the original field learner are trained here.
