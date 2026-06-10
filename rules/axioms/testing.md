# Axioms: Testing

---

## TST-001 — The Testing Trophy: Integration Tests Are the High-Value Middle

**ID:** TST-001
**Domain:** testing
**Added:** 2026-06-10
**Source:** Kent C. Dodds — Testing Trophy (alternative to classic Testing Pyramid); Martin Fowler (test categories); Google Testing Blog

---

**Triggers when:**
- Deciding what kinds of tests to write
- A test suite is slow, fragile, or failing too often in CI
- There are too many unit tests that pass but bugs still reach production
- Deciding where to invest testing effort on a new codebase
- The question is "should I write a unit test or an integration test?"

**What to do:**
Testing Trophy from bottom to top (invest from middle outward):
1. **Static analysis / type checking** — catches typos, type mismatches, obvious errors. Free and fast. Do this first.
2. **Integration tests (bulk of investment)** — test multiple units working together against real dependencies (real DB, real API responses). These catch the bugs that unit tests miss: integration contracts, data shape mismatches, unexpected side effects.
3. **Unit tests** — for pure logic functions with complex branching. Only when the logic is complex enough that integration tests don't isolate it well.
4. **End-to-end tests (few, targeted)** — for the critical happy path only. Expensive, slow, fragile. Don't use for edge cases.

**What NOT to do:**
- Write unit tests with mocked dependencies as your primary test strategy — mocks lie. They test the mock, not the real behavior.
- Write an E2E test for every feature — pick the 2–3 critical flows only
- Skip integration tests because "they're slower" — they're slower AND more reliable

**Examples:**
- Space shooter: unit test for score calculation (pure math), integration test for "enemy killed → score updates → HUD shows new score," E2E for "start game → kill enemies → reach win condition → see victory screen."
- Magic Picks: integration test for "given category param → API called → images returned → rendered in grid." Not a unit test per image component, not E2E for every category.

**Verification test:**
Is the majority of test investment in integration tests? Are E2E tests limited to 2–3 critical paths? Are unit tests reserved for complex logic, not for simple pass-throughs?

---

## TST-002 — Testing as Investigation, Not Verification

**ID:** TST-002
**Domain:** testing
**Added:** 2026-06-10
**Source:** James Bach & Michael Bolton — Rapid Software Testing (satisfice.com); Elisabeth Hendrickson — *Explore It!*

---

**Triggers when:**
- A feature is "done" but needs testing before shipping
- A bug was reported that automated tests didn't catch
- Automated tests are passing but something feels wrong
- Testing a new feature for the first time
- The question is "how do I test this?"

**What to do:**
1. Treat testing as investigation, not box-checking. The question is "what could go wrong that we haven't thought of?"
2. Write exploratory testing charters: "Explore [area] using [technique] to find [risk type]." Example: "Explore image loading using slow network simulation to find loading state errors."
3. Follow threads. If something feels off, pursue it — don't stop at the happy path.
4. Test the boundaries, not just the middle: empty states, max values, unexpected input, network failure, session expiry.
5. Record what you found and what you tested — not just pass/fail, but "I explored X and found Y."

**What NOT to do:**
- Treat a test plan as a checklist to complete — checking boxes doesn't find bugs, following threads does
- Stop testing when the happy path works
- Assume automated tests caught everything — they only test what they were programmed to test

**Examples:**
- Magic Picks exploratory charter: "Explore image purchase flow using incomplete payment information to find error handling gaps."
- Space shooter exploratory charter: "Explore boss fight using maximum bullet spray to find hitbox/collision edge cases."

**Verification test:**
After testing: can you answer "what interesting thing did I discover that I wasn't looking for?" If the answer is "nothing," the testing was likely surface-level.

---

## TST-003 — Shift Left: Quality Is a Design Decision, Not a Final Check

**ID:** TST-003
**Domain:** testing
**Added:** 2026-06-10
**Source:** Lisa Crispin & Janet Gregory — *Agile Testing*; Google DORA research (deployment frequency and change failure rate); Kent Beck (TDD as shift-left)

---

**Triggers when:**
- Testing is planned "after development is done"
- QA is a separate phase at the end of a sprint or feature cycle
- Bugs are being found late (in staging, or by users)
- The phrase "we'll test it once it's built" appears in planning

**What to do:**
1. Think about how to test a feature BEFORE writing a line of code — not after
2. Acceptance criteria written during planning = test criteria. They are the same thing.
3. Write the test that would fail if the feature is wrong — before building the feature (see ENG-002)
4. Define "done" as: code + tests + review + no known bugs. Not just "code complete."
5. If a feature can't be tested in isolation: it's a design problem. Fix the design.

**What NOT to do:**
- Treat testing as a final phase — it's a parallel activity throughout
- Write acceptance criteria that you can't verify with a test — if you can't test it, you can't ship it
- "Test later" is a commitment to finding bugs later, when fixing them is more expensive

**Verification test:**
For any feature in progress: "Does a failing test exist that will turn green when this feature is correctly implemented?" If no — shift left. Write it now.
