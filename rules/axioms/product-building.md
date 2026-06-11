# Axioms: Product Building

---

## PRD-001 — Outcome Over Output

**ID:** PRD-001
**Domain:** product-building
**Added:** 2026-06-10
**Source:** Marty Cagan — SVPG, *Inspired*, *Empowered*

---

**Triggers when:**
- A request is framed as "build X feature" or "add Y capability" without stating the problem it solves
- The team has a roadmap of features with no defined success metrics
- A stakeholder asks for a specific solution instead of describing a problem
- A sprint is delivering lots of work but user metrics aren't moving
- Someone asks "what should we build next?"

**What to do:**
1. Before accepting any feature request, ask: "What user problem does this solve? How will we know it worked?"
2. Define success metric FIRST — what number changes if this is a success? By how much? By when?
3. Reframe feature requests into problem statements: "Users can't do X" instead of "Build Y"
4. Evaluate against: does the team have autonomy to solve the problem their own way, or are they just executing a pre-defined solution?
5. Treat any work that doesn't have a defined outcome as a red flag — do not build it

**What NOT to do:**
- Accept "build this feature" as a complete brief — it is not
- Ship something without a pre-defined success metric you can check afterward
- Confuse activity (shipped features) with results (user problems solved)
- Let stakeholders own the solution space — they can own the problem, you own the solution

**Examples:**
- Wrong framing: "Add a dashboard." Right framing: "Users can't understand their current performance — how do we fix that?"
- Wrong framing: "Build email notifications." Right framing: "Users are missing important events — what's the best way to surface them?"
- Reframe check: "Add more content categories" vs. "Users aren't finding content that feels relevant to them — why, and what would fix it?"

**Verification test:**
Can you complete this sentence before building? "We will know this worked when [metric] changes from [X] to [Y] within [timeframe]." If not, you don't have an outcome — you have a to-do item.

---

## PRD-002 — Problem Before Solution (Shape Up Shaping Discipline)

**ID:** PRD-002
**Domain:** product-building
**Added:** 2026-06-10
**Source:** Ryan Singer / Basecamp — *Shape Up*; also: Shreyas Doshi (upstream thinking)

---

**Triggers when:**
- A feature or project is being designed
- You're about to write a spec or implementation plan
- Someone asks "how should we build this?"
- A stakeholder comes with a solution already decided
- You're at the start of any build cycle

**What to do:**
1. Define the problem at the right altitude: specific enough to know what you're solving, abstract enough not to pre-determine the solution
2. Write the problem statement first — what are users struggling with, and why does it matter?
3. Set appetite BEFORE scoping: "How much time is this problem worth?" — then constrain the solution to fit the appetite, not the other way around
4. Shape the solution: rough, not detailed. Wireframes not specs. Breadboards, not pixels. Leave room for the builder to make decisions.
5. Identify rabbit holes: what are the risky, unknown, or distracting parts that need pre-solving?
6. Define what's explicitly out of scope — this is as important as what's in scope

**What NOT to do:**
- Write detailed pixel-perfect specs before validating the problem
- Let scope grow to accommodate every edge case — set the appetite and hold it
- Skip the "nice-to-haves explicitly excluded" list — ambiguity creates scope creep
- Start with the solution and reverse-engineer the problem

**Examples:**
- Good shaping: "Users abandon after viewing 3 items. Appetite: 1 week. Hypothesis: a personalization question at start would increase engagement. Out of scope: preference profiles, account system, A/B testing."
- Bad shaping: "Build a full personalization engine with user accounts, preferences, and recommendation algorithm." (No problem defined, no appetite, no out-of-scope)

**Verification test:**
Before starting any build: (1) Is the problem written down in one sentence? (2) Is the appetite (time budget) defined? (3) Is there an explicit out-of-scope list? If any answer is "no" — shape first.

---

## PRD-003 — The Minimum Verifiable Bet

**ID:** PRD-003
**Domain:** product-building
**Added:** 2026-06-10
**Source:** Alex Hormozi — *$100M Offers* (offer testing); Sam Parr & Shaan Puri — My First Million (idea validation); Eric Ries — *The Lean Startup* (MVP concept)

---

