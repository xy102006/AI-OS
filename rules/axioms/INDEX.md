# Axiom Library Index

All axioms are in enriched format with: ID, Name, Domain, Criticality tier (C1-C4), Triggers when, What to do, What NOT to do, Examples, Verification test, Sources, Added date.

**Total axioms:** 80 across 12 domains. Version 0.5.0.

---

## Registered Axioms

| ID | Name | Domain | Criticality | File |
|----|------|--------|-------------|------|
| PRD-001 | Outcome over output | product-building | C2 | product-building.md |
| PRD-002 | Problem before solution | product-building | C2 | product-building.md |
| PRD-003 | The minimum verifiable bet | product-building | C2 | product-building.md |
| PRD-004 | RICE prioritization | product-building | C3 | product-building.md |
| ARC-001 | Design for change: evolutionary architecture | planning-architecture | C2 | planning-architecture.md |
| ARC-002 | Start with the data model | planning-architecture | C2 | planning-architecture.md |
| ARC-003 | Define API contracts before implementation | planning-architecture | C2 | planning-architecture.md |
| ENG-001 | Obtain causal evidence before writing any fix | engineering/debugging | C1 | debugging.md |
| ENG-002 | Red-Green-Refactor: tests as design, not QA | engineering | C2 | engineering.md |
| ENG-003 | YAGNI: build what you need now, not later | engineering | C2 | engineering.md |
| ENG-004 | Short-lived branches: trunk-based development | engineering | C2 | engineering.md |
| ENG-005 | Reverse debug mindset | engineering/debugging | C3 | debugging.md |
| ENG-006 | Systematic debugging: hypothesis testing | engineering/debugging | C3 | debugging.md |
| ENG-007 | Simplicity as cognitive efficiency | engineering | C4 | engineering.md |
| ENG-008 | Bottleneck efficiency: find the constraint first | engineering | C3 | engineering.md |
| BKD1 | Design for failure | backend | C1 | engineering.md |
| BKD2 | Monolith first, decompose later | backend | C2 | engineering.md |
| BKD3 | Four golden signals from day one | backend | C3 | engineering.md |
| BKD4 | Idempotency at network boundaries | backend | C1 | engineering.md |
| BKD5 | Service owns its data | backend | C1 | engineering.md |
| BKD6 | Backward-compatible APIs | backend | C1 | engineering.md |
| BKD7 | Database selected by access pattern | backend | C2 | engineering.md |
| FE1 | Rendering strategy is an architecture decision | frontend | C2 | frontend.md |
| FE2 | LCP resource loads before everything else | frontend | C1 | frontend.md |
| FE3 | Main thread yields under 50ms (INP) | frontend | C1 | frontend.md |
| FE4 | State colocated at lowest owning component | frontend | C3 | frontend.md |
| FE5 | Server state separated from UI state | frontend | C3 | frontend.md |
| FE6 | Bundle budget enforced per route | frontend | C3 | frontend.md |
| FE7 | Tests verify user behavior, not internals | frontend | C2 | frontend.md |
| FE8 | CLS prevented structurally | frontend | C3 | frontend.md |
| FE9 | Semantic HTML always | frontend | C4 | frontend.md |
| FE10 | Constrained design system | frontend | C4 | frontend.md |
| SEC1 | Never trust input from any source | security | C1 | security.md |
| SEC2 | Use proven auth libraries, never roll your own | security | C1 | security.md |
| SEC3 | Encrypt with KMS, never plaintext secrets | security | C1 | security.md |
| SEC4 | Rotate any secret that touched code | security | C1 | security.md |
| SEC5 | Least privilege on every IAM role | security | C2 | security.md |
| SEC6 | SAST in CI before merge | security | C2 | security.md |
| SEC7 | Log security events, never log PII | security | C2 | security.md |
| SEC8 | SBOM and CVE monitoring | security | C3 | security.md |
| SEC9 | Auth + rate limits on every endpoint | security | C3 | security.md |
| SEC10 | Security as continuous process | security | C4 | security.md |
| DEV1 | Error budgets before feature roadmaps | devops/sre | C1 | devops.md |
| DEV2 | Trunk-based development + feature flags | devops/sre | C2 | devops.md |
| DEV3 | Canary deployment with baseline comparison | devops/sre | C2 | devops.md |
| DEV4 | Blameless postmortem within 48 hours | devops/sre | C3 | devops.md |
| DEV5 | Infrastructure is code — no manual changes | devops/sre | C1 | devops.md |
| DEV6 | Eliminate toil every quarter | devops/sre | C4 | devops.md |
| DEV7 | SAST/SCA in CI, block on critical | devops/sre | C2 | devops.md |
| DEV8 | Secrets via workload identity | devops/sre | C3 | devops.md |
| DEV9 | Observability three pillars from day one | devops/sre | C3 | devops.md |
| DEV10 | Chaos engineering once steady state defined | devops/sre | C4 | devops.md |
| DAT1 | Access-pattern-first database selection | data-engineering | C2 | data-engineering.md |
| DAT2 | Idempotency is infrastructure | data-engineering | C1 | data-engineering.md |
| DAT3 | Expand-contract for schema migrations | data-engineering | C1 | data-engineering.md |
| DAT4 | Exactly-once semantics for financial data | data-engineering | C1 | data-engineering.md |
| DAT5 | Partition by time for append-heavy data | data-engineering | C3 | data-engineering.md |
| DAT6 | OLTP and analytics on separate systems | data-engineering | C3 | data-engineering.md |
| DAT7 | Data contracts for cross-team consumers | data-engineering | C3 | data-engineering.md |
| DAT8 | Index aligned to access pattern | data-engineering | C2 | data-engineering.md |
| DAT9 | Shard only at physical hardware limits | data-engineering | C4 | data-engineering.md |
| DAT10 | Cache with explicit invalidation plan | data-engineering | C4 | data-engineering.md |
| TST-001 | Testing Trophy: integration tests are high-value | testing | C2 | testing.md |
| TST-002 | Testing as investigation, not verification | testing | C3 | testing.md |
| TST-003 | Shift left: quality is a design decision | testing | C2 | testing.md |
| TST4 | Tests verify behavior, not implementation | testing | C1 | testing.md |
| TST5 | Pyramid distribution: 70/20/10 | testing | C2 | testing.md |
| TST6 | Flaky tests are organizational debt | testing | C1 | testing.md |
| TST7 | Mocks only at true system boundaries | testing | C2 | testing.md |
| TST8 | Mutation testing over coverage percentage | testing | C4 | testing.md |
| TST9 | Exploratory testing on every release | testing | C3 | testing.md |
| TST10 | Contract tests for cross-service interfaces | testing | C3 | testing.md |
| SHP-001 | Feature flags: merge now, release later | shipping | C2 | shipping.md |
| SHP-002 | Ship small, get signal, iterate | shipping | C2 | shipping.md |
| RES-001 | Primary over secondary: talk to users first | research-analysis | C2 | research-analysis.md |
| RES-002 | Separate problem space from solution space | research-analysis | C2 | research-analysis.md |
| RES-003 | Clone what works before innovating | research-analysis | C3 | research-analysis.md |
| COM-001 | Lead with the answer (Pyramid Principle) | communication | C2 | communication.md |
| COM-002 | Signal over volume | communication | C2 | communication.md |
| COM-003 | Build shared understanding before broadcasting | communication | C3 | communication.md |

