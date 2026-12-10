# PropertyRL v0.1.1 release draft

Proposed source release. The current package version remains 0.1.0 until the release checks are complete.

## Release notes

- Try the simulator with six bundled games using Python alone. The demo checks the final state against an archived hash.
- Follow the English quick start, compare the [development results](RESULTS.md) and use the new contribution guide.
- PPO uses a fixed rollout size across worker counts. Recompute older discount sweeps if their rollout metadata is missing or incompatible.
- Inspect interrupted experiments with `propertyrl doctor`. See the [changelog](../CHANGELOG.md) for recovery behavior.

Install from a complete checkout. The training workflow uses repository configurations. The replay demo works offline. Training checkpoints and final held-out scores are outside this draft.

## Before tagging

- [ ] Record the G5 outcome and review the release decision under A-07 in [ASSUMPTIONS](ASSUMPTIONS.md).
- [ ] Complete the review described in [LEGAL](LEGAL.md), including third-party notices. Run `propertyrl license-check`.
- [ ] Align the package and runtime versions with the tag and date the changelog.
- [ ] Verify a clean checkout on Linux and Windows. Run the CI matrix, coverage checks, smoke pipeline and `python examples/replay.py all`.
- [ ] Verify the extracted source archive includes configs and fixtures. Record the tested commit, commands, results and archive checksum before publishing.