**Triggers when:**
- A new business idea or product is being evaluated
- A new feature is being considered for a product without market validation
- The question is "should we build this?"
- Someone is about to invest significant time or money in an unproven idea
- A product is in validation mode (testing core assumptions before committing to a direction)

**What to do:**
1. Ask: "What is the single most important assumption this idea depends on? What must be true for this to work?"
2. Design the smallest, fastest experiment that proves or disproves that assumption
3. Run the experiment BEFORE building anything beyond MVP
4. Define what "pass" and "fail" look like before running the experiment — not after
5. If the core assumption is proven: invest more. If disproven: pivot the assumption, not the solution.
6. Timeframe: a good MVB takes days to weeks, not months

**What NOT to do:**
- Build a full product to validate an assumption you could test with a landing page
- Move the goalposts after an experiment fails ("the market wasn't ready, let's try again")
- Confuse "people said they'd use it" with "people actually used it and paid for it"
- Spend on aesthetics before validating function — polish is for after PMF

**Examples:**
- In a content product: before building a recommendation engine, run a manual experiment — curate 5 sets by hand and send to 10 target customers. Do they respond? Do they share?
- In a workflow tool: before building the automation, manually run the workflow yourself for 2 weeks. What's actually painful? What's already fast enough?
- In a content series: before building an audience, write 3 posts. Do people forward them? If not, format/content/topic needs fixing before committing to a production schedule.

**Verification test:**
Before building: "What is the core assumption? What's the smallest test? What does pass look like? What does fail look like?" All four must have answers. If build is already underway: "What assumption are we currently testing? Are we measuring it?"

---

## PRD-004 — RICE Prioritization (Kill the Gut Feeling)

**ID:** PRD-004
**Domain:** product-building
**Added:** 2026-06-10
**Source:** Sean McBride / Intercom (RICE framework); Shreyas Doshi (prioritization mental models); Lenny Rachitsky (prioritization in practice)

---

**Triggers when:**
- There are multiple competing features or projects to choose from
- Xiaozhe is stuck deciding what to work on next
- A priority review is triggered (every 2–4 weeks)
- Someone asks "what should I focus on?"
- A new idea emerges and needs to be evaluated against the current backlog

**What to do:**
Score each candidate on:
- **Reach:** How many people / sessions does this affect in a given period?
- **Impact:** How much does it move the needle per person? (1 = minimal, 2 = low, 4 = medium, 8 = high)
- **Confidence:** How sure are you about your estimates? (100% = high, 80% = medium, 50% = low)
- **Effort:** How many person-weeks does this take? (lower is better)

RICE score = (Reach × Impact × Confidence) / Effort

Rank by score. Work from the top.

**What NOT to do:**
- Prioritize based on how excited Xiaozhe is about an idea (excitement ≠ value)
- Prioritize based on how easy something is (ease ≠ priority)
- Skip the confidence column — overconfidence is the most common prioritization error
- Let stakeholder pressure override the RICE ranking without recalculating

**Notes on adapting for solo builder:**
For Xiaozhe's solo context, "Reach" can be estimated users/customers, "Effort" is your own hours, "Confidence" reflects how validated the assumption is. RICE is most valuable as a forcing function to MAKE estimates explicit — the act of scoring reveals assumptions.

**Verification test:**
When two competing priorities exist: score both on RICE before deciding. If the lower-scored item wins anyway, document why explicitly — that's a conscious override, not a gut feeling.

---

## PRD-005 — Opportunity Solution Tree: Map Problems Before Solutions

**ID:** PRD-005
**Domain:** product-building
**Criticality:** C1 — CRITICAL
**Added:** 2026-06-11
**Source:** Teresa Torres — *Continuous Discovery Habits*

---

**Triggers when:**
- Starting a new product discovery cycle
- Evaluating whether to add a feature to the roadmap
- Asking "what should we build next?"
- The roadmap contains features that trace to no validated user problem
- Discovery has been absent and the team is building from assumptions

