# CareIQ Data Dictionary

**Version:** 1.0 (31 December 2026)
**Status:** Approved 31 December 2026. No tables have been created

This document defines the CareIQ tables, categories and metrics. It replaces the schema in version 1.0 of the specification.

**Reading the tables**

- **PK** is the primary key. **FK** is a link to another table.
- **Null** says whether the value may be missing. A missing value is stored as missing, never guessed.
- **Source** names the CQC API field where its documentation shows one. Fields marked "confirm" must be checked against live data in Phase 1.
- Names in `code` are exact.

---

## 1. Overview

| Table | One row per | Status against the original specification |
|---|---|---|
| `data_import_batches` | Import run | Kept, with three added fields |
| `source_records` | Original CQC record per change | New |
| `local_authorities` | Borough | Kept |
| `area_population` | Borough, year and age band | New |
| `providers` | CQC provider | Kept, with import tracking |
| `locations` | CQC location in the seven boroughs | Changed |
| `location_links` | Link between two registrations | New |
| `service_types`, `location_service_types` | Service, and service per location | Kept |
| `specialisms`, `location_specialisms` | Specialism, and specialism per location | New |
| `regulated_activities`, `location_regulated_activities` | Activity, and activity per location | New |
| `ratings` | Published rating for one question, service and report | Changed |
| `reports` | CQC report | Replaces `inspections` |

`location_rating_history` is replaced by the `rating_changes` view.

### Fields on every imported table

These appear on every table except `data_import_batches` and `local_authorities`, and are not repeated below.

| Field | Type | Null | Meaning |
|---|---|---|---|
| `import_batch_id` | UUID, FK | No | Import that last wrote the row |
| `created_at` | TIMESTAMPTZ | No | When CareIQ first stored the row |
| `updated_at` | TIMESTAMPTZ | No | When CareIQ last changed the row |

---

## 2. Import tracking

### `data_import_batches`

| Field | Type | Null | Meaning |
|---|---|---|---|
| `id` | UUID, PK | No | |
| `source_name` | TEXT | No | For example, CQC ratings file or CQC API |
| `source_version` | TEXT | Yes | File name or release |
| `source_published_date` | DATE | Yes | Date CQC or ONS gives for the data |
| `rule_version` | TEXT | No | Version of the eligibility rule applied |
| `started_at` | TIMESTAMPTZ | No | |
| `completed_at` | TIMESTAMPTZ | Yes | Missing while running, or if it stopped early |
| `status` | TEXT | No | `running`, `succeeded`, `failed` or `published` |
| `records_processed` | INTEGER | No | |
| `records_created` | INTEGER | No | |
| `records_updated` | INTEGER | No | |
| `records_rejected` | INTEGER | No | |
| `records_outside_area` | INTEGER | No | Rest of England, counted but not stored |
| `error_summary` | TEXT | Yes | |

### `source_records`

Keeps the original values, so that any figure can be traced and any cleaning can be checked.

| Field | Type | Null | Meaning |
|---|---|---|---|
| `id` | UUID, PK | No | |
| `source_name` | TEXT | No | |
| `source_record_id` | TEXT | No | CQC location or provider ID |
| `content_hash` | TEXT | No | Fingerprint used to detect changes |
| `content` | JSONB | No | Original record, with excluded fields removed |

**Unique:** `source_name`, `source_record_id` and `content_hash` together. A new row is stored only when the record changes.

---

## 3. Geography

### `local_authorities`

| Field | Type | Null | Meaning |
|---|---|---|---|
| `id` | UUID, PK | No | |
| `code` | TEXT, unique | No | ONS code |
| `name` | TEXT | No | |
| `region` | TEXT | No | |
| `created_at` | TIMESTAMPTZ | No | |

| Code | Borough |
|---|---|
| `E08000025` | Birmingham |
| `E08000026` | Coventry |
| `E08000027` | Dudley |
| `E08000028` | Sandwell |
| `E08000029` | Solihull |
| `E08000030` | Walsall |
| `E08000031` | Wolverhampton |

