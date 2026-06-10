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
- Space shooter: before adding a new powerup, write a test that says "when player collects speed powerup, moveSpeed increases by 50%." Then implement.
- Magic Picks API: before writing the image fetch function, write a test that says "given a category, returns at least 1 image URL." Then implement.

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
- Magic Picks: don't build a user account system to "support future personalization" before validating that users want personalization at all.
- Space shooter: don't build a level editor "so players can make their own levels" — no one has asked for this. Ship M3 first.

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
- Space shooter M3: don't work in a "m3-mobile" branch for 2 weeks. Slice mobile into: (1) touch input detection, (2) UI scaling, (3) control buttons — each merged to main within a day.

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
- Magic Picks: one flat product table beats a polymorphic inheritance hierarchy, even if someone can argue the latter is "more extensible."
- Space shooter: a simple state enum (PLAYING, PAUSED, GAME_OVER) beats a full state machine library unless there's a real requirement for the transitions the library enables.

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
- Magic Picks load time: before optimizing JavaScript bundle size, profile where actual time is spent. If 80% is the API call, optimizing JS is wasted effort.
- Space shooter: before rewriting the rendering loop, use a profiler. The bottleneck might be in collision detection, not rendering.
- Job search workflow: before automating cover letter writing, identify where the actual time goes. If it's researching companies, automate that first.

**Verification test:**
Before any optimization work: "Do we have profiling/measurement data showing this specific component is the bottleneck?" If not — measure first, optimize second.
