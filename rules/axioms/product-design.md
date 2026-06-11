# Axioms: Product Design

---

## DES1 — Feedback Required for Every Action

**ID:** DES1
**Domain:** product-design
**Criticality:** C1 — CRITICAL
**Added:** 2026-06-11
**Source:** Don Norman — *The Design of Everyday Things* (feedback loops, system status visibility); Nielsen Norman Group — Heuristic #1: Visibility of System Status

---

**Triggers when:**
- A user submits a form, taps a button, or triggers any async operation
- A background process runs that the user initiated
- An action succeeds silently or fails silently
- There is any delay between user action and visible result
- Designing any interactive element (button, toggle, drag, upload)

**What to do:**
1. For every user action, provide immediate acknowledgment — within 100ms — even if the result isn't ready yet (a spinner, a pressed state, a loading indicator).
2. Communicate the outcome: success (what happened), failure (what went wrong), or in-progress (what is happening and how long).
3. Calibrate feedback intensity to action weight: minor actions (toggle) get subtle feedback; major actions (payment submitted) get prominent confirmation.
4. On async operations: show progress, not just a spinner. "Uploading 3 of 5 files" is better than "Loading…".
5. On failure: tell the user what failed, why (if knowable), and what to do next. Never show "An error occurred." alone.

**What NOT to do:**
- Never let a button click produce no visible response — users will click again, causing duplicate actions
- Never use the same feedback pattern for success and failure (e.g., same toast color for both)
- Never hide errors in a log or console that the user cannot see
- Never assume the user will "just know" their action worked because the UI changed subtly

**Examples:**
- In a SaaS product: after the user clicks "Save", the button transitions to a spinner, then to a green checkmark with "Saved" text — not just a silent return to idle state
- In a mobile app: after a user submits a payment form, a full-screen confirmation screen appears — not a small toast that auto-dismisses in 2 seconds
- In a consumer product: a "like" button plays a micro-animation immediately on tap, before the server confirms — then corrects silently if the server rejects it

**Verification test:**
Can you describe, for every interactive element in the design, what the user sees in the 100ms after they act, what they see when the operation completes successfully, and what they see when it fails? If any answer is "nothing" — this axiom was not applied.

---

## DES2 — Error Recovery Designed In, Not Bolted On

**ID:** DES2
**Domain:** product-design
**Criticality:** C1 — CRITICAL
**Added:** 2026-06-11
**Source:** Don Norman — *The Design of Everyday Things* (error prevention, slips vs. mistakes); Nielsen Norman Group — Heuristics #5 (Error Prevention) and #9 (Help Users Recognize, Diagnose, and Recover from Errors)

---

**Triggers when:**
- Designing any destructive action (delete, archive, cancel subscription, revoke access)
- Designing any form with irreversible submission
- A user can reach an error state through normal use
- Error messages are being written
- Reviewing a flow for the first time

**What to do:**
1. **Prevent first:** remove or constrain inputs that produce errors before the user makes them. Disable a submit button until the form is valid. Show inline validation before submission.
2. **Confirm before destroying:** any destructive action requires a confirmation step. The confirmation must name what will be destroyed ("Delete 'Q4 Report'?" not "Are you sure?").
3. **Make recovery possible:** provide undo for any action where undo is technically feasible. Soft-delete before hard-delete. Drafts before final publish.
4. **Write error messages in plain language:** state what went wrong, why, and the exact next action. "Password must be at least 8 characters — yours has 5." not "Invalid password."
5. **Return the user to a recoverable state:** after an error, preserve their input. Never clear a form on failed submission.

**What NOT to do:**
- Never use a single "OK" button in a destructive confirmation dialog — require the user to type the name or click a clearly labeled destructive button
- Never clear form fields after a failed submission
- Never show a generic "Something went wrong" without a path forward
- Never make an action irreversible when a soft version is technically possible
- Never design error handling as a post-launch patch — errors discovered late cost 10x more to fix

**Examples:**
- In a SaaS product: deleting a workspace shows "Delete 'Acme Corp workspace'? This will permanently remove 12 projects and 4 members. Type DELETE to confirm."
- In a consumer app: a user accidentally swipes away a post they were writing — the app prompts "Discard draft?" with a "Keep Editing" primary button and "Discard" secondary
- In a marketplace: a seller who enters an invalid bank account number sees the specific field highlighted with "Routing number must be 9 digits" before they can submit

