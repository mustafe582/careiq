# CAREIQ
## Product Requirements

**Version:** 1.2 (31 December 2026)  
**Status:** Phase 0, foundation. See `ROADMAP.md` for the current phase  
**Release type:** Free, non-commercial portfolio project with no running costs  
**Initial market:** West Midlands, England  
**Primary data source:** Care Quality Commission (CQC)  
**Development approach:** AI-assisted, Claude Code-led  
**Product category:** Healthcare intelligence / Care sector analytics

---

# 1. EXECUTIVE SUMMARY

CareIQ is a care sector intelligence platform designed to consolidate publicly available information about registered care locations, providers, regulatory ratings and geographical distribution.

The platform will transform fragmented public information into an accessible, searchable and analytical environment.

CareIQ will initially cover the seven metropolitan boroughs of the West Midlands:

- Birmingham
- Coventry
- Dudley
- Sandwell
- Solihull
- Walsall
- Wolverhampton

The platform will serve two audiences:

**Public users**
- People researching care homes.
- Families comparing registered care providers.
- Individuals seeking information about local care provision.

**Professional users**
- Care home operators.
- Healthcare consultants.
- Investors and acquisition researchers.
- Local authorities.
- Researchers and sector analysts.

## Core product proposition

"One platform to explore, understand and analyse care homes in the West Midlands."

CQC regulates care in England only, so CareIQ must not claim UK coverage.

## Product objectives

1. Consolidate publicly available care home information.
2. Provide interactive geographical discovery.
3. Enable comparison of care homes and providers.
4. Analyse regulatory ratings and historical changes.
5. Identify geographical patterns and care provision gaps.
6. Establish an extensible data infrastructure for future AI-powered intelligence.

---

# 2. PRODUCT SCOPE

## 2.1 Approved V1 scope

| Module | V1 | Note |
|---|---|---|
| A. Overview dashboard | In | |
| B. Care Home Explorer | In | |
| C. Care home profiles | In | Registered managers are not named |
| D. Provider intelligence | In | No CareIQ portfolio score |
| E. Analytics and benchmarking | In | Leads with beds per 1,000 residents aged 75 and over |
| F. Comparison and export | In | Works without an account |
| G. Professional workspace | Deferred | After V1, if wanted |
| AI intelligence | Deferred | Post-V1 |
| Subscriptions, pricing and demo requests | Out | The site stays non-commercial |

## 2.2 V1 modules

### Module A: Overview Dashboard

The primary landing dashboard.

Display:

- Total eligible registered care locations.
- Number of distinct providers.
- Distribution of published CQC ratings.
- Service split in three groups: nursing, residential, and both.
- Geographic distribution across the seven boroughs.
- Recently published inspection and rating changes, where source data supports this.
- Last successful dataset refresh.

Provide geographical and rating filters.

All KPIs must be calculated from the underlying database, not manually entered.

### Module B: Care Home Explorer

The principal interactive discovery feature.

Requirements:

- Interactive map of the West Midlands.
- One marker per eligible registered location.
- Marker clustering at lower zoom levels.
- Marker styling based on published CQC rating.
- Search by care home name.
- Search by postcode.
- Search by provider.
- Filter by local authority.
- Filter by rating.
- Filter by service type.
- List and map views.
- Synchronised search results and map markers.
- Pagination for list results.

Clicking a marker should display a summary containing:

- Care home name.
- Address.
- Postcode.
- Provider.
- CQC rating.
- Service type.
- Link to official CQC information.

### Module C: Care Home Profiles

Each registered location should have an individual profile.

Required information:

**Identity**
- Location name.
- CQC location identifier.
- Address.
- Postcode.
- Local authority.
- Latitude and longitude.
- Registration status.

**Provider**
- Provider name.
- Provider identifier.
- Provider type where available.
- Number of associated registered locations within the platform.

**Regulatory information**
- Current published overall rating.
- Rating publication date where available.
- Inspection date.
- Individual key question ratings where available.
- Historical ratings where source records support them.
- Whether a rating was inherited from an earlier registration, with the original inspection date.
- Official CQC profile link.

Every home must show exactly one of these rating states:

- A published overall rating.
- "Rated by service": CQC gives no overall rating, but publishes ratings for individual services.
- "No published rating".

**Services**
- Registered service types.
- Number of registered beds.
- Relevant specialisms, including dementia care, where supported by the source data.

