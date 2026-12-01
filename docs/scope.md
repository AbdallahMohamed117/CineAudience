# Movie Ratings & Performance Platform: Scope


## 1. Problem Statement


**Core questions:**

1. What movies perform better by ratings in cinema vs. in digital release?
2. Do movies with higher cinema ratings perform well financially?

**Learning goal:** apply the data engineering lifecycle end to end in a real, working system, making and documenting the architectural trade-offs along the way.

**Differentiators** (what makes this more than a basic pipeline):

- A self-collected, scheduled **rating history** (time series), not just one-off snapshots
- **Measured entity resolution** across sources (precision and recall reported)
- **Data contracts and observability** across the pipeline
- A **rigorous analysis** with pre-stated hypotheses and honest treatment of confounders
- **CI with data checks** and **infrastructure as code**

## 2. Definitions


| Term | My definition |
|---|---|
| "Perform better by ratings" | <!-- higher average score? bigger rating change? which source? --> TBD |
| "Cinema rating" | <!-- source (critics/audience), when captured --> TBD |
| "Digital release rating" | <!-- platform(s), time window after release --> TBD |
| "Perform well financially" | <!-- gross, profit, ROI? inflation-adjusted? --> TBD |
| "Higher cinema rating" | <!-- threshold or percentile? --> TBD |
| "Movie identity" | <!-- canonical ID strategy; how a movie is matched across sources --> TBD |
| "Rating snapshot" | <!-- what is captured per run: movie, source, score, vote count, timestamp --> TBD |
| "Acceptable match quality" | <!-- target precision / recall for entity resolution --> TBD |

## 3. Scope by Data Engineering Lifecycle Stage

### 3.1 Generation (source systems)

<!-- You don't own these systems, but you must understand them: schema, update frequency, reliability, rate limits, how they change. -->

| Source | What it provides | Access (API / download / scrape) | Update frequency | Cost / limits / license | Known quirks |
|---|---|---|---|---|---|
| TBD | <!-- cinema ratings --> | TBD | TBD | TBD | TBD |
| TBD | <!-- digital ratings --> | TBD | TBD | TBD | TBD |
| TBD | <!-- budget / box office --> | TBD | TBD | TBD | TBD |

### 3.2 Ingestion

- [ ] Batch vs. streaming decision: TBD <!-- likely batch; justify -->
- [ ] Full load vs. incremental load: TBD
- [ ] **Scheduled rating snapshots:** capture ratings per movie per source on a recurring schedule, to build history
  - [ ] Snapshot frequency: TBD <!-- daily / weekly; may vary by movie age -->
  - [ ] Which movies are tracked: TBD <!-- e.g., recent releases plus a fixed reference set -->
  - [ ] Backfill strategy for history you did not collect: TBD
- [ ] Handling of API failures, rate limits, retries, schema drift: TBD
- [ ] Raw data preserved unchanged (immutable landing zone): TBD
- [ ] Schema validation at the boundary (see data contracts, section 4.1)

### 3.3 Storage

- [ ] Storage layers: TBD <!-- raw / staging / marts, or bronze / silver / gold -->
- [ ] Storage technology: TBD <!-- object storage, Postgres, DuckDB, warehouse -->
- [ ] File / table formats: TBD <!-- Parquet, Iceberg / Delta if time travel is needed -->
- [ ] Modeling of history: TBD <!-- append-only snapshot table, slowly changing dimensions -->
- [ ] Retention policy: TBD

### 3.4 Transformation

- [ ] Cleaning and standardization (rating scales, currencies, dates): TBD
- [ ] **Entity resolution (movie matching across sources):**
  - [ ] Matching approach: TBD <!-- deterministic IDs first, then fuzzy / probabilistic (e.g., Splink) -->
  - [ ] Hand-labelled evaluation sample (size: TBD)
  - [ ] Precision and recall measured and reported
  - [ ] Handling of unmatched and ambiguous records: TBD
  - [ ] Match results versioned so analysis is reproducible
- [ ] Modeling approach: TBD <!-- dimensional / star schema, wide tables -->
- [ ] Transformation tooling: TBD <!-- SQL, dbt, Python -->
- [ ] Financial normalization (e.g., inflation adjustment): TBD

### 3.5 Serving

- [ ] Analytics per the analysis plan (section 5)
- [ ] Dashboard: TBD <!-- Streamlit / Metabase / Superset / custom -->
- [ ] API: TBD <!-- optional: FastAPI endpoints -->
- [ ] Views needed: TBD <!-- cinema vs. digital comparison, rating trajectory, rating vs. revenue, movie detail, data quality status -->
- [ ] Reverse ETL / ML serving: <!-- likely out of scope; state it in section 6.2 -->

