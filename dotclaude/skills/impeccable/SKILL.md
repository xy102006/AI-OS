---
name: impeccable
description: "Use when the user wants to design, redesign, shape, critique, audit, polish, clarify, distill, harden, optimize, adapt, animate, colorize, extract, or otherwise improve a frontend interface. Covers websites, landing pages, dashboards, product UI, app shells, components, forms, settings, onboarding, and empty states. Handles UX review, visual hierarchy, information architecture, cognitive load, accessibility, performance, responsive behavior, theming, anti-patterns, typography, fonts, spacing, layout, alignment, color, motion, micro-interactions, UX copy, error states, edge cases, i18n, and reusable design systems or tokens. Also use for bland designs that need to become bolder or more delightful, loud designs that should become quieter, live browser iteration on UI elements, or ambitious visual effects that should feel technically extraordinary. Also triggers for: fix, repair, clean up, tighten, or adjust a specific UI element; hover states, focus states, active states, disabled states; spacing, padding, alignment, or margin corrections; any incremental UI repair where craft standards still apply. Not for backend-only or non-UI tasks."
argument-hint: "[command] [target]"
user-invocable: true
allowed-tools:
  - Bash(npx impeccable *)
license: Apache 2.0
---

Designs and iterates production-grade frontend interfaces. Real working code, committed design choices, exceptional craft.

## Layered design system

This skill is **Layer 2 (execution quality)** in a two-layer design system:

**Layer 1 — DES1-DES10 axioms (always active)**
Interaction principles from Don Norman / NNGroup / WCAG. Answers: *Is this interaction well-designed?*
- DES1: Every action has feedback within 100ms (C1)
- DES2: Error recovery designed in (C1)
- DES3: Accessibility from day one — contrast, touch targets, labels, focus, alt text (C1)
- DES4: Visual hierarchy communicates priority (C2)
- DES5: Spacing as communication — 4px base scale (C2)
- DES6: Color for meaning, not decoration (C2)
- DES7-DES10: Recognition, progressive disclosure, consistency, minimum design

**Layer 2 — This skill (triggers when visual/aesthetic dimension exists)**
Execution quality. Answers: *Does this avoid looking AI-generated? Is it distinctive (brand) or appropriately familiar (product)?*

**DES3 (Accessibility, C1-CRITICAL) stays active at design time.** This skill's `audit` command handles the accessibility verification pass — it does not replace DES3's upfront requirements.

---

## Setup (required before every task)

1. **Declare the register** — the single most important decision:
   - **Brand register** (landing pages, marketing, campaigns, portfolios — design IS the product): read `reference/brand.md`. Goal: distinctive. Failure mode: invisible.
   - **Product register** (app UI, dashboards, admin tools — design SERVES the product): read `reference/product.md`. Goal: earned familiarity. Failure mode: strangeness without purpose.
   - Pick by first match: (1) task cue; (2) surface in focus; (3) `register` field in PRODUCT.md if present.

2. **For new projects** — run `node {{scripts_path}}/context.mjs` once per session. If it reports `NO_PRODUCT_MD`, follow `reference/init.md` first.

3. **Read existing design conventions** — read at least one project file (CSS / tokens / theme / representative component). Don't reinvent what already exists.

4. **If invoking a sub-command** (`craft`, `audit`, `polish`, etc.) — read `reference/<command>.md`. Non-optional.

5. **For brand-new projects with no committed brand colors** — run `node {{scripts_path}}/palette.mjs` to receive a seed color. Use OKLCH throughout.

---

## Design rules

### Color

- Use **OKLCH** for all new color work. Never hand-type HSL or hex in CSS (only in third-party examples or imported assets).
- Verify contrast: body text ≥4.5:1; large text ≥3:1; placeholder text ≥4.5:1.
- Gray text on a colored background: use a darker shade of the background's own hue, or transparency — never plain gray.
- **Tinted neutrals**: add 0.005–0.015 chroma toward the brand's hue. Not toward generic warm or cool.

**For new projects — pick a color strategy before picking any color:**
- Restrained: tinted neutrals + one accent ≤10% (product default)
- Committed: one saturated color at 30–60% of surface (brand default)
- Full palette: 3–4 named roles used deliberately
- Drenched: the surface IS the color

**THE CREAM BAN.** The warm-neutral band (OKLCH L 0.84-0.97, C < 0.06, hue 40-100) is the saturated AI default of 2026. Token names like `--paper`, `--cream`, `--sand`, `--bone`, `--linen`, `--parchment` are tells in themselves. If the brief is "warm" or "editorial", carry warmth via accent + typography + imagery — not by making the body background cream.

**Dark vs. light:** never a default. Write one sentence of physical scene — who uses this, where, under what light, in what mood — before choosing. If the sentence doesn't force the answer, add detail until it does.

### Typography

- Cap body line length at 65–75ch (`max-width: 65ch`).
- Pair on contrast axis (serif + sans, geometric + humanist) or use one family in multiple weights. Never two similar families.
- Hero display ceiling: `clamp()` max ≤ 6rem (~96px).
- Display letter-spacing floor: ≥ -0.04em.
- Use `text-wrap: balance` on h1–h3; `text-wrap: pretty` on long prose.
- Light text on dark: bump line-height +0.05–0.1 and consider one weight step up (regular → medium).

