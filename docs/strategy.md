# Competition Strategy

## Ranking philosophy

The official rules emphasize success, speed, and stability. That means:

- a reckless fast policy that falls is weak
- an ultra-safe slow policy is also weak
- the best strategy is stage-aware aggression

## Recommended training stack

1. Train a conservative base gait first.
2. Add path-aware command scaling.
3. Add disturbance recovery triggers.
4. Stress test on roughness, turn sharpness, and sensor noise.
5. Track finish rate before chasing raw speed.

## Suggested ablations

- base gait vs route-aware gait
- no recovery gating vs recovery gating
- no delay randomization vs delay randomization

## Submission discipline

- freeze seed and checkpoint names
- log every experiment in a manifest
- track failure modes with short notes

