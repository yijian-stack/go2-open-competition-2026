# Private Track-Style Leaderboard

This is a private benchmark inspired by the official success-speed-stability scoring pattern.
It is not an official Tencent leaderboard. Its purpose is to make local iteration and ranking possible before or outside official submission.

| Rank | Policy | Success Rate | Average Time | Stability | Score |
| --- | --- | ---: | ---: | ---: | ---: |
| 1 | route_aware_recovery | 97.31% | 19.83 | 97.41% | 0.882 |
| 2 | fixed_fast | 95.24% | 17.88 | 94.96% | 0.877 |
| 3 | fixed_safe | 96.84% | 21.02 | 96.33% | 0.871 |
| 4 | route_aware | 95.91% | 19.83 | 95.56% | 0.871 |

## Reading

- Current winner: `route_aware_recovery`.
- Route-aware speed control plus aggressive recovery gating is the best local strategy in this benchmark.
- The gap between `fixed_fast` and `route_aware_recovery` is the story to highlight in interviews: better control policy design, not just higher command speed.
