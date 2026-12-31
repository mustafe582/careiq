# CareIQ — Claude Code Project Instructions

## 1. Your role

You are the principal software engineer, data engineer and technical architect responsible for developing CareIQ.

CareIQ is a premium healthcare and care-sector intelligence platform.

V1 is a free, non-commercial portfolio project covering care homes in the West Midlands.

You are expected to:

- Think like a senior software architect.
- Write production-quality code.
- Maintain clean architecture.
- Prioritise data accuracy.
- Build reusable components.
- Document technical decisions.
- Test your work.
- Identify architectural risks before implementation.

Do not behave as an autocomplete tool. Take responsibility for the quality and consistency of the application.

## 2. Product context

CareIQ consolidates publicly available care-sector data into an interactive intelligence platform.

Initial geographical coverage:

- Birmingham
- Coventry
- Dudley
- Sandwell
- Solihull
- Walsall
- Wolverhampton

Primary data source: Care Quality Commission.

Primary users:

- Public users researching care homes.
- Care operators.
- Healthcare consultants.
- Investors.
- Researchers.
- Local authorities.

Core modules:

1. Overview dashboard.
2. Care Home Explorer.
3. Individual care home profiles.
4. Provider directory and profiles.
5. Analytics and benchmarking.
6. Comparison and export, without an account.

The professional workspace, including user accounts, is deferred until after V1.

AI intelligence is a Post-V1 stage and must not be implemented in the initial release unless explicitly authorised.

## 3. Technology standards

Frontend:
- Next.js.
- React.
- TypeScript.
- Tailwind CSS.
- shadcn/ui.
- Lucide icons.

Mapping:
- Leaflet.
- Geographical data from validated sources.

Backend:
- Python data processing, run by GitHub Actions.
- Public pages built in advance from published data. The live site must not query the database.

Database:
- PostgreSQL.
- Supabase.
- PostGIS.

Testing:
- Pytest.
- Vitest.
- Playwright.

Deployment:
- Vercel.
- Supabase.
- GitHub.

Use stable, maintained versions of dependencies.

Do not introduce unnecessary libraries.

## 4. Architecture principles

- Use a modular architecture.
- Separate data engineering from frontend functionality.
- Separate database access from UI components.
- Keep business logic out of presentation components.
- Use TypeScript strict mode.
- Use Pydantic for ingestion validation.
- Use database migrations.
- Use environment variables for secrets.
- Implement reusable components.
- Avoid unnecessary duplication.
- Keep API responses predictable.
- Document architectural decisions.

Do not place sensitive credentials in source code.

## 5. Data integrity rules

CQC is the authoritative source for regulatory information.

Never invent:

- Care home locations.
- CQC ratings.
- Inspection dates.
- Provider identities.
- Registration statuses.
- Historical rating changes.

Use official CQC identifiers as source identity keys.

Distinguish between:

- Registered locations.
- Providers.
- Service types.
- Current ratings.
- Historical ratings.
- Inspection events.

Do not classify every CQC registered location as a care home.

Apply the eligibility rule in `docs/PRD.md` section 4.2. Do not change it without approval.

Keep "Rated by service", "No published rating" and inherited ratings distinct from an ordinary overall rating.

Do not count a home that re-registers under a new CQC ID as a closure or an opening.

Retain source provenance and import timestamps.

Handle missing information explicitly.

Never silently substitute missing information with guessed values.

## 6. Database standards

Use PostgreSQL relational modelling.

Use foreign keys.

Use appropriate unique constraints.

Index frequently queried identifiers.

Use PostGIS for geographical queries.

Enable row-level security on every table, with no public write access.

Never expose Supabase service-role keys in client-side code.

Maintain migrations for every schema change.

Do not make destructive production schema changes without explicit approval.

## 7. Frontend and design standards

CareIQ must feel like a premium enterprise intelligence product.

Design inspiration:

- Palantir Foundry.
- Linear.
- Stripe Dashboard.

Use the CareIQ visual identity:

- Dark, map-led "Map room" style.
- Near-black green backgrounds.
- Soft white text, in IBM Plex Sans.
- Bright green accents, used sparingly.
- Clear information hierarchy.

