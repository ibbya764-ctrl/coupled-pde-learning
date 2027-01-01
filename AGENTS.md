# Shared working agreement for Codex and Claude

Read README.md, VISION.md, EVIDENCE.md, ROADMAP.md and HANDOFF.md. Inspect the current branch and outstanding work before editing. Treat historical folders as evidence. Copy the closest baseline for new work and retain failed conditions.

1. Coordinate with one issue per question. Record who owns implementation and who independently checks it. Use separate codex/ or claude/ branches and one pull request per experiment. Check open branches before reserving IDs.
2. Write the prediction, supplied mechanisms, controls, metrics, seed split and stopping rule first. Keep calibration separate from held-out evaluation. Count independent worlds rather than correlated sites.
3. Run python check.py at the root. Run each study from its own folder. Never import similarly named modules across snapshots without explicit tests. Keep large generated intermediates in runs/.
4. Record the command, parent commit, dependency versions, timing, seeds, raw per-seed scores, numerical checks and failures. Include comparisons with simpler methods and matched activity budgets. Preserve the source of every plotted quantity.
5. Before merging, the reviewer should rerun a condition, audit target leakage and challenge the strongest claim. State which behaviours were programmed, which emerged and what remains uncertain. Update HISTORY.md, EVIDENCE.md and HANDOFF.md with links.

No agent runs automatically. A model needs repository access in its own session. Do not commit credentials, private chat exports or personal files.
