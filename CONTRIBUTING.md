# Contributing to PropertyRL

A useful first contribution is to reproduce a game on a new platform, explain a confusing rule in English, or turn a failing sequence of decisions into a small regression test.

## Reproduce an issue

Run `python examples/replay.py all` from the checkout. For a mismatch, include the game name, expected and actual hashes, OS, Python version and commit. For training issues, include the seed, ruleset, worker count, rollout size and the smallest command that reproduces the problem. Remove credentials and local paths from shared logs.

## Change and test

1. Fork the repository, create a focused branch and follow the [development installation](README.md#install-the-training-tools).
2. Add a regression test for behavior changes. For rule changes, cite the matching entry in [RULESPEC](docs/RULESPEC.md). Explain any change to archived hashes before updating fixtures.
3. Keep the engine independent of third-party packages. Document changes to action masks, observations and replay compatibility.
4. Run the relevant checks from the repository root.

```sh
ruff check .
ruff format --check .
mypy src/propertyrl/engine src/propertyrl/env
pytest tests/determinism/test_archived_replays.py
pytest -n auto -m "not slow"
```

For changes to training or evaluation, also run `pytest tests/smoke`. Use development seeds for tuning and keep held-out TEST seeds reserved for final evaluation.

## Open a pull request

Describe the problem, your change, the checks you ran and any remaining uncertainty. For performance claims, include the baseline, hardware, step budget and seeds. Keep checkpoints and generated reports local. English and German examples are welcome.
