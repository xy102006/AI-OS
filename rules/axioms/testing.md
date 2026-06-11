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
- In a game: unit test for a pure math function like score calculation; integration test for "player kills enemy → score updates → HUD reflects new value"; E2E for "start game → reach win condition → see victory screen."
- In a product with API-driven content: integration test for "given category param → API called → items returned → rendered in grid." Not a unit test per component, not E2E for every category.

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
- Exploratory charter for an e-commerce product: "Explore purchase flow using incomplete payment information to find error handling gaps."
- Exploratory charter for an action game: "Explore combat mechanics using maximum simultaneous inputs to find hitbox/collision edge cases."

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

---

## TST4 — Tests Verify Behavior, Not Implementation

**ID:** TST4
**Domain:** testing
**Criticality:** C1 — CRITICAL
**Added:** 2026-06-11
**Source:** Kent C. Dodds — epicweb.dev, "Testing Implementation Details" (2019); Martin Fowler — "Test Boundaries" (martinfowler.com)

---

**Triggers when:**
- Writing any test
- A refactor breaks tests even though user-facing behavior hasn't changed
- Deciding what to assert in a test
- Tests are fragile and break frequently despite code working correctly

**What to do:**
1. Write tests from the user/consumer perspective: "given this input, produce this output"
2. Assert on what the user sees or what the caller receives — not internal state
3. If refactoring breaks a test without changing behavior: the test is wrong — rewrite it
4. Use Testing Library: query by role, label, text — not by CSS class or data-testid (preferred only when nothing else works)

**What NOT to do:**
- Assert on component internal state (`wrapper.state('isError') === true`)
- Assert on CSS class names or internal variable names
- Break tests by renaming internal methods that users never see
- Test implementation details that the caller/user doesn't care about

**Good test:** "When user submits form with empty email, error message 'Email is required' appears"
**Bad test:** "When user submits form, component state `errorMsg` is `'Email is required'`"

**Verification test:**
"Would this test still pass if the implementation was completely rewritten while keeping the same user-facing behavior?" If yes — it's a good test.

---

## TST5 — Pyramid Distribution: 70% Unit / 20% Integration / 10% E2E

**ID:** TST5
**Domain:** testing
**Criticality:** C2 — HIGH
**Added:** 2026-06-11
**Source:** Martin Fowler — "Test Pyramid" (martinfowler.com); Google Testing Blog — "Just Say No to More End-to-End Tests"; Mike Cohn — *Succeeding with Agile*

---

**Triggers when:**
- Planning test coverage for a new feature
- Test suite is slow or fragile
- E2E tests are the majority of the test suite
- Production bugs consistently escape the test suite

**What to do:**
1. **Unit tests (~70%)**: fast, isolated, pure logic functions. Run in milliseconds. No external dependencies.
2. **Integration tests (~20%)**: test multiple units together against real dependencies (real DB in test environment, real API calls). Catch integration bugs that unit tests miss.
3. **E2E tests (~10%)**: only for critical user journeys (purchase flow, auth, core happy path). Slow, expensive, fragile — use sparingly.
4. Measure the actual distribution quarterly. Adjust if production bugs are escaping.

**Note for frontend:** Apply the Testing Trophy instead — more integration tests, fewer unit tests. See TST-001.

