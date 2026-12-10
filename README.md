# PropertyRL

Train and compare reinforcement learning agents in a property trading game with auctions, negotiation and bankruptcy. Run experiments on a CPU, inspect individual decisions and replay a game to check its final state.

**Python 3.11–3.13** · [MIT](LICENSE) · [Results](docs/RESULTS.md) · [Contributing](CONTRIBUTING.md) · [Deutsch](README.de.md)

## Replay a game without installing dependencies

Download and extract the source, or clone it with Git.

```sh
git clone https://github.com/Bademeischta/PropertyRL.git
cd PropertyRL
```

From the repository root, run

```sh
python examples/replay.py
```

The [demo](examples/replay.py) feeds 769 recorded decisions through the engine and checks the resulting state against the archived hash. Expected output

```text
official_2p | 769 decisions | final state verified
8fa9fa7f08cd6a50417873ad3ffafe61433ea0796fc640cfd3c2e9b2936f40d9
```

Run `python examples/replay.py all` to verify all six games, including a scarcity auction and an eight-player game. Use `python3` on Unix or `py -3.12` on Windows if needed.

## What can you study?

How much does an agent learn from its reward function? Does it still perform well when it must negotiate trades? PropertyRL lets you vary those choices while keeping the rules, opponents and evaluation protocol fixed.

| Component | What you can do |
|---|---|
| Simulator | Choose among four rulesets, clone states and replay decisions using only the standard library. |
| Baselines | Compare five built-in policies, from random legal moves to rules that estimate returns. Delegate trading, auctions or debt decisions. |
| Environments | Use Gymnasium or PettingZoo with legal action masks and variable time between decisions. |
| Training | Compare four reward designs, train masked PPO, run curriculum training and self-play, or share a policy across four seats. |
| Evaluation | Rotate seats, separate selection and test seeds, and report uncertainty with Wilson intervals and seed-level bootstrap estimates. |

## A result from development

Increasing the number of parallel environments used to change how often PPO updated its policy. The trainer now collects 512 transitions per update across workers. The two selected checkpoints below used different training budgets.

![Selection scores of 62.3% after one million steps and 56.9% after half a million steps](docs/selection.svg)

These scores come from one training seed on the selection split. See the [experiment notes and limitations](docs/RESULTS.md) for the comparison at equal training budgets. The [historical build report](docs/BUILD_REPORT.md) records 425 passing tests and 98.4% engine line coverage.

## Install the training tools

Use an editable install from the repository root so the CLI can access the versioned configurations. The CI workflow covers Linux and Windows. Some CLI output and the detailed research notes are in German.

### Linux and macOS

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
# On macOS use python -m pip install torch instead of the next line.
python -m pip install torch --index-url https://download.pytorch.org/whl/cpu
python -m pip install -e ".[dev]"
```

### Windows PowerShell

```powershell
py -3.12 -m venv .venv
$env:PATH = "$PWD\.venv\Scripts;$env:PATH"
$env:PYTHONUTF8 = "1"
python -m pip install --upgrade pip
python -m pip install torch --index-url https://download.pytorch.org/whl/cpu
python -m pip install -e ".[dev]"
```

For the pinned Linux x86-64 Python 3.12 environment, start in a fresh virtual environment, install `requirements-lock.txt` with pip and run `python -m pip install -e . --no-deps`. That lock includes CUDA runtime packages. Optional extras include `wandb` and, on Unix, `mutmut`.

### Play and inspect a new game

```sh
propertyrl play --seed 1
propertyrl replay --log artifacts/logs/play_OFFICIAL_US_CLASSIC_2008_2p_seed1.jsonl
propertyrl gates
propertyrl doctor
```

For a small end-to-end trial, set `PROPERTYRL_HOME` to a separate directory and run `propertyrl pipeline --smoke-all`. Use `export PROPERTYRL_HOME="$HOME/prl_smoke"` in Bash or `$env:PROPERTYRL_HOME="$HOME/prl_smoke"` in PowerShell. Start a fresh shell and reactivate the environment before running real experiments.

### Use the engine from Python

```python
from propertyrl.agents import make_policy, respond
from propertyrl.engine import AgentRng, Engine, EngineOptions
from propertyrl.infra import load_setup

