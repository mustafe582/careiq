"""Checks that decide whether an import can be trusted.

Blocking checks stop publication. The rest are listed for a person to review.
"""

from collections import Counter
from dataclasses import dataclass

import pandas as pd

from ..config import BOROUGHS, NOT_A_RATING, RATINGS
from ..pipeline.classify import NO_PUBLISHED_RATING, RATED_BY_SERVICE
from ..pipeline.run import Result, dual_pairs

STATES = (*RATINGS, RATED_BY_SERVICE, NO_PUBLISHED_RATING)


@dataclass(frozen=True)
class Check:
    name: str
    passed: bool
    detail: str
    blocking: bool = True


def _overall_in_ratings_file(home) -> str | None:
    values = [
        r.rating_value for r in home.ratings if r.scope == "overall" and r.question == "overall"
    ]
    return values[0] if len(values) == 1 else None


def run_checks(
    result: Result, locations: pd.DataFrame, ratings: pd.DataFrame, dual: pd.DataFrame
) -> list[Check]:
    homes = result.homes
    ids = locations["cqc_location_id"]
    accounted = (
        len(homes)
        + sum(result.excluded.values())
        + sum(r.source == "filters" for r in result.rejections)
        + result.rows_outside_area
        + result.rows_area_unknown
    )
    # Counted straight from the file, without using the pipeline's own rules.
    direct = int(
        (
            (locations["care_home_flag"].astype(str).str.strip() == "Y")
            & locations["local_authority"].astype(str).str.strip().isin(BOROUGHS)
        ).sum()
    )
    local_rejections = sum(r.in_area for r in result.rejections)
    repeated = int(ratings.duplicated(["cqc_location_id", "service_name", "question"]).sum())
    disagree = [
        h.location.cqc_location_id
        for h in homes
        if h.ratings and _overall_in_ratings_file(h) != h.location.overall_rating
    ]
    pairs = dual_pairs(homes, dual)
    paired = {h.location.cqc_location_id for pair in pairs for h in pair}
    unpaired = [
        h.location.cqc_location_id
        for h in homes
        if h.location.dual_registration and h.location.cqc_location_id not in paired
    ]
    published = {
        str(value).strip()
        for column in (locations["overall_rating"], ratings["rating_value"])
        for value in column.dropna().unique()
    }
    unknown = sorted(published - {""} - set(RATINGS) - NOT_A_RATING)
    state_total = sum(Counter(h.rating_state for h in homes)[s] for s in STATES)

    def listed(name: str, found: list[str], blocking: bool = False) -> Check:
        shown = ", ".join(sorted(found)[:20]) + (" and more" if len(found) > 20 else "")
        return Check(name, not found, f"{len(found)}" + (f": {shown}" if found else ""), blocking)

    def homes_where(test) -> list[str]:
        return [h.location.cqc_location_id for h in homes if test(h)]

    return [
        Check(
            "No CQC location ID appears twice", ids.is_unique, f"{ids.duplicated().sum()} repeats"
        ),
        Check(
            "Every row in the file is accounted for",
            accounted == result.rows_read,
            f"{accounted:,} of {result.rows_read:,}",
        ),
        Check(
            "Eligible homes match a direct count of the file",
            len(homes) == direct,
            f"{len(homes)} imported, {direct} counted directly",
        ),
        Check(
            "No record in the seven boroughs was rejected",
            local_rejections == 0,
            f"{local_rejections} rejected",
        ),
        Check(
            "Every home has exactly one rating state",
            state_total == len(homes),
            f"{state_total} of {len(homes)}",
        ),
        listed("Every rating value in both files is a known one", unknown, blocking=True),
        Check("No rating is listed twice", repeated == 0, f"{repeated} repeats"),
        listed("Both CQC files give the same overall rating", disagree, blocking=True),
        listed("Each dual registration has one matching partner", unpaired, blocking=True),
        listed(
            "Homes with no bed number, or zero", homes_where(lambda h: not h.location.bed_count)
        ),
        listed("Homes with no coordinates", homes_where(lambda h: h.location.latitude is None)),
        listed(
            "Homes with neither type of care home service",
            homes_where(lambda h: h.service_group == "Needs review"),
        ),
        listed("Care homes in England with no local authority", result.care_homes_area_unknown),
        Check(
            "Locations with a blank care home field",
            not result.excluded["care_home_flag_missing"],
            str(result.excluded["care_home_flag_missing"]),
            blocking=False,
        ),
    ]
