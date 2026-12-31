# CareIQ Testing

**Version:** 1.0 (31 December 2026)
**Status:** Approved 31 December 2026. No tests exist yet

This document sets out what must be tested, when, and what counts as a pass.

---

## 1. Rules

- Do not say that a test passed unless it was run. Report the command and the result.
- Every bug fix comes with a test that would have caught the bug.
- Test data is made up and clearly labelled, with IDs that cannot be mistaken for real CQC IDs, such as `TEST-0001`.
- Do not commit real CQC downloads as test data.
- Automated tests run on every proposed change. A failed test blocks the change.

---

## 2. Tools

| Tool | Tests |
|---|---|
| Pytest | Data pipeline, database rules and metrics |
| Vitest | Website logic, such as filters and comparison links |
| Playwright | Full journeys in a browser, on desktop and mobile sizes |
| TypeScript and ESLint | Code correctness and consistency |

Database tests run on a temporary PostgreSQL and PostGIS database, never on the real one.

---

## 3. Phase 1: Data pipeline

### Classification and ratings

| Test case | Expected result |
|---|---|
| Registered care home in Dudley | Eligible |
| Registered homecare agency in Dudley | Excluded, `not_care_home` |
| Care home whose registration has ended | Excluded, `not_registered` |
| CQC care home field is blank | Excluded, `care_home_flag_missing`, and listed for review |
| Care home outside the seven boroughs | Not stored, but counted |
| Home with a Birmingham postal address in another borough | Placed in the borough CQC gives |
| Home registered with and without nursing | One home, in the "Both" group |
| No overall rating, two service ratings | "Rated by service", with both shown |
| No ratings at all | "No published rating" |
| Rating marked as coming from an earlier registration | Labelled as inherited, with the original date |

### Links and history

| Test case | Expected result |
|---|---|
| Home re-registers under a new ID | Linked. No opening and no closure counted |
| Two homes with similar names and no CQC link | Not linked |
| New report with a different rating | One genuine change |
| Same report with a changed rating | Correction, and not counted as a change |
| Overall rating replaced by service ratings | Not counted as a decline |

### Import safety

| Test case | Expected result |
|---|---|
| Same data imported twice | No new, changed or duplicate rows |
| Home changes its name or address | Same record, updated |
| Import fails halfway | Database unchanged |
| Expected column renamed | Import stops before loading |
| Unknown rating value | Publication stops |
| Record contains a registered manager's name | Name absent from the database, logs and published files |
| Bed number missing | Stored as missing, not zero |

---

## 4. Phase 2: Core site

- The map and list show the same homes for every filter combination tested.
- Search finds a home by name, postcode (with or without a space) and provider.
- Selecting a marker or list item opens the same summary.
- Homes that share a postcode can each be selected on the map.
- Each of the six rating displays is clear without colour: the four CQC ratings, "Rated by service" and "No published rating".
- A profile shows the same values as its published record, with its source and date.
- Empty results, missing values and failed map tiles each show a clear message.
- The main journeys work at phone, tablet and desktop widths.
- The site builds and every page works with no database connection.

---

## 5. Phase 3: Analytics

- Each metric, M1 to M12, equals a separately written check query.
- Borough totals add up to the overall total.
- Percentages show the number of homes behind them.
- Homes without bed numbers are counted and disclosed.
- A comparison link opens the same comparison in a new browser.
- A CSV export matches the filtered list, and includes the source, source date and attribution.
- Spreadsheet programs treat exported text as text, never as a formula.

---

## 6. Phase 4: Launch

### Accessibility

- Automated WCAG 2.2 AA checks pass on every page type.
- Every main journey is completed by keyboard alone.
- Search, the results list and a profile are checked with a screen reader.

Automated checks cannot find every accessibility problem, so the manual checks are required.

### Security and privacy

- No secret appears in the repository, its history, the published files or the browser.
- Requests to the database without a password return no data.
- The site sets no tracking cookies.
- No registered manager's name appears in any published file.

### Release

- The quality targets in `ARCHITECTURE.md` are met.
- Twenty homes, spread across all seven boroughs and covering every rating state found, are compared by hand with CQC's website.
- The independence statement, attribution and source date appear on every page type.
- A failed refresh leaves the site working.

---

## 7. Evidence for each gate

At the end of a phase, report:

1. The commands run and their results.
2. Any failed or skipped tests, with reasons.
3. The latest data quality report, from Phase 1 onwards.
4. Known problems that remain.

The founder then approves or rejects the gate in `ROADMAP.md`.
