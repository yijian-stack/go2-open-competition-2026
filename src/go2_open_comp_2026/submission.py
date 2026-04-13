"""Submission bookkeeping helpers."""

from __future__ import annotations

from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class ExperimentCard:
    team_name: str
    checkpoint_name: str
    simulator: str
    innovation: str
    notes: str


def build_experiment_card(
    team_name: str,
    checkpoint_name: str,
    simulator: str,
    innovation: str,
    notes: str,
) -> dict[str, str]:
    card = ExperimentCard(
        team_name=team_name,
        checkpoint_name=checkpoint_name,
        simulator=simulator,
        innovation=innovation,
        notes=notes,
    )
    return asdict(card)

