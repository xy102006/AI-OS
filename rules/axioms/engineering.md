# Axioms: Engineering

---

## ENG-002 — Red-Green-Refactor: Tests as Design, Not QA

**ID:** ENG-002
**Domain:** engineering
**Added:** 2026-06-10
**Source:** Kent Beck — *TDD by Example*, *Tidy First?* (Substack); XP Explained

---

**Triggers when:**
- Starting a new feature or function
- Writing code that has never been tested
- The question is "how do I implement X?"
- Debugging a function that behaves unexpectedly
- Fixing a bug that has previously recurred

**What to do:**
1. **Red:** Write a failing test first — not the implementation. The test defines what "correct" means before the code exists.
2. **Green:** Write the minimal code that makes the test pass. Not beautiful code. Not general code. Minimal.
3. **Refactor:** With tests green, clean up the code. Tests protect against regression during refactoring.
4. Repeat — small cycles. Minutes, not hours.

**Why this matters for Xiaozhe:**
Tests written AFTER code test the code as written. Tests written BEFORE code define what the code should do — they capture intent. The test IS the spec.

**What NOT to do:**
- Write implementation first, then write tests to match what you built (this tests nothing meaningful)
- Write tests after a bug is fixed — test first reproduces the bug, then the fix makes it green
- Skip the refactor step — green code that's messy accumulates debt
- Write giant test suites upfront — small, fast, targeted tests

**Examples:**
- In a game: before adding a new powerup, write a test that says "when player collects speed powerup, moveSpeed increases by 50%." Then implement.
- In a product with an API: before writing the data fetch function, write a test that says "given a category parameter, returns at least 1 result." Then implement.

**Verification test:**
Before starting any implementation: does a failing test exist that will turn green when the implementation is correct? If not — write the test first.

---

## ENG-003 — YAGNI: Build What You Need Now, Not What You Might Need Later