**Reflex-reject font list — banned as training-data defaults:**
Fraunces, Newsreader, Lora, Crimson Pro, Playfair Display, Cormorant Garamond, Syne, IBM Plex Mono/Sans/Serif, Space Mono, Space Grotesk, Inter, DM Sans, DM Serif Display, Outfit, Plus Jakarta Sans, Instrument Sans/Serif, Geist.

**Font selection procedure (brand register):**
1. Write three concrete brand-voice words (physical objects, not "modern/elegant")
2. List three reflex picks
3. Reject any from the list above
4. Browse a real catalog
5. Cross-check: does the result match the original reflex? If yes, iterate.

### Layout

- Cards are the lazy answer — only when truly the best affordance. Nested cards are always wrong.
- Flexbox for 1D, Grid for 2D.
- Responsive without breakpoints: `repeat(auto-fit, minmax(280px, 1fr))`.
- Semantic z-index scale: dropdown → sticky → modal-backdrop → modal → toast → tooltip. Never 999 or 9999.
- Use `gap` for sibling spacing. 4pt base scale: 4, 8, 12, 16, 24, 32, 48, 64, 96px.
- Container queries for components; viewport queries for page layouts.

### Motion

- Intentional — plan it as part of the build, not after.
- Ease: ease-out-quart / quint / expo. **No bounce, no elastic** — they feel dated.
- Duration tiers: 100–150ms (instant feedback), 200–300ms (state changes), 300–500ms (layout), 500–800ms (entrances).
- `prefers-reduced-motion` is mandatory. Every animation needs an alternative (crossfade or instant).
- **Section-fade-on-scroll on every section is the AI tell.** Staggering items within one list = legitimate. One identical entrance applied to every section = AI grammar.
- Motion materials beyond transform/opacity: blur, backdrop-filter, clip-path, mask, shadow/glow — when they materially improve the effect and stay smooth.

### Interaction — all 8 states required

Every interactive element must have all states:
1. Default · 2. Hover · 3. Focus (keyboard-visible) · 4. Active/pressed · 5. Disabled · 6. Loading · 7. Error · 8. Empty

---

## Absolute bans

Match-and-refuse. If you're about to write any of these, rewrite with different structure:

- **Side-stripe borders.** `border-left` / `border-right` > 1px as a colored accent on cards, callouts, alerts.
- **Gradient text.** `background-clip: text` + gradient background. Single solid color instead.
- **Glassmorphism as default.** Blurs and glass cards used decoratively.
- **The hero-metric template.** Big number + small label + supporting stats + gradient accent.
- **Identical card grids.** Same-sized cards with icon + heading + text, repeated.
- **Eyebrow on every section.** Small all-caps tracked label above every heading.
- **Numbered section markers as default scaffolding.** 01/02/03 above every section unless the sequence carries actual information.
- **Text that overflows its container.**
- **Em-dash (—) anywhere visible to the user.** The LLM's #1 visual tell. No exceptions, no limited-use allowance. Rewrite the sentence.

---

## The AI slop test

**First-order:** if someone could guess the theme + palette from the category alone, it's the first training-data reflex. Rework.

**Second-order:** if someone could guess the aesthetic family from category + anti-references (e.g., "AI workflow tool that's not SaaS-cream → editorial-typographic"), the trap is one tier deeper. Rework until both answers are not obvious.

---

## Commands

| Command | Category | Description |
|---|---|---|
| `craft [feature]` | Build | Shape, then build a feature end-to-end |
| `shape [feature]` | Build | Plan UX/UI before writing code |
| `init` | Build | Set up project context: PRODUCT.md, DESIGN.md |
| `document` | Build | Generate DESIGN.md from existing project code |
| `extract [target]` | Build | Pull reusable tokens and components into design system |
| `critique [target]` | Evaluate | UX design review with heuristic scoring |
| `audit [target]` | Evaluate | Technical quality checks (a11y, perf, responsive) |
| `polish [target]` | Refine | Final quality pass before shipping |
| `bolder [target]` | Refine | Amplify safe or bland designs |
| `quieter [target]` | Refine | Tone down aggressive or overstimulating designs |
| `distill [target]` | Refine | Strip to essence, remove complexity |
| `harden [target]` | Refine | Production-ready: errors, i18n, edge cases |
| `onboard [target]` | Refine | Design first-run flows, empty states, activation |
| `animate [target]` | Enhance | Add purposeful animations and motion |
| `colorize [target]` | Enhance | Add strategic color to monochromatic UIs |
| `typeset [target]` | Enhance | Improve typography hierarchy and fonts |
| `layout [target]` | Enhance | Fix spacing, rhythm, and visual hierarchy |
| `delight [target]` | Enhance | Add personality and memorable touches |
| `clarify [target]` | Fix | Improve UX copy, labels, and error messages |
| `adapt [target]` | Fix | Adapt for different devices and screen sizes |
| `optimize [target]` | Fix | Diagnose and fix UI performance |
| `live` | Iterate | Visual variant mode: browser live iteration |
