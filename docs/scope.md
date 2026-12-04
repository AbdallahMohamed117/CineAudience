# Release Strategy Tracking Platform: Scope (Template)

## 1. Problem Statement

Studios choose a release strategy for each film (wide theatrical, limited or platform, theatrical then premium VOD then streaming, or direct-to-streaming), but the landscape keeps shifting. Theatrical windows are shrinking, day-and-date releases come and go, and streaming deals change. A one-off study goes stale within months. This project builds a continuously updated data platform that tracks films from 2022 to the present through their release lifecycle (release events, weekly box office, rating snapshots, streaming chart positions) and keeps a current view of how each release strategy is performing, for which kinds of films, and how films currently in release are tracking against comparable films.

**Questions:**

1. **Landscape:** Which release strategies have been used since 2022, for which kinds of films (budget, genre, franchise status, distributor), and how is that mix shifting over time?
2. **Strategy comparison:** For a given film profile, how have outcomes differed across strategies among comparable films, with what uncertainty?
3. **Live tracking:** For films currently in release, how are they performing at each point in their life compared with comparable films released the same way?
4. **Early signals:** Do early audience ratings and their trajectory from theatrical to digital predict later performance, and how soon is the signal reliable?
5. **Stability:** As new data arrives each month, how much do the conclusions in questions 2 to 4 change?

## 2. Definitions

| Term | My definition |
|---|---|
| Release strategy (taxonomy and assignment rules) | TBD |
| Wide release | Global Release |
| Outcome (per strategy) | TBD <!-- streaming-only films have no public revenue --> |
| ROI (formula and approximation) | TBD |
| Comparable films | TBD |
| Early rating window | TBD |
| Overperformer | TBD |
| Currently in release | TBD |
| Theatrical window | TBD |
| Tracked film | TBD |

## 3. Scope by Data Engineering Lifecycle Stage

### 3.1 Generation (source systems)

| Source | What it provides | Access (API / download / scrape) | Update frequency | Backfillable? | Cost / limits / license | Known quirks |
|---|---|---|---|---|---|---|
| TBD | <!-- release events: dates and types per region --> | TBD | TBD | TBD | TBD | TBD |
| TBD | <!-- box office: weekly --> | TBD | TBD | TBD | TBD | TBD |
| TBD | <!-- ratings: cinema and digital --> | TBD | TBD | TBD | TBD | TBD |
| TBD | <!-- streaming chart positions --> | TBD | TBD | TBD | TBD | TBD |
| TBD | <!-- budget and film attributes: genre, franchise, distributor --> | TBD | TBD | TBD | TBD | TBD |

### 3.2 Ingestion

- [ ] Batch vs. streaming decision: TBD <!-- likely batch; justify -->
- [ ] Full load vs. incremental load: TBD
- [ ] **Refresh cadence per source:** TBD <!-- e.g., daily ratings and charts, weekly box office, monthly metadata -->
- [ ] **Tracked set rule:** TBD <!-- which films get frequent snapshots (in active release) vs. sparse (older films) -->
- [ ] **Scheduled snapshots:** capture ratings and chart positions on a recurring schedule, to build history
  - [ ] Snapshot frequency: TBD
  - [ ] Backfill strategy, per source: TBD <!-- release dates and box office can be backfilled, ratings and chart positions cannot -->
- [ ] Handling of API failures, rate limits, retries, schema drift: TBD
- [ ] Raw data preserved unchanged (immutable landing zone): TBD
- [ ] Schema validation at the boundary (see data contracts, section 4.1)

### 3.3 Storage

- [ ] Storage layers: TBD <!-- raw / staging / marts, or bronze / silver / gold -->
- [ ] Storage technology: TBD <!-- object storage, Postgres, DuckDB, warehouse -->
- [ ] File / table formats: TBD <!-- Parquet, Iceberg / Delta if time travel is needed -->
- [ ] Modeling of history: TBD <!-- append-only snapshot tables, slowly changing dimensions -->
- [ ] Retention policy: TBD

### 3.4 Transformation