### `area_population`

| Field | Type | Null | Meaning |
|---|---|---|---|
| `id` | UUID, PK | No | |
| `local_authority_id` | UUID, FK | No | |
| `reference_year` | INTEGER | No | For example, 2025 for mid-2025 |
| `age_band` | TEXT | No | `all`, `65_plus` or `75_plus` |
| `population` | INTEGER | No | |

**Unique:** `local_authority_id`, `reference_year` and `age_band` together.

---

## 4. Providers and locations

### `providers`

| Field | Type | Null | Meaning | Source |
|---|---|---|---|---|
| `id` | UUID, PK | No | | |
| `cqc_provider_id` | TEXT, unique | No | | `providerId` |
| `name` | TEXT | No | | `name` |
| `provider_type` | TEXT | Yes | | `ownershipType` |
| `registration_status` | TEXT | No | | `registrationStatus` |
| `may_be_individual` | BOOLEAN | No | Provider may be a named person, so review before publishing | CareIQ rule |
| `company_number` | TEXT | Yes | Not published in V1 | Confirm |
| `website` | TEXT | Yes | | `website` |

### `locations`

Holds every CQC location in the seven boroughs, whether or not it is an eligible care home.

| Field | Type | Null | Meaning | Source |
|---|---|---|---|---|
| `id` | UUID, PK | No | | |
| `cqc_location_id` | TEXT, unique | No | | `locationId` |
| `provider_id` | UUID, FK | No | | `providerId` |
| `local_authority_id` | UUID, FK | No | Matched to the ONS code | `localAuthority` |
| `name` | TEXT | No | | `name` |
| `address_line_1` | TEXT | No | | `postalAddressLine1` |
| `address_line_2` | TEXT | Yes | | `postalAddressLine2` |
| `city` | TEXT | Yes | Postal town. Never used to decide the borough | `postalAddressTownCity` |
| `postcode` | TEXT | No | | `postalCode` |
| `latitude` | DOUBLE PRECISION | Yes | Postcode position | `onspdLatitude` |
| `longitude` | DOUBLE PRECISION | Yes | Postcode position | `onspdLongitude` |
| `geo_point` | GEOGRAPHY(Point, 4326) | Yes | Generated from latitude and longitude, never typed in | Calculated |
| `coordinate_source` | TEXT | Yes | `cqc` or `ons_postcode_directory` | CareIQ |
| `coordinate_recorded_at` | TIMESTAMPTZ | Yes | When the coordinates were obtained | CareIQ |
| `borough_check` | TEXT | No | `match`, `mismatch` or `not_checked` | CareIQ |
| `registration_status` | TEXT | No | | `registrationStatus` |
| `registration_start_date` | DATE | Yes | | `registrationDate` |
| `registration_end_date` | DATE | Yes | | Confirm |
| `care_home_flag` | BOOLEAN | Yes | CQC's own care home field | `careHome` |
| `bed_count` | INTEGER | Yes | | `numberOfBeds` |
| `is_eligible_care_home` | BOOLEAN | No | Result of the eligibility rule | CareIQ |
| `eligibility_reason` | TEXT | No | See section 7 | CareIQ |
| `source_updated_at` | TIMESTAMPTZ | Yes | | Confirm |
| `last_verified_at` | TIMESTAMPTZ | No | Last import in which CQC still listed the record | CareIQ |

### `location_links`

Connects registrations that CQC says belong together.

| Field | Type | Null | Meaning | Source |
|---|---|---|---|---|
| `id` | UUID, PK | No | | |
| `new_cqc_location_id` | TEXT | No | Record that names the earlier one | `locationId` |
| `old_cqc_location_id` | TEXT | No | Earlier record. It may lie outside the stored area, so this is not an FK | `relatedLocationId` |
| `link_type` | TEXT | No | For example, HSCA Predecessor | `type` |
| `reason` | TEXT | Yes | | `reason` |

