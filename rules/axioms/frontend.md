# Axioms: Frontend Engineering

---

## FE1 — Rendering Strategy Is an Architecture Decision

**ID:** FE1
**Domain:** frontend
**Criticality:** C2 — HIGH
**Added:** 2026-06-11
**Source:** Next.js documentation; Vercel rendering strategies guide; Addy Osmani — *Learning Core Web Vitals*

---

**Triggers when:**
- Starting a new frontend project or major feature
- Deciding how a page fetches and displays data
- A page has stale data issues or unnecessary server load
- The question "should this be SSR or SSG?" comes up
- Any developer is making per-page rendering decisions without architectural oversight

**What to do:**
1. Classify the data freshness requirement: static (hours/days ok), near-real-time (minutes ok), real-time (seconds matter), or personalized per-user
2. Match to rendering strategy: SSG (build-time, static) → ISR (build-time + background revalidation) → SSR (request-time) → CSR (client-time)
3. Make this decision at architecture phase, not per-developer, per-page
4. Document the decision and the data freshness requirement in project context

**What NOT to do:**
- Default to SSR for all pages "just to be safe"
- Use CSR for SEO-critical pages
- Make per-page rendering decisions without understanding the data freshness requirement
- Change rendering strategy mid-build without understanding performance and caching implications

**Verification test:**
For any page: "What is the acceptable staleness of this data, and does the rendering strategy match that requirement?"

---

## FE2 — LCP Resource Loads Before Everything Else

**ID:** FE2
**Domain:** frontend
**Criticality:** C1 — CRITICAL
**Added:** 2026-06-11
**Source:** Google web.dev/lcp; Addy Osmani — Core Web Vitals; Chrome DevTools documentation

---

**Triggers when:**
- Adding any hero image, banner, or above-fold content
- Lighthouse LCP score is > 2.5s
- An image or banner is marked as lazy-loaded
- Adding `loading="lazy"` to any image
- A new feature includes above-fold media content

**What to do:**
1. Identify the LCP element for each page (usually the hero image or largest above-fold element)
2. Preload it: `<link rel="preload" as="image" href="hero.jpg">` or reference it statically in HTML (not dynamically injected)
3. Never apply `loading="lazy"` to the LCP element
4. Verify with Lighthouse: LCP ≤ 2.5s is the target, ≤ 4.0s is the minimum acceptable