**Data transparency**
- Original source.
- Last imported date.
- Last verified date.
- Source record identifier.

Never infer missing ratings or inspection dates.

Registered managers are not named anywhere in CareIQ. Pins and coordinates must be labelled as approximate, because they mark the postcode and not the building.

### Module D: Provider Intelligence

Provide a consolidated view of care providers.

Requirements:

- Provider directory.
- Provider search.
- Provider profile.
- Associated registered locations.
- Geographic portfolio distribution.
- Rating distribution across locations.
- Provider comparisons.
- Location count.
- Historical rating changes where supported.

Provider-level ratings must not be calculated or presented as official CQC ratings.

V1 has no CareIQ portfolio score. Provider pages show the distribution of CQC's own ratings instead.

### Module E: Analytics and Benchmarking

Professional intelligence module.

Required analytical capabilities:

**Rating analysis**
- Distribution of ratings.
- Rating distribution by local authority.
- Rating distribution by service type.
- Outstanding and Good proportions.
- Unrated location proportions.

**Geographical analysis**
- Registered care locations by borough.
- Care home beds per 1,000 residents aged 75 and over. This is the lead provision measure.
- Provider concentration.
- Geographical coverage.

**Provider analysis**
- Number of locations per provider.
- Portfolio rating distribution.
- Comparison between providers.
- Geographic concentration.

**Historical analysis**
- Published rating changes.
- Changes in inspection information.
- New registrations and closures where source data supports reliable identification. A home that re-registers under a new CQC ID is neither.

Historical reporting must distinguish actual observed changes from changes caused by source-data corrections or changes in methodology.

### Module F: Comparison and Export

- Compare selected care homes or providers side by side.
- Hold the selection in the page address, so a comparison can be shared as a link.
- Export filtered results as a CSV file that includes the source, source date and attribution.
- Require no account.

### Module G: Professional Workspace (deferred)

Not part of V1. If it is approved later, it covers:

- Account registration and authentication.
- User dashboard.
- Saved care homes, providers, comparisons and search filters.

The public site must stay usable without an account.

---

# 3. PRODUCT DESIGN REQUIREMENTS

## 3.1 Design philosophy

CareIQ should look like a premium enterprise intelligence platform.

Design references:
- Palantir Foundry.
- Bloomberg Terminal, adapted for modern web usability.
- Linear.
- Stripe Dashboard.

Do not copy their branding or interfaces.

## 3.2 Visual identity

Approved direction: "Map room", a dark, map-led style.

- Product name: CareIQ.
- Background: Near-black green.
- Primary accent: Bright signal green, used sparingly.
- Text: Soft white, with grey-green for supporting text.
- Typography: IBM Plex Sans.
- Layout: Structured and data-focused, with the map leading the overview.

