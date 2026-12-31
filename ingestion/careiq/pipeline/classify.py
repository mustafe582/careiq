"""Applies the approved rules: eligibility, rating state and service group."""

from collections.abc import Iterable

from ..config import BOROUGHS, RATINGS
from ..validation.models import Location, ServiceRating

RATED_BY_SERVICE = "Rated by service"
NO_PUBLISHED_RATING = "No published rating"


def area(location: Location) -> str:
    """Return inside, outside or unknown. The postal town is never used."""
    if location.local_authority is None:
        return "unknown"
    return "inside" if location.local_authority in BOROUGHS else "outside"


def eligibility(location: Location) -> str:
    """Return the eligibility reason for a location inside the seven boroughs.

    Every row in this file is currently registered, so the registration test has
    already been passed. See docs/PRD.md section 4.2.
    """
    if location.care_home_flag is None:
        return "care_home_flag_missing"
    return "eligible" if location.care_home_flag else "not_care_home"


def rating_state(location: Location, ratings: Iterable[ServiceRating]) -> str:
    """Return exactly one of the six rating states."""
    if location.overall_rating in RATINGS:
        return location.overall_rating
    if any(
        r.scope == "service" and r.question == "overall" and r.rating_value in RATINGS
        for r in ratings
    ):
        return RATED_BY_SERVICE
    return NO_PUBLISHED_RATING


def service_group(location: Location) -> str:
    match bool(location.has_nursing), bool(location.has_residential):
        case True, True:
            return "Both"
        case True, False:
            return "Nursing"
        case False, True:
            return "Residential"
        case _:
            return "Needs review"
