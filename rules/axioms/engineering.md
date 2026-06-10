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
