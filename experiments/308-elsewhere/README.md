# E308 | The same pattern in a new place (pilot only, parked)

**Status.** Development runs on four calibration worlds, seeds 1601–1604. The design was chosen on these same worlds. No held-out run exists, so nothing here is a result. Parked while the direction of the project is discussed.

**Question.** After practising a journey in one place, is the same shape recognised elsewhere, moved or turned?

**Supplied.** The E306 medium, plus a movement memory at each site. A firing site passes on its last three moves, and an entry says which move tends to follow. Entries strengthen on a touch and weaken after a false expectation. A local bistable law lets strong entries spread to neighbours and faint ones fade. All sites share the same meaning of left, right and forward. That common language is supplied and does much of the work.

**Journeys.** The practised one (same), moved, turned, mirrored, an unrelated journey, and a medium with no practice (naive). None of the new places shares a site with the practised one.

**What the pilot showed**, prepared / false out of 16 on the first meeting after a long rest (6000 units). Full table in pilot.txt.

| Arm | Moved | Turned | Mirrored | Unrelated |
|---|---:|---:|---:|---:|
| Links tied to places | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| Movement memory, no spreading | 0 / 0 | 0 / 0.2 | 0 / 0 | 0 / 0 |
| Plain diffusion | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| Spreading | 14.0 / 4.8 | 14.0 / 3.2 | 3.8 / 7.0 | 5.2 / 4.8 |
| Spreading, compass directions | 15.0 / 4.0 | 0.8 / 2.5 | 1.2 / 2.8 | 4.5 / 5.2 |
| Spreading, imagination unchecked | 13.2 / 94.0 | 13.2 / 79.0 | 6.5 / 101.5 | 8.5 / 112.8 |
| Copied to every site at once | 14.0 / 5.0 | 14.0 / 3.5 | 4.0 / 7.2 | 5.2 / 5.0 |

- With no rest after practice, the spreading arms showed no transfer. Copying to every site did at once. Spreading matches the copied table only after it has had time, so it has no performance advantage here.
- Letting general expectations trigger further ones without a touch flooded the sheet. In the main arm only a touched site may launch one.
- False expectations barely fell over four meetings (4.8 to 3.2). Neighbours may re-teach a rule that one site has dropped. This is untested.
- On a journey it had never practised, the spreading arm with no practice was still at 12.2 of 16 on the fourth meeting, against 15 for links alone.

`python elsewhere.py pilot.csv 1601 1604 && python report.py pilot.csv` takes about 35 s. `early/` keeps the earlier versions and the scan of how far expectation may run ahead. Not independently reviewed.