**Verification test:**
Walk every destructive or high-stakes action in the flow. Can a user undo or recover from each one? Does every error message name the problem and state the fix? If the answer is no to either — this axiom was not applied.

---

## DES3 — Accessibility from Day One

**ID:** DES3
**Domain:** product-design
**Criticality:** C1 — CRITICAL
**Added:** 2026-06-11
**Source:** Web Content Accessibility Guidelines (WCAG 2.1); Nielsen Norman Group — inclusive design research; Don Norman — human-centered design (designing for the full range of human capability)

---

**Triggers when:**
- Designing any new screen, component, or interaction
- Choosing colors, type sizes, or contrast ratios
- Adding icons, images, or non-text content
- Designing interactive controls (buttons, toggles, inputs, modals)
- Building anything that involves motion, animation, or auto-playing media
- A design is described as "clean" by reducing labels or visible affordances

**What to do:**
1. **Contrast:** maintain a minimum 4.5:1 contrast ratio for body text, 3:1 for large text and UI components (WCAG AA). Test with a contrast checker — do not eyeball it.
2. **Touch targets:** minimum 44×44px tap targets on mobile. Space interactive elements so adjacent targets cannot be hit simultaneously.
3. **Labels on every input:** never use placeholder text as the only label. Labels must be visible when the field has content.
4. **Focus indicators:** ensure keyboard focus is visible on every interactive element. Never remove the browser's default outline without replacing it.
5. **Alt text on images:** every non-decorative image has alt text describing its meaning, not its appearance.
6. **Motion:** any animation that lasts more than 5 seconds or repeats must be pausable. Respect `prefers-reduced-motion`.
7. **Color is never the only signal:** error states, status badges, and data charts must use shape, text, or pattern alongside color.

**What NOT to do:**
- Never defer accessibility to "after launch" — retrofitting costs 3–5x the original implementation effort
- Never rely on screen-reader-only hidden text as the primary accessibility strategy — visible affordances benefit everyone
- Never use color contrast as an aesthetic override — low-contrast "elegant" text fails real users
- Never treat accessibility as a checklist for one user group — accessible design measurably improves usability for all users

**Examples:**
- In a mobile app: a form field for email shows a floating label above the input once the user starts typing — placeholder text does not disappear and leave users without context
- In a SaaS dashboard: a status badge uses both color (green/red) and a label ("Active" / "Inactive") — colorblind users are not excluded
- In a consumer product: an onboarding animation has a "Skip animation" option and respects the OS-level reduced-motion setting

**Verification test:**
Run the design through a contrast checker (Figma plugin or browser extension). Tab through the entire interaction without a mouse — can every action be completed? Does every image, icon, and status indicator have a non-color signal? If any answer is no — this axiom was not applied.

---

## DES4 — Visual Hierarchy Communicates Priority

**ID:** DES4
**Domain:** product-design
**Criticality:** C2 — HIGH
**Added:** 2026-06-11
**Source:** Adam Wathan & Steve Schoger — *Refactoring UI* (visual hierarchy, type weight, size contrast); Nielsen Norman Group — F-pattern and Z-pattern reading research

---

**Triggers when:**
- Designing a screen with more than one piece of information
- Reviewing a layout that "feels flat" or "hard to scan"
- Choosing font sizes, weights, or colors for text
- Deciding which element on a screen is the primary action
- Adding a new element to an existing layout

**What to do:**
1. Identify the single most important element on the screen. It must be visually dominant: larger, bolder, or more saturated than everything else.
2. Assign every other element a tier: secondary (supporting information), tertiary (supplementary detail). Each tier must be visually subordinate to the tier above it.
3. Use size, weight, and color to signal tier — not all three simultaneously. Pick the highest-signal dimension and use it consistently.
4. Verify the hierarchy by squinting at the design: the most important element should still be identifiable when the design is blurry.
5. Limit primary elements to one per screen section. Two "primary" elements cancel each other out.

**What NOT to do:**
- Never make all text the same size and weight — this is the most common source of flat, unreadable UIs
- Never use bold for decoration — bold signals importance; overuse destroys the signal
- Never add color emphasis to secondary or tertiary elements — it pulls the eye away from the primary
- Never rely on layout position alone to convey hierarchy — a large heading in the center beats a small one at the top

**Examples:**
- In a SaaS product: a pricing page has the plan name in 14px regular weight, the price in 48px bold, and the feature list in 13px gray — the eye goes directly to price without reading anything else
- In a mobile app: the primary CTA button is filled with the brand color; secondary actions are text-only links; destructive actions are red text without a container
- In a consumer product: a product card has the product image dominant, the product name in 16px medium weight, and the price in 14px gray — the image is the entry point, not the text