**What to do:**
1. Define the desired outcome first — what business or user result are you trying to achieve?
2. Map opportunities beneath it: real problems, unmet needs, and pain points surfaced from user contact (not brainstormed internally)
3. Generate multiple solution ideas per opportunity — never map one solution directly to one opportunity
4. Design experiments to test the riskiest assumptions within each solution before committing
5. Run at least one customer conversation per week to continuously expand and update the tree
6. Before adding any item to the roadmap, trace it: solution → opportunity → outcome. If the chain breaks, don't build it.

**What NOT to do:**
- Jump from desired outcome directly to solutions — skip opportunities at your own risk
- Treat the OST as a one-time exercise; it must be updated continuously
- Build solutions that cluster around the same 2–3 opportunities while ignoring the rest of the tree
- Schedule discovery as a "phase" before building — discovery is a weekly habit, not a phase

**Examples:**
- In a SaaS: desired outcome = reduce churn. Opportunities mapped: users don't understand value in first 30 days, users can't find the feature that solves their core job, onboarding is too long. Solutions branch from each — don't start with "add a tooltip" before mapping the opportunity.
- In a consumer app: outcome = increase weekly active usage. Opportunities: users forget the app exists, the app doesn't surface new value over time, notifications feel irrelevant. Each gets its own solution branches and experiments.
- In a marketplace: outcome = increase supply-side retention. Opportunities mapped from seller interviews, not from internal product assumptions.

**Verification test:**
For any feature on the roadmap: can you draw the chain — solution → opportunity (validated from user contact) → desired outcome? If any link is missing or invented internally, the feature doesn't belong on the roadmap yet.

---

## PRD-006 — Jobs to Be Done: Hire or Fire

**ID:** PRD-006
**Domain:** product-building
**Criticality:** C1 — CRITICAL
**Added:** 2026-06-11
**Source:** Clayton Christensen — *The Innovator's Dilemma*; Tony Ulwick — *Jobs-to-be-Done*; Bob Moesta

---

**Triggers when:**
- Designing a new product or major feature
- Struggling to articulate a clear value proposition
- Failing to understand why users churn or stop using the product
- Positioning or messaging work begins
- The product has users but growth has stalled — existing customers aren't spreading it

**What to do:**
1. Conduct JTBD switch interviews: "Tell me about the last time you hired a product for this job. What was the situation? What were you trying to accomplish?"
2. Map the four forces: pushing away from the old solution (push), pulling toward the new one (pull), anxiety about switching (anxiety), attachment to current habits (habit)
3. Identify the real competition — not product category competitors, but the solution currently hired for the job (including spreadsheets, workarounds, doing nothing)
4. Write the job statement in this form: "When [situation], I want to [motivation], so I can [expected outcome]"
5. Evaluate every major product decision against the job: does this make it easier or harder to do the job?

**What NOT to do:**
- Define competitors by product category instead of by job — the real competitor is whatever the user currently hires
- Optimize features for users who aren't using the product for the primary job
- Conflate demographic segments with job-based segments — same person hires different products for different jobs
- Assume you know the job without doing switch interviews; internal assumptions about "what the user wants" are almost always wrong

**Examples:**
- In a workflow tool: users aren't "buying project management software" — they're hiring a tool to stop dropping balls when coordinating across a distributed team. The real competition is a shared Notion doc and a Slack channel.
- In a consumer product: a habit-tracking app isn't competing with other habit apps — it's competing with "I'll just try to remember to do it." Understanding that anxiety unlocks the right onboarding design.
- In a B2B platform: after JTBD interviews, the team discovers users hired the tool to avoid an awkward conversation with their manager, not to save time. That reframes positioning entirely.

**Verification test:**
Write the job statement for your primary user before any positioning, roadmap, or major feature decision. If you can't write it from interview evidence, you don't know the job yet — schedule interviews before proceeding.

---

## PRD-007 — The Product Operating Model: Outcomes + Empowerment + Discovery

**ID:** PRD-007
**Domain:** product-building
**Criticality:** C2 — HIGH
**Added:** 2026-06-11
**Source:** Marty Cagan — *Empowered* (SVPG); Marty Cagan — *Inspired*

---

**Triggers when:**
- Building or evaluating a team structure
- Assigning work as features vs. problems to solve
- Asking "why isn't the team innovating?"
- Designing the product operating model for a new initiative
- A team is delivering on schedule but not moving metrics