- [ ] Cleaning and standardization (rating scales, currencies, dates, regions): TBD
- [ ] **Entity resolution (film matching across sources):**
  - [ ] Matching approach: TBD <!-- deterministic IDs first, then fuzzy / probabilistic -->
  - [ ] Hand-labelled evaluation sample (size: TBD)
  - [ ] Precision and recall measured and reported
  - [ ] Handling of unmatched and ambiguous records: TBD
  - [ ] Match results versioned so analysis is reproducible
- [ ] **Release strategy classification:** rule, where it lives, how it is versioned: TBD
- [ ] **Comparable-film logic:** rule, where it lives, how it is versioned: TBD
- [ ] **Expected-performance baseline** used for live tracking: TBD
- [ ] Modeling approach: TBD <!-- dimensional / star schema, e.g., film dimension plus release-event, box-office, rating-snapshot and chart facts -->
- [ ] Transformation tooling: TBD <!-- SQL, dbt, Python -->
- [ ] Financial normalization (e.g., inflation adjustment): TBD

### 3.5 Serving

- [ ] Analytics per the analysis plan (section 5)
- [ ] Dashboard: TBD <!-- Streamlit / Metabase / Superset / custom -->
- [ ] API: TBD <!-- optional -->
- [ ] Views needed:
  - [ ] Strategy landscape (Q1): TBD
  - [ ] Strategy comparison (Q2): TBD
  - [ ] Films in release vs. comparables (Q3): TBD
  - [ ] Signal reliability over time (Q4): TBD
  - [ ] Conclusion stability across refreshes (Q5): TBD
  - [ ] Data quality and freshness status: TBD
- [ ] Reverse ETL / ML serving: <!-- likely out of scope; state it in section 6.2 -->

## 4. Scope by Undercurrent

<!-- These span every stage above. Decide how far you go in each. -->

| Undercurrent | What it means for this project | In scope? |
|---|---|---|
| **Security** | Secrets management for API keys, least-privilege access, no credentials in the repo | TBD |
| **Data management** | Data contracts, quality tests, lineage, metadata / data dictionary, source licensing and compliance (section 4.1) | TBD |
| **DataOps** | CI with data checks (4.2), CD, observability, alerting, incident handling | TBD <!-- likely in scope by default --> |
| **Data architecture** | Architecture diagram, trade-off analysis, decisions log (section 9) | TBD |
| **Orchestration** | Scheduled DAGs, dependencies, backfills, idempotent re-runs: TBD <!-- Airflow / Dagster / Prefect --> | TBD <!-- likely in scope by default --> |
| **Software engineering** | Code structure, version control, unit and integration tests, containerization, infrastructure as code (4.3) | TBD |

### 4.1 Data Contracts & Observability

**Data contracts**

- [ ] Schema defined per source and per internal layer: TBD <!-- field names, types, nullability, allowed ranges -->
- [ ] Enforcement point(s): TBD <!-- at ingestion, between layers, before serving -->
- [ ] Behavior on violation: TBD <!-- fail the run, quarantine bad rows, alert -->
- [ ] Schema drift detection for external sources
- [ ] Contract versioning and change process: TBD

**Data quality tests**

- [ ] Tooling: TBD <!-- dbt tests, Great Expectations, Soda -->
- [ ] Test categories: TBD <!-- freshness, completeness, uniqueness, valid ranges, referential integrity, volume anomalies -->
- [ ] Quality thresholds (e.g., match rate, null rate, snapshot gap tolerance): TBD

**Observability**

- [ ] Lineage: TBD
- [ ] Pipeline metrics: TBD <!-- run duration, rows in/out, failure counts, freshness -->
- [ ] Alerting channel and rules: TBD
- [ ] Data quality status visible on the dashboard or a status page: TBD

### 4.2 CI with Data Checks

- [ ] CI platform: TBD
- [ ] Code checks on every change: TBD <!-- lint, format, type check, unit tests -->
- [ ] Sample dataset for CI: TBD <!-- small, versioned, includes edge cases such as title collisions and missing financials -->
- [ ] Pipeline run on the sample in CI (ingestion through marts)
- [ ] Data tests and contract checks run in CI
- [ ] Output diff for transformation changes: TBD <!-- compare marts before and after -->
- [ ] Entity resolution regression check against the labelled sample (fail if precision or recall drops below threshold)
- [ ] Strategy classification regression check: TBD
- [ ] Infrastructure plan validation in CI (see 4.3)
- [ ] Build container images in CI
- [ ] Merge rules: TBD
- [ ] Target CI run time: TBD

