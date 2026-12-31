"""Made-up records. The TEST- IDs cannot be mistaken for real CQC IDs."""

import pandas as pd
import pytest

from careiq.config import LOCATION_COLUMNS, RATING_COLUMNS

DEFAULT = dict.fromkeys(LOCATION_COLUMNS.values(), "") | {
    "care_home_flag": "Y",
    "is_dormant": "N",
    "name": "Sample Home",
    "bed_count": 20.0,
    "overall_rating": "Good",
    "is_inherited": "N",
    "local_authority": "Dudley",
    "address_line_1": "1 Example Street",
    "city": "Dudley",
    "postcode": "XX1 0XX",
    "latitude": "52.5",
    "longitude": "-2.1",
    "cqc_provider_id": "TEST-P1",
    "provider_name": "Sample Provider",
    "provider_type": "Organisation",
    "has_residential": "Y",
}


@pytest.fixture
def locations():
    def build(*changes: dict) -> pd.DataFrame:
        rows = [
            DEFAULT | {"cqc_location_id": f"TEST-{i:04}"} | change
            for i, change in enumerate(changes, 1)
        ]
        return pd.DataFrame(rows, columns=list(DEFAULT), dtype=object)

    return build


@pytest.fixture
def ratings():
    def build(*rows: tuple) -> pd.DataFrame:
        """Each row is (location ID, service, domain, rating)."""
        full = [
            {
                "cqc_location_id": i,
                "service_name": s,
                "question": q,
                "rating_value": v,
                "report_date": "",
                "is_inherited": "N",
            }
            for i, s, q, v in rows
        ]
        return pd.DataFrame(full, columns=list(RATING_COLUMNS.values()), dtype=object)

    return build


@pytest.fixture
def dual():
    def build(*pairs: tuple[str, str]) -> pd.DataFrame:
        rows = [row for a, b in pairs for row in ((a, b, "Y"), (b, a, "N"))]
        columns = ["cqc_location_id", "linked_location_id", "is_dual_primary"]
        return pd.DataFrame(rows, columns=columns, dtype=object)

    return build
