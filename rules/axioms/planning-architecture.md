# Axioms: Planning and Architecture

---

## ARC-001 — Design for Change: Evolutionary Architecture Over Upfront Design

**ID:** ARC-001
**Domain:** planning-architecture
**Added:** 2026-06-10
**Source:** Martin Fowler — *Refactoring*, *Patterns of Enterprise Application Architecture*, martinfowler.com; ThoughtWorks Technology Radar

---

**Triggers when:**
- Designing a new system or feature from scratch
- There is pressure to "design everything upfront" before building
- The architecture discussion is going in circles without any code written yet
- A system is getting hard to change
- Evaluating whether to refactor or rewrite

**What to do:**
1. Make the simplest architecture that works today. Defer architectural decisions until the last responsible moment — when you have more information.
2. Design for changeability: keep components independently deployable, keep coupling loose, make seams explicit (interfaces, boundaries, APIs)
3. Refactor continuously — small improvements as you go prevent big rewrites later. *Tidy First* (Kent Beck): clean up the code before making a change, not after.
4. Ask: "What is the fitness function for this architecture?" — what tests or metrics tell you if the architecture is still correct? Run them.
5. When adding new capability: follow the Open-Closed Principle — extend, don't modify existing working code.

**What NOT to do:**
- Design a system for hypothetical future requirements (see ENG-003 — YAGNI)
- Build microservices before you have the domain understanding to know the right service boundaries
- Let refactoring accumulate — small continuous refactors are cheaper than periodic big ones
- Rewrite from scratch when targeted refactoring would fix the real problem

**Examples:**
- Magic Picks: don't design a microservices architecture before you know what the product actually does. Start monolith. Split when you understand the boundaries.
- Space shooter: before adding M3 features, tidy the M2 code (clean up technical debt) — this makes M3 easier to add correctly.

**Verification test:**
Can you change any component of the system without changing the other components? If changing one thing requires changing many things — the architecture is coupled. Fix it.

---

## ARC-002 — Start With the Data Model

**ID:** ARC-002
**Domain:** planning-architecture
**Added:** 2026-06-10
**Source:** Alex Xu — *System Design Interview*, ByteByteGo; Martin Fowler — Domain-Driven Design; Fred Brooks — "show me your data structures"

---

**Triggers when:**
- Designing a new feature or system
- Technical planning before implementation
- Something is getting complicated and it's not clear why
- An API design needs review

**What to do:**
1. Before writing any code: sketch the data model. What entities exist? What are their relationships? What does each entity need to store?
2. Get the data model right first — it drives everything else. A good data model makes the API obvious. A bad data model makes everything complicated.
3. Ask: "What queries does this data need to answer?" Design the model to make those queries efficient.
4. Keep the data model normalized first. Denormalize for performance only when you have evidence of a problem.
5. Validate the data model against real use cases — not hypothetical ones.

**What NOT to do:**
- Start with the UI and reverse-engineer the data model
- Add fields to a model "just in case" — every field has a cost
- Design for scale (sharding, replication) before reaching scale
- Change the data model without understanding the migration cost

**Examples:**
- Magic Picks: data model question first — "What does an Image entity need? What does a Collection need? What does the relationship between User→Collection→Image look like?" Then API. Then UI.
- Job search tool: "What does a JobApplication entity need? What's the state machine (applied → interview → offer → rejected)?" Define before building any UI.

**Verification test:**
For any system being designed: does a data model exist on paper (even rough)? Can you answer "where does X live?" for every piece of data the system needs? If not — model first.

---

## ARC-003 — Define API Contracts Before Implementation

**ID:** ARC-003
**Domain:** planning-architecture
**Added:** 2026-06-10
**Source:** Alex Xu — ByteByteGo; Google API Design Guide; Stripe API design philosophy

---

**Triggers when:**
- Building a service that other code will call
- Two components need to communicate
- Multiple people (or agents) are building different parts of the same system
- Planning integration between frontend and backend

**What to do:**
1. Write the API contract first: endpoint, method, request shape, response shape, error codes
2. Agree on the contract before writing implementation on either side
3. Validate the contract against real use cases: can the consumer get everything it needs from this API?
4. Make the API consistent: same naming conventions, same error format, same pagination pattern throughout
5. Version the API from day one — even internal APIs change, and versioning makes change safe

**What NOT to do:**
- Build API and consumer simultaneously without defining the contract first (they'll diverge)
- Return different error shapes from different endpoints — errors are part of the contract
- Design APIs that expose internal implementation details (leaky abstractions)
- Skip API versioning because "it's just internal"

**Examples:**
- Magic Picks: before building image fetch, define: `GET /images?category=string → { images: [{id, url, alt, category}], total: number }`. Agree on this. Then build both sides.

**Verification test:**
Before implementing any API endpoint: does a written contract exist (even a comment or doc) specifying request + response + errors? If a consumer was written against the contract, would it work with the implementation?
