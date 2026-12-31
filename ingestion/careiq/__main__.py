"""Run with: python -m careiq --raw ../data/raw --out out"""

import argparse
import sys
from pathlib import Path

from .config import DUAL_COLUMNS, LOCATION_COLUMNS, RATING_COLUMNS
from .pipeline.run import dual_pairs, run
from .report import build
from .sources.cqc_files import LayoutChanged, download, read_table
from .validation.quality import run_checks


def main() -> int:
    parser = argparse.ArgumentParser(description="Import and check CQC's care home data")
    parser.add_argument("--raw", type=Path, default=Path("../data/raw"))
    parser.add_argument("--out", type=Path, default=Path("out"))
    args = parser.parse_args()

    try:
        files = download(args.raw)
        filters, ratings_file = files["filters"], files["ratings"]
        locations = read_table(filters[1], "HSCA_Active_Locations", LOCATION_COLUMNS)
        dual = read_table(filters[1], "Dual_Registration_Locations", DUAL_COLUMNS)
        ratings = read_table(ratings_file[1], "Locations", RATING_COLUMNS)
    except (LayoutChanged, OSError) as error:
        print(f"Import stopped before loading anything: {error}", file=sys.stderr)
        return 2

    result = run(locations, ratings)
    checks = run_checks(result, locations, ratings, dual)
    sources = {
        "Care directory with filters": f"{filters[0].published:%d %B %Y}",
        "Care directory with ratings": f"{ratings_file[0].published:%d %B %Y}",
    }
    args.out.mkdir(parents=True, exist_ok=True)
    report = build(result, checks, sources, dual_pairs(result.homes, dual))
    (args.out / "quality-report.md").write_text(report, encoding="utf-8")

    failed = [c for c in checks if c.blocking and not c.passed]
    for check in failed:
        print(f"FAILED: {check.name}: {check.detail}", file=sys.stderr)
    print(f"{len(result.homes)} care home registrations imported, {len(failed)} blocking failures")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
