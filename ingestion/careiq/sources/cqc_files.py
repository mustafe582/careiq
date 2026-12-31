"""Finds, downloads and reads CQC's published files."""

import re
import urllib.request
from dataclasses import dataclass
from datetime import date, datetime
from html import unescape
from pathlib import Path
from urllib.parse import quote, unquote, urljoin, urlsplit

import pandas as pd
from python_calamine import CalamineWorkbook

from ..config import CQC_DATA_PAGE, CQC_HOSTS, USER_AGENT

# The words that identify each file's link on CQC's data page.
LINK_TEXT = {
    "filters": "Care directory with filters",
    "ratings": "Care directory with ratings",
}


class LayoutChanged(Exception):
    """CQC's page or file no longer has the layout that the import was written for."""


@dataclass(frozen=True)
class SourceFile:
    key: str
    url: str
    published: date


def find_files(page_html: str) -> dict[str, SourceFile]:
    """Read the current file links and their dates from CQC's data page."""
    links = [
        (urljoin(CQC_DATA_PAGE, unescape(href)), re.sub(r"\s+", " ", re.sub("<[^>]+>", " ", text)))
        for href, text in re.findall(r'<a\b[^>]*?href="([^"]+)"[^>]*>(.*?)</a>', page_html, re.S)
    ]
    found = {}
    for key, words in LINK_TEXT.items():
        pattern = re.compile(rf"{re.escape(words)}\s*\((\d{{1,2}} \w+ \d{{4}})\)", re.I)
        matches = [
            (url, match.group(1))
            for url, text in links
            if (match := pattern.search(unescape(text)))
        ]
        if len(matches) != 1:
            raise LayoutChanged(f"expected one link for {words!r}, found {len(matches)}")
        url, published = matches[0]
        if urlsplit(url).scheme != "https" or urlsplit(url).hostname not in CQC_HOSTS:
            raise LayoutChanged(f"the link for {words!r} does not lead to CQC's site")
        found[key] = SourceFile(key, url, datetime.strptime(published, "%d %B %Y").date())
    return found


def fetch(url: str, timeout: int = 180) -> bytes:
    parts = urlsplit(url)
    safe = parts._replace(path=quote(unquote(parts.path))).geturl()
    request = urllib.request.Request(safe, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return response.read()


def download(folder: Path) -> dict[str, tuple[SourceFile, Path]]:
    folder.mkdir(parents=True, exist_ok=True)
    files = find_files(fetch(CQC_DATA_PAGE).decode("utf-8", errors="replace"))
    saved = {}
    for key, source in files.items():
        path = folder / f"{key}.ods"
        path.write_bytes(fetch(source.url))
        saved[key] = (source, path)
    return saved


def read_table(path: Path, sheet: str, columns: dict[str, str]) -> pd.DataFrame:
    """Read one sheet, keep only the listed columns, and rename them.

    Raises LayoutChanged if the sheet or any listed column is missing or repeated.
    """
    book = CalamineWorkbook.from_path(path)
    if sheet not in book.sheet_names:
        raise LayoutChanged(f"{path.name} has no sheet called {sheet!r}")
    rows = book.get_sheet_by_name(sheet, load_merged_cells=False).to_python()
    if len(rows) < 2:
        raise LayoutChanged(f"{path.name}, {sheet}: no data rows")
    header = [str(cell).strip() for cell in rows[0]]
    problems = [name for name in columns if header.count(name) != 1]
    if problems:
        raise LayoutChanged(f"{path.name}, {sheet}: missing or repeated columns {problems}")
    positions = [header.index(name) for name in columns]
    return pd.DataFrame(
        [[row[i] for i in positions] for row in rows[1:]],
        columns=list(columns.values()),
        dtype=object,
    )
