from go2_open_comp_2026.private_benchmark import generate_leaderboard


def test_route_aware_recovery_wins_private_leaderboard() -> None:
    rows = generate_leaderboard()
    assert rows[0].policy_name == "route_aware_recovery"
