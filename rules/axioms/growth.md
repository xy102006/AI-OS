# Axioms: Growth

---

## GRW1 — Retention Before Acquisition

**ID:** GRW1
**Domain:** growth
**Criticality:** C1 — CRITICAL
**Added:** 2026-06-11
**Source:** Alex Schultz (Meta/Facebook VP Growth) — "Retention is the single most important thing for growth." Lecture at Stanford GSB, CS183C.

---

**Triggers when:**
- Any conversation about running ads, acquisition campaigns, or paid growth
- Considering hiring a growth marketer before measuring retention
- Planning to scale a channel before understanding if users come back
- Setting OKRs or roadmap items that are acquisition-heavy

**What to do:**
1. Before any acquisition spend, pull the retention curve: what % of users from week 1 are still active at week 2, 4, 8, 12?
2. If the retention curve is still declining at week 8, halt acquisition spend. Fix the product.
3. Only after the curve shows meaningful flattening should acquisition be treated as the constraint.
4. Frame the conversation explicitly: "We are pouring users into a leaky bucket. We need to fix the bucket first."

**What NOT to do:**
- Spend on paid acquisition before measuring 4-week retention
- Use "total signups" or "total downloads" as the primary growth metric
- Assume acquisition will fix a retention problem ("we just need more top-of-funnel")
- Optimize for viral loops before the core product retains a baseline

**Examples:**
- In a consumer app: if 80% of new users churn in week 1, adding a referral program only accelerates churn — each cohort recruits new users who also churn.
- In a SaaS: investing in Google Ads before measuring 30-day activation rate produces expensive trials with no conversion to paid.
- In a content product: growing the newsletter list before measuring open rate trends results in a large but unengaged list that suppresses deliverability.

**Verification test:**
Before approving any acquisition initiative: has 8-week retention been measured for at least one cohort? Is the curve flat or still declining? If declining — block the acquisition spend and redirect to retention work.

---

## GRW2 — Retention Curve as PMF Test

**ID:** GRW2
**Domain:** growth
**Criticality:** C1 — CRITICAL
**Added:** 2026-06-11
**Source:** Alex Schultz (Meta/Facebook VP Growth) — "If your retention curve flattens, you have product-market fit. If it goes to zero, you don't. Nothing else matters until it flattens."

---

**Triggers when:**
- Any discussion about whether the product has product-market fit
- Debating whether it's time to scale or keep iterating
- Interpreting growth metrics — downloads, DAU, revenue — without cohort context
- Setting a fundraising narrative or investor update

**What to do:**
1. Pull a cohort retention curve: for users who joined in week N, what % are active at weeks 1, 2, 4, 8, 12, 26?
2. Assess the shape: is it still declining, or has it leveled off at any non-zero floor?
3. If it goes to zero by week 8 — no PMF. Do not scale. Return to product iteration.
4. If it flattens — even at a low floor (e.g., 15%) — that is the PMF signal. The floor is the retained core; scaling can now compound it.
5. Track the floor across cohorts over time. A rising floor = strengthening PMF.

**What NOT to do:**
- Claim PMF based on growth rate, press coverage, or investor interest
- Use aggregate DAU without cohort separation — aggregate masks declining cohorts
- Confuse "people use it once and tell others" with retention-based PMF
- Set a PMF threshold that ignores category benchmarks (e.g., 15% flat for a daily-use app is different from 15% flat for a monthly-use tool)

**Examples:**
- In a consumer social app: a flat retention curve at 25% by week 8 means 1 in 4 users has made it a habit — PMF signal. Flat at 5%: investigate whether the use case is real.
- In a marketplace: measure both supply and demand retention separately. PMF requires both curves to flatten.
- In a B2B SaaS: monthly retention curve below 60% at month 3 is a PMF red flag regardless of ARR growth — expansion is masking churn.

**Verification test:**
When a PMF claim is made: pull the cohort retention curve and show the actual shape. Does it flatten? At what floor? At what week? Those three answers define the PMF reality.

---

## GRW3 — Define North Star Before Tactics

**ID:** GRW3
**Domain:** growth
**Criticality:** C1 — CRITICAL
**Added:** 2026-06-11
**Source:** Alex Schultz (Meta/Facebook VP Growth) — North star metric as the single metric that best captures the core value the product delivers to users. All growth work must serve the north star.

---

**Triggers when:**
- Planning any growth initiative, experiment, or roadmap sprint
- The team is debating which metric to optimize
- Multiple metrics are trending in different directions
- Setting quarterly OKRs or growth goals

