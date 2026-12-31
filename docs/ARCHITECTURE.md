# CareIQ Architecture

**Version:** 1.0 (31 December 2026)
**Status:** Approved 31 December 2026

This document explains how CareIQ is put together and why. `PRD.md` says what it must do. `DATA_DICTIONARY.md` defines the tables and metrics.

---

## 1. Overview

CareIQ is a website built in advance from checked data. Once a week, a Python job imports CQC data, checks it, stores it in PostgreSQL and publishes a set of data files. The website is rebuilt from those files.

The live site never contacts the database, so it keeps working when the free database is paused.

```
CQC downloads      CQC API      ONS data
      |               |             |
      +-------+-------+-------------+
              |
              v
   Weekly GitHub Actions job (Python)
   import -> validate -> classify -> link
              |
              v
   PostgreSQL + PostGIS (Supabase)
   history, provenance, metrics
              |
              v
   Quality checks -- fail --> stop, keep the current site
              |
             pass
              v
   Published data files, committed to GitHub
              |
              v
   Vercel rebuilds the site (Next.js)
              |
              v
   Visitor's browser: pages, map, search, comparison
```

---

## 2. Design decisions

| ID | Decision | Reason | Consequence |
|---|---|---|---|
| A1 | Build public pages in advance | Free, fast, and unaffected by a paused database | Data is up to a week old. Every page shows its source date |
| A2 | Pass data to the site as published files, not database queries | The site can be rebuilt even while the database is paused, and each refresh leaves a visible history in GitHub | The files must contain only data that is safe to publish |
| A3 | Use CQC downloads and the CQC API together | Downloads give the full list. The API adds past ratings and links between registrations | A CQC API key is needed |
| A4 | Keep one ratings table and calculate changes from it | Two stored copies of history could disagree | Rating changes are a database view |
| A5 | Search and filter in the browser | No search service to run or pay for | The search file must stay small. See section 9 |
| A6 | Hold comparisons in the page address | Can be shared, and needs no account | The number of homes compared at once is limited |
| A7 | Use CQC IDs in page addresses | Stable and traceable to the source | A re-registered home gets a new address. The old page links to the new one |
| A8 | Use Pandas for data processing | The dataset is small, and Pandas is widely used | Polars is not used |
| A9 | No accounts in V1 | Removes personal data, sign-in risk and dependence on a live database | Workspace tables are not created |
| A10 | Public GitHub repository | Free automation, and the code can be shown to employers | Secrets and raw downloads must never be committed |

The founder approved these decisions on 31 December 2026.

---

## 3. Technology

| Area | Choice |
|---|---|
| Website | Next.js, React, TypeScript in strict mode |
| Styling | Tailwind CSS, shadcn/ui, Lucide icons |
| Map | Leaflet with marker clustering |
| Data processing | Python 3.13, Pandas, Pydantic. `python-calamine` reads CQC's spreadsheet files |
| Database | PostgreSQL with PostGIS, on Supabase |
| Automation | GitHub Actions |
| Hosting | Vercel |
| Testing | Pytest, Vitest, Playwright, ESLint |

Exact versions are chosen and fixed when each part is first set up: data tools in Phase 1, website tools in Phase 2. Use current stable releases, and commit the lock files. The data tools are fixed in `ingestion/constraints.txt`.

---

## 4. Weekly refresh

1. **Start.** Open an import batch. Record the source files and their dates.
2. **Fetch.** Download the CQC files. Call the API for care homes in the seven boroughs.
3. **Check the layout.** Stop if an expected column or field is missing or renamed.
4. **Remove excluded fields.** Drop registered managers' names before anything is stored.
5. **Validate.** Check every record with Pydantic. Reject bad records and log the reason.
6. **Classify.** Apply the eligibility rule and record each exclusion reason.
7. **Link.** Connect re-registered homes to their earlier records.
8. **Load.** Write everything in one transaction, so that a failure changes nothing.
9. **Check quality.** Run the publishing checks in `DATA_GOVERNANCE.md`.
10. **Publish.** Export the site files and rating history, and commit them. Vercel then rebuilds the site.

The job can also be started by hand. Schedule it away from the start of the hour, when GitHub says delays are more likely.

### When something fails

| Failure | What happens |
|---|---|
| CQC file or API unavailable | Stop. The current site stays up with its existing date |
| Column or field layout changed | Stop. Nothing is loaded |
| Database paused | Stop. Resume it from the Supabase dashboard, then run the job again |
| Publishing check fails | Data stays in the database but is not published |
| Website build fails | Vercel keeps serving the previous version |

---

## 5. Published files

