# E133–136 | Internal tests of mathematical operations

Run from a copy in Python 3 with NumPy, pandas and Matplotlib. The included rich.py is the earlier E117 field model.

```bash
export OPENBLAS_NUM_THREADS=1
for f in experiment laws repair confirm
do
  python "$f.py" || exit 1
done
python audit.py > checks.txt
python figure.py
```

Each script uses 32 independent random seeds. A seed changes the scrambled coordinates, training examples and test inputs. Each 8 by 8 periodic lattice trains 64 local bilinear maps. A 2 by 2 matrix is represented by four numbers in an orthogonally mixed basis with additive noise of standard deviation 0.005. This code fully specifies the underlying transformation in the noiseless limit. At each update a site sees a pair, adjusts its 16 by 4 weights by normalised prediction error, then diffuses weights to four neighbours. Training uses 4096 pairs recycled over 1350 lattice updates. There is no symbolic algebra learner. The interaction family, candidate patterns, search objectives, numerical tolerances and evaluation checks are supplied. This is the mathematical prototype, separate from the physical wave simulator.

## E133 | experiment.py
The identity candidate should leave varied probe codes unchanged in both orders. Each site has a probe. A damped residual update runs for 160 steps with spatial averaging, then averages the site results. For each test object a similar local update searches for a partner giving the estimated identity in both orders. No explicit inverse formula or solver is used. The external evaluator decodes the candidate and measures RMS Frobenius residual over both orders relative to identity, dividing the sum of squared residuals by four before taking the square root. Success requires less than 0.05. False acceptance is a fraction of all trials. The regular test is restricted to condition numbers at most four. Mirror flips one output coordinate. Singular makes one row a multiple of the other. Identity error is measured separately on fresh objects. There are 64 tests per category per seed. Circle training uses rotations alone, train adds shears, rich includes stretches. A small identity error does not ensure correct internal composition.

## E134 | laws.py
Two worlds use BA and (BA+AB)/2. Each is trained only on two-object examples. Enumerate the six permutations of three inputs in Python itertools order, with left then right grouping for each, yielding 12 expressions and 66 unordered pairs. Compare expressions on 64 fresh triples. The score is the mean difference norm divided per triple by the average output norm. Below 0.05 counts as internal agreement. The external reference uses maximum gap below 1e-9 over the same test inputs with the true operation. This is finite testing, not proof. Active is the true gap at the example selected for maximal internal disagreement. Random is the expected gap for a uniform random example. Best is the largest available true gap. Checks include sensitivity to the internal threshold.

## E135–136 | repair.py and confirm.py
Each additional experiment selects one of 512 random code pairs of norm sqrt(2). All sites see that pair and its noisy composition outcome. Test inverses are scored separately, with no test feedback used to select queries. Coverage ranks a 16-channel product feature f by low fᵀCf, where C summarises past feature outer products and increases by 0.1 ffᵀ after each query. This score is a heuristic for exposure. Disagreement ranks variance across the 64 site predictions. The exploratory run estimates initial coverage from a fresh sample of training-family inputs. The confirmation uses the original training inputs, new seeds and a static ranking control. Report confirmation results when comparing methods. Success rates in CSV files are fractions. Bootstrap intervals resample the 32 paired seed means 10,000 times. They do not represent uncertainty across different mathematical families.

The 16-query result is additional practice after initial training. Active selection is an external routine. Internal trial generation and candidate discovery are not autonomous. The field does not establish impossibility proofs.