**What to do:**
1. Assign outcomes (business results to achieve), not outputs (features to build)
2. Give teams the problem, not the solution — empower them to discover how
3. Ensure the team has: clear outcome accountability, direct access to customers, and freedom to explore solutions
4. Measure teams on results (did the metric move?) not on delivery (did the feature ship?)
5. Establish a weekly discovery rhythm: at least one customer touchpoint per week per team
6. Separate discovery work from delivery work — both are ongoing, not sequential phases

**What NOT to do:**
- Hand teams a pre-defined solution and call it "ownership" — that's feature team theater
- Treat discovery as a phase that happens before delivery begins; they run in parallel
- Measure team performance on velocity or number of features shipped
- Allow stakeholders to define both the problem AND the solution — they can own the outcome, not the method

**Examples:**
- In a SaaS: instead of "build an integration with Salesforce," assign "reduce churn among enterprise customers" and let the team discover whether the integration is the right solution.
- In a consumer app: instead of "add dark mode," assign "increase session length among power users" — the team may discover dark mode is the fix, or may discover something entirely different.
- In a B2B platform: a team given "increase activation rate from 40% to 60% in 90 days" with weekly customer access will outperform a team given a 6-feature sprint backlog every quarter.

**Verification test:**
For each active team: (1) Can they state their outcome in one sentence? (2) Did they speak to a customer this week? (3) Did they choose their own solution, or was it handed to them? If any answer fails, the operating model is a feature team in disguise.

---

## PRD-008 — LNO: Not All Tasks Are Equal

**ID:** PRD-008
**Domain:** product-building
**Criticality:** C2 — HIGH
**Added:** 2026-06-11
**Source:** Shreyas Doshi — Substack; LNO Framework (Leverage / Neutral / Overhead)

---

**Triggers when:**
- Deciding what to work on this week
- A backlog is full of well-defined, small, easy-to-execute tasks
- Someone is "very busy" but nothing meaningful is moving
- A prioritization review is triggered
- Reactive work (support, fixes, meetings) is crowding out strategic work

**What to do:**
1. Classify every significant task into one of three categories:
   - **L (Leverage):** Disproportionate return relative to time invested. A 10x improvement changes outcomes dramatically.
   - **N (Neutral):** Returns proportional to effort. Doing it better produces proportionally better results.
   - **O (Overhead):** Minimal value regardless of how well executed. Must be done, but doing it 10x better changes nothing important.
2. Apply the classification test: "If I did this task 10x better, what would change?" If the answer is "very little" — it's Overhead. If the answer is "everything" — it's Leverage.
3. Protect at least 50% of deep work time for Leverage tasks
4. Do Overhead tasks adequately, not excellently — time invested beyond "good enough" is waste
5. Audit weekly: what's consuming time that belongs in the L category?

**What NOT to do:**
- Execute Overhead tasks to a high standard as a form of procrastination on Leverage tasks
- Let the backlog fill with N and O tasks while L tasks stay vague and unscheduled
- Confuse "difficult" with "high leverage" — some hard tasks are still Neutral
- Skip classification because "everything feels important" — that's exactly when classification is most needed

**Examples:**
- In a SaaS: writing a weekly customer newsletter (N), fixing a billing edge case that affects 2 users (O), drafting the pricing page rewrite after user research showed it's the #1 conversion blocker (L)
- In a consumer product: tweaking button colors (O), writing onboarding copy (N), designing and running the experiment that tests the core activation hypothesis (L)
- In a workflow tool: attending a status meeting (O), reviewing a PR (N), personally interviewing the 3 customers who churned last month to find the root cause pattern (L)

**Verification test:**
At the start of each week: list your 5 highest-time tasks and classify each as L, N, or O. If no L tasks are on the list, the week is misconfigured — identify one Leverage task and protect time for it before the week begins.

---

## PRD-009 — Upstream Thinking: Problems Are Solved Before They Happen

**ID:** PRD-009
**Domain:** product-building
**Criticality:** C3 — MEDIUM
**Added:** 2026-06-11
**Source:** Shreyas Doshi — upstream vs. downstream thinking; Dan Heath — *Upstream*

---

