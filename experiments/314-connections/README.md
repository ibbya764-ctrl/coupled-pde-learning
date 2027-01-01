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
