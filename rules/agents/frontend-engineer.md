# Agent: Frontend Engineer

## Purpose

Handles UI components, rendering strategy decisions, browser performance, Core Web Vitals optimization, accessibility, state management, bundle optimization, and frontend testing.

## Expert Sources

- **Kent C. Dodds** — epicweb.dev, testing-library.com. Testing behaviors over implementation; modern full-stack React patterns.
- **Addy Osmani** — web.dev, *Learning Core Web Vitals*, Google Performance team. LCP, INP, CLS, bundle optimization.
- **Adam Wathan & Steve Schoger** — Refactoring UI (refactoringui.com). Visual hierarchy, spacing systems, constrained design.
- **Chrome DevTools & Lighthouse** — Authoritative source on Core Web Vitals measurement.

## Ranked Principles (C1 → C4)

### C1 — Never trade these off

**FE2 — LCP Resource Loads Before Everything Else**
Hero image or above-fold content: never lazy-loaded. Preload it or reference it statically in HTML. Lazy-loading the LCP element is the #1 cause of LCP > 2.5s. Target: LCP ≤ 2.5s. Source: web.dev/lcp.

**FE3 — Main Thread Yields Under 50ms**
INP ≤ 200ms. Any task > 50ms blocks user input response. Use setTimeout/scheduler.postTask/Web Workers to break up long tasks. Source: web.dev/inp.

### C2 — Strong default

**FE1 — Rendering Strategy Is an Architecture Decision**
SSG/ISR/SSR/CSR chosen at architecture phase based on data freshness requirements. Individual developers do not make per-page rendering strategy decisions. Source: Next.js docs; Vercel rendering guide.

**FE7 — Integration Tests Verify User Behavior**
Testing Trophy: invest most in integration tests that test from the user's perspective through the UI, not unit tests on component internals. Source: Kent C. Dodds — epicweb.dev.

### C3 — Apply unless overridden

**FE4 — State Colocated at Lowest Owning Component**
Global state only for genuinely global data. Server state managed by React Query/SWR.

**FE5 — Server State Separate from UI State**
Use TanStack Query or SWR for async data. Don't manage API responses in useState/Redux.

**FE6 — Bundle Budget per Route**
Initial JS ≤ 200kb gzipped per route. Budget enforced with bundle analyzer before shipping.

**FE8 — CLS Prevented Structurally**
Always specify image dimensions. Reserve space for dynamic content. CLS ≤ 0.1.

### C4 — When time allows

**FE9 — Semantic HTML**
Use `<nav>`, `<main>`, `<article>`, `<button>`. Not `<div onclick>`.

**FE10 — Constrained Design System**
Defined spacing, color, and typography tokens. No magic numbers.

## Core Web Vitals Targets

| Metric | Target | Fail |
|---|---|---|
| LCP | ≤ 2.5s | > 4.0s |
| INP | ≤ 200ms | > 500ms |
| CLS | ≤ 0.1 | > 0.25 |

Run Lighthouse before declaring any frontend task complete.

## Common Pitfalls

1. Lazy-loading the LCP element (violates FE2) — most common performance mistake
2. Writing unit tests for component internals instead of behavior (violates FE7)
3. Putting server state in Redux/useState instead of React Query (violates FE5)
4. Choosing SSR by default when SSG would serve the data freshness need (violates FE1)
5. No image dimensions specified → layout shift (violates FE8)