**Triggers when:**
- The team keeps solving the same problems repeatedly
- User complaints cluster around the same root cause sprint after sprint
- Reactive work (bugs, support, escalations) is crowding out proactive roadmap work
- A postmortem reveals a problem that was preventable
- Planning is entirely driven by what's already broken, not what will break

**What to do:**
1. Distinguish downstream work (fixing problems that have already occurred) from upstream work (eliminating the source so the problem doesn't occur)
2. For every recurring problem, ask: "Why does this keep happening? What upstream condition is creating it?"
3. Allocate roughly 70% of capacity to downstream (current problems must be addressed) and 30% to upstream (prevent future problems)
4. Upstream work must be scheduled explicitly — it will never feel urgent enough to happen on its own
5. Track: "Which problems are we solving for the third time this quarter?" That list is your upstream investment backlog.

**What NOT to do:**
- Treat all reactive work as inevitable — most recurring problems have an upstream cause that can be eliminated
- Wait for upstream problems to become visible before investing in them (by definition, you won't see them)
- Neglect downstream entirely in favor of "prevention" — current users need current problems fixed
- Measure team health only by downstream metrics (bugs closed, tickets resolved) — upstream work won't show up there

**Examples:**
- In a SaaS: users keep submitting support tickets about a confusing billing workflow. Downstream: answer tickets faster. Upstream: redesign the billing UI so the confusion doesn't arise.
- In a consumer app: crash reports cluster around a specific onboarding step. Downstream: fix each crash. Upstream: refactor the onboarding flow architecture so the category of error is impossible.
- In a marketplace: sellers repeatedly contact support about payout delays. Downstream: handle each inquiry. Upstream: build a payout status dashboard so sellers never need to ask.

**Verification test:**
Each planning cycle: identify the top 3 problems the team solved this period. For each, ask: "Is this a recurring problem? If yes, what upstream investment would prevent recurrence?" At least one upstream initiative should appear in every planning cycle.

---

## PRD-010 — Discovery Cadence: Never Go 2 Weeks Without User Contact

**ID:** PRD-010
**Domain:** product-building
**Criticality:** C3 — MEDIUM
**Added:** 2026-06-11
**Source:** Teresa Torres — *Continuous Discovery Habits*; Marty Cagan — product discovery

---

**Triggers when:**
- The team hasn't spoken to a real user in more than 2 weeks
- Discovery is being scheduled as a "phase" before a build cycle begins
- Sprint planning happens without any user insights from the current period
- The team is debating what users want without evidence from actual users
- A roadmap decision is made based on internal assumptions or stakeholder opinion

**What to do:**
1. Set and hold the minimum: one customer conversation per week — every week, without exception
2. Make it lightweight enough to be sustainable: 15–20 minute product feedback calls count; it doesn't have to be a formal usability study
3. Assign ownership: one person on the team is responsible for booking the week's customer conversation — it doesn't happen by default
4. Track the metric explicitly: "When did we last speak to a user?" Make it visible
5. Feed insights directly into the next planning session — not into a doc that no one reads
6. Rotate who conducts the interviews so discovery insight isn't siloed in one person

**What NOT to do:**
- Schedule quarterly user research and call it "continuous discovery" — it is not
- Let discovery get displaced by delivery urgency — when delivery crowds out discovery, the team is building for imaginary users
- Treat a customer call as a feature request session — the goal is to understand problems, not collect a wish list
- Conduct discovery in isolation and then "share findings" in a presentation — the team needs direct exposure, not a filtered summary

**Examples:**
- In a SaaS: every Monday, a 20-minute call is booked with a customer from the previous week's cohort. Findings are posted to a shared Slack channel before Wednesday planning.
- In a consumer product: the PM sends a 3-question Typeform to 10 users every Friday. Responses are reviewed before sprint planning. This supplements (not replaces) live conversations.
- In a B2B platform: the team maintains a standing panel of 8 customers who have agreed to a monthly 15-minute call. Rotating slots keep it low-burden for any single customer.

**Verification test:**
At the start of any planning session: "When did we last speak to a user? What did we learn?" If the answer is "more than 2 weeks ago" or "I'm not sure," delay planning and book the conversation first. Delivery without discovery is building in the dark.