**Verification test:**
Show the design to someone unfamiliar with it for 5 seconds, then ask: "What is this screen about? What are you supposed to do here?" If they can't answer both questions — the hierarchy is not working.

---

## DES5 — Spacing as Communication

**ID:** DES5
**Domain:** product-design
**Criticality:** C2 — HIGH
**Added:** 2026-06-11
**Source:** Adam Wathan & Steve Schoger — *Refactoring UI* (spacing systems, visual grouping, consistent scale); Gestalt psychology — law of proximity

---

**Triggers when:**
- A layout feels "crowded" or "airy" without clear reason
- Elements that belong together don't read as a group
- Adding padding or margin values to a design or component
- Choosing whitespace around section headers, cards, or list items
- A design uses arbitrary spacing values (13px, 17px, 22px)

**What to do:**
1. Adopt a spacing scale before building: 4px base unit with multipliers (4, 8, 12, 16, 24, 32, 48, 64, 96). Every spacing value in the product must be on this scale.
2. Use proximity to express relationships: elements that belong together get small gaps (4–8px); distinct sections get large gaps (32–64px).
3. Tighten space within groups; loosen space between groups. The gap between a label and its input should be smaller than the gap between two separate form fields.
4. Add more whitespace than feels comfortable at first — most first-pass designs are too dense.
5. Section-level spacing (between major page sections) should be 2–3x the component-level spacing within each section.

**What NOT to do:**
- Never use arbitrary spacing values — they create visual inconsistency that users feel even when they can't articulate it
- Never use the same spacing value between elements that belong together and elements that are separate — proximity is how users infer grouping
- Never add a horizontal rule or divider to separate sections when increased whitespace would accomplish the same goal more cleanly
- Never compress spacing to "fit more content" — this forces users to work harder to parse the layout

**Examples:**
- In a SaaS product: a settings form groups each label-input pair with 4px between label and input, 16px between separate fields, and 40px between form sections — the grouping is legible without any dividers
- In a mobile app: a card component has 16px internal padding and 8px between cards in a list — the card boundary is obvious from spacing alone, not just from a border
- In a consumer product: a homepage section has 80px vertical padding above and below — the generous spacing signals "this is a major section" without a heading

**Verification test:**
List every unique spacing value in the design. Are they all on the chosen scale? For every group of related elements — is the gap within the group smaller than the gap to the next group? If either answer is no — this axiom was not applied.

---

## DES6 — Color for Meaning, Not Decoration

**ID:** DES6
**Domain:** product-design
**Criticality:** C2 — HIGH
**Added:** 2026-06-11
**Source:** Adam Wathan & Steve Schoger — *Refactoring UI* (color in HSL, semantic color, color as signal); WCAG 2.1 — success criterion 1.4.1 (Use of Color)

---

**Triggers when:**
- Assigning colors to UI elements, icons, or backgrounds
- Designing status indicators, alerts, badges, or data visualizations
- A design uses many colors simultaneously
- Color is being used to differentiate elements that have the same meaning
- A design "looks colorful" but feels chaotic

**What to do:**
1. Define a semantic color system before assigning any color: one primary action color, one success color, one warning color, one error color, one neutral color. Stick to this system.
2. Use color to reinforce meaning that already exists in text or shape — never as the sole carrier of meaning.
3. Define colors in HSL (hue, saturation, lightness) rather than hex — this makes adjusting shade and creating accessible variants predictable.
4. Limit the palette: 1 brand color, 1–2 neutral grays, 3 semantic colors (success/warning/error), 1 accent. More than this creates noise.
5. Test every color-coded element by desaturating the design to grayscale — meaning must still be recoverable.

**What NOT to do:**
- Never use color as the only signal for status (e.g., a red dot that means "error" with no label) — approximately 8% of men have red-green color blindness
- Never add color to elements that have no semantic meaning to add — decoration color competes with signal color
- Never assign colors arbitrarily to categories in a chart — use a sequential or diverging palette chosen for accessibility
- Never use fully saturated colors (HSL saturation 100%) for large backgrounds — they are visually fatiguing

**Examples:**
- In a SaaS product: an error state shows a red border on the input field AND an error icon AND the text "Email is invalid" — removing color still communicates the error
- In a data dashboard: a line chart uses both distinct colors and distinct line patterns (solid, dashed, dotted) so colorblind users can distinguish series
- In a mobile app: a "success" notification uses green background with a checkmark icon and "Payment sent" text — a colorblind user reading the icon and text loses nothing