---

## Criticality Tiers

| Tier | Definition | Agent behavior |
|---|---|---|
| C1 — CRITICAL | Violation causes: production incidents, data loss, security breach, cascading failure | Agent REFUSES to proceed if forced to violate. Escalates to user. |
| C2 — HIGH | Violation causes: major quality issues, significant rework, compounding technical debt | Applied by default; only overridden with explicit user instruction |
| C3 — MEDIUM | Best practices with meaningful but recoverable impact | Applied unless explicitly overridden by project constraints |
| C4 — GROWTH | Optimization principles; improve quality but not blocking | Applied when time/scope allows |

---

## Routing Quick Reference

| Task | Load These Axioms |
|------|-------------------|
| Bug / unexpected behavior | ENG-001 (always first), ENG-005, ENG-006 |
| New feature or product | PRD-001, PRD-002, PRD-003 |
| Prioritization question | PRD-004 |
| Architecture / system design | ARC-001, ARC-002, ARC-003, ENG-007, BKD2, BKD7 |
| Backend API design | BKD4, BKD5, BKD6, ARC-003 |
| Backend service design | BKD1, BKD2, BKD3, BKD7 |
| Frontend feature | FE1, FE2, FE3, FE7 (C1/C2 first) |
| Frontend performance | FE2, FE3, FE6, FE8 |
| Frontend state management | FE4, FE5 |
| Security review | SEC1, SEC2, SEC3, SEC4 (C1 always), SEC5, SEC6 |
| Auth or payment feature | SEC1, SEC2, SEC3, SEC4 (ALL C1 security) |
| Deploy / pipeline | DEV1, DEV2, DEV3, DEV5, DEV7 |
| Incident response | DEV4, DEV1 (error budget), ENG-001 |
| Infrastructure change | DEV5, DEV8 |
| Data model / schema | DAT1, DAT2, DAT3, ARC-002 |
| Schema migration | DAT3 (expand-contract — always) |
| Financial data pipeline | DAT2, DAT4 (both required) |
| Writing tests | ENG-002, TST4, TST5, TST-001, TST-003 |
| Debugging | ENG-001, ENG-005, ENG-006, TST-002 |
| Flaky test | TST6 (highest priority in testing domain) |
| Performance optimization | ENG-008 (bottleneck first) |
| Shipping / launching | SHP-001, SHP-002, DEV3 |
| Market research / validation | RES-001, RES-002, RES-003 |
| Writing for Xiaozhe | COM-001, COM-002 |
| Exec communication | COM-001, COM-002, COM-003 |
| Code complexity review | ENG-003, ENG-007 |