## 4. Scope by Undercurrent

<!-- These span every stage above. Decide how far you go in each. -->

| Undercurrent | What it means for this project | In scope? |
|---|---|---|
| **Security** | Secrets management for API keys, least-privilege access, no credentials in the repo | TBD |
| **Data management** | Data contracts, quality tests, lineage, metadata / data dictionary, source licensing and compliance (section 4.1) | TBD |
| **DataOps** | CI with data checks (4.2), CD, observability, alerting, incident handling | TBD |
| **Data architecture** | Architecture diagram, trade-off analysis, decisions log (section 9) | TBD |
| **Orchestration** | Scheduled DAGs, dependencies, backfills, idempotent re-runs: TBD <!-- Airflow / Dagster / Prefect --> | TBD |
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
- [ ] Quality thresholds (e.g., match rate, null rate): TBD

**Observability**

- [ ] Lineage: TBD <!-- e.g., OpenLineage, orchestrator lineage -->
- [ ] Pipeline metrics: TBD <!-- run duration, rows in/out, failure counts, freshness -->
- [ ] Alerting channel and rules: TBD
- [ ] Data quality status visible on the dashboard or a status page: TBD

### 4.2 CI with Data Checks

- [ ] CI platform: TBD <!-- GitHub Actions / GitLab CI -->
- [ ] Code checks on every change: TBD <!-- lint, format, type check, unit tests -->
- [ ] Sample dataset for CI: TBD <!-- small, versioned, representative incl. edge cases such as title collisions and missing financials -->
- [ ] Pipeline run on the sample in CI (ingestion through marts)
- [ ] Data tests and contract checks run in CI
- [ ] Output diff for transformation changes: TBD <!-- compare marts before and after, flag unexpected changes in row counts, match rate, key metrics -->
- [ ] Entity resolution regression check against the labelled sample (fail if precision or recall drops below threshold)
- [ ] Infrastructure plan validation in CI (see 4.3)
- [ ] Build container images in CI
- [ ] Merge rules: TBD <!-- required checks before merging to main -->
- [ ] Target CI run time: TBD

### 4.3 Infrastructure as Code

- [ ] IaC tool: TBD <!-- Terraform / OpenTofu / Pulumi -->
- [ ] Resources managed as code: TBD <!-- storage, compute, networking, database, orchestrator, scheduler, IAM, secrets -->
- [ ] Environments: TBD <!-- e.g., local, dev, prod; how they differ -->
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
| H1 | TBD <!-- e.g., average ratings differ between cinema and digital audiences --> | Q1 |
| H2 | TBD <!-- e.g., higher cinema rating is associated with higher ROI after controls --> | Q2 |

### 5.2 Methods

- [ ] Descriptive comparison of cinema vs. digital ratings: TBD
- [ ] Rating trajectory analysis using snapshot history: TBD <!-- window after release -->
- [ ] Controls / confounders: TBD <!-- genre, budget, release year, studio, runtime, marketing scale, number of votes -->
- [ ] Modeling approach: TBD <!-- matched comparisons / propensity matching, regression with controls, Bayesian hierarchical model -->
- [ ] Uncertainty reported: TBD <!-- confidence or credible intervals, effect sizes, not just p-values -->
- [ ] Robustness checks: TBD <!-- alternative definitions, subsets, sensitivity to match quality -->

### 5.3 Threats to Validity

- [ ] Survivorship and selection bias (which movies have both cinema and digital ratings, which have financial data): TBD
- [ ] Rating bias (different audiences, review bombing, small vote counts): TBD
- [ ] Missing data mechanism and handling: TBD
- [ ] Entity resolution error propagation: TBD
- [ ] Limited history (snapshots only cover the period since collection began): TBD
- [ ] Correlation vs. causation: state clearly what can and cannot be claimed

### 5.4 Reproducibility

- [ ] Analysis runs from versioned marts and fixed match results
- [ ] Notebooks or scripts committed and runnable end to end
- [ ] Written report of findings, limitations and caveats

## 6. Boundaries

### 6.1 In Scope (summary)

- TBD <!-- e.g., movies released 2010-2024, English-language, wide release -->
- TBD

### 6.2 Out of Scope

<!-- Examples: -->

