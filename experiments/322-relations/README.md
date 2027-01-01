# E322 | Lessons as relations: in what respect are two things alike?

## Protocol, committed before seeds 2801–2832

**Question.** The owner suggested that lessons might pass between parts as mathematical relationships, which could allow catches across domains. A lesson can be told literally or abstractly. "3, 5, 9" says a lot and applies rarely. "Each step is twice the last" says less and applies widely. Can a medium find out for itself which way of telling carries?

**Why it matters here.** From E314 to E320 I decided that patterns should be told as turns relative to the last move. That was my choice, and it decided in advance what could be caught. Here the choice is handed over.

**World.** Sixteen domains, met one after another, four times each. A domain is a sequence of eight values with its own starting level and size, standing for beats, loudness or places along a path. Each new domain resembles one of three families in one respect.

| Told as | Example | Still true after |
|---|---|---|
| values | 3, 5, 9 | Nothing may change |
| steps | up 2, up 4 | A shift |
| proportions | the second step is twice the first | A shift and a change of size |
| rule | each step is made from the last two in the same way | A different sequence made the same way |

Worlds differ in what their domains share: values, steps, proportions, rule, mixed (a new respect each time), nothing, and bent (the same shape seen through a curved sense, sometimes upside down).

**How it works.** Every old lesson makes a forecast here, told each of the four ways. Forecasts compete by how well they have just done, together with "same as last time" and "same as a moment ago". `earned` also carries forward how far each way of telling has served in earlier domains. `all` has every way of telling and keeps no such memory. Others have one fixed way, or none (`scratch`). `told` knows the right family and respect.

**Supplied.** The four ways of telling, the competition, and that domains come as sequences. **Not supplied.** Which domains are related, in what respect, or whether any are. Weighing forecasts by success is a well-known method. The question is what it finds here.

**Predictions from pilot seeds 1601–1608.** Error is for the first meeting with domains 9 to 16.
1. No fixed way of telling does well everywhere. Each has a world where it is at least 0.25 worse than told. Earned stays within 0.15 of told in every world with something to share.
2. Earned trust differs by world, and where domains share values, steps or a rule, the trust is highest for that one.
3. Earned beats scratch by more than 0.3 wherever something is shared.
4. Looking for connections where there are none costs something. In `nothing`, earned is worse than scratch by 0.03 to 0.12, and `all` is worse than earned.
5. Earned beats `all` by a small margin (below 0.1).
6. In `bent`, where no way of telling is exactly true, earned still beats scratch.

One held-out run, no changes to relations.py or run.py.