**What to do:**
1. Define one north star metric: the single number that best measures whether users are getting core value. It must be an action metric, not a vanity metric (e.g., "messages sent per week" not "registered users").
2. Write the north star definition in one sentence: "[Metric] captures whether [user type] is achieving [core value]."
3. Decompose the north star into its input levers: acquisition × activation × engagement × retention.
4. Before running any tactic, ask: "Which lever does this move, and by how much?" If the answer is unclear, redesign the tactic.
5. Revisit the north star when the product changes significantly — it should evolve as the product matures.

**What NOT to do:**
- Use revenue or ARR as the north star at early stage — it's a lagging indicator of value, not value itself
- Use two north stars simultaneously — forces trade-offs to be made implicitly rather than explicitly
- Choose a metric the team can game (e.g., "sessions" — can be inflated by bad UX forcing re-opens)
- Skip the decomposition step — tactics without a lever mapping are unaccountable

**Examples:**
- In a consumer utility app: north star = "tasks completed per active user per week." Revenue is downstream of this.
- In a SaaS: north star = "number of active teams using the core workflow at least 3 days per week."
- In a marketplace: north star = "successful transactions per week" — captures both supply and demand health simultaneously.
- In a content product: north star = "articles read to completion per subscriber per week" — not opens, not clicks.

**Verification test:**
Before any growth meeting: is the north star visible on the dashboard? Can every team member state it from memory? Can every proposed initiative be mapped to a specific lever of the north star? If not — stop and define it.

---

## GRW4 — Find and Minimize Time-to-Magic-Moment

**ID:** GRW4
**Domain:** growth
**Criticality:** C2 — HIGH
**Added:** 2026-06-11
**Source:** Andrew Chen (a16z GP, former Uber growth lead) — "Magic moment" = the first time a user experiences the core value that makes the product worth using. Time-to-magic-moment is the most important activation metric.

---

**Triggers when:**
- Designing or redesigning an onboarding flow
- Activation rate is below benchmark or declining
- Users sign up but don't return after day 1
- Debugging why users who "complete onboarding" still churn

**What to do:**
1. Identify the magic moment: the single action or experience where users first feel the core value. Frame it as a verb: "User [does X] and immediately understands why the product exists."
2. Measure time-to-magic-moment for retained users vs. churned users. Retained users almost always reach the magic moment faster.
3. Count every step between signup and the magic moment. Eliminate, defer, or parallelize every step that isn't strictly required to reach it.
4. Test whether moving the magic moment earlier in the flow improves activation rate. Run it as an experiment with a declared hypothesis.
5. Personalize the path to the magic moment based on user segment if segments experience different magic moments.

**What NOT to do:**
- Front-load profile completion, settings, or tutorials before delivering core value
- Assume the magic moment is obvious — measure which action correlates with long-term retention
- Conflate "completed onboarding checklist" with "experienced magic moment" — checklists are a proxy, not the outcome
- Optimize for time-to-signup instead of time-to-value

**Examples:**
- In a consumer social app: magic moment = "first time a user gets a meaningful response to a post from someone they don't know." Everything before that is friction to be minimized.
- In a productivity SaaS: magic moment = "first completed workflow that saves measurable time." The onboarding should create that moment, not just explain the features.
- In a marketplace: magic moment for buyers = "first successful purchase arrives." For sellers = "first sale notification." These are different — optimize separately.

**Verification test:**
Can the team state the magic moment in one sentence? Is time-to-magic-moment measured in the analytics stack? Is there data showing that users who reach the magic moment within day 1 retain at a meaningfully higher rate than those who don't?

---

## GRW5 — PMF Survey Before Scaling

**ID:** GRW5
**Domain:** growth
**Criticality:** C2 — HIGH
**Added:** 2026-06-11
**Source:** Sean Ellis (coined "growth hacking," founder of GrowthHackers) — "If at least 40% of users say they would be very disappointed if they could no longer use the product, you probably have product-market fit." Survey methodology published in 2009, later validated across hundreds of startups.

---

**Triggers when:**
- Considering scaling acquisition spend or team size
- Debating whether the product is "ready" to grow
- Investors or advisors ask about PMF evidence
- Retention curve data is ambiguous or hard to interpret

