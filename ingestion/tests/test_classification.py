import pytest

from careiq.pipeline.run import run


def only(result):
    assert len(result.homes) == 1
    return result.homes[0]


def test_registered_care_home_in_a_borough_is_eligible(locations, ratings):
    assert only(run(locations({}), ratings())).location.local_authority == "Dudley"


def test_homecare_agency_is_excluded_with_a_reason(locations, ratings):
    result = run(locations({"care_home_flag": "N"}), ratings())
    assert not result.homes and result.excluded == {"not_care_home": 1}


def test_blank_care_home_field_is_not_guessed(locations, ratings):
    result = run(locations({"care_home_flag": ""}), ratings())
    assert not result.homes and result.excluded == {"care_home_flag_missing": 1}


def test_home_outside_the_area_is_counted_but_not_kept(locations, ratings):
    result = run(locations({"local_authority": "Staffordshire"}), ratings())
    assert not result.homes and result.rows_outside_area == 1


def test_home_with_no_local_authority_is_listed_not_placed(locations, ratings):
    result = run(locations({"local_authority": "", "city": "Dudley"}), ratings())
    assert not result.homes and result.care_homes_area_unknown == ["TEST-0001"]


def test_postal_town_never_decides_the_borough(locations, ratings):
    result = run(locations({"city": "Birmingham", "local_authority": "Solihull"}), ratings())
    assert only(result).location.local_authority == "Solihull"


@pytest.mark.parametrize(
    ("nursing", "residential", "group"),
    [("Y", "Y", "Both"), ("Y", "", "Nursing"), ("", "Y", "Residential"), ("", "", "Needs review")],
)
def test_service_group(locations, ratings, nursing, residential, group):
    table = locations({"has_nursing": nursing, "has_residential": residential})
    assert only(run(table, ratings())).service_group == group


@pytest.mark.parametrize("value", ["Outstanding", "Good", "Requires improvement", "Inadequate"])
def test_overall_rating_is_shown_as_published(locations, ratings, value):
    assert only(run(locations({"overall_rating": value}), ratings())).rating_state == value


def test_home_rated_by_service(locations, ratings):
    table = ratings(
        ("TEST-0001", "Overall", "Overall", "Not Rated"),
        ("TEST-0001", "Care Homes", "Overall", "Good"),
    )
    home = only(run(locations({"overall_rating": "Not Rated"}), table))
    assert home.rating_state == "Rated by service" and len(home.ratings) == 2


@pytest.mark.parametrize("value", ["", "Not Rated", "Insufficient evidence to rate"])
def test_home_with_no_rating_at_all(locations, ratings, value):
    home = only(run(locations({"overall_rating": value}), ratings()))
    assert home.rating_state == "No published rating"


def test_a_question_rating_alone_does_not_count_as_rated_by_service(locations, ratings):
    table = ratings(("TEST-0001", "Care Homes", "Safe", "Good"))
    home = only(run(locations({"overall_rating": "Not Rated"}), table))
    assert home.rating_state == "No published rating"
