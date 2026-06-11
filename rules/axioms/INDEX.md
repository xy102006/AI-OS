# Axiom Library Index

All axioms are in enriched format with: ID, Name, Domain, Criticality tier (C1-C4), Triggers when, What to do, What NOT to do, Examples, Verification test, Sources, Added date.

**Total axioms:** 131 across 18 domains. Version 0.6.0.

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
| BBD1 | Clone before inventing | business-building | C1 | business-building.md |
| BBD2 | The 4 market indicators test | business-building | C1 | business-building.md |
| BBD3 | Willingness-to-pay validation before building | business-building | C1 | business-building.md |
| BBD4 | Unit economics before channel | business-building | C1 | business-building.md |
| BBD5 | The Grand Slam Offer | business-building | C2 | business-building.md |
| BBD6 | The contrarian bet | business-building | C2 | business-building.md |
| BBD7 | Idea maze over first-mover advantage | business-building | C2 | business-building.md |
| BBD8 | Heads I win, tails I don't lose much | business-building | C3 | business-building.md |
| BBD9 | Unsexy beats trendy | business-building | C3 | business-building.md |
| BBD10 | Last mover advantage | business-building | C3 | business-building.md |
| DES1 | Feedback required for every action | product-design | C1 | product-design.md |
| DES2 | Error recovery designed in, not bolted on | product-design | C1 | product-design.md |
| DES3 | Accessibility from day one | product-design | C1 | product-design.md |
| DES4 | Visual hierarchy communicates priority | product-design | C2 | product-design.md |
| DES5 | Spacing as communication | product-design | C2 | product-design.md |
| DES6 | Color for meaning, not decoration | product-design | C2 | product-design.md |
| DES7 | Recognition over recall | product-design | C3 | product-design.md |
| DES8 | Progressive disclosure | product-design | C3 | product-design.md |
| DES9 | Consistent patterns within the product | product-design | C3 | product-design.md |
| DES10 | Minimum design = maximum communication | product-design | C4 | product-design.md |
| GRW1 | Retention before acquisition | growth | C1 | growth.md |
| GRW2 | Retention curve as PMF test | growth | C1 | growth.md |
| GRW3 | Define north star before tactics | growth | C1 | growth.md |
| GRW4 | Find and minimize time-to-magic-moment | growth | C2 | growth.md |
| GRW5 | PMF survey before scaling | growth | C2 | growth.md |
| GRW6 | Test each channel at minimum viable budget first | growth | C2 | growth.md |
| GRW7 | Validate the full funnel | growth | C3 | growth.md |
| GRW8 | Experiment with a declared hypothesis and end date | growth | C3 | growth.md |
| MKT1 | Positioning before campaigns | marketing | C1 | marketing.md |
| MKT2 | Permission before broadcast | marketing | C1 | marketing.md |
| MKT3 | Specificity beats volume | marketing | C1 | marketing.md |
| MKT4 | Headlines are half the work | marketing | C2 | marketing.md |
| MKT5 | Build a personal monopoly | marketing | C2 | marketing.md |
| MKT6 | Rate of revelation | marketing | C2 | marketing.md |
| MKT7 | The Onliness Statement | marketing | C3 | marketing.md |
| MKT8 | Create once, distribute many | marketing | C3 | marketing.md |
| PRD-005 | Opportunity Solution Tree: map problems before solutions | product-building | C1 | product-building.md |
| PRD-006 | Jobs to Be Done: hire or fire | product-building | C1 | product-building.md |
| PRD-007 | The Product Operating Model | product-building | C2 | product-building.md |
| PRD-008 | LNO: not all tasks are equal | product-building | C2 | product-building.md |
| PRD-009 | Upstream thinking: problems solved before they happen | product-building | C3 | product-building.md |
| PRD-010 | Discovery cadence: never go 2 weeks without user contact | product-building | C3 | product-building.md |
| COM-004 | SCQA: Situation-Complication-Question-Answer | communication | C2 | communication.md |
| COM-005 | Rate of revelation: the hook is not the point | communication | C2 | communication.md |
| COM-006 | One big idea per piece | communication | C2 | communication.md |
| COM-007 | CARE format for concise executive updates | communication | C3 | communication.md |
| COM-008 | Write to one person, not an audience | communication | C3 | communication.md |
| RES-004 | Continuous discovery: weekly touchpoints, not research phases | research-analysis | C1 | research-analysis.md |
| RES-005 | The Mom Test: talk about their life, not your idea | research-analysis | C1 | research-analysis.md |
| RES-006 | Customer development: discover before you build | research-analysis | C2 | research-analysis.md |
| RES-007 | Jobs to Be Done in research: what are they hiring this for? | research-analysis | C2 | research-analysis.md |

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
| New business / idea evaluation | BBD1, BBD2, BBD3, BBD4 (all C1 first) |
| Market selection / ICP | BBD2, BBD7 |
| Pricing / offer design | BBD3, BBD5 |
| Competitive strategy | BBD6, BBD7, BBD10 |
| Risk / investment decision | BBD8, BBD9 |
| Business model evaluation | BBD4, BBD9 |
| Writing for Xiaozhe | COM-001, COM-002 |
| Exec communication | COM-001, COM-002, COM-003 |
| Code complexity review | ENG-003, ENG-007 |
| UI / interaction design | DES1, DES2, DES3 (C1 always), DES4, DES5, DES6 |
| Accessibility review | DES3, DES6, DES7 |
| Visual design / layout | DES4, DES5, DES10 |
| Color system | DES6 |
| Complex feature / advanced UI | DES8, DES7 |
| Design system / consistency | DES9, DES10 |
| Growth / retention question | GRW1, GRW2, GRW3 (always first) |
| PMF assessment | GRW2, GRW5 |
| Acquisition / channel planning | GRW1, GRW6, GRW3 |
| Onboarding / activation | GRW4, GRW7 |
| Growth experiment / A/B test | GRW8, GRW7 |
| Scaling decision | GRW2, GRW5, GRW3 |
| Marketing strategy / launch | MKT1, MKT2, MKT3 (all C1 first) |
| Content strategy | MKT3, MKT5, MKT6 |
| Copywriting / ad creative | MKT4 (headline always), MKT3 |
| Brand differentiation | MKT1, MKT7 |
| Personal brand / creator strategy | MKT5, MKT6, MKT3 |
| Content production planning | MKT6, MKT8 |
| Email / newsletter | MKT2, MKT4, MKT3 |
| Content distribution | MKT8, MKT6 |
| Product discovery / user research | RES-004, RES-005, PRD-005, PRD-006 |
| User interview design | RES-005 (Mom Test always), RES-007 (JTBD framing) |
| Customer development / go-to-market | RES-006, PRD-006 |
| Product prioritization | PRD-008 (LNO), PRD-004 (RICE) |
| Product roadmap / feature decision | PRD-005 (OST), PRD-007 (operating model) |
| Executive communication / stakeholder email | COM-001, COM-004 (SCQA), COM-007 (CARE) |
| Content hook / social media writing | COM-005 (rate of revelation), COM-006 (one big idea) |
| Audience writing / newsletter | COM-008 (write to one person), COM-005, COM-006 |
| Upstream problem prevention | PRD-009, PRD-002 |
| Discovery cadence check | PRD-010, RES-004 |