| File | Contents | Used by |
|---|---|---|
| Homes | One record per eligible home, with ratings, services and sources | Care home profiles |
| Providers | One record per provider with an eligible home | Provider profiles |
| Search index | ID, name, postcode, borough, provider, services, rating state, coordinates | Explorer, directories |
| Metrics | Every dashboard and analytics figure | Overview, Analytics |
| Rating history | All known ratings per home, with report dates | Profiles, Analytics, backup |
| Boundaries | Simplified outlines of the seven boroughs | Map |
| Release details | Import batch, source dates, record counts, check results | Every page footer, Data sources page |

Metrics are calculated in the database and exported. The website displays them and never recalculates them.

---

## 6. Folder structure

```
careiq/
├── CLAUDE.md
├── README.md
├── .env.example
├── .github/workflows/     Weekly refresh, automated tests
├── web/
│   ├── app/               Routes
│   ├── components/        Reusable interface parts
│   ├── features/          Explorer, profiles, analytics, comparison
│   ├── lib/               Loading published data, formatting
│   └── tests/
├── ingestion/
│   ├── careiq/            The Python package
│   │   ├── sources/       CQC downloads, CQC API, ONS
│   │   ├── pipeline/      Classify, link, load, publish
│   │   └── validation/    Pydantic models, quality checks
│   └── tests/
├── database/
│   ├── migrations/
│   └── views/             Metrics and rating changes
├── data/
│   ├── raw/               Not committed
│   └── published/         Committed by the weekly refresh
└── docs/
```

This replaces the structure in version 1.0 of the specification. `packages/shared` is dropped because there is only one application, and `apps/web` becomes `web`.

---

## 7. Routes

Every V1 route is public.

| Route | Page |
|---|---|
| `/` | Landing page |
| `/overview` | Intelligence dashboard |
| `/explore` | Map and list |
| `/care-homes` | Care home directory |
| `/care-homes/[cqcLocationId]` | Care home profile |
| `/providers` | Provider directory |
| `/providers/[cqcProviderId]` | Provider profile |
| `/analytics` | Analysis and benchmarking |
| `/compare` | Side-by-side comparison |
| `/methodology` | Rules and metric definitions |
| `/data-sources` | Sources, dates and licences |
| `/about` | About CareIQ |
| `/privacy` | Privacy |
| `/contact` | Contact |

`/workspace`, `/login` and `/register` are deferred with accounts.

The contact page uses a link, such as a LinkedIn profile. A contact form would collect visitors' personal data.

---

## 8. Map

- Use OpenStreetMap tiles with visible attribution. Keep the tile address in a setting, so that the provider can be changed.
- Do not download tiles in bulk or in advance.
- Show the rating state with a shape or label as well as a colour.
- Separate pins that share a postcode, so that each can be selected.
- Label pins as approximate.
- Offer the same results as a list that works with a keyboard and a screen reader.

---

## 9. Quality targets

These are proposed targets, to be confirmed against real data in Phase 2.

| Target | Value |
|---|---|
| Search index, compressed | Under 300 KB |
| Main content visible on a mid-range phone | Within 2.5 seconds |
| Filter response | Within 200 milliseconds |
| Accessibility | WCAG 2.2 AA |

---

## 10. Security

- The website holds no database address or key.
- The CQC key and database password are stored as GitHub Actions secrets. `.env.example` lists names only.
- Row-level security is enabled on every table, with no public policies. Supabase's automatic data API is switched off if the project settings allow it.
- The refresh job uses its own database account, limited to CareIQ tables. Migrations use a separate one.
- Turn on GitHub secret scanning before the first commit that touches a real key.
- Workflows triggered by outside contributors must not have access to secrets.

---

## 11. Free-tier limits

Checked on 31 December 2026.

| Service | Limit | Response |
|---|---|---|
| Vercel Hobby | Personal or non-commercial use. 100 GB data transfer a month. Vercel may remove projects without notice | Keep the site non-commercial. It can be rebuilt on another host from the repository |
| Supabase Free | 500 MB database. Pauses after 1 week of inactivity. No automatic backups | Store full records for the seven boroughs only. Export rating history on every refresh |
| GitHub Actions | Free on standard runners for public repositories. Schedules stop after 60 days without repository activity | Each successful refresh commits files |
| OpenStreetMap tiles | Best-effort service, with no guarantee | Keep the provider changeable |

---

## 12. Open technical questions

| Question | Resolve in |
|---|---|
| Does a weekly import count as enough activity to stop Supabase pausing? | Phase 1. If not, the project must be resumed by hand before a refresh. The public site is unaffected |
| How far back do the API's past ratings go? | Phase 1, on a sample of West Midlands homes |
| Do the live API's fields match its older documentation? | Phase 1, with the first live response |
| How large are the published files? | Phase 1, before the website is designed around them |
