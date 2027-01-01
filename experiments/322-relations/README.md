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

## Results, seeds 2801–2832

`python run.py results.csv 2801 2832 3` took 53 s. Full tables in summary.txt. Forecast error on first meeting a new domain, lower is better:

| Domains share | On its own | Values | Steps | Proportions | Rule | **Earned** | Told |
|---|---:|---:|---:|---:|---:|---:|---:|
| values | 0.98 | 0.36 | 0.53 | 0.63 | 0.99 | **0.34** | 0.31 |
| steps | 1.02 | 0.89 | 0.62 | 0.70 | 1.00 | **0.61** | 0.58 |
| proportions | 1.24 | 1.21 | 0.89 | 0.79 | 1.19 | **0.77** | 0.74 |
| rule | 1.21 | 1.23 | 1.12 | 0.93 | 0.77 | **0.80** | 0.76 |
| a new respect each time | 1.18 | 1.07 | 0.85 | 0.81 | 0.80 | **0.76** | 0.71 |
| nothing | 0.94 | 1.15 | 1.03 | 1.03 | 0.97 | **1.00** | – |
| bent | 0.97 | 1.00 | 0.68 | 0.78 | 0.97 | **0.69** | – |

1. **A relation carries a lesson where the literal one cannot.** With only a rule in common, literal lessons were no better than having none. Lessons told as a rule removed about a third of the error, though no two sequences were alike.
2. **No single way of telling is right.** Each fixed one was at least 0.33 worse than told in some world. Earned was never more than 0.05 worse. It found out in what respect its world repeats itself.
3. **More abstract is not better.** Where domains share actual values, telling only the rule gave up everything that was known. The best lesson was the most literal one that still held.
4. **False connections have a price.** Where nothing was shared, earned did worse than learning alone by 0.05 [0.04, 0.07]. Trying every way of telling with no memory of which had served cost 0.15.
5. **An approximate likeness still helps.** In bent, no way of telling was exactly true, and earned still beat learning alone by 0.28 [0.25, 0.32].

Predictions 1 to 4 and 6 held. Prediction 5 held only in part. Earned beat `all` clearly in the worlds of values, rule, nothing and bent, and not in steps, proportions or mixed. Most of the gain comes from letting old lessons compete. The memory of which way served mostly prevents false connections.

**Limits.** The four ways of telling are still mine, and so is the competition. The medium chose among them and did not invent one. Domains are bare sequences with a size and a starting level, so calling them rhythm or loudness is only an illustration. Nothing here runs in the sheet yet. Not independently reviewed.

**Settings.** After the held-out run, `robust.py` varied the competition on eight held-out worlds. Errors moved by 0.10 or less. Sharper competition was worst where nothing was shared (1.06 against 0.95), because it believes early coincidences.
