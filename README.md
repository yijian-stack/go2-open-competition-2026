# Go2 Open Competition 2026

A competition-ready repository targeting the **Tencent AI Arena 2026 Embodied AI Track: Legged Robot Locomotion Control with RL**.

This repo is meant to bridge the gap between "I know locomotion RL" and "I know how to ship for a competition."

## Why this competition

As of **April 13, 2026**, the official Tencent AI Arena page shows:

- the 2026 global competition is ongoing
- the legged locomotion track is active
- the track centers on Go2 quadruped locomotion control with reinforcement learning
- the semifinals evaluate success, speed, and stability in simulation
- the finals include real-world deployment on a Unitree Go2

It also states that the legged track registration closed on **March 31, 2026**. If you were not already registered by that date, treat this repo as a competition-grade benchmark starter for the next cycle.

## Eligibility note

The official track details say enrolled students can participate, and graduates from **after 2021** within five years can also form teams. A 2024 graduate fits that rule.

## What this repo provides

- stage-aware score models for mock local evaluation
- a private track-style leaderboard for local ranking
- eligibility and timeline helpers
- an experiment card generator for disciplined submissions
- a technical report template
- innovation notes for a rank-oriented strategy

## Proposed innovation direction

The main innovation theme in this repo is:

**route-aware command shaping + disturbance recovery gating**

Instead of treating locomotion as constant velocity tracking only, the policy stack should:

1. reduce speed before sharp turns or narrow passages
2. bias stance stability when roughness spikes
3. switch to recovery behavior aggressively after disturbance cues

That is a practical competition story because the official scoring emphasizes success count, speed, and stability together.

## Quickstart

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e .[dev]
pytest
python scripts/score_mock_submission.py
python scripts/generate_report_stub.py
python scripts/run_private_leaderboard.py
```

## Repo structure

- `src/go2_open_comp_2026/track.py`: official-track modeling helpers
- `src/go2_open_comp_2026/scoring.py`: mock score functions for local ranking logic
- `src/go2_open_comp_2026/innovation.py`: route-aware heuristics and stability bias
- `src/go2_open_comp_2026/private_benchmark.py`: local track-style benchmark and leaderboard
- `src/go2_open_comp_2026/submission.py`: experiment manifest generator
- `docs/official_notes.md`: time-sensitive official summary
- `docs/strategy.md`: how to attack the track like a serious team
- `templates/technical_report.md`: report starter
- `results/`: generated local leaderboard and report artifacts

## Why this is useful even if registration is closed

Interviewers still like competition-oriented code because it shows deadline awareness, metric awareness, and a bias toward reproducible submission workflows.

## Current artifacts

- `results/private_leaderboard.md`: private ranking report on local benchmark tracks
- `results/private_leaderboard.csv`: sortable score table
- `results/experiment_card.json`: first submission-style manifest

## License

MIT
