"""Turns CQC's two files into checked, classified care homes."""

from collections import Counter, defaultdict
from dataclasses import dataclass, field

import pandas as pd
from pydantic import BaseModel, ValidationError

from ..config import BOROUGHS
from ..pipeline.classify import area, eligibility, rating_state, service_group
from ..validation.models import Location, ServiceRating


@dataclass(frozen=True)
class Home:
    """An eligible care home with its derived labels."""

    location: Location
    ratings: tuple[ServiceRating, ...]
    rating_state: str
    service_group: str

    @property
    def is_second_registration(self) -> bool:
        """True for the registration CQC says to leave out when measuring provision."""
        return bool(self.location.dual_registration) and not self.location.is_dual_primary


@dataclass(frozen=True)
class Rejection:
    source: str
    record_id: str
    in_area: bool
    reason: str


@dataclass
class Result:
    homes: list[Home] = field(default_factory=list)
    excluded: Counter = field(default_factory=Counter)
    rejections: list[Rejection] = field(default_factory=list)
    rows_read: int = 0
    rows_outside_area: int = 0
    rows_area_unknown: int = 0
    care_homes_area_unknown: list[str] = field(default_factory=list)


def dual_pairs(homes: list[Home], dual: pd.DataFrame) -> list[tuple[Home, Home]]:
    """Match the two registrations of each dual-registered home, primary first."""
    linked = dict(zip(dual["cqc_location_id"], dual["linked_location_id"], strict=True))
    seconds = {h.location.cqc_location_id: h for h in homes if h.is_second_registration}
    firsts = [h for h in homes if h.location.is_dual_primary and h.location.dual_registration]
    return [
        (first, seconds[linked[first.location.cqc_location_id]])
        for first in firsts
        if linked.get(first.location.cqc_location_id) in seconds
    ]


def _validate[M: BaseModel](
    model: type[M], table: pd.DataFrame, source: str, local_ids: set[str], rejected: list[Rejection]
) -> list[M]:
    records = []
    for row in table.to_dict("records"):
        try:
            records.append(model(**row))
        except ValidationError as error:
            first = error.errors(include_url=False, include_input=False)[0]
            where = ".".join(str(part) for part in first["loc"]) or "record"
            record_id = str(row.get("cqc_location_id") or "(no ID)")
            rejected.append(
                Rejection(source, record_id, record_id in local_ids, f"{where}: {first['msg']}")
            )
    return records


def run(locations: pd.DataFrame, ratings: pd.DataFrame) -> Result:
    result = Result(rows_read=len(locations))
    borough = locations["local_authority"].astype(str).str.strip()
    local_ids = set(locations.loc[borough.isin(BOROUGHS), "cqc_location_id"].astype(str))

    eligible = []
    for location in _validate(Location, locations, "filters", local_ids, result.rejections):
        match area(location):
            case "outside":
                result.rows_outside_area += 1
            case "unknown":
                result.rows_area_unknown += 1
                if location.care_home_flag:
                    result.care_homes_area_unknown.append(location.cqc_location_id)
            case _ if (reason := eligibility(location)) == "eligible":
                eligible.append(location)
            case _:
                result.excluded[reason] += 1

    ids = {location.cqc_location_id for location in eligible}
    wanted = ratings[ratings["cqc_location_id"].isin(ids)]
    by_home = defaultdict(list)
    for rating in _validate(ServiceRating, wanted, "ratings", local_ids, result.rejections):
        by_home[rating.cqc_location_id].append(rating)

    for location in eligible:
        own = tuple(by_home[location.cqc_location_id])
        result.homes.append(
            Home(location, own, rating_state(location, own), service_group(location))
        )
    return result
