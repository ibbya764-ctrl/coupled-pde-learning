# Current handoff

**Branches, stacked in this order, all draft.** claude/e301-inner-life, e305-practice, e306-serve, e308-elsewhere (pilot only), e312-its-own-time, e313-own-choice, e314-connections, e315-seasons, e316-language, e317-whole, e319-fading (with the E318 pilot), e320-revisit (pilot), e321-blind-spot, e322-relations, e323-paths, e324-links, e325-openness, e326-method, e327-propagation, e328-awake, e329-moving, e330-eyes-shut, e331-letting-go, e332-things, e333-elsewhere, e334-finding, e335-language (with these records).

**Direction agreed with the owner.** Lessons that are part of the medium, learning how it learns, depth as slowness, and lessons passed as relations (ideas 7 to 10 in VISION.md).

**Last completed study.** E335. See experiments/335-language/README.md for the commands. E314 to E320 and E324 to E335 need numba.

**Checked.** Parts of E314 to E317, E319 and E321 to E335 were rerun from committed code and matched exactly.

**Open objections.** The joining test failed in E317 and again in E326, where a conflict blends the lesson away and a stored copy is not found in time. It passed by a small margin in E327, where lessons are kept apart and called back by how touches spread, and again in E328, where the places hold the lessons. E321 to E328 are separate small models, and nothing in them acts or chooses. In E324 and E325 most of the gain from inner activity comes from stronger links. Learning rules, fields, wave types and ways of telling are supplied. Nobody has independently checked E301–328.

**Next concrete test.** None chosen. The owner is to pick from the top of ROADMAP.md. My proposal is several things moving at once.

**Seeds.** Held-out used: 1501–1524, 1701–1716, 1801–1816, 2001–2024, 2101–2124, 2201–2232, 2301–2324, 2401–2424, 2501–2524, 2601–2632, 2701–2748, 2801–2832, 2901–2924, 3001–3024, 3101–3132, 3201–3232, 3301–3332, 3401–3432, 3501–3532, 3601–3632, 3701–3732, 3801–3832, 3901–3932, 4001–4032, 4101–4132. Calibration: 1601–1664.

## For an outside reviewer of E301–328

Nobody has checked these studies who did not also make them. This is where I would press.

**Start with five.** They carry most of what is claimed. Each folder's README has the protocol (committed before the held-out run), the command and the results. Times are for four cores.

| Study | Run in its folder | Claim | Weakest spot |
|---|---|---|---|
| E328 | `python run.py out.csv 3401 3432` (166 s) | Places hold their own lessons, and having met A helps with C (0.020) | Two opposite styles, strongly drawn out. With milder styles the leads shrink to 0.002 and 0.006 |
| E327 | `python run.py out.csv 3301 3332` (142 s) | Lessons can be called back by how touches spread | Controls without spreading gained as much from A |
| E323 | `python run.py out.csv 2901 2924 2` (44 s) | It learns how to learn: 0.50 error against 0.80 | Any place could join any other. The path rule is close to an ordinary estimate of what goes with what, and was not compared with one |
| E317 | see its README (about 230 s) | Removing release, choice, language or dreams each hurts | The central test failed. Many parts, each with supplied settings |
| E314 | `python run.py out.csv 2201 2232` (200 s) | Variety or quiet replay frees what is general | Depends on patterns being learned slowly. Replay also invented connections |

**Questions worth asking of each.** Does anything in the score use touches the sheet had not yet felt? Were all settings chosen on pilot seeds (1601–1664)? Would a plain method with the same touches do as well? Which result was built in by the choice of world?

**Known failures, kept.** The central test in E317 and E326. Pilots E308, E318 and E320.

---

# Earlier handoff, after E300

**Last completed study** · E297–300. **Next proposed study** · E301 silent-reset replication. No experiment after E300 has been run here.

Use experiments/297-online/online.py for the current recurrence, diversity.py for the reset and compare.py for paired summaries. Inspect the two-state reset and read-only probe first. The fixed-field stability argument in experiments/293-regulation/README.md has limited scope.

Initial import checks covered Python compilation, a frozen and live numerical replay of seed 1301, paired aggregates and 72 archived reset outcomes. Earlier results are archival. Remaining recovery work includes gaps before E76, E185 and missing intermediate arrays. Do not assign experiment numbers from guesses.

For the next handoff record the branch, commit, question, changed files, exact run command, findings, failed controls, open objections and next concrete test.
