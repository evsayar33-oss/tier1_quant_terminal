from datetime import date
from fomc_schedule import FOMC_DATES


def test_revised_2027_policy_decisions_and_next_year():
    assert [d for d in FOMC_DATES if d.startswith('2027-')] == [
        '2027-01-27', '2027-03-17', '2027-04-28', '2027-06-09',
        '2027-07-28', '2027-09-15', '2027-11-17',
    ]
    assert '2027-10-27' not in FOMC_DATES
    assert '2027-12-08' not in FOMC_DATES
    assert FOMC_DATES[-1] == '2028-01-26'


def test_order_uniqueness_and_past_preserved():
    parsed = [date.fromisoformat(d) for d in FOMC_DATES]
    assert parsed == sorted(set(parsed))
    assert len([d for d in FOMC_DATES if d.startswith('2025-')]) == 8
    assert len([d for d in FOMC_DATES if d.startswith('2026-')]) == 8
    assert '2026-12-09' in FOMC_DATES
