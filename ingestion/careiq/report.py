"""Writes the data quality report. It contains totals and CQC IDs, never people's names."""

from collections import Counter

from .config import BOROUGHS, RATINGS, RULE_VERSION
from .pipeline.run import Home, Result
from .validation.quality import STATES, Check


def _beds(homes: list[Home]) -> int:
    return sum(h.location.bed_count or 0 for h in homes)


def _table(header: list[str], rows: list[list]) -> list[str]:
    def line(cells):
        return "| " + " | ".join(f"{c:,}" if isinstance(c, int) else str(c) for c in cells) + " |"

    align = "|---|" + "---:|" * (len(header) - 1)
    return [line(header), align, *map(line, rows), ""]


def build(
    result: Result,
    checks: list[Check],
    sources: dict[str, str],
    pairs: list[tuple[Home, Home]],
) -> str:
    homes = result.homes
    blocking = [c for c in checks if c.blocking]
    failed = [c for c in blocking if not c.passed]
    verdict = f"{len(failed)} blocking checks FAILED." if failed else "All blocking checks passed."
    out = ["# CareIQ data quality report", ""]
    out += [f"- {name}: {when}" for name, when in sources.items()]
    out += [f"- Eligibility rule version: {RULE_VERSION}", ""]
    out += [
        f"**{verdict}**",
        "",
        "## Care homes by borough",
        "",
    ]

    rows = []
    for borough in [*BOROUGHS, None]:
        group = [h for h in homes if borough in (None, h.location.local_authority)]
        rated = [h for h in group if h.rating_state in RATINGS]
        good = sum(h.rating_state in ("Good", "Outstanding") for h in rated)
        rows.append(
            [
                borough or "**All seven**",
                len(group),
                _beds(group),
                f"{good / len(rated):.1%} of {len(rated)}" if rated else "none rated",
                sum(h.is_second_registration for h in group),
                sum(bool(h.location.is_dormant) for h in group),
            ]
        )
    header = ["Borough", "Registrations", "Beds", "Good or Outstanding", "Second registrations"]
    out += _table([*header, "Dormant"], rows)

    out += ["## Effect of dual registration and dormancy", ""]
    once = [h for h in homes if not h.is_second_registration]
    active = [h for h in homes if not h.location.is_dormant]
    both = [h for h in once if not h.location.is_dormant]
    out += _table(
        ["Counting", "Homes", "Beds"],
        [
            ["Every registration (the current rule)", len(homes), _beds(homes)],
            ["Each dual-registered home once", len(once), _beds(once)],
            ["Leaving out dormant homes only", len(active), _beds(active)],
            ["Both adjustments", len(both), _beds(both)],
        ],
    )

    def agree(value) -> int:
        return sum(value(first) == value(second) for first, second in pairs)

    out += _table(
        ["Dual-registered pairs", "Pairs"],
        [
            ["All pairs", len(pairs)],
            ["Same postcode", agree(lambda h: h.location.postcode)],
            ["Same borough", agree(lambda h: h.location.local_authority)],
            ["Same number of beds", agree(lambda h: h.location.bed_count)],
            ["Same rating state", agree(lambda h: h.rating_state)],
            ["Same provider", agree(lambda h: h.location.cqc_provider_id)],
        ],
    )

    states = Counter(h.rating_state for h in homes)
    out += ["## Rating states", ""]
    out += (
        _table(
            ["State", "Homes", "Share"],
            [[s, states[s], f"{states[s] / len(homes):.1%}"] for s in STATES],
        )
        if homes
        else ["No homes.", ""]
    )
    groups = Counter(h.service_group for h in homes)
    out += ["## Type of care", "", *_table(["Group", "Homes"], [[g, n] for g, n in groups.items()])]

    owners = Counter(h.location.provider_type or "Not published by CQC" for h in homes)
    out += ["## Other totals", ""]
    out += _table(
        ["Measure", "Count"],
        [
            ["Providers", len({h.location.cqc_provider_id for h in homes})],
            ["Homes with an inherited rating", sum(bool(h.location.is_inherited) for h in homes)],
            *[[f"Homes run by: {name}", count] for name, count in owners.most_common()],
            ["Rows read, all of England", result.rows_read],
            ["Outside the seven boroughs", result.rows_outside_area],
            ["No local authority given", result.rows_area_unknown],
            ["In the boroughs but not a care home", result.excluded["not_care_home"]],
            ["Rejected, all of England", len(result.rejections)],
        ],
    )

    for title, group in (
        ("Checks that stop publication", blocking),
        ("For review", [c for c in checks if not c.blocking]),
    ):
        out += [f"## {title}", "", "| Check | Result | Detail |", "|---|---|---|"]
        for c in group:
            verdict = "Pass" if c.passed else ("**FAIL**" if c.blocking else "Review")
            out.append(f"| {c.name} | {verdict} | {c.detail} |")
        out.append("")
    if result.rejections:
        reasons = Counter((r.source, r.reason) for r in result.rejections)
        out += ["## Rejected records", "", "| File | Reason | Count |", "|---|---|---:|"]
        out += [f"| {s} | {why} | {n:,} |" for (s, why), n in reasons.most_common(20)]
        out.append("")
    return "\n".join(out)