- TBD <!-- e.g., streaming ingestion / CDC, ML prediction models, reverse ETL -->
- TBD <!-- e.g., TV series, non-feature films -->
- TBD <!-- e.g., user accounts and authentication on the dashboard -->
- TBD

### 6.3 Boundaries

| Dimension | Boundary |
|---|---|
| Release years | TBD |
| Regions / markets | TBD |
| Languages | TBD |
| Digital platforms | TBD |
| Expected data volume | TBD |
| Snapshot frequency and tracked movie count | TBD |
| Refresh frequency | TBD |

## 7. Phases & Milestones

<!-- Each phase should end with something working. Start snapshot collection as early as possible: history can't be backfilled. -->

| Phase | Focus | Done when | Target |
|---|---|---|---|
| **0. Discovery** | Profile sources, check overlap and completeness, finalize definitions, draft hypotheses | Sources chosen; match rate and missing-data rate known | TBD |
| **1. Walking skeleton** | Thin end-to-end slice through all five stages, basic CI (lint, tests), **start scheduled snapshot collection** | Answers Q1 and Q2 roughly in a notebook; snapshots accumulating | TBD |
| **2. Storage, transformation & orchestration** | Layered storage, modeling, incremental loads, scheduling, entity resolution with labelled sample | Pipeline runs on a schedule, idempotent and re-runnable; precision/recall measured | TBD |
| **3. Data management & DataOps** | Data contracts, quality tests, lineage, observability, alerting, **CI data checks and output diffs** | Bad data and failures are caught loudly, including in CI | TBD |
| **4. Analysis & serving** | Rigorous analysis per section 5, dashboard / API | Findings written up with caveats; results explorable without running code | TBD |
| **5. Production & IaC** | **Infrastructure as code**, containers, CD, deployment, security hardening, cost controls | One-command provision and teardown; runs unattended | TBD |

## 8. Done Criteria

- [ ] Both core questions answered with supporting evidence and stated caveats
- [ ] Every lifecycle stage implemented and documented
- [ ] Every in-scope undercurrent addressed (section 4)
- [ ] Rating snapshots collected on schedule for at least TBD weeks/months
- [ ] Entity resolution precision ≥ TBD and recall ≥ TBD on the labelled sample
- [ ] Data contracts enforced; quality checks pass; failures alert
- [ ] Pipeline runs on a schedule and can be re-run safely
- [ ] CI runs code checks, the sample pipeline, data tests and output diffs on every change
- [ ] All cloud infrastructure provisioned and destroyed from code
- [ ] Analysis follows the pre-stated plan; deviations documented
- [ ] A new person could set it up from the README
- [ ] TBD

## 9. Key Decisions Log

<!-- One line per major architectural decision: what, and the trade-off you accepted. -->

| Decision | Choice | Alternatives considered | Reason / trade-off |
|---|---|---|---|
| Batch vs. streaming | TBD | TBD | TBD |
| Storage / warehouse | TBD | TBD | TBD |
| Table format (plain Parquet vs. Iceberg / Delta) | TBD | TBD | TBD |
| Orchestrator | TBD | TBD | TBD |
| Transformation tool | TBD | TBD | TBD |
| Data model (incl. history) | TBD | TBD | TBD |
| Entity resolution approach | TBD | TBD | TBD |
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
| Performance | TBD |
| Cost | TBD <!-- monthly budget ceiling --> |
| Maintainability | TBD |

## 11. Risks & Open Questions

| Risk / question | Plan |
|---|---|
| Movies hard to match across sources (title collisions, remakes) | TBD |
| Financial data missing for many titles | TBD |
| Different rating scales across sources | TBD |
| Source API limits, terms of use (including for scraping and storing ratings), or access changes | TBD |
| Snapshot collection gaps or late start, leaving too little history | TBD |
| Not enough time-varying signal in ratings to analyze trajectories | TBD |
| Analysis findings are weak or inconclusive | <!-- plan: report honestly, discuss limitations --> TBD |
| CI becomes slow or flaky with data checks | TBD |
| IaC mistakes causing unexpected cloud cost or exposed resources | TBD |
| Scope creep across all stages, undercurrents and add-ons | <!-- e.g., phases strictly sequential --> TBD |
| Over-engineering for the data volume (this data is small) | TBD |
| Tool sprawl (too many new technologies at once) | TBD |
| TBD | TBD |

## 12. Assumptions & Constraints

<!-- Things you're assuming are true, plus limits on time, budget, API quotas, hours per week, tools. -->

- TBD
