import pytest

from careiq.pipeline.run import dual_pairs, run
from careiq.report import build
from careiq.validation.quality import run_checks


def check(checks, words):
    return next(c for c in checks if words in c.name)


@pytest.fixture
def checked(dual):
    def go(locations, ratings, pairs=()):
        result = run(locations, ratings)
        return result, run_checks(result, locations, ratings, dual(*pairs))

    return go


def test_missing_bed_number_stays_missing(locations, ratings, checked):
    result, checks = checked(locations({"bed_count": ""}), ratings())
    assert result.homes[0].location.bed_count is None
    assert not check(checks, "no bed number").passed


def test_missing_coordinates_stay_missing(locations, ratings, checked):
    result, checks = checked(locations({"latitude": "", "longitude": ""}), ratings())
    assert result.homes[0].location.latitude is None
    assert not check(checks, "no coordinates").passed


def test_unknown_rating_value_stops_publication(locations, ratings, checked):
    result, checks = checked(locations({"overall_rating": "Splendid"}), ratings())
    assert not result.homes and "unknown rating value" in result.rejections[0].reason
    assert not check(checks, "was rejected").passed


def test_unknown_rating_value_elsewhere_in_england_also_stops_publication(
    locations, ratings, checked
):
    table = locations({}, {"local_authority": "Kent", "overall_rating": "Splendid"})
    assert not check(checked(table, ratings())[1], "is a known one").passed


def test_bad_record_elsewhere_in_england_does_not_stop_publication(locations, ratings, checked):
    table = locations({}, {"local_authority": "Kent", "latitude": "999"})
    result, checks = checked(table, ratings())
    assert len(result.rejections) == 1 and all(c.passed for c in checks if c.blocking)


def test_repeated_location_id_stops_publication(locations, ratings, checked):
    table = locations({"cqc_location_id": "TEST-1"}, {"cqc_location_id": "TEST-1"})
    assert not check(checked(table, ratings())[1], "appears twice").passed


def test_files_that_disagree_on_a_rating_stop_publication(locations, ratings, checked):
    table = ratings(("TEST-0001", "Overall", "Overall", "Inadequate"))
    assert not check(checked(locations({}), table)[1], "same overall rating").passed


def test_every_row_is_accounted_for(locations, ratings, checked):
    table = locations(
        {},
        {"care_home_flag": "N"},
        {"care_home_flag": ""},
        {"local_authority": "Kent"},
        {"local_authority": ""},
        {"name": ""},
    )
    assert check(checked(table, ratings())[1], "accounted for").detail == "6 of 6"


def test_dual_registration_is_flagged_and_both_records_are_kept(locations, ratings, dual, checked):
    table = locations(
        {"dual_registration": "Dual Registration", "is_dual_primary": "Y"},
        {"dual_registration": "Dual Registration", "is_dual_primary": "N"},
    )
    result, checks = checked(table, ratings(), [("TEST-0001", "TEST-0002")])
    assert [h.is_second_registration for h in result.homes] == [False, True]
    assert check(checks, "matching partner").passed
    pairs = dual_pairs(result.homes, dual(("TEST-0001", "TEST-0002")))
    report = build(result, checks, {}, pairs)
    assert "| Each dual-registered home once | 1 | 20 |" in report
    assert "| Same number of beds | 1 |" in report


def test_dual_registration_with_no_partner_stops_publication(locations, ratings, checked):
    table = locations({"dual_registration": "Dual Registration", "is_dual_primary": "Y"})
    assert not check(checked(table, ratings())[1], "matching partner").passed


def test_same_data_twice_gives_the_same_result(locations, ratings):
    table = locations({}, {"local_authority": "Walsall"})
    assert run(table, ratings()) == run(table, ratings())
