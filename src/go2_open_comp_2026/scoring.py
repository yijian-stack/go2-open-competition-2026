"""Mock local score models aligned with official evaluation themes."""

from __future__ import annotations


def semifinals_score(success_rate: float, average_time: float, stability: float) -> float:
    time_score = max(0.0, 1.0 - average_time / 60.0)
    return 0.45 * success_rate + 0.3 * time_score + 0.25 * stability


def finals_score(online_score: float, real_track_score: float, technical_report_score: float) -> float:
    return 0.2 * online_score + 0.7 * real_track_score + 0.1 * technical_report_score

