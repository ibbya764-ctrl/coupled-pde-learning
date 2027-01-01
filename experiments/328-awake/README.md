# E328 | Lessons held by the medium, and different lessons awake in different places

## Protocol, committed before seeds 3401–3432

**Where it comes from.** In E327 the sheet called lessons back by how touches spread. But its lessons sat in a list outside the sheet, and one choice was made for the whole sheet. The project's owner has asked that memories be part of the system and not something it has access to. So here both move into the medium.

**The idea in the model.** World, links, law and the sound of spreading touches are those of E326 and E327 (links.py, method.py and recall.py are copies). Every place holds the same six slots. A slot is a law (how links form), an impression of its circumstances, and how much it has been used. What slots hold evens out between neighbours, so a lesson learned in one place reaches others.

- **Hearing.** Each place hears the spreading only in its own patch, and compares it with its own impressions.
- **Waking.** How awake each slot is settles by dg/dt = g (fit − average fit) + D (neighbours' g − g). Slots compete within a place, and wakefulness spreads between places.
- **Learning.** What is awake learns. The first unused slot fits everything equally badly, so it wakes where nothing else fits.

**The new test, X.** A layout that is A's kind in one half and B's in the other. The halves lie along or across, anywhere, and move with each of the four layouts. A single choice for the whole sheet cannot suit both. That is true by logic. The question is whether places can hear well enough, from a patch, to gain from choosing for themselves.

| Arm | |
|---|---|
| law | One law for all of life |
| told | Each place is told its kind |
| store | E327's ring: lessons in a list outside, one choice for all |
| whole | The slots of this study, with hearing averaged over the sheet and one choice for all |
| alone | Each place chooses by itself (D = 0) |
| medium | Neighbours settle it between them |

Lives: A B C (the central test), O B C (never met A), A B X.

**Pilot, seeds 1601–1620.** `early/patches.py` measured how well a patch tells A from B. `p1.py` opened only one slot, because the sheet began by expecting its signs to waver too much. `p2.py` to `p4.py` tried patch size, settling time, how readily new slots open, and letting wakefulness travel only through strong links. That last variant made no difference and is not run again. Defaults in awake.py changed between these scripts, so running them today does not give the figures seen at the time. For instance, p1 opened only one slot with new=2.5, patch=6 and a first guess of waver of 1.

**Predictions.** Season 3, error after 32 touches. C means its first ten problems.
1. On X, store and whole are no better than one law (within 0.003).
2. **On X, medium beats one law and store, each by more than 0.004.** It stays short of told by more than 0.002.
3. On C, medium beats one law by more than 0.015.
4. Moving into the medium costs a little on C: medium is 0 to 0.012 worse than store, because a patch hears less than the whole sheet.
5. Having met A helps medium with C, by more than 0.005, with an interval above zero.
6. **Settling it between neighbours adds nothing that matters**: alone and medium are within 0.004 on both X and C.
7. On X, far from the border, 65 to 90% of places wake a lesson of their own kind. Near the border it is fewer.

One held-out run, with no changes to awake.py or run.py.

## Results, seeds 3401–3432

`python run.py results.csv 3401 3432` took 166 s (stored compressed, `python report.py results.csv.gz`). Full tables in summary.txt. All seven predictions held.

Better than one law by (errors run from about 0.71 to 0.82):

| | X, half and half | C, after A and B | Gain on C from having met A |
|---|---:|---:|---:|
| told | 0.017 [0.015, 0.018] | 0.040 | 0.013 |
| store (list outside, one choice) | 0.001 [-0.000, 0.002] | 0.031 [0.026, 0.036] | 0.014 [0.008, 0.020] |
| whole (one choice) | 0.000 | 0.010 | 0.010 |
| alone | 0.010 [0.008, 0.012] | 0.027 [0.022, 0.032] | 0.018 [0.013, 0.024] |
| **medium** | **0.007 [0.006, 0.009]** | **0.027 [0.022, 0.032]** | **0.020 [0.015, 0.025]** |

1. **The lessons can live in the medium.** With nothing kept outside the sheet, it did nearly as well on C as with the outside list (0.004 [0.000, 0.008] worse), and the central test passed again, in 30 of 32 worlds.
2. **Different parts of the sheet can use different lessons at once.** In the half-and-half world a single choice gained nothing, as it had to. Sheets that choose place by place recovered a little under half (medium) or a little over half (alone) of what being told is worth. Away from the border, 80% of places woke a lesson of their own kind. Within two places of it, 64% did. Guessing would give about half.
3. **Settling it between neighbours did not help.** On C it made no difference. On X it was slightly worse than each place choosing by itself, by 0.003 [0.002, 0.003]. Places already hear through a patch that overlaps with their neighbours', and what slots hold evens out. Spreading wakefulness on top blurs the border.
4. **What the store lost on X, and the medium did not, is combination.** The sheet never met an X before. It handled X by using two old lessons side by side. This is the simplest form of combining. Nothing new was made from the two.

**Checks.** `robust.py`, run afterwards on twelve of the same worlds.
- *Hearing is the limit.* A cheat that wakes lessons after hearing all 128 touches, but still predicts from 32, came close to told on X (0.016 against 0.017). Part of that may come from hearing more of the very thing to be predicted.
- *Habit helps here.* Without carry-over of trust, the lead on C halved (0.014 against 0.029), and it shrank on X. In E327, habit mostly delayed recall. Where each place hears little, leaning on the last impression is worth more.
- *Patch size* mattered little between 12 and 24. A narrow patch (4) was worse.
- *With milder styles* the lead fell to 0.002 on X and 0.006 on C.

A rerun of two worlds from committed code matched exactly.

**Limits.** Two opposite styles again, and two halves. The number of slots, the order in which unused ones wake, the signs, and the strength of habit are supplied. Each problem still goes through the sheet in steps (hear, wake, predict, learn) set from outside. Weighing signs at a place uses an 11 by 11 table that each place keeps, which is a lot to ask of a simple place. Effects on X are small. Not independently reviewed.

**What this points to.** Two lessons side by side are not yet a new one. The next step towards making something new is a place where neither old lesson fits, but parts of both do.
