"""Generate local leaderboard artifacts for the competition-style benchmark."""

from __future__ import annotations

import json
from pathlib import Path

from go2_open_comp_2026 import build_experiment_card, generate_leaderboard
from go2_open_comp_2026.private_benchmark import to_csv, to_dicts, to_markdown


def main() -> None:
    rows = generate_leaderboard()
    results_dir = Path("results")
    results_dir.mkdir(parents=True, exist_ok=True)
    csv_path = results_dir / "private_leaderboard.csv"
    md_path = results_dir / "private_leaderboard.md"
    card_path = results_dir / "experiment_card.json"

    csv_path.write_text(to_csv(rows), encoding="utf-8")
    md_path.write_text(to_markdown(rows), encoding="utf-8")
    card = build_experiment_card(
        team_name="yijian-stack",
        checkpoint_name="route_aware_recovery_v1",
        simulator="private_track_benchmark",
        innovation="route-aware command scaling plus disturbance-recovery gating",
        notes="Private leaderboard winner on local competition-style benchmark.",
    )
    card_path.write_text(json.dumps(card, indent=2), encoding="utf-8")

    print(to_markdown(rows))
    print(json.dumps(to_dicts(rows), indent=2))
    print(f"Saved {csv_path}")
    print(f"Saved {md_path}")
    print(f"Saved {card_path}")


if __name__ == "__main__":
    main()