**Verification test:**
Desaturate the entire design to grayscale. Can you still identify: which button is the primary action, which field has an error, which status badge means "active"? If not — color is carrying meaning it shouldn't carry alone.

---

## DES7 — Recognition Over Recall

**ID:** DES7
**Domain:** product-design
**Criticality:** C3 — MEDIUM
**Added:** 2026-06-11
**Source:** Nielsen Norman Group — Heuristic #6: Recognition Rather Than Recall; cognitive load theory (working memory limits)

---

**Triggers when:**
- Designing navigation, menus, or multi-step flows
- A user must remember something from a previous screen to complete a current action
- Designing search, filter, or selection interfaces
- Adding abbreviations, codes, or domain-specific labels to the UI
- A user must return to a previous state or context

---

**What to do:**
1. Surface the information the user needs at the point they need it — do not require them to remember it from a previous screen.
2. In multi-step flows, show a summary of prior choices at each subsequent step ("You selected: Annual plan, $99/year").
3. Use labels, not icons alone, for navigation items until the product has established icon literacy with its users.
4. In selection interfaces (dropdowns, autocomplete), show the full option — do not use codes or abbreviations that require memorization.
5. For search interfaces: show recent searches, suggested queries, and result previews — reduce the need to remember the exact query that worked before.

**What NOT to do:**
- Never remove context from the current screen that the user needs to make a decision on that screen
- Never use acronyms or internal codes as the primary label in a UI — spell them out or add a tooltip
- Never use icon-only navigation in a new product before the icon set has been validated with users
- Never expect users to remember their position in a flow — always show progress indicators and summaries

**Examples:**
- In a SaaS product: a multi-page checkout shows a persistent sidebar with the selected plan, billing period, and total — users don't need to navigate back to remember what they chose
- In a mobile app: a "recently viewed" section appears at the top of a browse screen so users don't need to recall item names they were considering
- In a consumer product: a filter panel shows the currently active filters as chips at the top of the results page — users can see their active filters without reopening the filter panel

**Verification test:**
Walk through the flow and identify every point where the user must remember something from a previous step or screen. Is that information visible on the current screen? If not — this axiom was not applied.

---

## DES8 — Progressive Disclosure

**ID:** DES8
**Domain:** product-design
**Criticality:** C3 — MEDIUM
**Added:** 2026-06-11
**Source:** Nielsen Norman Group — progressive disclosure research; Don Norman — *The Design of Everyday Things* (complexity management, conceptual models)

---

**Triggers when:**
- A screen has more than 5–7 interactive elements
- Designing settings, configuration, or advanced feature panels
- A new user flow exists alongside a power-user flow for the same feature
- A design feels overwhelming or "too busy" on first review
- Adding optional or rarely-used fields to a form

**What to do:**
1. Show the minimum required to complete the most common task. Reveal additional options only when the user signals they need them.
2. Identify the 80% use case and design the default view for it. Put the 20% use case behind an "Advanced" toggle or secondary screen.
3. Use progressive disclosure in forms: show optional fields under an "Add more details" expander, not in the main flow.
4. In settings panels: surface the 3–5 most commonly changed settings at the top; group the rest under named categories collapsed by default.
5. Trust that users will explore — they will click "Advanced" when they need it. Do not show everything upfront "in case they need it."

**What NOT to do:**
- Never add fields or options to the primary flow because "some users might want them" — put them in a secondary disclosure
- Never use progressive disclosure to hide required information — only optional or advanced content gets disclosed progressively
- Never nest disclosures more than 2 levels deep — "Advanced > More Options > Expert Settings" is a navigation problem, not a disclosure pattern
- Never use disclosure as a substitute for removing features that have no users — disclose; do not hoard

**Examples:**
- In a SaaS product: an email composition screen shows To, Subject, and Body by default. CC, BCC, and scheduling options appear when the user clicks "More options" — not before.
- In a mobile app: a profile setup form shows Name, Email, and Password as required fields. Profile photo, bio, and social links appear under "Customize your profile (optional)."
- In a consumer product: a checkout form shows shipping address fields by default. "Ship to a different billing address" expands only when the user explicitly checks the box.

**Verification test:**
Identify the most common task on the screen. How many elements must the user look at to complete it? If the answer is more than 7 — the design is not progressively disclosed.

---

## DES9 — Consistent Patterns Within the Product

