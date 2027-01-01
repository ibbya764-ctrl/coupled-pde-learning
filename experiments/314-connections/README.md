# E314 | When does a medium find what its experiences have in common?

## Protocol, committed before seeds 2201–2232

**Question.** Does repetition, variety, limited room or quiet time lead a medium to a pattern it can use somewhere new?

**Medium.** `core.py`, a compiled version of the E306/E312 sheet. `check_core.py` repeats the E312 taking-turns lives and matches them. It has two memories that share one budget, each made of associations with strength 0 to 1.
- A **place link** says "when my neighbour fires, expect me". It belongs to one site.
- A **pattern** says "after these recent moves, expect that move". One site holds it, and any place within reach can ask for it by message. The activity passes on its last three moves.

Both learn only from what was not already expected (1 - place - pattern), and both lose strength when they raise a false expectation.

**Supplied.** Both forms of memory, the message, the shared meaning of left and right, and the rule that surprise drives learning. Patterns are learned more slowly than places (rate 0.1 against an effective 0.5 or so). **Not supplied.** Which journeys are related, or that any are.

**Worlds.** Journeys of 8 sites that never share a site. Relatives have the same shape, moved and turned. Strangers have random shapes. Scores are (prepared - false)/7. `relative` is a new relative never practised, met once with learning off.

| Part | Compared |
|---|---|
| Variety | 24 journeys met, spread over 1, 2, 3 or 6 relatives. Awake only, with replay, with vivid replay, without blocking (each memory learns whatever the other already expects), or place links only. Also one journey met 48 times |
| Room | Six journeys, kin or strangers, budget 8 to unlimited, with and without patterns. Also patterns that reach only 5 sites |
| Mixed | Three relatives beside three loners |
| Unrelated | Six strangers, with and without quiet time |
| Rate | Other speeds of pattern learning |

**Quiet time.** After each journey, one start found in the medium's own links fires with no world present. In `replay` it runs along place links only. In `vivid` patterns help to drive it too. What runs teaches the patterns.

**Predictions from pilot seeds 1601–1608.** A faulty attribution rule and a faulty control were fixed on these worlds first.
1. One journey repeated 24 or 48 times gives almost nothing on a new relative. The same practice over six gives over 0.7.
2. Replay after one repeated journey gives over 0.7. Meeting it twice as often awake does not.
3. Without blocking, one repeated journey is enough. What holds repetition back is that it is already expected.
4. Vivid replay helps with two and three relatives. Plain replay does not.
5. With unrelated journeys and free room, vivid replay lowers what is known and raises false expectations on a stranger.
6. For kin in room 12 the two memories together beat place links alone. For strangers in room 24, and in free room, they do worse.
7. Limited room does **not** improve the score on a new relative. It makes connections pay, and does not create them.
8. In the mixed world at room 16, relatives are kept better than loners.

One held-out run, no changes to core.py, kin.py or run.py. Seeds 2201–2208 repeat at half the time step.

## Results, seeds 2201–2232

`python run.py results.csv 2201 2232` took 200 s. Full tables in summary.txt. All eight predictions held.

| 24 journeys met as... | Knows what it practised | Understands a new relative |
|---|---:|---:|
| One journey, repeated | 1.00 | 0.00 |
| One journey, 48 times | 1.00 | 0.00 |
| Six varied relatives | 0.98 | 0.81 |
| One journey + quiet replay | 0.97 | 0.82 |
| One journey, no blocking | 1.00 | 0.82 |
| Two relatives, awake / replay / vivid | 0.83 / 0.79 / 0.83 | 0.03 / 0.15 / 0.68 |

1. **Repetition ties a memory to its place. Variety frees it.** Once a place link expects an event, nothing is left for the pattern to learn. Relatives keep the pattern surprising in each new place while it stays the same pattern.
2. **Quiet time can do the work of variety.** In replay the question becomes whether the pattern alone would have expected it. Meeting the same journey more often while awake did nothing.
3. **Quiet time also invents.** With six unrelated journeys in free room, vivid replay cut what was known from 0.83 to 0.45 and raised false expectations on a stranger from 0.25 to 7.25. It rehearses its own guesses, with no world to correct them.
4. **Limits do not create connections. They make them pay.** At room 12, relatives scored 0.49 with patterns and 0.00 without. A new relative was understood less well in limited room (0.53 against 0.81 free).
5. **Looking for connections costs something when there are none.** With strangers in free room, patterns lowered what was known by 0.17 [0.16, 0.18].
6. **Reach matters.** When a message could travel only 5 sites, kin were kept barely better than strangers. Sharing a memory needs parts that can hear each other.

Half-step results on 2201–2208 (half_step.txt) agree in sign and closely in size on every paired comparison.

**Limits.** The size of the variety effect depends on patterns being learned slowly. At rate 0.35 one repeated journey already gave 0.52, and at 0.05 even six relatives gave nothing while awake. The shared meaning of left and right is still supplied, and with full reach one holder serves the whole sheet like a common table. Blocking, replay and variety effects resemble ideas from the study of learning and memory. That is where the hypotheses came from and is no evidence about brains. Not independently reviewed.
