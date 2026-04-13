from go2_open_comp_2026.scoring import finals_score, semifinals_score


def test_semifinals_score_prefers_better_time_when_other_terms_equal() -> None:
    faster = semifinals_score(success_rate=0.8, average_time=20.0, stability=0.8)
    slower = semifinals_score(success_rate=0.8, average_time=40.0, stability=0.8)
    assert faster > slower


def test_finals_score_uses_weighted_average() -> None:
    score = finals_score(online_score=0.8, real_track_score=0.9, technical_report_score=1.0)
    assert abs(score - 0.89) < 1e-8

