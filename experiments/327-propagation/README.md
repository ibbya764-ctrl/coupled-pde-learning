# E327 | The way an experience spreads says which lesson to use

## Protocol, committed before seeds 3301–3332

**Where it comes from.** E326 found that keeping a lesson is not the hard part. Knowing when an old one applies is. Two ways forward were proposed: learn *when* as well as *how*, and go and look. The project's owner chose both, and added the idea tested here: "perhaps the way that the experience propagates through the medium could teach it something about what it's experienced and what lessons to use".

**The idea in the model.** The life, links and law of E326 (method.py and links.py are copies, and the world is the same). A *lesson* is now a law together with an impression of its circumstances. Touches arrive and spread through the sheet. Each lesson is heeded by how well the spreading fits its impression. Afterwards the lesson that fits best learns, and if none fits a new one is opened at once. So what conflicts is kept apart from the first moment.

| Arm | What it goes by |
|---|---|
| law | One law for all of life (E326) |
| told | A lesson for each style, and told which applies |
| ring | The spread through an even sheet: how steep along and across, at five moments, and how loud. It learns which of these signs to trust, by how much each wavers within a lesson |
| ring_unweighed | The same, all signs trusted alike |
| settle | The touches settle through the sheet as each lesson would have it. It goes by how badly they fit |
| settle_look | The same, and when in doubt 4 of the 32 touches go where the two best lessons disagree most ("go and look") |
| near | Control without spreading. How alike directly neighbouring touches were, along and across |
| far | Stronger control without spreading. The same at one to four steps apart, and how loud |

**Pilot, seeds 1601–1664.** `early/cues.py` compared cues before any was built in. `early/looks.py` compared places to touch. `early/p1.py` to `p3.py` tried the whole life on seeds 1601–1620, with two to four thresholds for opening a lesson in each arm. ring, settle, near and far use the better ones.

**Predictions.** First ten problems of C. Gain means never met A minus met A.
1. law gains less than 0.01, as in E326.
2. **ring and settle gain from A**, by 0.005 to 0.03, with intervals above zero. This would be the first pass of the central test without being told.
3. After A and B, ring and settle beat the single law by more than 0.02.
4. They end within 0.02 of told.
5. Spreading beats near by more than 0.005. Against far its lead is small, 0 to 0.015.
6. Learning which signs to trust helps ring: it beats ring_unweighed by more than 0.003.
7. Going to look changes little, less than 0.01 either way.
8. On the very first problem of C there is no clear gain except for told.

One held-out run, with no changes to recall.py or run.py.

## Results, seeds 3301–3332

`python run.py results.csv 3301 3332` took 142 s (stored compressed, `python report.py results.csv.gz`). Full tables in summary.txt. Seven of eight predictions held. In prediction 2, settle gained 0.004 where at least 0.005 was predicted.

First ten problems of C. Errors run from about 0.71 to 0.79.

| | Gain from having met A | Better than one law, after A and B | Short of told |
|---|---:|---:|---:|
| law | 0.001 [-0.000, 0.003] | – | 0.038 |
| told | 0.010 [0.006, 0.013] | 0.038 | – |
| **ring** | **0.012 [0.006, 0.019]** | **0.028 [0.024, 0.032]** | 0.010 |
| ring_unweighed | 0.011 [0.006, 0.017] | 0.022 | 0.015 |
| settle | 0.004 [0.000, 0.007] | 0.029 [0.025, 0.033] | 0.008 |
| settle_look | 0.005 [0.001, 0.010] | 0.034 [0.029, 0.040] | 0.003 |
| near (no spreading) | 0.010 [0.006, 0.013] | 0.015 [0.011, 0.019] | 0.023 |
| far (no spreading) | 0.009 [0.004, 0.016] | 0.013 [0.008, 0.018] | 0.024 |

1. **The central test passes for the first time without the sheet being told.** Having lived with A helps with C after a conflicting B. The gain is small, 0.012 for ring, in 24 of 32 worlds.
2. **Keeping conflicting lessons apart was worth more than having met A.** The sheets that recall beat the single law by 0.028, and less than half of that comes from A itself. Much of the rest also reaches sheets that never met A, because B no longer spoils what they learn in C.
3. **How the experience spreads is the better guide.** Both ways of using it left sheets 0.013 to 0.016 better off after A and B than counting how alike touches were, near or far. But the controls also gained from having met A, by about as much (ring's gain minus near's is 0.002 [-0.004, 0.009]). So spreading improves recall. It is not what made the pass possible. Opening a separate lesson at the first mismatch is common to all of them, and is the likelier cause.
4. **Learning which signs to trust helped a little** (0.006 [0.002, 0.009]).
5. **Going to look helped a little** (0.005 [0.003, 0.009]), for 4 touches of 32.
6. **Habit hides the lesson at first.** On the first problem of C nothing was gained. A check made afterwards shows why. By design the sheet carries over half its trust from one problem to the next, and after forty problems of B it still leaned on B's lesson. Without that carry-over, ring gained 0.026 [0.015, 0.037] on the very first problem. But over the ten problems after A and B its lead on one law was slightly smaller (0.024 against 0.028), because single impressions are sometimes wrong. A habit of trust steadies recall and slows it.

**Checks.** `robust.py`, run afterwards on twelve of the same worlds. With room for three lessons, results are about the same. With milder styles the lead over one law shrinks to 0.011 for ring and 0.018 for settle, far's vanishes, and the gain from having met A is no longer clear for ring. With so few worlds most gains are uncertain. A rerun of two worlds from committed code matched exactly.

**Limits.** There are two clearly opposite styles, and direction is exactly what ring listens for along and across. The five moments, the threshold for opening a lesson and the form of law are supplied. Lessons and impressions are held by the sheet as a whole, and weighing them uses arithmetic over the whole sheet. Only the spreading, the links and the law are local. settle and the two non-spreading arms filled all or most of their eight places, splitting styles more finely than needed. Thresholds were chosen on pilot seeds. Not independently reviewed.

**What this points to.** Two things remain outside the medium: the store of lessons, and the choosing among them. And how long to go on trusting a habit is itself something the sheet could learn, from how often its first impressions have turned out right.