rules, board, decks = load_setup("OFFICIAL_US_CLASSIC_2008", 2)
engine = Engine.new(rules, board, decks, 2, 1, EngineOptions())
seats = [make_policy("strong_a_v1"), make_policy("strong_b_v1")]
rngs = [AgentRng(1, 0), AgentRng(1, 1)]
while not engine.is_over() and engine.state.round_index < 300:
    d = engine.pending()
    engine.apply(respond(seats[d.seat], engine, rngs[d.seat]))
print("Winner:", engine.result().winner)
```

## Run a study

Start with the [training guide](docs/TRAINING_GUIDE.md) and [benchmark protocol](docs/BENCHMARK_PROTOCOL.md). Estimate runtime with `propertyrl plan --experiments all`. The table summarizes the sequence. Check prerequisites and replace placeholders before running commands. In PowerShell, set environment variables separately.

| Stage | Commands | Purpose |
|---|---|---|
| G0 | `propertyrl gates --confirm-v-points` (after checking V1–V6 in `docs/RULESPEC.md`) | Verify the rules and inputs |
| G1 | `pytest -n auto --cov=propertyrl --cov-branch`, `propertyrl fuzz --total-decisions 10000000 --rare-events`, `propertyrl markov-check --moves 10000000 --tolerance-pp 0.05` | Check engine invariants and transition frequencies |
| G2 | `PROPERTYRL_MASK_STEPS=1000000 pytest tests/env/test_masks_leak.py --junitxml=artifacts/test-reports/junit_env.xml`, `propertyrl benchmark` | Test action masks and measure throughput |
| G3 | `propertyrl round-robin`, `propertyrl calibrate-horizon`, `propertyrl power --freeze 2p=1200,4p=250` | Freeze the baseline, horizon and test size |
| G4 | `propertyrl sweep-gamma`, `propertyrl train --experiment mcr_official_2p --seed 1`, `propertyrl evaluate --agent experiment:mcr_official_2p:1 --split select --experiment mcr_official_2p` | Select the first checkpoint |
| G5 | `propertyrl pipeline --experiment mcr_official_2p` | Evaluate on held-out games |
| P1 | `propertyrl pipeline --experiment <ablation>` für alle Ablationen | Compare rewards and action spaces |
| G6 | `propertyrl pipeline --experiment selfplay_official_2p` | Evaluate self-play |
| G7 | `propertyrl pipeline --experiment fourp_official` (Fallback `fourp_single_seat_fallback`) | Evaluate four-player policies |
| G8 | `propertyrl repro --run runs/<mcr_s1_run>`, then `propertyrl report --experiment mcr_official_2p` | Replay evaluations and generate the report |

## Reproducibility and repository layout

- [Configurations](configs/) define boards, decks, policies, experiments and seed pools. Training, selection, testing and smoke checks use separate seeds. A ledger tracks test evaluations.
- [Source](src/propertyrl/) contains the simulator, agents, environments, training and evaluation. See the [API](docs/API.md) and [architecture](docs/ARCHITECTURE.md).
- [Tests](tests/) include archived games, property checks and integration tests. [Tools](tools/) generate parts of the specifications.
- Each local run records its revision, configuration, schema versions, seed checksums, dependencies and hardware in `runs/<id>/run.json`. With the saved artifacts, `propertyrl repro --run runs/<id>` replays evaluations and regenerates the report.
- Set `PROPERTYRL_HOME` to relocate `artifacts/`, `runs/` and `reports/`. Keep generated data out of commits.

## License and project status

[MIT license](LICENSE). See the [changelog](CHANGELOG.md) and [release preparation notes](docs/RELEASE.md).

<!-- legal-start -->
PropertyRL is an independent research project. It has no affiliation with or endorsement from Hasbro. It models game mechanics with neutral names. The project calls for specialist review before a public release. See [sources and licensing notes](docs/LEGAL.md).
<!-- legal-end -->
