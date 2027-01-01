# E8 / E9  •  Cue-dependent conductivity after a reversal

From this directory on Linux with GCC, Python, NumPy and Matplotlib run

    gcc -O3 -fPIC -shared wave.c -o wave.so
    python test.py
    python local.py
    python summary.py

The last command alone uses the included measurements. The prior folder contains the 12 conductivity inputs and previous model implementation from rehearsal.zip. The new C solver uses the same periodic 64 by 64 lattice, explicit Euler, symmetric face conductivity, pulse and recovery equations and memory trace. Detector latency uses linear interpolation of first crossing of 0.5 by mean voltage in central disk, radius 2. Source disks radius 3 at distance 16. IDs 0 through 3 correspond to east, south, west, north. The regression check compares unprepared latencies with the previous discrete samples. Full trace measured at time 32, after arrival. Time is dimensionless.

Each of four cues has a separate retained map G. This storage and cue selection are supplied by design. Initial broad G is the mean of four calibration traces from the unprepared field. Voltage, recovery and event trace m reset each trial. Conductivity is D*(1+1.5 G) rescaled to preserve the original spatial mean. Only G persists. The anatomy remains fixed. Each step solves the wave equations before updating the selected map pointwise by G += rate*(m-G).

Trace uses .25, fast .45. Frozen follows trace for 12 trials then stops updating. Feedback uses clip(.25+.11*(arrival-broad arrival for this source),.06,.65). This is an engineered global error signal using a supplied comparison, with no future access. Local uses .06+.59*abs(m-G) pointwise with no detector feedback. Global normalization and cue gating still apply. None and broad run once per geometry and source because they are static. Test and local scripts reuse identical schedules and controls. Local.py shares a generic feedback comment in the loop but its rate uses only local mismatch.

Each geometry has a seeded permutation from cue to source. Each trial has .85 probability of the assigned source and .05 each for alternatives. Reverse to opposite after 12, train another 12, then freeze all and draw six uniform probes per cue. Probe draws can be imbalanced. Each CSV row measures latency before seeing that step's trace. Random probes are not part of training means. Windows in summary.py are descriptive. Step numbers zero based. Frozen and trace coincide before reversal. A smaller step on two geometries tests temporal sensitivity. No mesh convergence test. Archive includes all repeated runs, example map snapshots, seed means and descriptive percentile intervals from paired resampling of 12 geometry/schedule clusters. These are exploratory with multiple comparisons and one schedule per geometry. Four cue channels are independent, so this cannot test interference between cues. 
