# E332 | Several things moving at once

## Protocol, committed before seeds 3801–3832

**The question.** In E329 to E331 the whole world changed alike, and one ordinary estimate for the whole sheet did as well as a sheet of places. What if different places change differently at the same moment? This is where a sheet of places should earn its keep. If it cannot win here, that is a serious warning.

**World** (world.py). A thing lies on top of a ground. It is an irregular patch over about 40% of the sheet, with its own pattern and its own law. When its pattern drifts, its shape drifts too, covering and uncovering the ground. The ground has another law. Nobody says that there are two, where the border is, or when a law changes. 32 of 256 places are touched each moment. Life is 30 stretches of 30 to 60 moments.

**Sheet.** Places learn as in E329. What changes is how widely they share what they know. The sheet holds two views of itself: in one, places share widely, in the other, only with about twenty neighbours. Each place believes the view that has lately met less surprise around it. This is E331's rule, used for another purpose.

| Arm | |
|---|---|
| sheet | Wide and narrow view, each with its past, and trust |
| one law | The ordinary estimate that did as well until now |
| two laws | An ordinary rival that knows there are two: two whole pictures, each with one law, and each place believes one of them (`Layers` in medium.py) |
| wide, narrow | One view only |
| sheet, no past | The same two views without a slow part |
| sheet and a fresh look | A third view that leans on no past |
| told | Both laws, and where the thing is at every moment. The best these touches allow |

**Tests**, four of each: *apart* (the two laws share no kind), *alike* (one law for both), *new* (the thing moves in a way never met). Error at moments 5 to 15, and 16 to 45.

**Just watching.** Do places that move together come to act as one? After each test the places are split in two by their laws alone. How many fall on the right side, against a shape from another world?

**Pilots, seeds 1641–1652** (early/README.md). Three designs: sharing at one width, sharing less where neighbours' laws differ, and trust between two widths. The second broke down or was no better. The rival that knows there are two was given nine settings, and keeps the best.

**Predictions.**
1. **Apart, moments 5 to 15: the sheet beats one law by more than 0.025, and two laws by more than 0.01.**
2. Later (16 to 45) it beats one law by more than 0.035, and is not worse than two laws.
3. Alike: it is within 0.006 of one law, and beats the narrow view by more than 0.025.
4. Apart, its past is worth more than 0.008.
5. New: with a fresh look as well, it does better than without by 0.002 to 0.012.
6. Told stays far ahead: by more than 0.12 on apart.
7. On apart, more places fall on the right side than for a borrowed shape, by 3 to 12 in 100. On alike the difference is nothing (within 2).

One held-out run, with no changes to world.py, medium.py, trust.py or run.py.
