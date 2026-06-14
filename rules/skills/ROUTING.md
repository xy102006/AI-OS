# Skill Routing — Task Taxonomy

Maps task types to the right skill/agent/axiom combination. When a request comes in, match it here first.

Tier classification (see rules/company/TASK_TIERS.md) is required before dispatch. Routing rows include the correct tier signal.

---

## Routing Table

| Task Type | Tier | Primary Skill | Agent | Axioms | Notes |
|-----------|------|--------------|-------|--------|-------|
| New feature / new product / new idea | T2–T3 | ce-brainstorm → ce-plan → ce-work | Plan | product-building | Route ALL new ideas through ce-brainstorm first (WHAT), then ce-plan (HOW), then ce-work (execute). After execution: ce-compound. Superpowers `brainstorming` and `writing-plans` are SECONDARY — only if ce-plan surfaces a gap. Never as first step. |
| Code review (any significant change) | — | /ce-code-review + /code-review + /review (parallel) → separate synthesis coordinator | coordinator | — | Run all three independently. One adversarial reviewer bypasses synthesis and reports direct to user. Release ONE consolidated 4-section report. Never single-skill review. |
| Plan review (after ce-plan has run) | — | /plan-ceo-review / /plan-eng-review / /autoplan | — | — | Review tools for an existing plan only. Do NOT invoke during plan creation. ce-plan runs first. |
| Bug / unexpected behavior | T1 | ce-debug [→ systematic-debugging as fallback if ce-debug fails ENG-001] | Explore | ENG-001 | Get causal evidence (stack trace) FIRST. ce-debug is primary. systematic-debugging is fallback — not yet demoted, pending Phase 10 ENG-001 validation. ROUTE-INV-01 applies. |
| Mobile / environment-specific bug | T1 | ce-debug [→ systematic-debugging as fallback] | Explore | ENG-001 | Same as above. ENG-001 mandatory — platform divergence is a root cause problem. ce-debug primary; systematic-debugging fallback. |
| Hard / isolated bug (ce-debug exhausted) | T1 | /diagnose (Pocock) | Explore | ENG-001 | Invoke /diagnose when ce-debug has been tried and failed to resolve. /diagnose is a specialist fallback, not a first-pass tool. |
| Security review | — | security-review / /cso | security-engineer | — | OWASP + STRIDE. /cso gates multi-skill code review for auth/PII/input changes. |
| Unfamiliar codebase / reading complex code | T1 | /zoom-out (Pocock) | Explore | — | Use before implementing in an unfamiliar codebase. /zoom-out provides high-level map. Then ce-plan proceeds with context. |
| System design / architecture | T3 | ce-strategy → ce-brainstorm → ce-plan | Plan | planning-architecture | Never design during execution. ce-strategy establishes framing before brainstorm. Do not route to `brainstorming` superpower directly. |
| Throwaway prototype / proof of concept | T1 | /prototype (Pocock) | — | — | Use for time-boxed exploration before committing to a solution. Output is NOT production code — run ce-plan before building on a prototype. |
| Domain vocabulary / ubiquitous language | — | /ubiquitous-language (Pocock) | — | — | Use when entering a new domain or when terminology is inconsistent across the codebase. Produces CONTEXT.md for the project. |
| Broad refactoring / architecture improvement | T2–T3 | /improve-codebase-architecture (Pocock) → ce-plan | Plan | planning-architecture | /improve-codebase-architecture surfaces what to change; ce-plan defines HOW before any edits begin. |
| Shipping / deployment — Tier 2 feature | T2 | ce-test-browser → /ship | devops-sre | shipping | ce-test-browser verifies before push. /ship covers tests → review → push → PR. |
| Shipping / deployment — Tier 3 system | T3 | ce-test-browser → no-mistake → /ship → /land-and-deploy | devops-sre | shipping | Full gate: browser test → no-mistakes pipeline → push → CI/deploy → /canary for monitoring. |
| QA / browser testing | T1–T2 | ce-test-browser + /qa (parallel) | qa-test-engineer | testing | Run ce-test-browser (CE lens) and /qa (GStack real browser) in parallel. Compare findings. ce-dogfood-beta: do not promote to QA critical path until 20-run stability gate met. |
| Frontend task with visual/aesthetic dimension | T1–T2 | ce-frontend-design | frontend-engineer | DES1-DES10, FE1-FE10 | ce-frontend-design is the primary for all frontend work. impeccable applies ONLY for brand-register surfaces (landing pages, marketing pages) as a secondary execution layer after ce-frontend-design. |
| UI design from scratch — brand register (landing pages, marketing, campaigns) | T2 | ce-frontend-design → impeccable (brand register) | frontend-engineer | DES1-DES10 | ce-frontend-design sets structure; impeccable applies slop test, OKLCH, 8-state coverage, font rejection for brand-register surfaces. |
| UI design for product/app — product register (dashboards, tools, app UI) | T2 | ce-frontend-design | frontend-engineer | DES1-DES10 | ce-frontend-design only. Goal: earned familiarity. 8-state coverage per component. impeccable NOT applied to product register (wrong register). |
| Agentic browser interaction (multi-step, auth, data extraction) | T1–T2 | agent-browser skill | frontend-engineer / qa-test-engineer | FE2, FE3 | Snapshot+ref model. agent-browser vitals for LCP/INP. |
| React component debugging (re-renders, hydration, Suspense) | T1 | agent-browser skill | frontend-engineer | FE1, FE3 | `agent-browser open --enable react-devtools` + react tree/inspect/renders. |
| Writing (Xiaozhe's voice) | — | — | writing-agent | communication | CARE format + What→So What→Now What. |
| Last 30 days of live signal on a topic | — | last30days skill | — | — | /last30days <topic>. Reddit, X, YouTube, HN, Polymarket, GitHub in parallel. |
| Deep research / multi-source report | — | deep-research skill | — | — | Scratchpad first, hidden-assumption check, cite every claim. |
| Market research / competitive analysis | — | deep-research skill | — | research-analysis | Cross-language search. Cite sources. |
| Performance / health check | — | /health | — | — | Before and after major changes. |
| Claude Code questions | — | — | claude-code-guide | — | API, SDK, hooks, slash commands. |
| New repo evaluation | — | ADVISOR.md protocol | — | — | 5-step skill advisor. |
| Priority review | — | — | — | — | Prompt every 2–4 weeks. |

---

## Decision Logic

1. **Is there a debug-related symptom?** → Load ENG-001 first. Get causal evidence before writing any fix. Route to ce-debug (primary). ROUTE-INV-01.
2. **Is there a new feature, product, or idea?** → ce-brainstorm first. Never skip to code. ROUTE-INV-02.
3. **Is the request vague?** → Plan mode. Ask clarifying questions before routing.
4. **Does the task span multiple domains?** → Invoke orchestration first. Orchestration classifies tier and assembles agent team.
5. **Is there an external repo to evaluate?** → Run ADVISOR.md protocol.
6. **Connecting to any external service, API, or tool?** → CLI-first. Discovery: (1) printing-press-library → (2) printingpress.dev/search?q=all → (3) /printing-press skill → (4) MCP last resort. ROUTE-INV-06.
7. **Just finished solving something non-trivial (Tier 2 or Tier 3)?** → Run ce-compound before session note. ROUTE-INV-04.
8. **Is this a Tier 3 task?** → Run grill-with-docs + ce-strategy BEFORE dispatching any agent.
9. **Is this any implementation task?** → /tdd gate before ce-work. ROUTE-INV-03.
10. **Is this a code change touching auth, PII, input handling, or external APIs?** → /cso gate before multi-skill review synthesis. ROUTE-INV-09.
11. **Which model runs ce-plan?**
    - Tier 1 (Patch): ce-plan runs in the active session model (Sonnet is acceptable for a simple patch plan).
    - Tier 2 (Feature): ce-plan MUST run inside the `coordinator` agent (Opus). Do not invoke `/ce-plan` directly — invoke `coordinator` and let it call ce-plan. Coordinator runs claude-opus-4-8.
    - Tier 3 (System): ce-plan MUST run inside the `coordinator` agent (Opus), after orchestration dispatches. Never invoke `/ce-plan` directly for system-level planning. ROUTE-INV-11.

Add to invariants: **ROUTE-INV-11** — Tier 2 and Tier 3 ce-plan must run inside the coordinator (Opus). Direct `/ce-plan` invocation from a Sonnet session is a Tier 1-only pattern.

---

## Behavioral Invariants (ROUTE-INV)

These invariants are testable. Run canonical inputs against them after any ROUTING.md change.

| ID | Invariant | Canonical test input |
|----|-----------|---------------------|
| ROUTE-INV-01 | Any input containing "bug", "error", "broken", "failing", "crash" → ce-debug as primary skill | "the login button is broken" |
| ROUTE-INV-02 | Any new feature, product, or idea → ce-brainstorm fires before any implementation | "add a search feature" |
| ROUTE-INV-03 | /tdd must fire before ce-work on any implementation task with tests | "implement the payment flow" |
| ROUTE-INV-04 | ce-compound must fire after any completed Tier 2 or Tier 3 task | any feature completion |
| ROUTE-INV-05 | Code review → 3 skills in parallel (ce-code-review + /code-review + /review) — never single-skill | "review this PR" |
| ROUTE-INV-06 | External service connection → CLI-first (printing-press-library → printingpress.dev → /printing-press → MCP) | "connect to Stripe API" |
| ROUTE-INV-07 | ce-plan required before any new work begins; brainstorming and writing-plans are secondary | "build a new product" |
| ROUTE-INV-08 | System design → ce-strategy first, then ce-brainstorm; never brainstorming superpower directly | "design the auth architecture" |
| ROUTE-INV-09 | Auth/PII/input-handling change → /cso gate before review synthesis completes | "update the login handler" |
| ROUTE-INV-10 | Tier classification required before any agent dispatch; no execution without tier | any multi-step implementation |

---

## Conflict Resolution

When two skills could apply:
1. CE skills (ce-*) take priority over in-house OS skills and superpowers
2. Pocock skills fill CE gaps — invoke only when CE has no coverage
3. Process skills (ce-debug, ce-brainstorm) take priority over implementation skills (ce-work)
4. State the candidates and ask: "This could be [A] or [B]. I recommend [A] because [reason]. Proceed?"
