# E297–300 | Online adaptation from ongoing activity

Use Python 3, NumPy and Matplotlib. Saved W matrices come from echo_fields.zip. The last three commands use supplied results without retraining.

    export OPENBLAS_NUM_THREADS=1
    python test.py
    python diversity.py
    python report.py > summary.txt
    python compare.py > comparisons.txt
    python plot.py

## Setup

Same 12 seeds 1301–1312 as the prior validation, with different pulse samples. Seed 1201 was used for pilot rates. Pretrained sites on an 8 by 8 grid received local experiences of two waves. Kind 1 has a reversal of one phase across the horizontal seam. Kind 0 has no seam. Transmission here occurs on independent 8-site horizontal rings. Each ring receives a single initial filtered wave at a random source. The prediction is measured at that source every eight updates. The correct signal reverses one component on odd circuits of twisted rings. No target or test error feeds into the evolution. One seed is a replicate, not each ring. All relative errors are percentages, lower is better. A zero output scores 100%.

Set V=W initially. The stimulus is filtered through the original W W^T. For C_ij = V_i V_j^T, S sums the two mapped neighbours, Q_i averages C_ij C_ij^T and M_i = (I+Q_i)/2. The initial step uses half M^-1 S applied to the launch state. Subsequent states use M^-1 S applied to the current state minus the previous one. This retains the prior designed local stabilisation and clock. Its fixed-operator stability guarantee does not automatically extend to time-dependent V. At t=64 in shock trials multiply each V by a site-specific uniform gain between 0.9 and 1.1 once. The return at t=64 is already in flight. The snapshot at that instant uses altered V.

## Local rule

Let f denote current activity, P_i=V_i^T V_i and Pbar the average of left and right P. Set h=V_i^T f, u=P_i h, v=P_i(h-P_i Pbar h). Add 0.05 V_i (vu^T+uv^T)/(2(1+||u||²)) to V_i for the next tick. Live uses this update directly. Slow applies a moving average of the proposed increments with 4% new and 96% old. Scalar replaces the symmetric term by its mean diagonal times identity. Frozen disables adaptation. Random replaces f in the plasticity rule only by independently generated unit-variance Gaussian sensor noise at every site and time. This injects extra probe activity, not an equal-budget comparison. The local echo rule, memory rate, wave equation and stimulus schedule are supplied. The previous separate calibration phase is removed. The pretraining of W remains separate.

## Readout

returns.csv is the current wave at each completed circuit. fresh.csv evaluates frozen snapshots at 0, 64, 128, 256 ticks by launching 32 independent additional events per ring from the same sites. These evaluation trajectories never feed back. Scores average the first eight returns. Summary columns are twist, shock, method, then first 8 current returns, current returns 9–32, last current return, four fresh scores and maximum activity norm. comparisons.txt reports paired means, differences, descriptive percentile bounds from 5000 seed resamples and number of positive differences. Chart axes differ in range.

## Diversity and reset

At tick 128 the auxiliary experiment clears both current and preceding wave states. The slow trace remains. The zero wave must remain zero by the homogeneous recurrence, so this test distinguishes residual plasticity from spontaneous regeneration. For dense launches each site receives a wave at t=0 with different phases within each ring. These use a separate stream segment from the fresh panel. An initial overlapping version was discarded. Dense_equal matches initial global Euclidean norm, not total wave energy. Dense uses full amplitude. Sparse_random matches local instantaneous probe norms to that arm's ongoing wave with random directions. Spread_random matches the instantaneous global norm but distributes Gaussian probes over the lattice. These are controls, not proposed autonomous mechanisms. Diversity summary columns are initial norm, fresh error and wave norm at tick 128 before reset, fresh error and wave norm at tick 256. The paired comparison uses tick 128. The main test has no reset.