**What to do:**
1. Survey active users (users who have used the product at least twice in the last 30 days) with one key question: "How would you feel if you could no longer use [product]?" Options: Very disappointed / Somewhat disappointed / Not disappointed / N/A — I no longer use it.
2. Calculate the "very disappointed" percentage. Below 40%: do not scale acquisition. Above 40%: scaling is now appropriate.
3. For users who answered "very disappointed," ask two follow-up questions: "What would you use instead?" and "What is the main benefit you get from [product]?" These answers define the positioning.
4. For users who answered "somewhat disappointed," ask: "What would need to change for [product] to be a must-have?" These answers define the product gap.
5. Resurvey every quarter. A rising "very disappointed" score indicates strengthening PMF.

**What NOT to do:**
- Survey all registered users — only survey recently active users; inactive users will pull the score down artificially
- Use the 40% threshold as a binary gate without reading the qualitative responses — the "why" matters as much as the number
- Treat 40% as a ceiling — aim for 60–70%+ before aggressive scaling
- Survey too early (fewer than 40 responses) — need statistical confidence; minimum 40–100 responses before drawing conclusions

**Examples:**
- In a consumer app: survey users who have opened the app at least twice in the past 2 weeks. If 38% are "very disappointed," do not increase ad spend — fix the product gap identified in "somewhat disappointed" responses first.
- In a B2B SaaS: survey users who have completed at least 3 workflows. A 45% "very disappointed" score with qualitative responses centered on "saves me hours per week" is a clear scaling signal.
- In a marketplace: survey both buyers and sellers separately. PMF requires both sides to be above threshold.

**Verification test:**
Before any decision to scale: is there a PMF survey result with at least 40 responses from recently active users? Is the "very disappointed" score above 40%? Have the qualitative responses been reviewed to understand the core use case?

---

## GRW6 — Test Each Channel at Minimum Viable Budget First

**ID:** GRW6
**Domain:** growth
**Criticality:** C2 — HIGH
**Added:** 2026-06-11
**Source:** Brian Balfour (former VP Growth at HubSpot, founder of Reforge) — Racecar Growth Framework. Channel testing discipline: validate at minimum viable budget/time before committing resources. Law of Shitty Clickthroughs (Andrew Chen): every channel degrades over time — always be testing new ones.

---

**Triggers when:**
- Considering a new acquisition channel (paid, SEO, content, influencer, partnerships, etc.)
- Allocating growth budget across channels
- A channel appears to be saturating or CAC is rising
- Planning a growth sprint or quarter

**What to do:**
1. Before committing to any channel, define the minimum viable test: $100 or 1 week (whichever comes first) to generate a signal. No exceptions.
2. Define success criteria before running the test: "This channel is worth pursuing further if CAC is below $[X] and conversion rate is above [Y]% within [Z] days."
3. Run the minimum viable test. Measure: impressions/reach, clicks/visits, signups, activation, CAC.
4. If the test passes criteria: scale to the next level ($1,000 or 1 month). Redefine success criteria before scaling again.
5. If the test fails: kill it. Document why. Don't revisit for 90 days without a changed hypothesis.
6. Run tests on multiple channels in parallel — channel discovery is a portfolio problem.

**What NOT to do:**
- Commit a quarterly budget to a channel before running a minimum viable test
- Run a test without pre-defined success criteria — post-hoc rationalization of failed tests wastes budget
- Assume a channel that worked for a competitor will work for the same product at a different stage
- Treat channel tests as one-time experiments — every mature channel eventually saturates and needs replacement

**Examples:**
- In a consumer app: test influencer marketing with one micro-influencer ($200 budget) before signing a brand ambassador deal. Measure installs, day-7 retention, and CAC per cohort.
- In a SaaS: test LinkedIn outbound with 50 manually written cold emails before building a sequence and hiring an SDR. Measure reply rate and meeting-booked rate.
- In a content product: test SEO by ranking one article on a high-intent keyword before investing in a content team. Measure organic traffic and email signups from that article within 60 days.

**Verification test:**
Before any channel investment above $500 or 2 weeks: is there a completed minimum viable test with pre-declared success criteria and a documented pass/fail result? If not — run the test first.

---

## GRW7 — Validate the Full Funnel

**ID:** GRW7
**Domain:** growth
**Criticality:** C3 — MEDIUM
**Added:** 2026-06-11
**Source:** Brian Balfour (Reforge, former HubSpot VP Growth) — Four Fits Framework and Racecar Growth Framework. "You cannot optimize one part of the funnel without measuring the whole. Local optimization without global visibility creates the illusion of progress."

