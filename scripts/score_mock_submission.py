"""Score a mock competition entry locally."""

from __future__ import annotations

from go2_open_comp_2026 import finals_score, semifinals_score


def main() -> None:
    semi = semifinals_score(success_rate=0.86, average_time=29.0, stability=0.83)
    final = finals_score(
        online_score=semi,
        real_track_score=0.79,
        technical_report_score=0.91,
    )
    print(f"Mock semifinals score: {semi:.3f}")
    print(f"Mock finals score: {final:.3f}")


if __name__ == "__main__":
    main()

