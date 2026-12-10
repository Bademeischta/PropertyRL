# Why CPU count mattered for training

A training run on a 16-core machine missed the target that a smaller diagnostic run had reached. The original implementation collected 256 transitions per parallel environment before updating the PPO policy. With 16 environments that meant 4,096 transitions per update. With two it meant 512. The larger run updated its policy eight times less often for the same number of transitions.

## Diagnostic comparison

![Two rollout sizes at the same training budget](rollouts.svg)

Both configurations used training seed 1, discount factor 0.99 and 500,000 training steps. Against `roi_markov_v1`, the reported SELECT scores were 31.2% with 16 environments and 50.7% with two. Parallelism changed too, so this comparison alone cannot isolate its effect.

## Fixed rollout size

The trainer now splits 512 transitions across workers. The following checkpoints used a discount factor of 0.999. Selection used `strong_a_v1`. Each reported matchup covers 400 SELECT games.

![Scores and Wilson intervals for the selected checkpoints](selection.svg)

| Environments × steps | Training steps | ROI baseline | Reported Wilson interval | Random legal |
|---|---:|---:|---:|---:|
| 16 × 32 | 1,000,000 | 62.3% | 57.4–66.9% | 100% |
| 4 × 128 | 500,000 | 56.9% | 52.0–61.6% | 100% |

At 500,000 steps the 16-environment run scored 41.4% against the ROI baseline. Comparing only the selected checkpoints would hide that difference in training budget.

These are development results from one training seed. The intervals describe game outcomes at a checkpoint and cannot measure variability across independent training runs. The held-out TEST evaluation is a separate experiment.

## Check the evidence

The figures transcribe [decision A-146](ASSUMPTIONS.md) and the [build report](BUILD_REPORT.md). The repository includes archived games for verifying the simulator. Repeating the training experiment requires new runs or the original run artifacts. Follow the [training guide](TRAINING_GUIDE.md) and record the commit, seeds, environment count, rollout size, discount factor and checkpoint. Keep TEST separate during tuning.
