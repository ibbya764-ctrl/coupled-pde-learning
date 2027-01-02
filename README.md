# Coupled PDE Learning

Can a medium learn how to represent, predict and transform its own experience through local interactions? This repository collects numerical experiments on that question. The most recent system couples wave propagation to slowly changing local representations on a periodic grid.

**Start here** · [Research vision](VISION.md) · [60 archived studies](HISTORY.md) · [Results and caveats](EVIDENCE.md) · [Next experiments](ROADMAP.md) · [Working together](AGENTS.md)

**Recent work.** E301 to E331 look at a medium that is active on its own. They are summarised in [EVIDENCE.md](EVIDENCE.md), and the latest proposals are at the top of [ROADMAP.md](ROADMAP.md). None has been independently reviewed.

## Archived baseline · E297–300

In twelve twisted fields, continuous local learning reduced average error on the travelling wave after a gain disturbance from 80.04% to 69.45%. A fresh pulse on the adapted fields scored 37.28% versus 45.70% on frozen fields. Both errors remain substantial. Clearing both wave states left the wave silent even with a surviving memory trace.

![The travelling wave and fresh test waves respond differently to changes in the medium](experiments/297-online/ongoing_activity.png)

The right panel evaluates independent probes on frozen copies. The random-probe arm receives extra stimulation during learning. Its advantage shrinks or reverses with tighter activity controls. Read the [experiment protocol](experiments/297-online/README.md) before comparing methods.

## Run the current baseline

Use Python 3.11 or 3.12 in a clean environment. From the repository root run

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python check.py
```

The check replays the frozen and live conditions for seed 1301, verifies summary values across twelve seeds and checks the 72 silent resets. It needs only NumPy. For a full replication, run in a copy so tracked measurements stay untouched.

```sh
mkdir -p runs
work=$(mktemp -d runs/online.XXXXXX)
cp -R experiments/297-online/. "$work/"
cd "$work"
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg
python test.py && python diversity.py && python report.py && python compare.py && python plot.py
```

The archive includes recovered source, experiment notes, CSV tables and selected summaries. The latest folder includes the saved site matrices needed for replay. Large intermediate arrays, most plots and compiled libraries from older runs are omitted. Some historical studies require GCC or regeneration of earlier outputs. The experiments are independent snapshots with different assumptions and local module names. Run each from its own directory.

## Research status

The results concern synthetic data and discrete simulations. They do not establish a biological brain model, general mathematical reasoning or an autonomous intelligence. No open-source licence has been selected.
