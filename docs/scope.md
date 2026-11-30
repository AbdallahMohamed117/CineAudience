# Movie Ratings & Performance Platform: Scope

> Fill in each section, then delete the `<!-- -->` hints. Structured around the data engineering lifecycle from *Fundamentals of Data Engineering* (Reis & Housley): the lifecycle stages plus the undercurrents that cut across them.

## 1. Problem Statement

<!-- 2-4 sentences: what are you trying to find out, and why do you care? -->

TBD

**Core questions:**

1. What movies perform better by ratings in cinema vs. in digital release?
2. Do movies with higher cinema ratings perform well financially?

**Learning goal:** apply the data engineering lifecycle end to end in a real, working system, making and documenting the architectural trade-offs along the way.

## 2. Definitions

<!-- Pin these down now. Ambiguity here causes rework later. -->

| Term | My definition |
|---|---|
| "Perform better by ratings" | <!-- higher average score? bigger rating change? which source? --> TBD |
| "Cinema rating" | <!-- source (critics/audience), when captured --> TBD |
| "Digital release rating" | <!-- platform(s), time window after release --> TBD |
| "Perform well financially" | <!-- gross, profit, ROI? inflation-adjusted? --> TBD |
| "Higher cinema rating" | <!-- threshold or percentile? --> TBD |
| "Movie identity" | <!-- how a movie is uniquely identified and matched across sources (e.g., IMDb ID, title + year) --> TBD |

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
- [ ] Handling of API failures, rate limits, retries, schema drift: TBD
- [ ] Raw data preserved unchanged (immutable landing zone): TBD

### 3.3 Storage

- [ ] Storage layers: TBD <!-- raw / staging / marts, or bronze / silver / gold -->
- [ ] Storage technology: TBD <!-- object storage, Postgres, DuckDB, warehouse -->
- [ ] File / table formats: TBD <!-- Parquet, partitioning strategy -->
- [ ] Retention and history (do you keep rating snapshots over time?): TBD

### 3.4 Transformation

- [ ] Cleaning and standardization (rating scales, currencies, dates): TBD
- [ ] Movie entity matching across sources: TBD
- [ ] Modeling approach: TBD <!-- dimensional / star schema, wide tables -->
- [ ] Transformation tooling: TBD <!-- SQL, dbt, Python, Spark -->
- [ ] Financial normalization (e.g., inflation adjustment): TBD

### 3.5 Serving

- [ ] Analytics: deeper analysis (controls for genre, budget, release year, studio; rating trajectory after digital release; statistical methods: TBD)
- [ ] Dashboard: TBD <!-- Streamlit / Metabase / Superset / custom -->
- [ ] API: TBD <!-- optional: FastAPI endpoints -->
- [ ] Reverse ETL / ML serving: <!-- likely out of scope; state it in 3.8 -->
- [ ] Views needed: TBD <!-- cinema vs. digital comparison, rating vs. revenue, movie detail -->

## 4. Scope by Undercurrent

<!-- These span every stage above. Decide how far you go in each. -->

| Undercurrent | What it means for this project | In scope? |
|---|---|---|
| **Security** | Secrets management for API keys, least-privilege access, no credentials in the repo | TBD |
| **Data management** | Data quality tests, metadata/data catalog, lineage, data dictionary, source licensing and compliance | TBD |
| **DataOps** | CI/CD, automated tests, monitoring, alerting, incident handling, observability | TBD |
| **Data architecture** | Architecture diagram, trade-off analysis, decisions log (section 8) | TBD |
| **Orchestration** | Scheduled DAGs, dependencies, backfills, idempotent re-runs: TBD <!-- Airflow / Dagster / Prefect --> | TBD |
| **Software engineering** | Code structure, version control, unit and integration tests, infrastructure as code, containerization | TBD |

## 5. Boundaries

### 5.1 In Scope (summary)

- TBD <!-- e.g., movies released 2010-2024, English-language, wide release -->
- TBD

### 5.2 Out of Scope

<!-- Examples: -->

- TBD <!-- e.g., streaming ingestion, ML models, reverse ETL -->
- TBD <!-- e.g., TV series, non-feature films -->
- TBD <!-- e.g., user accounts and authentication on the dashboard -->
- TBD

### 5.3 Boundaries

| Dimension | Boundary |
|---|---|
| Release years | TBD |
| Regions / markets | TBD |
| Languages | TBD |
| Digital platforms | TBD |
| Expected data volume | TBD |
| Refresh frequency | TBD |

## 6. Phases & Milestones

<!-- Each phase should end with something working. -->

| Phase | Focus | Done when | Target |
|---|---|---|---|
| **0. Discovery** | Profile sources, check overlap and completeness, finalize definitions | Sources chosen; match rate and missing-data rate known | TBD |
| **1. Walking skeleton** | Thin end-to-end slice through all five stages | Answers Q1 and Q2 in a notebook | TBD |
| **2. Storage, transformation & orchestration** | Layered storage, modeling, incremental loads, scheduling | Pipeline runs on a schedule, idempotent and re-runnable | TBD |
| **3. Data management & DataOps** | Quality tests, lineage/metadata, CI, monitoring, alerting | Bad data and failures are caught loudly | TBD |
| **4. Deeper analysis & serving** | Confounder controls, rating trajectories, dashboard/API | Results explorable without running code | TBD |
| **5. Production** | Containers, CD, deployment, security hardening, cost controls | Runs unattended in the target environment | TBD |

## 7. Done Criteria

- [ ] Both core questions answered with supporting evidence and stated caveats
- [ ] Every lifecycle stage is implemented and documented
- [ ] Every in-scope undercurrent is addressed (section 4)
- [ ] Pipeline runs on a schedule and can be re-run safely
- [ ] Data quality checks pass (e.g., >N% of movies matched across sources)
- [ ] CI passes on every change
- [ ] A new person could set it up from the README
- [ ] TBD

## 8. Key Decisions Log

<!-- One line per major architectural decision: what, and the trade-off you accepted. -->

| Decision | Choice | Alternatives considered | Reason / trade-off |
|---|---|---|---|
| Batch vs. streaming | TBD | TBD | TBD |
| Storage / warehouse | TBD | TBD | TBD |
| Orchestrator | TBD | TBD | TBD |
| Transformation tool | TBD | TBD | TBD |
| Data model | TBD | TBD | TBD |
| Dashboard / API stack | TBD | TBD | TBD |
| Hosting / deployment target | TBD | TBD | TBD |

## 9. Non-Functional Expectations

| Area | Expectation |
|---|---|
| Reproducibility | TBD |
| Data quality | TBD |
| Reliability | TBD <!-- retries, failure alerts --> |
| Performance | TBD |
| Cost | TBD <!-- monthly budget ceiling --> |
| Maintainability | TBD |

## 10. Risks & Open Questions

| Risk / question | Plan |
|---|---|
| Movies hard to match across sources (title collisions, remakes) | TBD |
| Financial data missing for many titles | TBD |
| Different rating scales across sources | TBD |
| Source API limits, terms of use, or access changes | TBD |
| Scope creep across all stages and undercurrents | <!-- e.g., phases strictly sequential --> TBD |
| Over-engineering for the data volume (this data is small) | TBD |
| Tool sprawl (too many new technologies at once) | TBD |
| Cloud costs growing unexpectedly | TBD |
| TBD | TBD |

## 11. Assumptions & Constraints

<!-- Things you're assuming are true, plus limits on time, budget, API quotas, hours per week, tools. -->

- TBD