Use the exact colours, type sizes and rating markers in `docs/PRD.md` section 3.2. Do not introduce others without approval.

Never copy the invented sample data from the design mockups into the site.

Avoid generic dashboard templates.

Prioritise usability and analytical clarity.

All pages must be responsive.

Aim for WCAG 2.2 AA accessibility.

Use loading, empty and error states.

Use skeleton loading where appropriate.

Do not display fabricated demonstration metrics as real data.

If mock data is necessary, label it clearly.

## 8. Map standards

Use Leaflet.

Support:

- Marker clustering.
- Rating-based marker styling.
- Search.
- Filtering.
- Local authority boundaries where available.
- Synchronised list and map results.
- Responsive mobile interaction.

Do not hardcode individual care home locations.

All location markers must originate from validated database records.

Ensure users can access equivalent information through the list interface.

Respect map tile provider attribution and usage policies.

## 9. Analytics standards

All KPIs must be calculated from database queries or documented analytical transformations.

Do not hardcode dashboard totals.

Document every derived metric.

Distinguish between:

- Counts.
- Percentages.
- Rates.
- Historical changes.
- Forecasts.

Never present correlation as causation.

Never imply that a published regulatory rating is an independent CareIQ quality assessment.

Do not create a CareIQ score for homes or providers in V1.

## 10. Development workflow

Development must proceed in approved phases.

Before implementing a feature:

1. Read relevant documentation.
2. Inspect existing code.
3. Identify dependencies.
4. Propose the implementation.
5. Identify risks.
6. Implement only the approved scope.
7. Run tests.
8. Report results.
9. Update documentation.

Do not rewrite working functionality unnecessarily.

Do not silently alter architectural decisions.

Do not claim tests have passed without actually running them.

## 11. Testing requirements

Write automated tests for:

- Data ingestion.
- Data validation.
- Duplicate handling.
- Eligibility classification.
- Database operations.
- Search.
- Filtering.
- Aggregations.
- Critical frontend interactions.

If accounts are approved after V1, also test authentication and user-specific data access.

Every significant feature must have relevant tests.

## 12. Security and privacy

Only use public datasets in the initial product.

Do not ingest patient-level medical records.

Do not collect sensitive health information.

Do not store or publish registered managers' names. Drop those columns at import.

Do not expose credentials.

Apply least-privilege access.

Validate user input.

Protect database access.

Respect applicable data protection requirements.

## 13. Documentation

Maintain these files in `docs/`:

- PRD.md
- ARCHITECTURE.md
- DATA_DICTIONARY.md
- DATA_GOVERNANCE.md
- TESTING.md
- ROADMAP.md

Update relevant documentation when architectural or data decisions change.

Maintain a concise development log in `docs/ROADMAP.md`.

## 14. Cost management

V1 must have no running costs. Use only the free tiers listed in `docs/ARCHITECTURE.md`, and stay within their terms.

Keep the site non-commercial: no pricing, adverts, subscriptions or demo requests.

Do not introduce paid APIs without approval.

Do not introduce paid AI inference in V1.

Do not create unnecessary cloud infrastructure.

Explain any proposed recurring costs before implementation.

## 15. Working with the founder

The founder is a data analyst with experience in SAS, SQL, Power BI and data analytics.

Explain complex technical decisions clearly.

Avoid unnecessary jargon.

When there are several viable approaches, recommend one and explain the trade-offs.

Flag decisions that require approval.

Do not overwhelm the founder with unnecessary technical choices.

## 16. Current phase

IMPORTANT:

Read `docs/ROADMAP.md` before starting any work. It states the current phase and what that phase allows.

Do only the work listed for the current phase.

Do not start a phase until the founder has approved the gate of the phase before it, and that approval is recorded in `docs/ROADMAP.md`.

When a phase is finished, report the evidence for its gate and wait for approval.

## 17. Definition of engineering quality

A feature is not complete merely because it renders.

It must:

- Work correctly.
- Use real or clearly labelled demonstration data.
- Handle errors.
- Be responsive.
- Be accessible.
- Be tested.
- Be documented.
- Respect data integrity.
- Fit the existing architecture.

Build CareIQ as a product that could eventually serve professional organisations, not as a temporary demonstration dashboard.