**ID:** DES9
**Domain:** product-design
**Criticality:** C3 — MEDIUM
**Added:** 2026-06-11
**Source:** Nielsen Norman Group — Heuristic #4: Consistency and Standards; Jakob's Law (users spend most of their time on other products — they expect yours to work the same way)

---

**Triggers when:**
- Adding a new interaction pattern to a product that already has a related one
- Designing a component that performs the same function as an existing component
- Two screens in the same product use different visual treatments for the same element type
- A new designer or engineer is adding UI without checking existing patterns
- Reviewing a design for the first time across multiple screens

**What to do:**
1. Before designing any new component, audit existing components in the product for the same or similar function. Extend existing patterns — do not invent new ones without clear justification.
2. Establish a single pattern for each common interaction: one way to confirm a destructive action, one way to show a loading state, one way to display empty states, one type of toast notification.
3. Document deviations explicitly: if a new pattern genuinely improves on an old one, update the old one everywhere — do not run two patterns in parallel.
4. Enforce consistency at the component level: build shared components, not per-screen implementations of the same UI.
5. Apply platform conventions where no product-specific convention exists — users have learned these patterns from other apps and expect them to transfer.

**What NOT to do:**
- Never invent a new pattern when an existing one serves the same function — even if the new pattern is "better"
- Never let two screens handle the same action differently (e.g., one uses a modal confirmation, another uses an inline confirmation)
- Never break platform conventions without a clear, tested reason — users expect "swipe to delete" on iOS, "back button" behavior on Android
- Never design components in isolation — always check the existing design system first

**Examples:**
- In a SaaS product: all delete actions across the product use the same two-step confirmation modal with identical copy structure — a user who learns the pattern on one screen applies it everywhere
- In a mobile app: empty states across all list screens use the same illustration style, heading format, and CTA button — each screen feels like it belongs to the same product
- In a consumer product: all form validation uses inline red error text below the field — no screen uses a different validation pattern (top-of-form error summary, toast, modal)

**Verification test:**
Pick any repeated action in the product (delete, save, confirm, navigate back). Does it work and look the same on every screen it appears on? If not — this axiom was not applied.

---

## DES10 — Minimum Design = Maximum Communication

**ID:** DES10
**Domain:** product-design
**Criticality:** C4 — GROWTH
**Added:** 2026-06-11
**Source:** Dieter Rams — *10 Principles of Good Design* (Principle 10: as little design as possible); Antoine de Saint-Exupéry — "Perfection is achieved not when there is nothing more to add, but when there is nothing left to take away"

---

**Triggers when:**
- A design feels "almost done" but cluttered
- There are decorative elements that don't carry information
- A screen has more than one visual style applied to elements that serve the same function
- Design review feedback is "it feels busy" or "I don't know where to look"
- Adding a new element to an existing design

**What to do:**
1. For every element in the design, ask: "What does this communicate that nothing else already communicates?" If the answer is "nothing" — remove it.
2. Remove decorative borders, background fills, and shadows before adding them. Add only when they solve a specific visual problem (separation, depth, containment).
3. Reduce color usage before expanding it. Add a color only when it carries a specific meaning.
4. Simplify copy: every label, heading, and button text should be the shortest version that is still unambiguous. "Submit application" → "Apply". "Click here to learn more" → "Learn more".
5. After removing elements, evaluate whether the design communicates its intent more clearly. If yes — the removed elements were noise. If the design becomes confusing — only then add back what is essential.

**What NOT to do:**
- Never add visual decoration to fill empty space — whitespace is not a problem to be solved
- Never add a drop shadow, gradient, or border radius to "make it look designed" — these are signals, not aesthetics
- Never keep an element because "it took effort to make" — sunk cost is not a design criterion
- Never confuse "simple" with "sparse" — minimum design means every element earns its space, not that the screen is empty

**Examples:**
- In a SaaS product: a data table removes row borders and alternating background fills, replacing them with generous row height and subtle hover states — the table becomes easier to scan, not harder
- In a mobile app: an onboarding screen removes the decorative background illustration and the secondary tagline — the single headline and CTA button now dominate without competition
- In a consumer product: a product card removes the "Add to cart" label from the icon button because the shopping cart icon is universally understood in context — one fewer element, same communication

**Verification test:**
Remove one element from the design. Does the design communicate its intent less clearly? If the answer is "no" or "the same" — the element should stay removed. If the answer is "yes, it's now confusing" — only then is the element earning its space.
