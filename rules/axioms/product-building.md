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
- Magic Picks framing check: "Add more image categories" vs. "Users aren't finding images that feel personal enough — why, and what would fix it?"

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
- Good shaping: "Magic Picks users abandon after viewing 3 images. Appetite: 1 week. Hypothesis: a personalization question at start would increase engagement. Out of scope: preference profiles, account system, A/B testing."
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
- Xiaozhe is in "Magic Picks pivot/validate" mode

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
- Magic Picks MVB: before building a recommendation engine, run a manual experiment — curate 5 image sets by hand and send to 10 target customers. Do they respond? Do they share?
- Job search MVB: before building a job application automation tool, manually run the workflow for yourself for 2 weeks. What's actually painful? What's fast enough already?
- Newsletter MVB: before building an audience, write 3 posts. Do people forward them? If not, format/content/topic is wrong — fix before committing to a production schedule.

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
