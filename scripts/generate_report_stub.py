"""Generate a simple experiment card example."""

from __future__ import annotations

from pprint import pprint

from go2_open_comp_2026 import build_experiment_card


def main() -> None:
    card = build_experiment_card(
        team_name="yijian-stack",
        checkpoint_name="go2_route_aware_v1",
        simulator="Isaac Lab",
        innovation="route-aware command shaping with recovery gating",
        notes="First public baseline for competition-style evaluation.",
    )
    pprint(card)


if __name__ == "__main__":
    main()