**Unique:** `new_cqc_location_id`, `old_cqc_location_id` and `link_type` together.

CareIQ never creates a link from similar names or addresses.

---

## 5. Services

The three lists share one pattern: a lookup table with `id`, `source_code` and `name`, and a joining table holding `location_id` and the lookup ID. Each pair in a joining table is unique.

| Lookup table | Joining table | Source |
|---|---|---|
| `service_types` (also has `category`) | `location_service_types` | `gacServiceTypes` |
| `specialisms` | `location_specialisms` | `specialisms` |
| `regulated_activities` | `location_regulated_activities` | `regulatedActivities` |

---

## 6. Ratings and reports

### `ratings`

| Field | Type | Null | Meaning | Source |
|---|---|---|---|---|
| `id` | UUID, PK | No | | |
| `location_id` | UUID, FK | No | Home the rating is published against | |
| `scope` | TEXT | No | `overall` for the whole location, or `service` for one service | |
| `service_name` | TEXT | Yes | Required when `scope` is `service`. Kept as CQC publishes it | `serviceRatings.name` |
| `question` | TEXT | No | `overall`, `safe`, `effective`, `caring`, `responsive` or `well_led` | `keyQuestionRatings` |
| `rating_value` | TEXT | No | As CQC publishes it | `rating` |
| `report_date` | DATE | Yes | | `reportDate` |
| `report_link_id` | TEXT | Yes | | `reportLinkId` |
| `inherited_from_cqc_id` | TEXT | Yes | Earlier registration the rating came from. Missing means not inherited | `organisationId` |
| `assessment_framework` | TEXT | Yes | Only when CQC states it. Never worked out from the date | Confirm |
| `is_current` | BOOLEAN | No | Listed by CQC as current in the latest import | `currentRatings`, `historicRatings` |
| `corrected_at` | TIMESTAMPTZ | Yes | When CQC changed the value for the same report. The old row is kept | CareIQ |

**Unique among uncorrected rows:** `location_id`, `scope`, `service_name`, `question`, `report_date` and `report_link_id` together, with missing values treated as equal.

### `reports`

| Field | Type | Null | Meaning | Source |
|---|---|---|---|---|
| `id` | UUID, PK | No | | |
| `location_id` | UUID, FK | No | | |
| `report_link_id` | TEXT | No | | `linkId` |
| `report_date` | DATE | Yes | Publication date | `reportDate` |
| `first_visit_date` | DATE | Yes | Shown as the inspection date | `firstVisitDate` |
| `report_uri` | TEXT | Yes | | `reportUri` |

**Unique:** `location_id` and `report_link_id` together.

A rating without a report does not create a report row.

### Views

| View | Purpose |
|---|---|
| `current_ratings` | Current, uncorrected ratings, with the rating state of each home |
| `rating_changes` | Consecutive overall ratings for a home, following links between registrations |

---

## 7. Categories

### Eligibility reasons

The first test that fails decides the reason.

| Code | Meaning | Eligible |
|---|---|---|
| `eligible` | Passed all three tests | Yes |
| `not_registered` | No longer registered. Kept for history | No |
| `not_care_home` | CQC's care home field says no | No |
| `care_home_flag_missing` | CQC's field is blank. Listed for review, not guessed | No |

Locations outside the seven boroughs are not stored. They are counted in `records_outside_area`.

### Rating states

Every eligible home has exactly one state, decided in this order.

| Order | State | Rule |
|---|---|---|
| 1 | Outstanding, Good, Requires improvement or Inadequate | A current overall rating with one of these four values |
| 2 | Rated by service | No current overall rating, but at least one current service rating |
| 3 | No published rating | Neither of the above |

"Inherited rating" is an extra label, not a state. It can appear beside any published rating.