---

## Sources Represented

**Product / Business**
- **Marty Cagan** — PRD-001, PRD-002, RES-001, RES-002
- **Shreyas Doshi** — PRD-002, PRD-004, COM-001, COM-002, COM-003
- **Lenny Rachitsky** — PRD-004, COM-002
- **Ryan Singer / Basecamp** — PRD-002
- **Alex Hormozi** — PRD-003, SHP-002
- **Sam Parr & Shaan Puri** — PRD-003, RES-003, SHP-002
- **Mohnish Pabrai** — RES-003

**Engineering**
- **Kent Beck** — ENG-002, ENG-003, ENG-004, TST-001, TST-003, TST4, TST6
- **Martin Fowler** — ARC-001, ARC-002 (ref), ENG-003, ENG-004, BKD2, TST4, TST7, DAT3
- **Alex Xu (ByteByteGo)** — ARC-002, ARC-003, BKD7, DAT1
- **Google SRE Book** — BKD1, BKD3, DEV1, DEV4, DEV6
- **Sam Newman** — BKD2, BKD5
- **Stripe Engineering** — BKD4, BKD6, DAT3

**Frontend**
- **Kent C. Dodds (epicweb.dev)** — FE7, TST4, TST5, TST7
- **Addy Osmani (Google)** — FE2, FE3, FE6
- **Adam Wathan & Steve Schoger (Refactoring UI)** — FE10
- **Chrome DevTools / web.dev** — FE2, FE3, FE8

**Security**
- **OWASP Foundation** — SEC1–SEC10 (all)
- **Troy Hunt** — SEC2, SEC4
- **Google BeyondCorp** — SEC5
- **Historical breaches** — SEC1 (Equifax), SEC3/SEC5 (Capital One), SEC4 (Uber)

**DevOps / SRE**
- **Jez Humble & Gene Kim** — DEV2, DEV3 (ref)
- **Kelsey Hightower** — DEV5
- **DORA Research** — DEV2, DEV7
- **Netflix Engineering** — DEV3, DEV10, TST6
- **Charity Majors (honeycomb.io)** — DEV9

**Data Engineering**
- **Martin Kleppmann (DDIA)** — DAT1, DAT2 (ref), DAT3 (ref), DAT4, DAT8, DAT9, DAT10
- **Maxime Beauchemin** — DAT2
- **Jay Kreps (Confluent)** — DAT4

**Testing**
- **James Bach & Michael Bolton** — TST-002
- **Elisabeth Hendrickson** — TST-002, TST9
- **Lisa Crispin & Janet Gregory** — TST-003
- **Meta Engineering Blog** — TST8
- **Google Testing Blog** — TST6, TST7
- **Barbara Minto** — COM-001
- **context-infrastructure (grapeot)** — ENG-005, ENG-006, ENG-007, ENG-008
