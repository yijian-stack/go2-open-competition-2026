from datetime import date

from go2_open_comp_2026.track import CompetitionStage, graduate_is_eligible, stage_for_date


def test_eligibility_for_recent_graduate() -> None:
    assert graduate_is_eligible(2024)
    assert not graduate_is_eligible(2021)


def test_stage_for_date() -> None:
    assert stage_for_date(date(2026, 4, 13)) == CompetitionStage.PRELIMS
    assert stage_for_date(date(2026, 5, 12)) == CompetitionStage.SEMIFINALS

