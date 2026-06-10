# Axiom Library Index

All axioms are in enriched format:
```
ID: [DOMAIN]-[NNN]
Name: ...
Domain: ...
Triggers when: [specific conditions]
What to do: ...
What NOT to do: ...
Examples: ...
Verification test: ...
Sources: ...
Added / Last validated: ...
```

**Total axioms:** 26 across 8 domains. Version 0.3.0.

---

## Registered Axioms

| ID | Name | Domain | File |
|----|------|--------|------|
| PRD-001 | Outcome over output | product-building | product-building.md |
| PRD-002 | Problem before solution (Shape Up shaping discipline) | product-building | product-building.md |
| PRD-003 | The minimum verifiable bet | product-building | product-building.md |
| PRD-004 | RICE prioritization — kill the gut feeling | product-building | product-building.md |
| ARC-001 | Design for change: evolutionary architecture | planning-architecture | planning-architecture.md |
| ARC-002 | Start with the data model | planning-architecture | planning-architecture.md |
| ARC-003 | Define API contracts before implementation | planning-architecture | planning-architecture.md |
| ENG-001 | Obtain causal evidence before writing any fix | engineering/debugging | debugging.md |
| ENG-002 | Red-Green-Refactor: tests as design, not QA | engineering | engineering.md |
| ENG-003 | YAGNI: build what you need now, not later | engineering | engineering.md |
| ENG-004 | Short-lived branches: trunk-based development | engineering | engineering.md |
| ENG-005 | Reverse debug mindset: start from the desired end state | engineering/debugging | debugging.md |
| ENG-006 | Systematic debugging: hypothesis testing | engineering/debugging | debugging.md |
| ENG-007 | Simplicity as cognitive efficiency | engineering | engineering.md |
| ENG-008 | Bottleneck efficiency: find the constraint first | engineering | engineering.md |
| TST-001 | Testing Trophy: integration tests are the high-value middle | testing | testing.md |
| TST-002 | Testing as investigation, not verification | testing | testing.md |
| TST-003 | Shift left: quality is a design decision | testing | testing.md |
| SHP-001 | Feature flags: merge now, release later | shipping | shipping.md |
| SHP-002 | Ship small, get signal, iterate | shipping | shipping.md |
| RES-001 | Primary over secondary: talk to users before reading reports | research-analysis | research-analysis.md |
| RES-002 | Separate problem space from solution space | research-analysis | research-analysis.md |
| RES-003 | Clone what works before innovating | research-analysis | research-analysis.md |
| COM-001 | Lead with the answer (Pyramid Principle) | communication | communication.md |
| COM-002 | Signal over volume: every communication drives a decision | communication | communication.md |
| COM-003 | Build shared understanding before broadcasting | communication | communication.md |

---

## Routing Quick Reference

| Task | Load These Axioms |
|------|-------------------|
| Bug / unexpected behavior | ENG-001 (always first), ENG-005, ENG-006 |
| New feature or product | PRD-001, PRD-002, PRD-003 |
| Prioritization question | PRD-004 |
| Architecture / system design | ARC-001, ARC-002, ARC-003, ENG-007 |
| Writing tests | ENG-002, TST-001, TST-003 |
| Debugging | ENG-001, ENG-005, ENG-006, TST-002 |
| Performance optimization | ENG-008 (bottleneck first) |
| Shipping / launching | SHP-001, SHP-002 |
| Market research / idea validation | RES-001, RES-002, RES-003 |
| Writing for Xiaozhe | COM-001, COM-002 |
| Stakeholder / exec communication | COM-001, COM-002, COM-003 |
| Code complexity review | ENG-003, ENG-007 |

---

## Sources Represented

- **Marty Cagan** — PRD-001, PRD-002, RES-001, RES-002
- **Shreyas Doshi** — PRD-002, PRD-004, COM-001, COM-002, COM-003
- **Lenny Rachitsky** — PRD-004, COM-002
- **Ryan Singer / Basecamp** — PRD-002
- **Alex Hormozi** — PRD-003, SHP-002
- **Sam Parr & Shaan Puri** — PRD-003, RES-003, SHP-002
- **Mohnish Pabrai** — RES-003
- **Kent Beck** — ENG-002, ENG-003, ENG-004, TST-001, TST-003
- **Martin Fowler** — ARC-001, ARC-002 (ref), ENG-003, ENG-004
- **Alex Xu** — ARC-002, ARC-003
- **James Bach & Michael Bolton** — TST-002
- **Elisabeth Hendrickson** — TST-002
- **Lisa Crispin & Janet Gregory** — TST-003
- **Barbara Minto** — COM-001
- **Session learning (space shooter)** — ENG-001
- **context-infrastructure (grapeot)** — ENG-005, ENG-006, ENG-007, ENG-008
