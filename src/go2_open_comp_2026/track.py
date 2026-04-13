"""Time-aware helpers for the Tencent AI Arena 2026 track."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from enum import Enum


class CompetitionStage(str, Enum):
    PRELIMS = "preliminaries"
    SEMIFINALS = "semi_finals"
    FINALS = "finals"


@dataclass(frozen=True)
class TrackTimeline:
    registration_close: date = date(2026, 3, 31)
    competition_start: date = date(2026, 4, 1)
    competition_end: date = date(2026, 8, 31)


def graduate_is_eligible(graduation_year: int, current_year: int = 2026) -> bool:
    if graduation_year <= 2021:
        return False
    return (current_year - graduation_year) <= 5


def stage_for_date(current_date: date, timeline: TrackTimeline | None = None) -> CompetitionStage | None:
    timeline = timeline or TrackTimeline()
    if current_date < timeline.competition_start:
        return None
    if current_date <= date(2026, 4, 30):
        return CompetitionStage.PRELIMS
    if current_date <= date(2026, 6, 30):
        return CompetitionStage.SEMIFINALS
    if current_date <= timeline.competition_end:
        return CompetitionStage.FINALS
    return None

