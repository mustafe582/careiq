import pandas as pd
import pytest

from careiq.config import DUAL_COLUMNS, LOCATION_COLUMNS, RATING_COLUMNS
from careiq.sources.cqc_files import LayoutChanged, find_files, read_table

LINK = '<a class="x" href="{}"><span>{}</span> <span>(ods, 1MB, English)</span></a>'
FILTERS = LINK.format("/system/files/a%20b.ods", "Care directory with filters (01 December 2026)")
RATINGS = LINK.format("/system/files/c.ods", "Care directory with ratings (01 December 2026)")
ARCHIVE = '<a href="/archive">See our archive of care directory with filters files</a>'


def test_finds_the_current_files_and_their_dates():
    files = find_files(FILTERS + ARCHIVE + RATINGS)
    assert files["filters"].url == "https://www.cqc.org.uk/system/files/a%20b.ods"
    assert str(files["ratings"].published) == "2026-12-01"


@pytest.mark.parametrize(
    "html",
    [
        FILTERS,
        FILTERS + FILTERS + RATINGS,
        FILTERS + RATINGS.replace("/system", "https://example.com"),
    ],
)
def test_missing_repeated_or_foreign_links_stop_the_import(html):
    with pytest.raises(LayoutChanged):
        find_files(html)


@pytest.fixture
def workbook(tmp_path):
    def write(header):
        path = tmp_path / "test.ods"
        frame = pd.DataFrame([["value"] * len(header)], columns=header)
        frame.to_excel(path, sheet_name="Sheet", index=False, engine="odf")
        return path

    return write


def test_only_listed_columns_are_kept(workbook):
    header = [*LOCATION_COLUMNS, "Registered manager", "Location Telephone Number"]
    table = read_table(workbook(header), "Sheet", LOCATION_COLUMNS)
    assert list(table.columns) == list(LOCATION_COLUMNS.values())


def test_renamed_column_stops_the_import(workbook):
    header = ["Care home flag" if c == "Care home?" else c for c in LOCATION_COLUMNS]
    with pytest.raises(LayoutChanged, match="Care home"):
        read_table(workbook(header), "Sheet", LOCATION_COLUMNS)


def test_missing_sheet_stops_the_import(workbook):
    with pytest.raises(LayoutChanged, match="no sheet"):
        read_table(workbook(["A"]), "Other", {"A": "a"})


def test_no_personal_columns_are_ever_requested():
    wanted = " ".join([*LOCATION_COLUMNS, *RATING_COLUMNS, *DUAL_COLUMNS]).lower()
    assert not any(word in wanted for word in ("manager", "telephone", "nominated", "partner"))
