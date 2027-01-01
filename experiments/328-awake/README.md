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

**Pilot, seeds 1601–1620.** `early/patches.py` measured how well a patch tells A from B. `p1.py` opened only one slot, because the sheet began by expecting its signs to waver too much. `p2.py` to `p4.py` tried patch size, settling time, how readily new slots open, and letting wakefulness travel only through strong links. That last variant made no difference and is not run again. These scripts set some options themselves. Defaults in awake.py changed between them, so their printed figures need the settings noted in each.

**Predictions.** Season 3, error after 32 touches. C means its first ten problems.
1. On X, store and whole are no better than one law (within 0.003).
2. **On X, medium beats one law and store, each by more than 0.004.** It stays short of told by more than 0.002.
3. On C, medium beats one law by more than 0.015.
4. Moving into the medium costs a little on C: medium is 0 to 0.012 worse than store, because a patch hears less than the whole sheet.
5. Having met A helps medium with C, by more than 0.005, with an interval above zero.
6. **Settling it between neighbours adds nothing that matters**: alone and medium are within 0.004 on both X and C.
7. On X, far from the border, 65 to 90% of places wake a lesson of their own kind. Near the border it is fewer.

One held-out run, with no changes to awake.py or run.py.