The approved screens are on the [mockup canvas](https://claude.ai/artifact/DwN6qg2mQsLXZDL7rQso4v), on the page "B. Map room, full set". Their data is invented and must never be used on the site.

### Colours

| Name | Value | Use |
|---|---|---|
| Night green | `#0B1613` | Page background |
| Panel | `#11201B` | Cards, lists, menus |
| Selected | `#1B342A` | Chosen items |
| Signal green | `#7FD1A6` | Buttons, bars, key rules |
| Link green | `#93E3BC` | Links |
| Main text | `#E6EFEA` | Headings and body |
| Quiet text | `#A9BDB3` | Labels, supporting text |
| Field line | `#6F877C` | Input borders |
| Rule | `#263C33` | Row dividers |

### Type sizes

| Use | Size |
|---|---|
| Large figures | 34 to 40 px |
| Page title | 27 to 36 px |
| Section heading | 19 to 24 px |
| Body | 15 px, or 16 px on profiles |
| Labels | 13 px |

### Rating markers

Every marker has its own shape, and always appears with its name in text or in a screen-reader label.

| Rating state | Shape | Colour |
|---|---|---|
| Outstanding | Diamond with O | `#E4F6EC` |
| Good | Circle with G | `#4FB488` |
| Requires improvement | Square with R | `#F0A93B` |
| Inadequate | Downward triangle with I | `#EC7B6A` |
| Rated by service | Three stacked bars | `#A3B7C7` |
| No published rating | Dashed circle with a dash | `#A9BDB3` |

### Dark style rules

- Do not use pure white for body text.
- Text must meet WCAG AA contrast against the surface it sits on.
- Show borough outlines when the map is zoomed out, and a darkened street map when zoomed in. Confirm this in Phase 2.
- V1 has one style. A light version is not planned.

Avoid:
- Generic hospital imagery.
- Excessive gradients.
- Oversized rounded cards everywhere.
- Cartoon illustrations.
- Excessive animations.
- Decorative charts without analytical purpose.

## 3.3 Main navigation

Primary navigation:

1. Overview
2. Explore
3. Care Homes
4. Providers
5. Analytics

Secondary navigation:

- About CareIQ.
- Data sources.
- Methodology.
- Privacy.
- Contact.

## 3.4 Responsive requirements

Desktop:
- Full analytical dashboard.
- Map and results displayed side by side.
- Expanded filtering.

Tablet:
- Adaptable map and list views.
- Collapsible filtering.

Mobile:
- Full-width map.
- Search-first experience.
- Bottom-sheet location details.
- Responsive provider and care home profiles.

Accessibility:
- Target WCAG 2.2 AA.
- Keyboard-accessible controls.
- Screen-reader-friendly map alternatives.
- Do not communicate CQC ratings using colour alone.

---

# 4. DATA STRATEGY

## 4.1 Primary source: Care Quality Commission

CQC is the authoritative source for regulated care location and provider information.

Official resource:

https://www.cqc.org.uk/about-us/transparency/using-cqc-data

Use both official routes in V1:

- **Downloads** give the full list of locations and are the basis for reconciliation.
- **The CQC API** adds past ratings, links between old and new registrations, inherited ratings, specialisms and coordinates.

`DATA_GOVERNANCE.md` lists every source, its licence and its refresh rules.

The ingestion pipeline must identify:

- Registered locations.
- Providers.
- Location identifiers.
- Provider identifiers.
- Addresses.
- Postcodes.
- Registration status.
- Regulated activities.
- Service types.
- Specialisms.
- Published ratings.
- Inspection information.

## 4.2 Eligibility rules

Do not classify every CQC location as a care home.

A location is an eligible care home when it passes three tests, in this order:

1. CQC lists it as currently registered.
2. CQC's own care home field says yes.
3. Its local authority is one of the seven boroughs.

This includes homes for younger adults and people with learning disabilities, so the site must not imply that every home is for older people.

Where a location provides multiple services, retain all relevant classifications.

Record the eligibility status and exclusion reason for every location in the seven boroughs. Count the rest of England in the import report only.

## 4.3 Geographical data

Use authoritative postcode and administrative geography reference data.

Potential resources:

- Office for National Statistics.
- ONS Postcode Directory.
- Ordnance Survey OpenData.
- Postcodes.io for supplementary postcode lookups.

Do not rely on a free geocoding endpoint for unrestricted bulk requests.

Decide borough membership from official ONS codes, never from the postal town.

Store:
- Postcode.
- Latitude.
- Longitude.
- Local authority code.
- Local authority name.
- Geocoding source.
- Geocoding timestamp.

## 4.4 Companies House enrichment

Not part of V1. Potential future integration:

https://developer.company-information.service.gov.uk/

Use this to enrich provider information where reliable company identifiers and matching evidence exist.

Do not assume a CQC provider and a Companies House company are the same legal entity based solely on similar names.

Preserve match confidence and source references.

## 4.5 Data governance

Every imported record should have:

- Source system.
- Source record identifier.
- Import batch identifier.
- Source publication date where available.
- Import timestamp.
- Data version.

Preserve original source values where practical.

Record transformations and normalisation separately.

Respect source licensing, attribution and redistribution requirements.

Clearly label CareIQ as an independent platform and not an official CQC service.

---

# 5. TECHNICAL ARCHITECTURE

See `ARCHITECTURE.md` for the technology stack, data flow, folder structure and design decisions.

---

# 6. DATABASE SCHEMA

See `DATA_DICTIONARY.md` for tables, fields, rating states and metric definitions.

---

# 7. APPLICATION ROUTES

See the routes section of `ARCHITECTURE.md`. Every V1 route is public.

---

# 8. DEVELOPMENT ROADMAP

See `ROADMAP.md` for phases, deliverables, gates and the current status.

| Phase | Name |
|---|---|
| 0 | Foundation |
| 1 | Data pipeline |
| 2 | Core site |
| 3 | Analytics |
| 4 | Launch |
| Post-V1 | Accounts and workspace, then AI intelligence |

---

# 9. TESTING STRATEGY

See `TESTING.md`.

---

# 10. SUCCESS METRICS

## Initial product metrics

- Percentage of eligible West Midlands care locations successfully imported.
- Percentage of locations with validated coordinates.
- Percentage of records with published ratings.
- Map interaction performance.
- Data refresh reliability.

V1 collects no visitor data, so it does not measure returning users or search behaviour.

## Portfolio metrics

- The public site and repository can be opened from a single link.
- Every figure on the site can be traced to its source.
- Running cost stays at zero.

## Commercial metrics

None apply to V1. They would need to be set if CareIQ ever became a commercial product.

---

# 11. COMMERCIAL ROADMAP

This section records future possibilities only. V1 is non-commercial, and the free Vercel plan does not allow commercial use. Moving past Stage 1 needs separate approval, including for the running costs it would bring.

### Stage 1: Public discovery

Make the West Midlands care home directory freely accessible.

Use it to attract users and demonstrate the product.

### Stage 2: Professional intelligence

Introduce professional subscriptions with enhanced analytics, provider benchmarking, saved research and export functionality.

### Stage 3: Enterprise

Introduce:

- Multi-user workspaces.
- Provider portfolio monitoring.
- Advanced benchmarking.
- Scheduled reports.
- Additional geographical coverage.
- Custom data integrations.

Indicative pricing should be tested with real prospective customers before being adopted.

---

# 12. NON-NEGOTIABLE PRODUCT PRINCIPLES

1. Official source data takes precedence over AI-generated interpretations.
2. Every regulatory claim must be traceable to its source.
3. Never fabricate missing information.
4. Distinguish location-level and provider-level information.
5. Distinguish current information from historical information.
6. Make data freshness visible.
7. Preserve source identifiers.
8. Respect source licensing and attribution.
9. Do not present CareIQ as an official CQC or NHS product.
10. Do not make clinical or safety recommendations based on provider ratings.
11. Build for national scalability from the beginning.
12. Prioritise accuracy and reliability over decorative functionality.

---

# 13. DEFINITION OF V1 COMPLETE

CareIQ V1 is complete when:

- All seven West Midlands local authorities are supported.
- Eligible registered care homes can be discovered.
- The interactive map works.
- Search and filtering work.
- Individual care home profiles work.
- Provider profiles work.
- CQC ratings are displayed accurately.
- Historical information is represented appropriately.
- Analytics are reconciled with source data.
- Comparison and CSV export work without an account.
- Every public page works while the database is paused.
- Running cost is zero.
- The application is responsive.
- Automated tests pass.
- The application is deployed publicly.
- Data provenance and methodology are documented.

Accounts, the professional workspace and AI intelligence are deliberately excluded from this completion definition.

---

# 14. CHANGE LOG

## Version 1.2, 31 December 2026

| Section | Change |
|---|---|
| 3.2 | Replaced the light visual identity with the approved dark "Map room" style. Added colours, type sizes and rating markers |

## Version 1.1, 31 December 2026

Approved by the founder after the readiness assessment.

| Section | Change |
|---|---|
| Header | Split the technical content into separate documents. Recorded the release as a free portfolio project |
| 1 | Replaced the claim of UK coverage with the West Midlands |
| 2 | Added the approved scope. Deferred the professional workspace, moved comparison and export into V1, removed the portfolio score, and made beds per 1,000 residents aged 75 and over the lead measure in place of locations per population and provision density |
| 2, Module C | Added the three rating states and inherited ratings. Ruled out naming registered managers |
| 3 | Removed My Workspace from the navigation |
| 4 | Added the CQC API to V1 and replaced the outline eligibility guidance with a three-step rule |
| 5 to 9 | Moved to `ARCHITECTURE.md`, `DATA_DICTIONARY.md`, `ROADMAP.md` and `TESTING.md` |
| 8 | Renamed the AI stage Post-V1 and placed launch before it |
| 10 and 11 | Removed measures that need visitor tracking. Marked the commercial content as future only |
| 13 | Removed accounts from the definition of V1 complete. Added the zero-cost and paused-database tests |

**END OF PRODUCT SPECIFICATION**
