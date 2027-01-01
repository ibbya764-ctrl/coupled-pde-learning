# E316 | Can neighbours come to mean the same thing by left and right?

## Protocol, committed before seeds 2401–2424

**Question.** E314 handed every site the same idea of left and right. A pattern learned here could be used there only because of that. Can sites agree on one from events they share, and does a pattern travel once they do?

**Born without it.** Each site has a private, arbitrary idea of its four neighbours: which are opposite one another (three ways) and which way round counts as positive (two ways). Before life starts, waves cross a strongly coupled sheet from random places.

| Learned | How |
|---|---|
| Which neighbours are opposite | The first to fire in a wave and the last are taken as opposite. Counts decide |
| Which way round | Each site reads from the wave which way round its first two neighbours fired, in its own terms, and tells its neighbours that one sign. A site that is mostly contradicted turns over |

**Supplied.** These two rules, the one-sign message, the knowledge of having four neighbours, and the memories of E314. **Not supplied.** A true direction, or which of the two equally good conventions to take.

**Test.** After the waves, practise six relatives awake for 24 journeys (the E314 condition that transfers). Then meet 12 new relatives, moved and turned, and 12 mirror images, learning off. Scores are (prepared - false)/7.

**Arms.** `given` (shared from birth). `private` (no waves). `pairs_only` (300 waves, no talk). `no_shared_event` (300 waves, but each site hears signs from random sites about the previous wave). `waves_10` to `waves_1000`.

**A sheet glued with a twist.** Going once round brings you back mirrored, as on a Klein bottle. No global left exists there, so agreement must stop somewhere. At least one line of 16 of the 512 links must disagree, so at most 0.969 of neighbours can agree.

**Predictions from pilot seeds 1601–1608.**
1. Without shared waves a new relative is hardly understood (below 0.2), though practised journeys are.
2. With 300 or more waves a new relative scores above 0.45, and more waves help up to there.
3. Learning only what is opposite, or talking without a shared event, leaves it below 0.25.
4. The learned language stays behind the given one, because regions settle on opposite conventions and a journey that crosses the border is misread.
5. In a place that speaks the other dialect, a mirror image is understood better than in one that shares the main dialect.
6. The twisted sheet never reaches full agreement. Some plain sheets do.

One held-out run with no changes to core.py, kin.py, language.py or run.py. Seeds 2401–2404 repeat at half the time step (the life, not the early waves).

## Results, seeds 2401–2424

`python run.py results.csv 2401 2424` took 60 s. Full tables in summary.txt. An earlier attempt stopped before writing any output, because the folder was moved while it ran.

| Before life began | Knows what it practised | New relative | Neighbours agree |
|---|---:|---:|---:|
| Given a shared left and right | 1.00 | 0.84 | 1.00 |
| No waves | 0.84 | -0.04 | 0.51 |
| 300 waves, opposites only | 0.76 | 0.15 | 0.51 |
| 300 waves, talk with no shared event | 0.76 | 0.15 | 0.50 |
| 30 waves, talk | 0.79 | 0.12 | 0.80 |
| 100 waves, talk | 0.77 | 0.31 | 0.88 |
| 300 waves, talk | 0.88 | 0.55 | 0.95 |
| 1000 waves, talk | 0.97 | 0.78 | 0.99 |

1. **A shared language can come from shared events.** Nobody is told a true left. Sites that describe the same passing wave to each other end up meaning the same thing by it, and only then does a pattern learned in one place work in another (1000 waves against none: 0.82 [0.74, 0.89], 24 of 24 worlds).
2. **It takes something in common to talk about.** The same amount of talk about different events taught nothing useful.
3. **Agreement must be nearly complete.** At 80% of neighbours agreeing, transfer was 0.12. A journey of eight sites breaks at the first misunderstanding.
4. **Dialects form.** Regions first settle on opposite conventions. A new relative scored 0.76 in the main dialect and 0.27 when it crossed a border. In the few places speaking the other dialect, a mirror image was understood better (0.34, 15 cases) than a relative (0.01, 13 cases).
5. **Some worlds cannot agree.** On the twisted sheet no run passed 0.961, under the limit of 0.969 that its shape sets. On the plain sheet 9 of 24 reached full agreement.

Prediction 4 held only weakly. After 1000 waves the learned language was behind the given one by 0.06 [0.00, 0.14]. The others held. Half-step results on 2401–2404 agree.

**Limits.** The two learning rules are supplied, and so is the message. The waves come from outside. The reader may recognise domains and walls from physics, where neighbours aligning is a familiar process. What is new here is only its use, as a condition for abstraction in this medium. E285 studied a twist of this kind in an earlier medium. Not independently reviewed.