### 4.3 Infrastructure as Code

- [ ] IaC tool: TBD
- [ ] Resources managed as code: TBD
- [ ] Environments: TBD
- [ ] Remote state and locking: TBD
- [ ] Secrets never stored in code or state in plaintext: TBD
- [ ] Least-privilege IAM defined in code
- [ ] Plan on pull request, apply on merge (or manual approval): TBD
- [ ] One-command provisioning and one-command teardown
- [ ] Cost tracking: tags, budgets, billing alerts: TBD
- [ ] Drift detection: TBD <!-- optional -->

## 5. Analysis Plan

<!-- Write this BEFORE looking at the results. It keeps the analysis honest. -->

### 5.1 Hypotheses (pre-stated)

| ID | Hypothesis | Related question |
|---|---|---|
| H1 | TBD | Q1 |
| H2 | TBD | Q2 |
| H3 | TBD | Q3 |
| H4 | TBD | Q4 |
| H5 | TBD | Q5 |

### 5.2 Methods

- [ ] Landscape description (Q1): TBD
- [ ] Strategy comparison among comparable films (Q2): TBD <!-- matching, regression with controls, hierarchical model -->
- [ ] Live tracking against comparables (Q3): TBD
- [ ] Rating trajectory analysis using snapshot history (Q4): TBD
- [ ] Controls / confounders: TBD <!-- genre, budget, release timing, franchise, distributor, marketing scale, number of votes -->
- [ ] Uncertainty reported: TBD
- [ ] Robustness checks: TBD

### 5.3 Refresh Policy

- [ ] What is re-run on every refresh: TBD
- [ ] What stays frozen between refreshes (e.g., model specification, definitions, match results): TBD
- [ ] How changes to definitions or rules are versioned and documented: TBD

### 5.4 Stability Analysis (Q5)

- [ ] Method: TBD <!-- e.g., re-fit on rolling data cuts and track how estimates move -->
- [ ] Metrics for "how much conclusions change": TBD
- [ ] Minimum number of refreshes needed: TBD

### 5.5 Threats to Validity

- [ ] Selection bias (studios choose strategies based on expected quality): TBD
- [ ] Survivorship and coverage bias (which films have complete data across sources): TBD
- [ ] Rating bias (different audiences, review bombing, small vote counts): TBD
- [ ] Missing data mechanism and handling (e.g., streaming originals without budget or viewership): TBD
- [ ] Entity resolution error propagation: TBD
- [ ] Limited history (snapshots only cover the period since collection began): TBD
- [ ] Regime shifts (e.g., 2023 strikes, shrinking windows): TBD
- [ ] Correlation vs. causation: state clearly what can and cannot be claimed

### 5.6 Reproducibility

- [ ] Analysis runs from versioned marts and fixed match results
- [ ] Notebooks or scripts committed and runnable end to end
- [ ] Written report of findings, limitations and caveats

## 6. Boundaries

### 6.1 In Scope (summary)

- TBD
- TBD

### 6.2 Out of Scope

- TBD
- TBD
- TBD

### 6.3 Boundaries

| Dimension | Boundary |
|---|---|
| Release window | TBD <!-- 2022 to present, rolling --> |
| Market | TBD |
| Film inclusion rule | TBD |
| Languages | TBD |
| Digital platforms | TBD |
| Expected data volume | TBD |
| Tracked film count | TBD |
| Snapshot frequency | TBD |
| Refresh frequency | TBD |

## 7. Phases & Milestones

<!-- Each phase should end with something working. Start snapshot collection as early as possible: history can't be backfilled. -->