**What NOT to do:**
- Write E2E tests for every feature (slow, fragile, expensive)
- Mock everything in integration tests (you're testing the mock, not the behavior)
- Skip integration tests because "they're slower" — they catch real bugs

**Verification test:**
Count tests by type. Is the distribution roughly 70/20/10? If E2E tests dominate — they're masking a gap in integration tests.

---

## TST6 — Flaky Tests Are Organizational Debt

**ID:** TST6
**Domain:** testing
**Criticality:** C1 — CRITICAL
**Added:** 2026-06-11
**Source:** Google Testing Blog — "Flaky Tests at Google and How We Mitigate Them" (2016); Netflix Test Engineering blog

---

**Triggers when:**
- A test sometimes passes and sometimes fails on the same code
- Team members are re-running CI until it passes
- "Just ignore that test, it always fails sometimes" appears in team communication
- Tests are marked `skip` or `xfail` without a date-bound resolution plan

**What to do:**
1. Fix flaky tests immediately — they are the highest priority testing debt
2. If fix takes > 1 day: quarantine (mark as skipped + open tracking issue with due date)
3. Never accept "it's only sometimes" as a status — all-or-nothing
4. Common causes: shared mutable state between tests, time-dependent assertions, network calls without mocking, race conditions in async code

**What NOT to do:**
- Re-run CI until the flaky test passes and merge
- Mark tests as flaky in a flaky test registry without fixing them
- Accept flakiness as "acceptable" for any test in the main test suite

**Why this matters:** Flaky tests are a trust problem. Once the team learns to ignore failures, real bugs get merged without detection.

**Verification test:**
Run the full test suite 3 times without code changes. Do all results match? Any inconsistency is a flaky test.

---

## TST7 — Mocks Only at True System Boundaries

**ID:** TST7
**Domain:** testing
**Criticality:** C2 — HIGH
**Added:** 2026-06-11
**Source:** Kent Beck; Google Testing Blog — "Mock Roles, Not Objects"; Martin Fowler — "Mocks Aren't Stubs" (martinfowler.com)

---

**Triggers when:**
- Writing a test and deciding whether to mock a dependency
- Tests pass but the same code has bugs in production
- Test setup is more complex than the code being tested

**What to do:**
Mock ONLY what you cannot control:
- External HTTP APIs (third-party services, payment gateways)
- Clocks and random number generators (for determinism)
- Email/SMS providers
- External file systems

Do NOT mock:
- Your own services or modules
- Database repositories (use a test database)
- Internal functions that are part of the system under test

**Why this matters:** Mocks that replace your own code create false confidence. The mock always behaves as you expect — real code doesn't. You end up with tests that pass and production bugs that weren't caught.

**Verification test:**
For each mock in this test: "Is this something outside my system boundary?" If no — remove the mock and use real implementations.

---

## TST8 — Mutation Testing Over Coverage Percentage

**ID:** TST8
**Domain:** testing
**Criticality:** C4 — GROWTH
**Added:** 2026-06-11
**Source:** Meta Engineering Blog — "Automated Testing at Scale"; Henry Coles — Pitest documentation; Stryker Mutator documentation

---

**Triggers when:**
- Code coverage is high but bugs still reach production
- Test suite "feels thorough" but confidence is low
- Coverage percentage is used as a proxy for test quality

**What to do:**
1. Code coverage measures lines executed — not whether tests would catch a bug
2. Mutation testing measures test quality: introduce small changes to the code (mutations) and check whether tests fail
3. High mutation score = tests would catch real bugs; low score = tests pass through broken code
4. Tools: Stryker (JavaScript/TypeScript), Pitest (Java), mutmut (Python)
5. Run mutation testing as a quarterly health check, not on every PR (expensive)

**Verification test:**
"If I introduced a subtle off-by-one error in this function, would any test catch it?" Mutation testing answers this automatically.

---

## TST9 — Exploratory Testing on Every Release

**ID:** TST9
**Domain:** testing
**Criticality:** C3 — MEDIUM
**Added:** 2026-06-11
**Source:** Elisabeth Hendrickson — *Explore It!* (Pragmatic Programmers, 2013); James Bach — Rapid Software Testing (satisfice.com)

---

**Triggers when:**
- Completing a new feature or release
- Automated tests are all passing but confidence is still low
- A bug was found in production that no automated test caught

**What to do:**
1. Write an exploratory test charter: "Explore [feature or area] using [technique] to find [risk type]"
2. Time-box: 30-60 minutes per charter
3. Follow threads: when something feels off, pursue it — don't just mark the happy path
4. Test edges: empty states, max values, unexpected order of operations, network slow/fail, session expiry
5. Document findings: not just pass/fail, but "I explored X and discovered Y"

**Examples of charters:**
- "Explore the purchase flow using incomplete payment info to find error handling gaps"
- "Explore user registration using duplicate email addresses to find auth edge cases"
- "Explore mobile touch controls using rapid multi-touch to find hitbox edge cases"

**Verification test:**
"After this release, can I answer: 'What interesting thing did I discover that I wasn't looking for?'" If the answer is "nothing" — the exploration was surface-level.

---

## TST10 — Contract Tests for Cross-Service Interfaces

**ID:** TST10
**Domain:** testing
**Criticality:** C3 — MEDIUM
**Added:** 2026-06-11
**Source:** Martin Fowler — "Contract Test" (martinfowler.com); Pact Foundation — pact.io; Ian Robinson — consumer-driven contracts

---

**Triggers when:**
- Two services communicate via REST, GraphQL, or events
- A service change breaks a consumer that wasn't tested
- Integration failures are discovered in staging rather than during development

**What to do:**
1. Consumer defines what it expects from the provider (the contract)
2. Provider verifies that it satisfies the consumer's contract
3. Run contract tests in CI for both sides
4. Tool: Pact (pact.io) — most widely adopted consumer-driven contract testing tool
5. Contract failures are treated as blocking — they reveal integration incompatibilities before deployment

**What NOT to do:**
- Discover integration incompatibilities in staging or production
- Test integration only through E2E tests (too slow, too fragile for this purpose)
- Let providers change APIs without checking consumer contracts

**Verification test:**
"If this service's API response changes, would a consumer's tests fail immediately?" If no — contract tests are missing.