---

**Triggers when:**
- Optimizing a single funnel stage (e.g., improving signup conversion) without measuring downstream impact
- Reporting growth metrics that cover only one or two funnel stages
- Debating whether to invest in acquisition vs. activation vs. retention vs. referral
- Setting growth OKRs for a quarter

**What to do:**
1. Map the full funnel: Acquisition (users reached) → Activation (users who experience core value) → Retention (users who return) → Referral (users who bring others) → Revenue (users who pay).
2. Measure the conversion rate between every adjacent pair of stages. Identify the single biggest drop-off.
3. Optimize the biggest drop-off first. Do not optimize a stage that isn't the binding constraint.
4. After each optimization cycle, re-measure all stages — fixing one bottleneck often reveals the next.
5. Report all five stages in every growth review. Never report only one or two.

**What NOT to do:**
- Optimize top-of-funnel (acquisition) when activation rate is below 20% — fixing the wrong constraint
- Report "signups grew 40%" without reporting what happened to activation and retention in the same period
- Treat the funnel as linear — referral can happen before retention in some products (e.g., social apps where sharing is part of the experience)
- Measure the funnel in aggregates — always measure by cohort and by acquisition channel

**Examples:**
- In a consumer app: improving the App Store conversion rate from 25% to 35% is wasted if only 10% of those who install ever complete onboarding. Fix activation first.
- In a SaaS: a 30% MoM revenue growth number is misleading if it's driven by expansion of existing accounts while new user activation has dropped from 60% to 40%.
- In a marketplace: measuring GMV without measuring supply-side retention creates blind spots — GMV can grow while the supplier base is quietly concentrating in fewer hands.

**Verification test:**
In any growth review: are all five funnel stages (acquisition, activation, retention, referral, revenue) measured and visible? Is the biggest drop-off identified? Is the current sprint optimizing that specific drop-off?

---

## GRW8 — Experiment with a Declared Hypothesis and End Date

**ID:** GRW8
**Domain:** growth
**Criticality:** C3 — MEDIUM
**Added:** 2026-06-11
**Source:** Eric Ries — *The Lean Startup* (2011); validated learning loop (Build → Measure → Learn). "The goal of every experiment is to discover how to build a sustainable business around a vision." A test without a hypothesis is just noise.

---

**Triggers when:**
- Starting any A/B test, growth experiment, or product change intended to move a metric
- Proposing to "try" a tactic without a defined success condition
- A previous experiment ran longer than planned because results were "inconclusive"
- Reviewing the results of a past experiment

**What to do:**
1. Before starting: write the hypothesis in one sentence: "We believe [change] will cause [metric] to [direction] by [magnitude] because [reason]."
2. Declare the success criteria: the specific number that constitutes a pass.
3. Declare the end date or sample size: when will this experiment be called, regardless of result?
4. Declare what decision will be made based on each outcome: "If pass: ship it. If fail: kill it and test [alternative]."
5. Run the experiment. Do not extend the timeline because results are close — pre-commit to the decision rule.
6. Document the result, the actual outcome, and the learning. Store in an experiment log.

**What NOT to do:**
- Run an experiment without a written hypothesis — "let's see what happens" generates no validated learning
- Extend an experiment because the result was "close" — this is p-hacking; pre-commit to the end date
- Run multiple simultaneous changes in the same experiment — violates isolation; you won't know which variable drove the result
- Declare a failed experiment inconclusive to avoid killing a beloved feature
- Skip the decision documentation — teams repeat failed experiments months later because no one recorded the learning

**Examples:**
- In a consumer app: "We believe showing the user's progress bar on the home screen will increase day-7 retention by 5+ percentage points because it creates a re-engagement trigger. We'll run this for 2 weeks on 50% of new users. If day-7 retention is ≥5pp higher in the treatment group, we ship it."
- In a SaaS: "We believe adding a 5-minute onboarding call offer in the welcome email will increase activation rate by 10pp because high-intent users want human guidance. We'll run for 3 weeks. If activation rate is ≥10pp higher, we operationalize the call program."
- In a content product: "We believe a daily digest email will increase weekly article reads per subscriber by 20% because a curated push drives re-engagement. We'll run for 4 weeks on a random 25% of subscribers."

**Verification test:**
Before any experiment starts: does a written document exist with (1) hypothesis, (2) success metric and threshold, (3) end date or sample size, and (4) declared decision for each outcome? If not — write it before the experiment runs.