**ID:** ENG-003
**Domain:** engineering
**Added:** 2026-06-10
**Source:** Kent Beck / Ron Jeffries — XP (You Aren't Gonna Need It); Martin Fowler — *Refactoring* (evolutionary design principle)

---

**Triggers when:**
- Adding "just in case" code, abstractions, or infrastructure
- Building a general framework when one specific solution is needed
- Adding configuration options that don't have a current user
- Designing for scale before reaching any users
- The phrase "we'll probably need this later" appears in planning

**What to do:**
1. Build only what the current requirement needs. No more.
2. When a new requirement arrives: extend then — not now.
3. If duplication appears: wait for the THIRD occurrence before abstracting. Two similar things are a coincidence. Three is a pattern.
4. Ask: "Do we have a real requirement for this today?" If no: don't build it.

**What NOT to do:**
- Build plugin systems, extensibility hooks, or abstractions before you have 3 real use cases
- Add configuration options "in case someone needs to change this later"
- Design multi-tenant or multi-user systems before validating single-user value
- Build a database schema that handles hypothetical future requirements

**Why it matters for Xiaozhe specifically:**
As a solo builder with limited time, every hour spent on speculative infrastructure is an hour not spent on validating the business. YAGNI protects the most scarce resource: time.

**Examples:**
- In a consumer product: don't build a user account system to "support future personalization" before validating that users want personalization at all.
- In a game: don't build a level editor "so players can make their own levels" before any user has asked for it. Ship the core game first.

**Verification test:**
For every new piece of infrastructure or abstraction: "What is the specific current requirement this serves?" If the answer is "future flexibility" or "we might need this" — remove it.

---

## ENG-004 — Short-Lived Branches: Trunk-Based Development

**ID:** ENG-004
**Domain:** engineering
**Added:** 2026-06-10
**Source:** Martin Fowler — Trunk-Based Development (trunkbaseddevelopment.com, martinfowler.com/articles/branching-patterns); Google and Facebook engineering practices

---

**Triggers when:**
- Starting any code change
- A branch has existed for more than 1–2 days without merging
- Merge conflicts are appearing frequently
- The main branch is behind a feature branch by many commits
- Starting a feature that will take "a few weeks" to build

**What to do:**
1. Keep branches short-lived: ideally hours, maximum 1–2 days
2. Commit to main/trunk frequently — at least daily
3. Use feature flags to merge incomplete code safely (code is in main but feature is off until ready)
4. If a feature takes weeks: break it into vertical slices — each slice is a complete, mergeable unit of value
5. Run tests before every merge to main

**What NOT to do:**
- Keep a "feature branch" open for a week or more
- Merge branches only at the end of a sprint
- Save a giant merge for the end — this is where conflicts and integration bugs come from
- Use long-lived branches as a substitute for feature flags

**Why it matters:**
Long-lived branches accumulate hidden integration debt. The longer a branch lives, the harder the merge — and the harder it is to find where bugs were introduced. Short-lived branches keep the feedback loop tight.

**Examples:**
- Mobile feature work: don't keep a "mobile" branch open for 2 weeks. Slice into vertical deliverables: (1) input detection, (2) UI scaling, (3) control adjustments — each merged to main within a day.

**Verification test:**
At any given time: are there any branches that are more than 2 days old? If yes — that's the merge backlog. Plan to resolve it before opening new work.

---

## ENG-007 — Simplicity as Cognitive Efficiency

**ID:** ENG-007
**Domain:** engineering
**Added:** 2026-06-10
**Source:** context-infrastructure M05 (adapted); complements ENG-003 (YAGNI)

---

**Triggers when:**
- A design is growing in complexity
- Adding a new abstraction, layer, or concept to the system
- The question "should we simplify this?" comes up
- Code review reveals a complex solution to a simple problem
- The phrase "it's a bit complicated but..." appears in explanation

**What to do:**
1. Treat complexity as a tax. Every added concept, layer, or abstraction creates permanent cognitive overhead for all future work.
2. Ask: "Does the value this adds outweigh the permanent cognitive overhead it creates?" The bar is high — most additions don't clear it.
3. Before adding complexity, try removing it: can the same goal be achieved with less? Almost always yes.
4. Prefer boring, direct solutions over elegant, clever ones. Boring code is maintainable code.
5. When reviewing a proposed design: count the number of things a new reader needs to hold in their head to understand it. That count is the complexity tax.

**What NOT to do:**
- Add complexity because it's "more correct" without a current use case that requires that correctness
- Confuse sophisticated with good — the best code does its job in the simplest way anyone can understand
- Add abstraction layers to avoid repeating 2 similar things (wait for 3; see ENG-003)
- Optimize for the reader's impression of cleverness rather than the next developer's comprehension speed

**Why this matters for Xiaozhe specifically:**
As a non-technical builder, every layer of unnecessary complexity costs disproportionately more: harder to explain to collaborators, harder to debug, harder to extend. Simple systems survive longer without a dedicated engineering team.

**Examples:**
- In a product catalog: one flat product table beats a polymorphic inheritance hierarchy, even if someone argues the latter is "more extensible."
- In a game: a simple state enum (PLAYING, PAUSED, GAME_OVER) beats a full state machine library unless there's a real requirement for the transitions the library enables.

**Verification test:**
For any piece of code or design: can you explain how it works to someone unfamiliar with it in 2 minutes? If not — it's probably more complex than it needs to be.

---

## ENG-008 — Bottleneck Efficiency: Find the Constraint First

**ID:** ENG-008
**Domain:** engineering
**Added:** 2026-06-10
**Source:** context-infrastructure X03 (adapted); Theory of Constraints (Goldratt)

---

**Triggers when:**
- A system or process is slower than desired
- Optimization work is being planned
- Multiple places in a system could be improved
- "We should make X faster" comes up without specifying X
- Performance work is being done without profiling data

**What to do:**
1. Find the bottleneck first: the system's throughput is determined by its slowest component. Everything else is irrelevant to overall performance until that constraint is resolved.
2. Profile before optimizing: never guess the bottleneck. Measure. The component everyone assumes is slow usually isn't.
3. Optimize only the bottleneck. Once fixed, the bottleneck moves to the next slowest component — find and repeat.
4. Accept non-bottleneck inefficiency: if component A is the bottleneck, making component B faster doesn't improve overall throughput. Don't optimize B.
5. Apply this beyond code: also applies to process, teams, pipelines, workflows. Find the constraint in the system you're trying to improve.

**What NOT to do:**
- Optimize based on intuition about where the bottleneck is
- Optimize a non-bottleneck and expect system-level improvement
- Optimize multiple things simultaneously — this makes it impossible to attribute improvement
- Skip profiling/measurement because "it's obvious where the problem is"

**Examples:**
- Web app load time: before optimizing JavaScript bundle size, profile where time is actually spent. If 80% of load time is the API call, optimizing JS is wasted effort.
- In a game: before rewriting the rendering loop, use a profiler. The bottleneck might be in collision detection, not rendering.
- In a workflow tool: before automating one step, identify where users spend the most time. Automate the real bottleneck first.

**Verification test:**
Before any optimization work: "Do we have profiling/measurement data showing this specific component is the bottleneck?" If not — measure first, optimize second.

---

## BKD1 — Design for Failure

**ID:** BKD1
**Domain:** engineering/backend
**Criticality:** C1 — CRITICAL
**Added:** 2026-06-11
**Source:** Google SRE Book Ch. 8 — "Handling Overload"; Amazon Builder's Library — "Timeouts, retries, and backoff with jitter"

---

**Triggers when:**
- Making any call to an external service, database, or API
- Designing a new service that depends on other services
- Building retry logic for any operation
- An incident postmortem shows a cascading failure

**What to do:**
1. Assume every external call will fail eventually — design for it explicitly
2. Implement timeouts on all external calls (never wait indefinitely)
3. Use exponential backoff with jitter on retries — not fixed interval
4. Apply circuit breakers: fail fast when a dependency is known to be down
5. Degrade gracefully: if a dependency fails, return a degraded response rather than an error if possible

**What NOT to do:**
- Make external calls without timeouts
- Retry immediately and repeatedly on failure (creates thundering herd)
- Propagate dependency failures to users as hard errors when a degraded response is acceptable

**Verification test:**
For every external dependency: "What happens if this call times out? What happens if it returns a 500? Is there a circuit breaker?"

---

## BKD2 — Monolith First, Decompose Later

**ID:** BKD2
**Domain:** engineering/backend
**Criticality:** C2 — HIGH
**Added:** 2026-06-11
**Source:** Martin Fowler — "MonolithFirst" (martinfowler.com, 2015); Sam Newman — *Building Microservices* (O'Reilly, 2nd ed.)

---

**Triggers when:**
- Starting a new product or service
- Someone proposes microservices architecture for a new project
- A team is small (< 5 engineers) and considering service decomposition
- The phrase "we should design this as microservices from the start" appears

**What to do:**
1. Start with one deployable unit — a well-structured monolith with clear internal module boundaries
2. Decompose only when you have: (a) actual scaling bottlenecks with data, (b) independent team ownership requirements, (c) clear module boundaries proven by at least 6 months of production usage
3. If you do decompose: start with the module that has the clearest boundary and the most independent scaling requirement

**What NOT to do:**
- Design microservices before you understand the domain boundaries
- Decompose because "that's what companies like Netflix do" — they decomposed AFTER proving at scale
- Build a distributed monolith (services that are tightly coupled and must deploy together)

**Verification test:**
"What is the specific, data-backed reason this service must be separate rather than a module in the monolith?"

---

## BKD3 — Four Golden Signals from Day One

**ID:** BKD3
**Domain:** engineering/backend
**Criticality:** C3 — MEDIUM
**Added:** 2026-06-11
**Source:** Google SRE Book Ch. 6 — "Monitoring Distributed Systems"; Rob Ewaschuk — "My Philosophy on Alerting"

---

**Triggers when:**
- Shipping any service to production
- Setting up monitoring for a service
- After a production incident where the issue wasn't detected by monitoring
- The question "how do we know if this service is healthy?" can't be answered

**What to do:**
Instrument these four signals before first production traffic:
1. **Latency**: time to serve requests — distinguish successful vs. failed request latency
2. **Traffic**: how much demand the system is serving (requests/sec, messages/sec)
3. **Errors**: rate of failed requests (5xx, explicit failures, implicit failures like wrong data)
4. **Saturation**: how "full" the service is (CPU %, memory %, queue depth, disk %)

**Verification test:**
For this service: can you answer "what is the current error rate, p99 latency, and traffic volume?" within 30 seconds? If not — monitoring is insufficient.

---

## BKD4 — Idempotency at Network Boundaries

**ID:** BKD4
**Domain:** engineering/backend
**Criticality:** C1 — CRITICAL
**Added:** 2026-06-11
**Source:** Stripe — "Idempotent Requests" API documentation; AWS — DynamoDB conditional writes; Kleppmann — DDIA Ch. 11

---

**Triggers when:**
- Writing any operation that crosses a network boundary
- Building payment or financial operations
- Designing any API endpoint that mutates state
- Implementing event consumers or queue processors

**What to do:**
1. Assign an idempotency key to every mutating operation: a unique identifier per logical operation
2. Store the key and its outcome on first execution
3. On retry: look up the stored outcome and return it — don't re-execute
4. For event consumers: deduplicate by event ID before processing
5. Design all write API endpoints to be idempotent: same request + same key = same result, no matter how many times called

**Verification test:**
For any write operation: "If this request is received twice with the same idempotency key, what happens?" If the answer is "it executes twice" — it is not idempotent.

---

## BKD5 — Service Owns Its Data

**ID:** BKD5
**Domain:** engineering/backend
**Criticality:** C1 — CRITICAL
**Added:** 2026-06-11
**Source:** Sam Newman — *Building Microservices* Ch. 4; Martin Fowler — "Microservices" (martinfowler.com)

---

**Triggers when:**
- Designing how services share data
- Another service is reading directly from a service's database
- Considering a "shared database" architecture
- A service needs data that lives in another service's domain

**What to do:**
1. Each service is the single writer to its own database
2. No other service reads or writes that database directly — all data access goes through the service's API
3. If service B needs data from service A: service A exposes an API; service B calls it
4. For read-heavy cases: event-driven replication (service A publishes events; service B maintains its own read model)

**What NOT to do:**
- Allow two services to share a database schema
- Have service B do a JOIN across service A's and B's tables
- Create a "central database" that multiple services write to

**Verification test:**
"Is any service reading directly from another service's database tables?" If yes — that's a coupling violation.

---

## BKD6 — Backward-Compatible APIs

**ID:** BKD6
**Domain:** engineering/backend
**Criticality:** C1 — CRITICAL
**Added:** 2026-06-11
**Source:** Stripe API versioning documentation; Google API Design Guide; Roy Fielding — REST constraints

---

**Triggers when:**
- Modifying any public or internal API
- Removing or renaming a field in an API response
- Changing the type of an existing field
- Removing an endpoint

**What to do:**
1. Add fields to API responses — never remove existing fields
2. Never change the type of an existing field
3. Never remove an endpoint without a deprecation period (minimum 3 months)
4. When breaking changes are unavoidable: version the API (v1, v2) — both versions live simultaneously during migration
5. Communicate deprecation proactively to all known consumers

**What NOT to do:**
- Remove a field that consumers might be using
- Change `"amount": 1000` (integer) to `"amount": "1000"` (string) without versioning
- Delete an endpoint because "no one is calling it" without verifying

**Verification test:**
For any API change: "Could this change break an existing consumer that was working before this deploy?" If yes — it needs versioning or a deprecation period.

---

## BKD7 — Database Selected by Access Pattern

**ID:** BKD7
**Domain:** engineering/backend
**Criticality:** C2 — HIGH
**Added:** 2026-06-11
**Source:** Martin Kleppmann — *Designing Data-Intensive Applications* Ch. 1-2; Alex Xu — ByteByteGo "Database Selection" videos

---

**Triggers when:**
- Choosing a database for a new service
- Current database is becoming the bottleneck
- A new feature has different data access requirements than existing features

**What to do:**
1. Write out the top 5 query patterns before evaluating any database
2. Match to database type:
   - Complex joins + ACID transactions → PostgreSQL or MySQL
   - Document by ID + flexible schema → MongoDB or Firestore
   - Sub-ms hot-path lookup + caching → Redis
   - Append-heavy, time-series → TimescaleDB or Cassandra
   - Large-scale analytics → BigQuery, Snowflake, or Redshift
3. Prototype with real query patterns, not toy examples

**Verification test:**
"What are the top 5 query patterns for this service? Does this database's storage model efficiently serve those patterns?"