### Service groups

| Group | Rule |
|---|---|
| Nursing | Registered for care home service with nursing only |
| Residential | Registered for care home service without nursing only |
| Both | Registered for both. CQC's files list such a home as nursing only, so this group is empty unless the API shows otherwise |
| Needs review | Eligible, but registered for neither |

---

## 8. Metrics

"Homes" means eligible care homes in the latest published import. Every percentage is shown with the number of homes behind it.

| ID | Metric | Calculation |
|---|---|---|
| M1 | Care homes | Count of homes |
| M2 | Providers | Count of different providers with at least one home |
| M3 | Beds | Sum of `bed_count`. Show how many homes have no bed number |
| M4 | Rating distribution | Count of homes in each rating state |
| M5 | Good or Outstanding | Homes rated Good or Outstanding ÷ homes with an overall rating |
| M6 | Without an overall rating | Homes in state 2 or 3 ÷ all homes, with the two states also shown separately |
| M7 | Service split | Count of homes in each service group |
| M8 | Beds per 1,000 residents aged 75 and over | Beds in the borough ÷ residents aged 75 and over × 1,000 |
| M9 | Provider concentration | Beds run by the borough's five largest providers ÷ all beds in the borough |
| M10 | Improved and declined ratings | Count of changes in the `rating_changes` view between two dates, by direction |
| M11 | Openings | New registrations of homes in the period, except those with a linked earlier registration |
| M12 | Closures | Homes whose registration ended in the period, except those linked to a later registration |

### Limits to state beside the metrics

- **M5** leaves out homes that are rated by service. Always show M6 with it.
- **M8** includes beds in homes for younger adults, and people do not always move to a home in their own borough. It describes supply, not unmet need.
- **M9** uses CQC provider IDs. Companies in the same group can hold separate IDs, so true concentration may be higher.
- **M10** counts only genuine changes, as defined in `DATA_GOVERNANCE.md`.
- **M11 and M12** depend on CQC recording the link between registrations, and CQC says some cancellations are appearing late.

No metric is a forecast, and none is a CareIQ judgement of quality.

---

## 9. What CQC's files contain

Checked against the files dated 1 December 2026. The code keeps only the columns listed in `ingestion/careiq/config.py` and drops the rest as each file is read, including managers' names and telephone numbers.

| Field | Column in the care directory with filters |
|---|---|
| `cqc_location_id` | `Location ID` |
| `care_home_flag` | `Care home?` |
| `bed_count` | `Care homes beds` |
| Local authority | `Location Local Authority` |
| `latitude`, `longitude` | `Location Latitude`, `Location Longitude` |
| Overall rating and its date | `Location Latest Overall Rating`, `Publication Date` |
| Inherited rating | `Inherited Rating (Y/N)`. It does not name the earlier registration |
| `provider_type` | `Provider Ownership Type` |
| Dormant | `Dormant (Y/N)` |
| Dual registration | `Location Dual Registered`, and `Primary ID (Dual registration locations)`, which holds Y or N |

The files do not link a home to its earlier registration, and do not identify individual reports. Both must come from the API.

### Values in the rating column that are not ratings

`Not Rated`, `Not applicable`, `Insufficient evidence to rate`, `No Approved Rating`, `Not yet assessed`, `Evidence requirements partially / not yet scored`, `Regulations met` and `Not all regulations met`. A home with one of these goes to rating state 2 or 3. Any value not on this list stops publication.

### Dual registration and dormant homes

- **Dual registration:** one home registered under two providers, so it has two CQC IDs. CQC marks one as the primary, and says to leave out the other when measuring provision.
- **Dormant:** registered, but nobody is using the service.

The eligibility rule currently counts both. How they should be counted is an open question in `ROADMAP.md`.

---

## 10. Deferred

These are not created in V1: `profiles`, `saved_locations`, `saved_providers`, and any tables for saved searches or saved comparisons.
