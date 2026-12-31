"""The shape every imported record must have."""

from datetime import date, datetime
from typing import Annotated, Any

from pydantic import BaseModel, BeforeValidator, ConfigDict, Field, model_validator

from ..config import NOT_A_RATING, QUESTIONS, RATINGS


def _blank_to_none(value: Any) -> Any:
    if value is None or value != value:  # NaN and NaT are never equal to themselves
        return None
    if isinstance(value, str):
        return value.strip() or None
    return value


def _yes_no(value: Any) -> Any:
    value = _blank_to_none(value)
    if isinstance(value, str) and value.upper() in {"Y", "N"}:
        return value.upper() == "Y"
    return value


def _date(value: Any) -> Any:
    value = _blank_to_none(value)
    return value.date() if isinstance(value, datetime) else value


def _whole(value: Any) -> Any:
    value = _blank_to_none(value)
    return int(value) if isinstance(value, float) and value.is_integer() else value


def _rating(value: Any) -> Any:
    value = _blank_to_none(value)
    if value is not None and value not in RATINGS and value not in NOT_A_RATING:
        raise ValueError(f"unknown rating value {value!r}")
    return value


Text = Annotated[str, BeforeValidator(_blank_to_none), Field(min_length=1)]
OptionalText = Annotated[str | None, BeforeValidator(_blank_to_none)]
YesNo = Annotated[bool, BeforeValidator(_yes_no)]
OptionalYesNo = Annotated[bool | None, BeforeValidator(_yes_no)]
OptionalDate = Annotated[date | None, BeforeValidator(_date)]
Rating = Annotated[str | None, BeforeValidator(_rating)]
# The limits apply to the number itself, so a blank stays None.
Latitude = Annotated[Annotated[float, Field(ge=49, le=61)] | None, BeforeValidator(_blank_to_none)]
Longitude = Annotated[Annotated[float, Field(ge=-9, le=3)] | None, BeforeValidator(_blank_to_none)]
Beds = Annotated[Annotated[int, Field(ge=0)] | None, BeforeValidator(_whole)]


class Location(BaseModel):
    """One row of CQC's care directory with filters."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    cqc_location_id: Text
    cqc_provider_id: Text
    name: Text
    provider_name: Text
    provider_type: OptionalText
    address_line_1: Text
    address_line_2: OptionalText
    city: OptionalText
    postcode: Text
    local_authority: OptionalText
    latitude: Latitude
    longitude: Longitude
    registration_start_date: OptionalDate
    care_home_flag: OptionalYesNo
    is_dormant: OptionalYesNo
    bed_count: Beds
    overall_rating: Rating
    overall_rating_date: OptionalDate
    is_inherited: OptionalYesNo
    has_nursing: OptionalYesNo
    has_residential: OptionalYesNo
    dual_registration: OptionalText
    is_dual_primary: OptionalYesNo

    @model_validator(mode="after")
    def dual_registrations_name_their_primary(self) -> "Location":
        if self.dual_registration and self.is_dual_primary is None:
            raise ValueError("dual registration without a primary flag")
        return self


class ServiceRating(BaseModel):
    """One row of CQC's care directory with ratings."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    cqc_location_id: Text
    service_name: Text
    question: Annotated[
        str,
        BeforeValidator(lambda v: QUESTIONS.get(str(v).strip(), f"unknown: {v}")),
        Field(pattern="^(overall|safe|effective|caring|responsive|well_led)$"),
    ]
    rating_value: Annotated[str, BeforeValidator(_rating)]
    report_date: OptionalDate
    is_inherited: YesNo

    @property
    def scope(self) -> str:
        return "overall" if self.service_name == "Overall" else "service"