| Phase | Focus | Done when | Target |
|---|---|---|---|
| **0. Discovery** | Profile sources, check overlap and completeness, finalize definitions, draft hypotheses | TBD | TBD |
| **1. Walking skeleton** | Thin end-to-end slice through all five stages, basic CI, **start scheduled snapshot collection** | TBD | TBD |
| **2. Storage, transformation & orchestration** | Layered storage, modeling, incremental loads, scheduling, entity resolution, strategy classification | TBD | TBD |
| **3. Data management & DataOps** | Data contracts, quality tests, observability, alerting, CI data checks | TBD | TBD |
| **4. Analysis & serving** | Analysis per section 5, dashboard views for Q1 to Q5 | TBD | TBD |
| **5. Production & IaC** | Optional extensions: IaC, containers, CD, security hardening, cost controls | TBD | TBD |

## 8. Done Criteria

- [ ] All five questions answered with supporting evidence and stated caveats
- [ ] Every lifecycle stage implemented and documented
- [ ] Every in-scope undercurrent addressed (section 4)
- [ ] Snapshots collected on schedule for at least TBD weeks/months
- [ ] Pipeline has run unattended for at least TBD weeks
- [ ] Live tracking view updates without manual steps
- [ ] At least TBD monthly refreshes completed so Q5 can be answered
- [ ] Entity resolution precision ≥ TBD and recall ≥ TBD on the labelled sample
- [ ] Data contracts enforced; quality checks pass; failures alert
- [ ] Pipeline can be re-run safely (idempotent)
- [ ] CI runs code checks, the sample pipeline, data tests and output diffs on every change
- [ ] Analysis follows the pre-stated plan; deviations documented
- [ ] A new person could set it up from the README
- [ ] TBD

## 9. Key Decisions Log

<!-- One line per major architectural decision: what, and the trade-off you accepted. -->

| Decision | Choice | Alternatives considered | Reason / trade-off |
|---|---|---|---|
| Batch vs. streaming | TBD | TBD | TBD |
| Refresh cadence per source | TBD | TBD | TBD |
| Storage / warehouse | TBD | TBD | TBD |
| Table format | TBD | TBD | TBD |
| Orchestrator | TBD | TBD | TBD |
| Transformation tool | TBD | TBD | TBD |
| Data model (incl. history) | TBD | TBD | TBD |
| Entity resolution approach | TBD | TBD | TBD |
| Where strategy classification and comparable-film logic live | TBD | TBD | TBD |
| Data quality / contract tooling | TBD | TBD | TBD |
| Observability / lineage tooling | TBD | TBD | TBD |
| Analysis method | TBD | TBD | TBD |
| CI platform | TBD | TBD | TBD |
| IaC tool | TBD | TBD | TBD |
| Dashboard / API stack | TBD | TBD | TBD |
| Hosting / deployment target | TBD | TBD | TBD |

## 10. Non-Functional Expectations

| Area | Expectation |
|---|---|
| Reproducibility | TBD |
| Data quality | TBD |
| Reliability | TBD <!-- retries, failure alerts, snapshot gaps tolerated --> |
| Freshness | TBD <!-- how stale can each view be --> |
| Performance | TBD |
| Cost | TBD |
| Maintainability | TBD |

## 11. Risks & Open Questions

| Risk / question | Plan |
|---|---|
| Films hard to match across sources (title collisions, remakes) | TBD |
| Financial data missing for many titles | TBD |
| Different rating scales across sources | TBD |
| Source API limits, terms of use, or access changes | TBD |
| A source changes format or terms mid-project | TBD |
| Snapshot collection gaps or late start, leaving too little history | TBD |
| Too few films currently in release for live tracking to be meaningful | TBD |
| Comparable-film groups too small for stable estimates | TBD |
| Conclusions flipping between refreshes | TBD |
| Not enough time-varying signal in ratings to analyze trajectories | TBD |
| Analysis findings are weak or inconclusive | TBD |
| CI becomes slow or flaky with data checks | TBD |
| IaC mistakes causing unexpected cloud cost or exposed resources | TBD |
| Scope creep across all stages, undercurrents and add-ons | TBD |
| Over-engineering for the data volume | TBD |
| Tool sprawl | TBD |
| TBD | TBD |

## 12. Assumptions & Constraints

<!-- Things you're assuming are true, plus limits on time, budget, API quotas, hours per week, tools. -->

- TBD
