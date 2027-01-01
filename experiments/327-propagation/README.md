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
