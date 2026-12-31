# CareIQ Data Governance

**Version:** 1.0 (31 December 2026)
**Status:** Approved 31 December 2026

This document sets the rules for where CareIQ data comes from, how it is checked, and what may be published. It is practical guidance, not legal advice.

---

## 1. Sources

| Source | Used for | Refresh by the publisher | Licence |
|---|---|---|---|
| [CQC care directory with filters](https://cqc.org.uk/about-us/transparency/using-cqc-data) | Full list, beds, service types | Usually monthly | Open Government Licence v3 |
| [CQC care directory with ratings](https://cqc.org.uk/about-us/transparency/using-cqc-data) | Latest ratings, including by service | Usually monthly | Open Government Licence v3 |
| [CQC deactivated locations](https://cqc.org.uk/about-us/transparency/using-cqc-data) | Archived registrations | Latest file 1 December 2026 | Open Government Licence v3 |
| [CQC API](https://api-portal.service.cqc.org.uk) | Past ratings, links, specialisms, coordinates | Daily | Open Government Licence v3 |
| [ONS Postcode Directory, via Postcodes.io](https://api.postcodes.io/docs/overview) | Borough check, missing coordinates | Quarterly | [Great Britain postcodes under the OS OpenData licence](https://api.postcodes.io/docs/licences) |
| [ONS mid-2025 population estimates, via Nomis](https://nmprod.dur.ac.uk/articles/1484.aspx) | Residents aged 75 and over | Yearly. Released 29 July 2026 | Confirm before launch |
| [ONS borough boundaries, December 2025](https://www.data.gov.uk/dataset/e2f256dc-9313-487b-8190-46b0da8c2798/local-authority-districts-december-2025-boundaries-uk-bgc) | Map outlines | When boundaries change | Confirm before launch |
| [OpenStreetMap tiles](https://operations.osmfoundation.org/policies/tiles/) | Map background | Continuous | Attribution required on the map |

CQC is the authority for registrations, ratings and reports. If another source disagrees, show CQC's value and log the difference.

### Attribution

The Data sources page and every CSV export must acknowledge CQC and link to the Open Government Licence. ONS, Ordnance Survey and Royal Mail statements may also be needed for postcode and boundary data. Confirm the exact wording on each publisher's licence page before launch.

---

## 2. Independence

Every page must say, in these or similar words:

> CareIQ is an independent project. It is not affiliated with, or endorsed by, the Care Quality Commission or the NHS. Ratings shown are CQC's own. Check the CQC website for the latest information before making a decision about care.

Do not use CQC or NHS logos. Do not recommend a home, or suggest that a rating proves a home is safe.

---

## 3. Data that is not collected

| Data | Rule |
|---|---|
| Registered managers' names | Drop at import. Do not keep them in `source_records` either |
| Other named contacts at a home or provider | Drop at import |
| Residents or patients | Never collect |
| Website visitors | No accounts, contact forms or tracking in V1 |

### Providers who may be individuals

Some providers may be people registered under their own names. The import marks likely cases in `may_be_individual`. Before launch, review each one and decide whether the name is needed.

The ICO says that public availability does not remove people's right to be told how their data is reused. If any named individual is published, record the reason, cover it in the privacy page, and complete the ICO's required steps first.

---

## 4. Provenance

Every published figure must trace back through this chain:

```
Figure on the site -> metric definition -> database rows -> import batch -> original CQC record
```

- Store the original record before cleaning it.
- Record every cleaning rule in the pipeline code, with a test.
- Show the source and its date on every page.
- Never fill a gap with a guess. Show "Not published by CQC" or a similar phrase.

---

## 5. Quality checks

### Checks that stop publication

If any of these fails, the existing site stays in place.

| Check | Passes when |
|---|---|
| File layout | Every expected column and field is present |
| Unique IDs | No CQC location or provider ID appears twice |
| Reconciliation | Every location in the CQC file is accounted for as eligible, excluded, rejected or outside the area |
| Eligible count | It equals the count obtained by filtering the CQC file directly |
| Large changes | Homes in any borough change by no more than 5% since the last import, unless a person confirms it |
| Rating values | Every value is on the list of known CQC values |
| Rating state | Every eligible home has exactly one state |
| Agreement | Both CQC files give the same overall rating for each home |
| Rejected records | No record in the seven boroughs was rejected |
| Dual registration | Each dual-registered home has one matching partner |
| Excluded data | No excluded field or value appears in the published files |
| Metrics | Every published figure equals the result of its documented query |

The 5% limit is a starting point. Review it after the first month of imports, because one closure in a small borough may exceed it.

### Checks that are reported

These appear in the data quality report but do not stop publication.

| Check | Lists |
|---|---|
| Coordinates | Homes with missing coordinates, or outside the West Midlands |
| Borough | Homes where the postcode lookup disagrees with CQC |
| Beds | Homes with no bed number, or zero |
| Services | Homes registered for neither type of care home service |
| Care home field | Locations where CQC's field is blank |
| Local authority | Care homes in England where CQC gives no local authority |
| Links | Homes linked to an earlier record that cannot be found |
| File against API | Homes where the two CQC sources disagree |

The API is updated daily and the files monthly, so some disagreement is expected. Show the API value and its date for care homes, and use the file for reconciliation.

---

## 6. Rating changes and corrections

| What CQC's data shows | Treat as |
|---|---|
| A new report with a different rating | Genuine change |
| A new report with the same rating | No change. Record the new report |
| The same report with a different rating | Correction. Keep the old value, marked as corrected |
| The same rating under a new CQC ID, marked as inherited | No change |
| An overall rating disappears and service ratings appear | Change in how CQC publishes ratings, not a decline |
| A record disappears without a cancellation | Missing from source. Do not report it as a closure |

CQC plans to replace its assessment framework for adult social care, and had not published a start date when this was written. Do not present ratings from different frameworks as directly comparable without a note.

---

## 7. Retention and recovery

| Data | Kept |
|---|---|
| Raw downloads | Outside the repository, until the next successful import |
| `source_records` | Each changed version, subject to the 500 MB limit |
| Rating history | Permanently. Exported to the repository on each refresh |
| Failed import logs | 90 days |

To recover from losing the database, create it from the migrations, load the rating history export, and run a fresh import. Older `source_records` versions would be lost.

---

## 8. Changing these rules

The founder approves any change to eligibility, rating states, metric definitions, excluded data or sources. Update this document and `DATA_DICTIONARY.md`, then record the decision in `ROADMAP.md`.

If someone reports an error on the site, compare it with CQC's current page. If CareIQ is wrong, correct the pipeline and add a test. If CQC's data is wrong, leave the value unchanged and refer the person to CQC.
