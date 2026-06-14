# E-Commerce Audit — Conversion Readiness Checklist

Score an e-commerce page or flow against conversion best practices. Returns a structured audit with scores, findings, and prioritized fixes.

## How to use

Provide one of:
- A URL (I will analyze what I can from the URL and any content you paste)
- A screenshot of the page (paste with Ctrl+V)
- A description of the page layout and content

Specify the page type: product page / category page / cart / checkout / landing page / homepage.

## Audit dimensions (7)

Each dimension scored 0–10. Industry benchmark shown for reference.

**1. Trust signals** (benchmark: 8/10)
Reviews, ratings count, security badges, return policy visibility, contact info, social proof. Is the visitor given reasons to trust before being asked to buy?

**2. Product clarity** (benchmark: 8/10)
Hero image quality, multiple angles, zoom, title clarity, description scannability, specs visibility. Does the visitor understand what they're buying?

**3. Pricing and value** (benchmark: 7/10)
Price prominence, comparison pricing, value proposition, discount clarity, shipping cost visibility. Is the price clear and justified?

**4. Call to action** (benchmark: 9/10)
Add to cart button prominence, placement, color contrast, copy, button size on mobile. Is the primary action obvious and frictionless?

**5. Checkout friction** (benchmark: 7/10)
Number of steps, guest checkout availability, payment options, form field count, autofill support. How hard is it to complete a purchase?

**6. Mobile experience** (benchmark: 8/10)
Tap target sizes, text readability, image loading, sticky CTA, scroll behavior. Does it work on a phone?

**7. Page performance signals** (benchmark: 7/10)
Visible above-the-fold load, image optimization signals, font loading, layout shift. Does it feel fast?

## Output format

1. Dimension scores table (score / benchmark / gap)
2. Overall conversion readiness score (weighted average)
3. Top 3 critical fixes (would move conversion rate most)
4. Quick wins (under 1 hour each)
5. Phase 2 improvements (require design or dev effort)
6. Verdict: SHIP-READY / NEEDS WORK / BLOCKED

## Rules

- Every dimension MUST have a numeric score (0–10). Do not substitute qualitative labels (Critical / Serious / Moderate / Acceptable) for numeric scores.
- The dimension scores table comes first, before any narrative findings.
- "Quick wins" means completable in under 1 hour by the store owner without a developer. Do not list items that require design or dev work here.
- The verdict must be exactly one of: SHIP-READY / NEEDS WORK / BLOCKED. No other phrasing.

## Common mistakes (from baseline testing)

| What agents do without this skill | What to do instead |
|---|---|
| Use Critical/Serious/Moderate/Acceptable buckets | Score each of the 7 dimensions numerically (0–10). |
| Write findings as a narrative audit | Start with the dimension scores table. Findings come after. |
| Omit the weighted average | Calculate and state the overall conversion readiness score. |
| Mix quick wins and dev-effort fixes together | Separate clearly: quick wins (≤1 hour) vs. Phase 2 (requires dev/design). |
| Say "not ready to launch" instead of a verdict | Verdict must be SHIP-READY / NEEDS WORK / BLOCKED. |
| Skip dimensions not visible in the input | Estimate 0–10 based on what IS known; note "not verified" in that row. |

## Phase 2 gate

If this audit is being run as the Phase 2 curriculum gate (Aug 8 target), the store must score 7.0+ overall with no dimension below 6 to pass.