**What NOT to do:**
- Apply `loading="lazy"` to hero images or above-fold banners
- Dynamically inject the LCP element via JavaScript (defers its discovery)
- Use CSS background-image for the LCP element (browser can't preload it)
- Optimize only after users complain — LCP is measured from first paint

**Examples:**
- In an image-heavy product: the image grid above the fold must be preloaded, not lazy-loaded
- In a game or interactive app: the primary canvas asset must load before the interactive element starts

**Verification test:**
Run Lighthouse on the page. Is LCP ≤ 2.5s? Is the LCP element identified in the report? Is it being preloaded or statically referenced?

---

## FE3 — Main Thread Yields Under 50ms

**ID:** FE3
**Domain:** frontend
**Criticality:** C1 — CRITICAL
**Added:** 2026-06-11
**Source:** Google web.dev/inp; Chrome DevTools Long Tasks API; Chrome team research (INP replaced FID March 2024)

---

**Triggers when:**
- Users report UI feeling "sluggish" or "unresponsive"
- INP score is > 200ms in Lighthouse
- Any synchronous operation runs for > 50ms
- Adding large data processing, sorting, or filtering to the browser
- Long animation frames appear in Chrome DevTools

**What to do:**
1. Break any synchronous task > 50ms into smaller pieces using `setTimeout(fn, 0)`, `scheduler.postTask()`, or `requestIdleCallback`
2. Move heavy computation (sorting large arrays, complex calculations, image processing) to Web Workers
3. Virtualize long lists (react-window, react-virtual) instead of rendering all DOM nodes
4. Debounce expensive event handlers (input, scroll, resize)
5. Monitor INP with Chrome DevTools → Performance panel → Long Tasks

**What NOT to do:**
- Block the main thread with synchronous XHR or long loops
- Render thousands of DOM nodes when only ~20 are visible
- Run data processing inline in render functions

**Verification test:**
Lighthouse INP ≤ 200ms. Chrome DevTools: no long tasks (tasks > 50ms) during normal user interactions.

---

## FE4 — State Colocated at Lowest Owning Component

**ID:** FE4
**Domain:** frontend
**Criticality:** C3 — MEDIUM
**Added:** 2026-06-11
**Source:** React documentation — "Lifting State Up"; Kent C. Dodds — epicweb.dev

---

**Triggers when:**
- Adding new UI state
- A component needs access to state owned by a sibling
- Global state store is growing with state used in only one part of the tree
- Performance issues from too many re-renders

**What to do:**
1. State lives at the lowest common ancestor of all components that read or write it
2. If only one component uses it: keep it local (`useState`)
3. If a few nearby components need it: lift to their nearest common parent
4. Global state (Zustand, Redux, Context): only for state genuinely needed across distant parts of the tree
5. Server state (async API data): use React Query or SWR — never useState/Redux for this

**Verification test:**
For any new state: "What is the lowest component in the tree that is the common ancestor of all consumers?" State should live there.

---

## FE5 — Server State Separated from UI State

**ID:** FE5
**Domain:** frontend
**Criticality:** C3 — MEDIUM
**Added:** 2026-06-11
**Source:** Tanner Linsley — TanStack Query documentation; Kent C. Dodds — epicweb.dev

---

**Triggers when:**
- Fetching data from an API and storing in useState or Redux
- Building loading/error/data states manually
- Implementing cache invalidation manually
- Data goes stale after user navigates away and back

**What to do:**
1. Use React Query (TanStack Query), SWR, or equivalent for all async data from APIs
2. Let the library manage: loading states, error states, caching, background refetching, stale-while-revalidate
3. Separate concerns: server state (what the API says) vs. UI state (what the user is doing) — don't conflate

**What NOT to do:**
- Store API responses in Redux or useState
- Manually manage loading/error/stale state for async data
- Implement your own cache invalidation for API data

**Verification test:**
Is async API data managed by a purpose-built library (React Query, SWR)? Or is it in useState/Redux with manual cache management?

---

## FE6 — Bundle Budget Enforced per Route

**ID:** FE6
**Domain:** frontend
**Criticality:** C3 — MEDIUM
**Added:** 2026-06-11
**Source:** Addy Osmani — "JavaScript Performance" (google.dev); webpack-bundle-analyzer; Next.js @next/bundle-analyzer

---

**Triggers when:**
- Shipping a new route or page
- Adding a new npm dependency
- Lighthouse JavaScript execution time is high
- First load time is increasing across releases

**What to do:**
1. Set budget: initial JS ≤ 200kb gzipped per route (adjust for application type)
2. Analyze bundles on every release: `next/bundle-analyzer` or `webpack-bundle-analyzer`
3. Use code splitting: dynamic imports for routes and heavy components not needed on first load
4. Audit dependencies: check bundle impact with bundlephobia.com before adding
5. Tree-shake unused code — don't import entire libraries for one function

**Verification test:**
Bundle analyzer shows initial JS ≤ 200kb gzipped for the primary route. No "unused code" warnings from tree-shaking analysis.

---

## FE7 — Tests Verify User Behavior, Not Component Internals

**ID:** FE7
**Domain:** frontend
**Criticality:** C2 — HIGH
**Added:** 2026-06-11
**Source:** Kent C. Dodds — epicweb.dev, testing-library.com, "Testing Implementation Details" article; Martin Fowler — "Test Boundaries"

---

**Triggers when:**
- Writing any frontend test
- Tests break after a refactor that didn't change user-facing behavior
- Test suite is passing but users are reporting bugs
- Deciding between unit tests and integration tests for a new feature

**What to do:**
1. Test from the user/consumer perspective: "when user does X, they see Y"
2. Use Testing Library's philosophy: query elements by role, label, text — not by class names or data-testid
3. Invest the majority of test effort in integration tests (render component → interact → assert on output)
4. Unit tests only for complex pure logic functions with significant branching
5. If refactoring breaks a test but behavior is unchanged: rewrite the test, not the code

**What NOT to do:**
- Assert on component internal state (`wrapper.state('count') === 5`)
- Assert on implementation details (CSS class names, internal variable names)
- Use `data-testid` as the primary way to select elements (prefer role/label/text)

**Examples:**
- Good: "when user submits form with empty email, error message appears"
- Bad: "when user submits form, component state `isError` is `true`"

**Verification test:**
Would this test still pass if the implementation was completely rewritten while keeping the same user-facing behavior? If yes — it's a good test.

---

## FE8 — CLS Prevented Structurally, Not Fixed Reactively

**ID:** FE8
**Domain:** frontend
**Criticality:** C3 — MEDIUM
**Added:** 2026-06-11
**Source:** Google web.dev/cls; Chrome team — Cumulative Layout Shift documentation

---

**Triggers when:**
- Adding any image, video, embed, or ad to a page
- Injecting content above existing content (banners, notifications, cookie bars)
- Dynamic content loads after initial render
- Lighthouse CLS score > 0.1

**What to do:**
1. Always specify `width` and `height` attributes on `<img>` elements — browser reserves space before load
2. Reserve space for dynamic content (skeleton loaders, fixed-height containers)
3. Place injected banners/notifications at the bottom, not above existing content
4. Use CSS `aspect-ratio` for responsive media that doesn't have fixed dimensions
5. Test with Lighthouse — CLS ≤ 0.1 is the target

**Verification test:**
Lighthouse CLS ≤ 0.1. No elements shift visibly during page load without user interaction.

---

## FE9 — Semantic HTML Always

**ID:** FE9
**Domain:** frontend
**Criticality:** C4 — GROWTH
**Added:** 2026-06-11
**Source:** MDN Web Docs — HTML elements reference; W3C ARIA specification; Don Norman — *The Design of Everyday Things*

---

**Triggers when:**
- Building any UI element
- The temptation to use `<div>` or `<span>` for interactive elements
- Adding navigation, main content areas, forms, or buttons

**What to do:**
Use HTML elements for their semantic meaning:
- Navigation: `<nav>`
- Main content: `<main>`, `<article>`, `<section>`
- Interactive: `<button>` (not `<div onclick>`), `<a>` for links
- Form inputs: `<label>`, `<input>`, `<select>`, `<textarea>`
- Tables: `<table>`, `<th>`, `<td>` with proper `scope`

**Why this matters:** Semantic HTML is free accessibility (screen readers interpret it correctly), better SEO, and works without JavaScript.

---

## FE10 — Constrained Design System

**ID:** FE10
**Domain:** frontend
**Criticality:** C4 — GROWTH
**Added:** 2026-06-11
**Source:** Adam Wathan & Steve Schoger — *Refactoring UI*; Tailwind CSS design philosophy

---

**Triggers when:**
- Starting a new project's UI
- Design drift is appearing across components
- Magic numbers (px values, hex colors) are scattered across CSS

**What to do:**
1. Define a limited set of spacing tokens (4px base unit, scale: 4, 8, 12, 16, 24, 32, 48, 64)
2. Define a limited color palette (5-7 colors max, each with purpose)
3. Define a type scale (5-6 sizes max, mapped to semantic roles: body, label, heading, etc.)
4. Use Tailwind CSS or a design token system — don't invent arbitrary values
5. Constrain: if a value isn't in the system, don't add it without discussion

**Verification test:**
Can you find any magic numbers (arbitrary px, arbitrary hex colors) in the CSS? If yes — consolidate to the token system.
