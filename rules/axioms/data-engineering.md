# Axioms: Data Engineering

---

## DAT1 — Access-Pattern-First Database Selection

**ID:** DAT1
**Domain:** data-engineering
**Criticality:** C2 — HIGH
**Added:** 2026-06-11
**Source:** Martin Kleppmann — *Designing Data-Intensive Applications* (O'Reilly) Ch. 1-2; Alex Xu — ByteByteGo System Design

---

**Triggers when:**
- Choosing a database for a new service or feature
- Current database is causing performance problems under load
- The question "should we use MongoDB or PostgreSQL?" comes up
- A service is scaling and the database is the bottleneck

**What to do:**
1. Write out the top 5 query patterns for this service before choosing any database
2. Match patterns to database type:
   - Complex joins, multi-table ACID transactions → PostgreSQL or MySQL
   - Document lookup by ID, flexible/nested schema → MongoDB or Firestore
   - Sub-millisecond key lookup, caching → Redis or Memcached
   - Append-heavy, time-ordered, sensor/event data → TimescaleDB, InfluxDB, or Cassandra
   - Large-scale analytics SQL over petabytes → BigQuery, Snowflake, or Redshift
   - Graph relationships as primary query → Neo4j or Amazon Neptune
3. Prototype and benchmark the top 2 candidates with real query patterns before deciding

**What NOT to do:**
- Choose PostgreSQL "by default" without checking access patterns
- Use MongoDB because "it's flexible" without a specific flexibility requirement
- Choose a database because it's trending

**Verification test:**
For this database choice: "What are the top 5 query patterns? Does this database's indexing and storage model serve those patterns efficiently?"

---

## DAT2 — Idempotency Is Infrastructure

**ID:** DAT2
**Domain:** data-engineering
**Criticality:** C1 — CRITICAL
**Added:** 2026-06-11
**Source:** Maxime Beauchemin — "Functional Data Engineering — A Modern Paradigm for Batch Data Processing" (medium.com/@maximebeauchemin, 2018); Apache Airflow documentation

---

**Triggers when:**
- Writing any pipeline task, ETL job, or data write operation
- A pipeline task failed and needs to be retried
- The question "what happens if this job runs twice?" is hard to answer
- A pipeline has produced duplicate records

**What to do:**
1. Every pipeline task and data write operation must produce identical output if run multiple times on the same input
2. Use idempotency keys on all writes: a unique identifier per logical operation that prevents duplicate processing
3. Design pipeline tasks as: "given input X, always produce output Y" — no side effects that change on retry
4. Use UPSERT (INSERT ON CONFLICT UPDATE) instead of INSERT to handle retries
5. Test retryability explicitly: run the job twice, confirm no duplicate records

**What NOT to do:**
- Write pipeline tasks that append to a target without checking for duplicates
- Assume a job will "never fail" and therefore never needs to be retried
- Use INSERT without idempotency key when processing the same event source

**Why this matters:** Every job failure triggers a retry. If the job isn't idempotent, the retry creates duplicate data. In analytics: wrong numbers. In payments: double charges. In inventory: wrong stock levels.

**Verification test:**
Run this pipeline task twice with the same input. Do the results differ? If yes — it is not idempotent.

---

## DAT3 — Expand-Contract Pattern for Schema Migrations

**ID:** DAT3
**Domain:** data-engineering
**Criticality:** C1 — CRITICAL
**Added:** 2026-06-11
**Source:** Martin Fowler — "Parallel Change" (martinfowler.com); Stripe engineering blog — schema migrations; Postgres documentation — ALTER TABLE

---

**Triggers when:**
- Renaming a column
- Removing a column
- Changing a column's type
- Adding a NOT NULL column to an existing table with data
- Any schema change to a table with live production traffic

**What to do (expand-contract sequence):**
1. **Add** new column (nullable, or with default) — application continues writing to old column
2. **Dual-write** — application writes to both old and new columns
3. **Backfill** — migrate old data to new column
4. **Switch reads** — application reads from new column only
5. **Remove old** — drop old column in a separate migration, after confirming zero reads to it

**What NOT to do:**
- Rename or drop a column in a single migration while the application is live
- Add a NOT NULL column without a default — this locks the table during migration
- Run a heavy backfill without testing performance impact on a production copy first

**Historical cost:** Single-step column renames are one of the most common causes of "Friday deploy" database incidents. The application starts reading a column that no longer exists → 500 errors for all users.

**Verification test:**
For any schema migration: "Is this a single-step operation on a column that existing application code reads?" If yes — it needs the expand-contract pattern.

---

## DAT4 — Exactly-Once Semantics for Financial Data

**ID:** DAT4
**Domain:** data-engineering
**Criticality:** C1 — CRITICAL
**Added:** 2026-06-11
**Source:** Jay Kreps — "I Heart Logs" (Confluent); Martin Kleppmann — DDIA Ch. 11; Confluent Kafka exactly-once documentation

---

**Triggers when:**
- Processing payment events
- Writing to a financial ledger
- Deducting from inventory or balance
- Any operation where duplicates cause real monetary or regulatory harm

**What to do:**
1. Use Kafka with idempotent producer + transactions for event-driven financial data
2. Or: database-level idempotency key (unique constraint on transaction ID) to prevent duplicate writes
3. Design the consumer as an idempotent function: "process this transaction ID only once"
4. Test: confirm duplicate events are rejected or deduplicated, not processed twice

**What NOT to do:**
- Use at-least-once delivery semantics for payment events
- Process payment events without deduplication
- Assume "it will never happen twice" — network retries, consumer restarts, and duplicate messages are normal

**Verification test:**
For this payment processing code: "What happens if the same transaction ID is received twice? Is it rejected, or processed twice?"

---

## DAT5 — Partition by Time for Append-Heavy Data

**ID:** DAT5
**Domain:** data-engineering
**Criticality:** C3 — MEDIUM
**Added:** 2026-06-11
**Source:** PostgreSQL documentation — Table Partitioning; Apache Cassandra data modeling guide; TimescaleDB documentation

---

**Triggers when:**
- Table is append-heavy (events, logs, sensor readings, audit trail)
- Queries almost always include a date or time range filter
- Table is growing large (> 10M rows) and queries are slowing down
- Data retention policy requires deleting old data

**What to do:**
1. Partition table by time window: day (high volume), week, or month (lower volume)
2. Queries that include a date range filter will scan only relevant partitions
3. Drop old partitions cheaply (no DELETE on millions of rows, just DROP PARTITION)
4. Use TimescaleDB (PostgreSQL extension) for automatic time-based partitioning + compression

**Verification test:**
For this table's primary queries: do they always include a time range? If yes — is the table partitioned by time?

---

## DAT6 — OLTP and Analytics on Separate Systems

**ID:** DAT6
**Domain:** data-engineering
**Criticality:** C3 — MEDIUM
**Added:** 2026-06-11
**Source:** Martin Kleppmann — DDIA Ch. 3; "Lambda Architecture" (Nathan Marz); Snowflake documentation

---

**Triggers when:**
- Running analytics queries against the production application database
- Application users are experiencing latency spikes when reports run
- A data analyst needs access to production data

**What to do:**
1. Operational data (OLTP): production database — optimized for fast, targeted reads and writes
2. Analytical data (OLAP): read replica or dedicated data warehouse — optimized for aggregate queries over large datasets
3. Sync mechanism: CDC (Change Data Capture) + streaming (Kafka, Debezium) for near-real-time; batch ETL for daily analytics
4. Separate credentials: analytics users never touch the production write database

**Verification test:**
Are analytics queries running against the production database? If yes — what is the impact on application latency?

---

## DAT7 — Data Contracts for Cross-Team Consumers

**ID:** DAT7
**Domain:** data-engineering
**Criticality:** C3 — MEDIUM
**Added:** 2026-06-11
**Source:** Chad Sanderson — "Data Contracts" (datacontract.com); Confluent Schema Registry; dbt documentation — data contracts

---

**Triggers when:**
- Another team or service consumes your data (via API, event stream, or shared table)
- A schema change broke a downstream consumer
- A new consumer needs to be onboarded to an existing data source

**What to do:**
1. Define a data contract: schema (field names + types) + versioning + SLA (freshness, availability) + owner
2. Version the contract when schemas change
3. Use Schema Registry (Confluent, AWS Glue) for event-driven data to enforce schema at publish time
4. Communicate breaking changes with a migration period, not silent drops

**Verification test:**
For each consumer of this data: is there a documented data contract? Have they been notified of this schema change?

---

## DAT8 — Index Aligned to Access Pattern

**ID:** DAT8
**Domain:** data-engineering
**Criticality:** C2 — HIGH
**Added:** 2026-06-11
**Source:** PostgreSQL documentation — Index Types; Martin Kleppmann — DDIA Ch. 3 — "Storage and Retrieval"

---

**Triggers when:**
- Queries are slow and might benefit from indexing
- Adding a new column that will be used in WHERE clauses
- Indexes exist but it's unclear which queries they serve
- Index size is growing and impacting write performance

**What to do:**
1. For each index: identify the specific query it serves
2. Run EXPLAIN ANALYZE on that query with the index vs. without — confirm it is used
3. Partial indexes for filtered queries: `CREATE INDEX ON orders (user_id) WHERE status = 'active'`
4. Covering indexes for queries that fetch specific columns: include all SELECT columns in the index
5. Drop indexes that EXPLAIN ANALYZE shows are never used

**What NOT to do:**
- Add indexes on every column "just in case"
- Add indexes without confirming via EXPLAIN ANALYZE that they're used
- Forget that indexes slow down writes — every write must update all indexes on that table

**Verification test:**
For each index on this table: run `EXPLAIN ANALYZE` on the query it serves. Is the index being used (Index Scan, not Seq Scan)?

---

## DAT9 — Shard Only at Physical Hardware Limits

**ID:** DAT9
**Domain:** data-engineering
**Criticality:** C4 — GROWTH
**Added:** 2026-06-11
**Source:** Martin Kleppmann — DDIA Ch. 6 — "Partitioning"; Percona blog — "When to Shard"

---

**Triggers when:**
- Database is approaching disk or memory capacity on largest available instance
- Read replicas are insufficient for read traffic
- Someone proposes sharding "for future scale"

**What to do:**
Sharding escalation order:
1. Vertical scale (larger instance) — try first, simplest
2. Read replicas — separate read traffic from write traffic
3. Caching layer (Redis) — reduce read load on DB
4. ONLY THEN: horizontal sharding

**What NOT to do:**
- Shard because "we'll need it someday"
- Shard before exhausting vertical scaling
- Add sharding complexity before you have data showing it's needed

**Verification test:**
Before adding sharding: "Have we exhausted vertical scaling? Do we have read replicas? Do we have data showing the database is the actual bottleneck?"

---

## DAT10 — Cache With Explicit Invalidation Plan

**ID:** DAT10
**Domain:** data-engineering
**Criticality:** C4 — GROWTH
**Added:** 2026-06-11
**Source:** Kleppmann — DDIA Ch. 5 — "Replication"; Facebook memcache paper (2013); Martin Fowler — "Cache" pattern

---

**Triggers when:**
- Adding caching to a data access path
- Cache serving stale data is causing bugs
- Cache invalidation logic is unclear or undocumented

**What to do:**
1. Measure the performance problem caching would solve — don't cache speculatively
2. Document the invalidation strategy before implementing: "cache is invalidated when X event occurs"
3. For consistency-critical data: use write-through or cache-aside with explicit invalidation on write
4. For stale-tolerant data: TTL-based invalidation is acceptable
5. Monitor cache hit rate — a cache with < 80% hit rate is probably not worth its complexity

**Verification test:**
For this cache: "What is the documented invalidation strategy? When does the cache become stale? How is staleness detected and resolved?"
