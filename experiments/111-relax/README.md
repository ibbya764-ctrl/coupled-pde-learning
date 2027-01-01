# E111–114 | Local learning, recall and recombination

Use Python 3, NumPy, SciPy, pandas and Matplotlib. In a copy run

```bash
export OPENBLAS_NUM_THREADS=1
for run in dynamics direct recall combine results maps
do
  python "$run.py" || exit 1
done
```

Other modules are inherited dependencies. checks.txt contains row checks, summaries and exploratory paired 95% bootstrap intervals over 32 layouts per experiment. Each experiment uses fresh seeds. Errors are ratios of Euclidean height error to clean target norm at frame 15 after observing frames 0–3. The streaming experiment averages per-movie ratios. The others pool test movies within each layout before computing the ratio. Errors can exceed one.

Each synthetic environment is a 16 by 16 periodic grid with noisy observations. Two nested hidden region maps are estimated from training movies. Operators use nine local heights, previous central height and two pooled memory channels with supplied retentions 0.65 and 0.85. Outer architecture, three by three neighbourhood, diffusion schedule and update rules are engineered. Training on each new layout starts from scratch.

## E111 | dynamics.py
For 16 axial and 16 diagonal layouts train on 12 movies and test on 12. Compare linear solves with damped iteration in region estimation and coefficient fitting. Given local feature moments A and cross moments q after diffusion, velocity becomes beta times old velocity plus 1.6 times (q minus Aw) divided by trace(A). Add velocity to weights. Inertia uses 160 steps and beta 0.8. Long uses 400 and 0.9. Plain and short reuse inertia regions and vary final fitting only. This changes the numerical method for the same regression objective.

## E112 | direct.py
Same sample sizes on a fresh cohort. Region estimation uses long relaxation. For operator learning, each observed transition adds mu times local prediction error times the feature vector divided by its squared length plus 0.001. Next diffuse weights to the four neighbours with step 0.16. Each pass replays the same 264 transitions. Mu is 0.65 for 12 passes then 0.06 for two more. Isolated disables coefficient diffusion for 12 passes. Relax uses the E111 long method. The reaction and diffusion steps are discrete and scheduled, with no continuum convergence claim.

## E113 | recall.py
Learn regions and initial weights from 12 axial movies. Hold these regions fixed. Stream four eight-movie blocks alternating axial and diagonal rules. Select the smallest error on the two visible transitions. Recent uses the last completed movie's relaxed weights, initialised with direct learning. Archive adds persistent initial weights and saves a new field from a completed movie if noisy relative error exceeds 0.25. Subsequent fits use 200 relaxation steps with beta 0.85. Local diffuses candidate losses before selecting per site. Packed averages each candidate's coefficients over space and selects among these averages. All variants share the archive triggered by the full model. This comparison isolates readout and does not measure total memory use. The initial encounter with diagonal coupling remains costly.

## E114 | combine.py
Learn both homogeneous rules separately with E112 direct updates on 12 movies each. Share region estimates learned on the axial movies. Retain 12 spatially averaged coefficients per rule plus shared region maps. No heterogeneous training examples. Test eight movies for each of three spatial mixtures. From the two observed transitions estimate the mixture as the clipped ratio of accumulated (observed minus axial prediction) times (diagonal minus axial prediction) to accumulated squared prediction difference. Global pools everywhere. Raw operates per site. Smooth diffuses the two sums for three steps. Guard does the same but closes edges with raw estimate differences at least 0.55. Known uses the true mixture. Apply the resulting weights inside every forecast step. Each irregular mixture assigns one rule per hidden small region. The mixing formula matches the simulator by design. The picture shows one example per condition.

The recall and combination scripts disable numpy.linalg.solve during trials as a check. Spatial averaging, archive triggers, memory selection and mixing remain designed operations. The experiments do not demonstrate invention of an operator family.
