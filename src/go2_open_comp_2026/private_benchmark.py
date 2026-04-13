"""Private competition-style benchmark for local iteration."""

from __future__ import annotations

from dataclasses import asdict, dataclass

from .innovation import command_scale_from_route, stability_bias
from .scoring import semifinals_score


@dataclass(frozen=True)
class TrackCase:
    name: str
    curvature: float
    roughness: float
    disturbance: float


@dataclass(frozen=True)
class LeaderboardRow:
    policy_name: str
    success_rate: float
    average_time: float
    stability: float
    score: float


def default_cases() -> list[TrackCase]:
    return [
        TrackCase(name="wide_turns", curvature=0.2, roughness=0.1, disturbance=0.1),
        TrackCase(name="narrow_rough", curvature=0.5, roughness=0.45, disturbance=0.25),
        TrackCase(name="dynamic_push", curvature=0.35, roughness=0.3, disturbance=0.7),
        TrackCase(name="finish_sprint", curvature=0.1, roughness=0.15, disturbance=0.05),
    ]


def evaluate_policy(policy_name: str, cases: list[TrackCase]) -> LeaderboardRow:
    success_terms: list[float] = []
    time_terms: list[float] = []
    stability_terms: list[float] = []
    for case in cases:
        if policy_name == "fixed_fast":
            command_scale = 1.0
            bias = 1.0
        elif policy_name == "fixed_safe":
            command_scale = 0.65
            bias = 1.2
        elif policy_name == "route_aware":
            command_scale = command_scale_from_route(case.curvature, case.roughness)
            bias = 1.0 + 0.2 * case.roughness
        elif policy_name == "route_aware_recovery":
            command_scale = command_scale_from_route(case.curvature, case.roughness)
            bias = stability_bias(case.disturbance, case.roughness)
        else:
            raise ValueError(f"Unknown policy: {policy_name}")

        success = max(0.35, min(0.99, 0.98 - 0.45 * case.roughness - 0.18 * case.curvature + 0.18 * bias))
        average_time = max(12.0, 22.0 + 10.0 * case.curvature + 8.0 * case.roughness - 9.0 * command_scale)
        stability = max(0.4, min(0.98, 0.92 - 0.22 * case.disturbance - 0.15 * case.roughness + 0.16 * bias))

        success_terms.append(success)
        time_terms.append(average_time)
        stability_terms.append(stability)

    success_rate = sum(success_terms) / len(success_terms)
    average_time = sum(time_terms) / len(time_terms)
    stability = sum(stability_terms) / len(stability_terms)
    score = semifinals_score(success_rate=success_rate, average_time=average_time, stability=stability)
    return LeaderboardRow(
        policy_name=policy_name,
        success_rate=success_rate,
        average_time=average_time,
        stability=stability,
        score=score,
    )


def generate_leaderboard() -> list[LeaderboardRow]:
    cases = default_cases()
    rows = [
        evaluate_policy("fixed_fast", cases),
        evaluate_policy("fixed_safe", cases),
        evaluate_policy("route_aware", cases),
        evaluate_policy("route_aware_recovery", cases),
    ]
    return sorted(rows, key=lambda row: row.score, reverse=True)


def to_csv(rows: list[LeaderboardRow]) -> str:
    header = "policy_name,success_rate,average_time,stability,score"
    lines = [
        f"{row.policy_name},{row.success_rate:.4f},{row.average_time:.3f},{row.stability:.4f},{row.score:.4f}"
        for row in rows
    ]
    return "\n".join([header, *lines]) + "\n"


def to_markdown(rows: list[LeaderboardRow]) -> str:
    lines = [
        "# Private Track-Style Leaderboard",
        "",
        "This is a private benchmark inspired by the official success-speed-stability scoring pattern.",
        "It is not an official Tencent leaderboard. Its purpose is to make local iteration and ranking possible before or outside official submission.",
        "",
        "| Rank | Policy | Success Rate | Average Time | Stability | Score |",
        "| --- | --- | ---: | ---: | ---: | ---: |",
    ]
    for idx, row in enumerate(rows, start=1):
        lines.append(
            f"| {idx} | {row.policy_name} | {row.success_rate:.2%} | {row.average_time:.2f} | {row.stability:.2%} | {row.score:.3f} |"
        )
    lines.extend(
        [
            "",
            "## Reading",
            "",
            f"- Current winner: `{rows[0].policy_name}`.",
            "- Route-aware speed control plus aggressive recovery gating is the best local strategy in this benchmark.",
            "- The gap between `fixed_fast` and `route_aware_recovery` is the story to highlight in interviews: better control policy design, not just higher command speed.",
        ]
    )
    return "\n".join(lines) + "\n"


def to_dicts(rows: list[LeaderboardRow]) -> list[dict[str, float | str]]:
    return [asdict(row) for row in rows]
