# CareIQ Roadmap

**Last updated:** 31 December 2026

---

## Current phase: Phase 1, Data pipeline

The founder approved the Phase 0 gate and the start of Phase 1 on 31 December 2026.

**Allowed now:** the work listed under Phase 1 below, and the packages it needs.

**Not allowed yet:**

- Website code.
- Setting up Vercel.
- Anything with a running cost.

Phase 2 starts only when the founder approves the Phase 1 gate and the approval is recorded in the decision log below.

---

## Phases

| Phase | Name | Status |
|---|---|---|
| 0 | Foundation | Complete |
| 1 | Data pipeline | In progress |
| 2 | Core site | Not started |
| 3 | Analytics | Not started |
| 4 | Launch | Not started |
| Post-V1 | Accounts and workspace, then AI intelligence | Deferred |

### Phase 0: Foundation

- [x] Readiness assessment
- [x] Seven founding decisions approved
- [x] `PRD.md` and `CLAUDE.md` corrected
- [x] `ARCHITECTURE.md`, `DATA_DICTIONARY.md`, `DATA_GOVERNANCE.md`, `TESTING.md` and `ROADMAP.md` drafted
- [x] Documents approved by the founder
- [x] Visual design mocked up: overview, map explorer, care home profile, phone explorer, colours, type and rating markers
- [x] Visual design approved by the founder
- [x] Public GitHub repository created

**Gate:** the founder approves the documents and the visual design.

### Phase 1: Data pipeline

- [ ] CQC API key obtained, and live fields compared with `DATA_DICTIONARY.md`
- [ ] Depth of past ratings tested on a sample of homes
- [ ] Database created from migrations
- [x] Import of CQC's two directory files, with validation
- [ ] CQC API and ONS imports, with validation
- [x] Eligibility and rating states
- [ ] Links between registrations
- [x] Data quality report, first version
- [ ] Published files and weekly schedule

**Gate:** eligible homes reconcile to the CQC file, and a repeat import changes nothing.

### Phase 2: Core site

- [ ] Layout, navigation and design components
- [ ] Overview dashboard
- [ ] Explorer with map, list, search and filters
- [ ] Care home and provider profiles
- [ ] Methodology, data sources, about, privacy and contact pages

**Gate:** the list and map agree, and every page works with the database paused.

### Phase 3: Analytics

- [ ] Rating, borough and provider analysis
- [ ] Rating history, if the Phase 1 test supports it
- [ ] Comparison links
- [ ] CSV export

**Gate:** every figure reconciles to a documented query.

### Phase 4: Launch

- [ ] Accessibility, security and speed checks
- [ ] Licence wording confirmed with each publisher's page
- [ ] Review of providers who may be individuals
- [ ] Twenty homes compared by hand with CQC's website
- [ ] README with screenshots, design decisions and the independence statement
- [ ] Public deployment
- [ ] LinkedIn post

**Gate:** all tests pass, and sources and disclaimers are in place.

### Post-V1

Each needs separate approval, including any running costs.

- Accounts and professional workspace.
- AI intelligence. It must use controlled access to structured data, link its answers to evidence, and never invent ratings, inspections or findings.
- Companies House enrichment.
- More areas of England.

---

## Accounts needed

| Account | Needed in | Plan |
|---|---|---|
| GitHub | Phase 0 | Free, public repository |
| CQC developer portal | Phase 1 | API key |
| Supabase | Phase 1 | Free |
| Vercel | Phase 2 | Hobby |

---

## Decision log

| Date | Decision | Approved by |
|---|---|---|
| 31 December 2026 | No running costs. CareIQ is a non-commercial portfolio project | Founder |
| 31 December 2026 | Accounts and the professional workspace are deferred until after V1 | Founder |
| 31 December 2026 | Use the CQC API in V1 as well as the downloads | Founder |
| 31 December 2026 | Define a care home by CQC's own care home field | Founder |
| 31 December 2026 | Build public pages in advance at each weekly refresh | Founder |
| 31 December 2026 | Lead with beds per 1,000 residents aged 75 and over | Founder |
| 31 December 2026 | No CareIQ portfolio score for providers | Founder |
| 31 December 2026 | Registered managers' names are not stored or published | Founder |
| 31 December 2026 | The GitHub repository is public | Founder |
| 31 December 2026 | The Phase 0 documents are approved | Founder |
| 31 December 2026 | The site is built from published data files, not from a database connection | Founder |
| 31 December 2026 | V1 has no visitor tracking | Founder |
| 31 December 2026 | Provider concentration is the share of a borough's beds run by its five largest providers | Founder |
| 31 December 2026 | Publication stops if the number of homes in a borough changes by more than 5% in one import, until a person confirms it | Founder |
| 31 December 2026 | The visual design is the dark "Map room" style (option B) | Founder |
| 31 December 2026 | Phase 1 may start | Founder |

---

## Open questions

| Question | Resolve in |
|---|---|
| Should a home registered under two providers count once or twice? | Phase 1, founder to decide |
| Should dormant homes count in the totals? | Phase 1, founder to decide |
| How far back do the API's past ratings go? | Phase 1 |
| Do the live API's fields match its older documentation? | Phase 1 |
| Does a weekly import stop the free database from pausing? | Phase 1 |
| Does CQC state which assessment framework a rating used? | Phase 1 |
| Can street map tiles be darkened clearly, at no cost and within the tile provider's terms? | Phase 2 |
| When does CQC's new adult social care framework start? | Check at each gate |

---

## Development log

| Date | Work |
|---|---|
| 31 December 2026 | Readiness assessment completed and approved. Specification and instructions corrected. Five supporting documents drafted and approved. Design mockups drafted with sample data, four options compared, and option B approved. Repository created. No application code written |
| 31 December 2026 | First import of CQC's files dated 1 December 2026. 749 registrations and 21,197 beds, matching a direct count of the file. All blocking checks passed. Found 15 homes registered twice (1,171 beds counted twice) and 20 dormant homes. The checks for borough postcodes and for changes of more than 5% are not built yet |