---

## Axiom Boundary Rules

When a task could route to multiple axiom files, use these boundaries:

| Task type | Primary file | NOT these files |
|---|---|---|
| Should we enter this market / is this the right business? | business-building.md | research-analysis.md, product-building.md |
| How do we build this product feature? | product-building.md | business-building.md |
| How do we acquire and retain users? | growth.md | business-building.md |
| Clone what works before inventing (business entry) | business-building.md (BBD1 — canonical) | research-analysis.md |
| Clone as research methodology (how to structure research) | research-analysis.md (RES-003 — research angle) | business-building.md |
| Should we build, buy, or integrate this capability? | vp-engineering sub-skill 2 | research-analysis.md |
| How should the user experience be constructed? | product-design.md | product-building.md |
| Who is the customer and what do they need? | product-building.md (PRD-006 JTBD) | research-analysis.md |
| What messages resonate with our audience? | marketing.md | communication.md |
| How do we write for executive stakeholders? | communication.md (COM-001, COM-004, COM-007) | marketing.md |
| PMF and retention signal? | growth.md (GRW1-3) | research-analysis.md |
| User interview methodology | research-analysis.md (RES-005 Mom Test) | product-building.md |

---

## Sources Represented

**Product / Business**
- **Marty Cagan** — PRD-001, PRD-002, RES-001, RES-002
- **Shreyas Doshi** — PRD-002, PRD-004, COM-001, COM-002, COM-003
- **Lenny Rachitsky** — PRD-004, COM-002
- **Ryan Singer / Basecamp** — PRD-002
- **Alex Hormozi** — PRD-003, SHP-002, BBD2, BBD5
- **Sam Parr & Shaan Puri** — PRD-003, RES-003, SHP-002, BBD7, BBD9
- **Mohnish Pabrai** — RES-003, BBD1, BBD8
- **Peter Thiel** — BBD6, BBD10
- **Rob Fitzpatrick** — BBD3
- **Reid Hoffman** — BBD4
- **David Skok** — BBD4
- **Madhavan Ramanujam** — BBD3
- **Balaji Srinivasan** — BBD7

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
- **Adam Wathan & Steve Schoger (Refactoring UI)** — FE10, DES4, DES5, DES6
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

**Growth**
- **Alex Schultz (Meta VP Growth)** — GRW1, GRW2, GRW3
- **Sean Ellis** — GRW5
- **Andrew Chen (a16z)** — GRW4, GRW6
- **Brian Balfour (Reforge)** — GRW6, GRW7
- **Eric Ries** — GRW8

**Marketing**
- **April Dunford** — MKT1, MKT7
- **Seth Godin** — MKT2, MKT3
- **Ann Handley** — MKT3, MKT8
- **David Ogilvy** — MKT4
- **David Perell** — MKT5, MKT6
- **Nicolas Cole** — MKT6, MKT8
- **Marty Neumeier** — MKT7

**Product Discovery / Research Methodology**
- **Teresa Torres (Continuous Discovery Habits)** — PRD-005 (OST), PRD-010, RES-004
- **Clayton Christensen / Tony Ulwick / Bob Moesta** — PRD-006 (JTBD), RES-007
- **Rob Fitzpatrick (The Mom Test)** — BBD3, RES-005
- **Steve Blank (Four Steps to the Epiphany)** — RES-006
- **Dan Heath (Upstream)** — PRD-009
- **Ryan Singer / Basecamp (Shape Up)** — PRD-002

**Communication / Writing**
- **Nicolas Cole (Ship 30 for 30)** — COM-005, COM-006, MKT6
- **David Perell (Write of Passage)** — MKT5, COM-006
- **Ryan Holiday** — COM-005 (ref)
- **Morning Brew** — COM-008

**Product Design**
- **Don Norman (The Design of Everyday Things)** — DES1, DES2, DES3, DES8
- **Adam Wathan & Steve Schoger (Refactoring UI)** — DES4, DES5, DES6
- **Dieter Rams (10 Principles of Good Design)** — DES10
- **Nielsen Norman Group** — DES1, DES2, DES7, DES8, DES9
- **WCAG 2.1 / W3C** — DES3, DES6
