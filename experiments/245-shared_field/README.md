# E245–248 | A shared field for composition

Use Python 3 with NumPy, SciPy and Matplotlib. From the extracted folder run

    export OPENBLAS_NUM_THREADS=1
    python worlds.py
    python run.py
    python inspect_law.py
    python realign.py
    python report.py
    python draw.py

The frozen wave encoders and generated training arrays are included. Only the above entry points are needed. Imported modules also contain older experiments. The encoder and spatial stencil come from earlier work. The shared field is a new controlled benchmark, separate from the memory archive.

## Training

Each of 16 runs has 256 periodic sites. A 2 by 2 geometric map is inferred from eight noisy moving point examples. The wave simulator transforms speed offset and drift by the same map conjugated by a hidden change of coordinates in one of two bands. The wave encoder infers these parameters from three noisy frames. A bridge is fitted on 16 single actions per site by prediction error and spatial diffusion with reduced flux across large coefficient differences. This fixes the four latent coordinates to the geometric map entries.

There are 40 further action pairs per site. The learner sees estimated A and B from point motion and a wave input and output. Only the simulator forms the exact product BA to generate the wave response. The learner receives the 16 possible cross-products between estimated entries. Starting at zero, a 16 by 4 coefficient field predicts four latent values from them. The frozen bridge predicts a wave response using those values. Error flows back through the bridge to update coefficients, with a four-neighbour graph Laplacian on the coefficients. The model is trained in stages. No oscillator data enter this fit. This design supplies bilinearity and a common coordinate convention. The latent basis itself does not emerge from an unconstrained field.

## Tests

The third environment represents a two-component oscillator state as sine and cosine amplitudes over 16 samples. Independent impulses are rotations with added shear and scaling. The model observes eight noisy demonstrations of each individual impulse at test time to infer its map using the supplied Fourier basis. It predicts the effect of two impulses applied in order to an independently observed initial state. There are 12 new pairs per site. Outcomes of composite oscillator actions are held back for evaluation. The harmonic basis makes relative waveform error equal to relative error in its two amplitudes. This is a controlled transfer between linear systems without a change of dimensionality.

The field, pooled and local variants share the wave bridge. Pooled averages updates across all sites instead of using diffusion in the composition layer. Local disables only composition-layer coupling. Fixed removes adaptive diffusion in the bridge. Shuffled offsets source action pairs in time. Swapped exchanges the two bridge regions. Explicit directly applies both inferred maps. Reversed swaps input order. Relabel consistently changes the oscillator state basis and undoes it after prediction. Scrambled applies a random orthogonal four-channel mixing of flattened map entries and undoes it at the output. It need not preserve composition.

The diagnostic compares coefficients to the exact operator only after training. The raw law error is a relative Frobenius norm over sites. Support uses an absolute threshold of 0.5 and is not proof of exact equality. The plot is one output of the first run, averaged over sites. Run 1 was inspected during development. The report includes results excluding it. Intervals resample runs 5,000 times.

## Follow-up

The exploratory realignment run trains a linear decoder from scrambled impulse codes and individual oscillator input-output observations, with no motion or wave pairings. Training codes here are noise-perturbed simulator maps. Test codes are still inferred from noisy harmonic observations. One example per site means 256 demonstrations in a world. The scramble is shared across sites. realign.csv compares local, diffusive, globally pooled and mismatched decoder learning. Its last three columns are learned-composition error, direct-composition error using the same decoder, and error of the calibration matrix against the true inverse. The target's absolute orientation and code layout are no longer fully hidden once these extra observations are provided. The alignment correction is exploratory and used the same runs.

CSV values are fractions. results.txt gives percentages and paired differences in percentage points. No evidence of autonomous invention of matrix multiplication or general cross-domain abstraction is claimed.
