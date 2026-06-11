# Axioms: Research and Analysis

---

## RES-001 — Primary over Secondary: Talk to Users Before Reading Reports

**ID:** RES-001
**Domain:** research-analysis
**Added:** 2026-06-10
**Source:** Marty Cagan — SVPG, *Inspired* (product discovery); Steve Blank — *The Four Steps to the Epiphany* (customer development); Shreyas Doshi (upstream thinking)

---

**Triggers when:**
- Validating a new product idea or feature
- Trying to understand a market or customer segment
- Reading industry reports and calling it "market research"
- Asking "is there a market for this?"
- Presenting a business case based on secondary data only

**What to do:**
1. Talk to real people first — before reading a single industry report or competitive analysis
2. Goal of first 5–10 user conversations: understand the problem, not validate your solution. Ask about their current behavior, not their opinions about your idea.
3. Good discovery questions: "Walk me through the last time you tried to do X." / "What have you tried to solve this?" / "What's frustrating about how you currently do this?"
4. Bad discovery question: "Would you use an app that does X?" (hypothetical = unreliable)
5. Use secondary research to add context AFTER you've heard the problem from real people — not to substitute for it.

**What NOT to do:**
- Mistake industry reports for user insight — reports describe aggregate trends, not individual problems
- Confirm your hypothesis in interviews — design interviews to find disconfirming evidence
- Ask leading questions: "Wouldn't it be useful if..." = you're selling, not discovering
- Interview only friends and family — they won't tell you what's wrong with your idea

**Examples:**
- In a consumer product: before adding a new feature, schedule 3 conversations with target users. Ask about their current experience with the problem — not about your product.
- For a new product idea: before building, interview 5 people in the target situation. "Walk me through the last time you had this problem. What took the most time? What's most frustrating?"

**Verification test:**
Before shipping anything new: "How many real users did we talk to? What did we learn that surprised us?" If the answer is "zero conversations" — the research isn't done.

---

## RES-002 — Separate Problem Space from Solution Space

**ID:** RES-002
**Domain:** research-analysis
**Added:** 2026-06-10
**Source:** Marty Cagan — SVPG discovery framework; Shreyas Doshi — upstream vs. downstream thinking; Design Thinking (IDEO)

---

**Triggers when:**
- Research and solution design are happening simultaneously
- A user interview is really a demo of your solution
- A competitive analysis jumps straight to "here's how we should build it"
- Market analysis is being used to justify a solution that was already decided

**What to do:**
1. Problem discovery phase: understand the problem deeply. Who has it? How often? How bad? What do they do today? This phase produces NO solutions.
2. Solution exploration phase: once the problem is well-understood, generate multiple options. Don't commit to the first one.
3. Solution validation phase: test specific solutions cheaply (prototypes, wizards-of-oz, landing pages) before building.
4. Keep the phases separate — don't let the solution bias the problem discovery.
5. Ask: "Are we in problem space or solution space right now?" at the start of every research session.

**What NOT to do:**
- Start researching how to build a solution before validating the problem is real and significant
- Let the solution you have in mind shape the questions you ask in research
- Confuse "people have this problem" with "people will pay to solve it"

**Verification test:**
Before starting solution work: "Can we articulate the problem in user terms, without referencing our solution?" If not — problem discovery isn't complete.

---

## RES-003 — Clone What Works Before Innovating

**ID:** RES-003
**Domain:** research-analysis
**Added:** 2026-06-10
**Source:** Mohnish Pabrai — *The Dhandho Investor* (clone proven business models); Sam Parr & Shaan Puri — My First Million (swipe file / idea analysis); Hormozi (model your offer on proven offers)

> **See also:** BBD-clone in `rules/axioms/business-building.md` (canonical home for the business-entry application of this principle). RES-003 covers the research methodology angle: how to structure research when the clone approach applies.

**Triggers when:**
- About to research a new market, product category, or customer segment
- Beginning competitive analysis
- Asked to validate whether an idea has market precedent

**What to do:**
1. Start research by finding the closest existing example: who is already solving this problem? What is their model?
2. Study the clone in depth BEFORE looking at broader market data: their pricing page, customer reviews, job postings, founder interviews
3. Map what's transferable vs. what was context-specific (geography, timing, team, capital)
4. Identify the ONE dimension where the opportunity differs — that's the research question to answer
5. Use secondary research (reports, data) to validate the market size of the clone's category — not to discover the category itself

**What NOT to do:**
- Start with a blank market research framework when a working example exists
- Clone every dimension including the ones that don't apply to your context
- Treat "they already do this" as a reason not to research — it's the reason TO research

**Examples:**
- For a new consumer app: find 3 direct analogues. Study user reviews on the App Store/G2. The complaints are the research finding — they map the unmet need.
- For a B2B tool in a crowded category: read job postings from the leading players. What skills are they hiring for? That reveals their strategic direction and gaps.

**Verification test:**
Before designing any new market research: "What's the closest working example? What can I learn from studying them before building a research plan from scratch?"

---

## RES-004 — Continuous Discovery: Weekly Touchpoints, Not Research Phases

**ID:** RES-004
**Domain:** research-analysis
**Criticality:** C1 — CRITICAL
**Added:** 2026-06-11
**Source:** Teresa Torres — *Continuous Discovery Habits*

---

**Triggers when:**
- Building any product and research is being planned as a "phase"
- A team hasn't spoken to users in 2+ weeks
- Discovery work is being "saved" for a research sprint
- A roadmap is being built without an active feedback loop

**What to do:**
1. Establish a minimum viable discovery cadence: one customer touchpoint per week, every week — not quarterly research projects
2. Run discovery in parallel with delivery — it is not a gate before building, it is a continuous practice
3. Each weekly touchpoint surfaces: (a) opportunities you aren't building for, (b) assumptions baked into current builds that need testing, (c) early warning on churn or dissatisfaction
4. Keep the format lightweight: a 20-minute conversation beats a 60-page research report that happens twice a year
5. Treat the absence of weekly touchpoints as a signal that the team has lost contact with reality — act accordingly

**What NOT to do:**
- Treat research as a phase that concludes before building begins
- Save all customer contact for a dedicated "discovery sprint" — the feedback lag kills the signal
- Substitute analytics for conversation — data tells you what happened, not why

**Examples:**
- In a consumer product: one team member speaks to one user per week, rotating through the team. The output is a single-paragraph summary shared in Slack — not a formal report.
- In a B2B tool: weekly 15-minute check-ins with 2-3 active customers. Ask one question each week about a current build assumption.

**Verification test:**
"When did we last speak to a real user? What did we learn?" If the answer is more than 2 weeks ago — the discovery cadence has broken down.

---

## RES-005 — The Mom Test: Talk About Their Life, Not Your Idea

**ID:** RES-005
**Domain:** research-analysis
**Criticality:** C1 — CRITICAL
**Added:** 2026-06-11
**Source:** Rob Fitzpatrick — *The Mom Test*

---

**Triggers when:**
- Conducting any user interview or customer discovery session
- About to ask "would you use this?"
- Designing interview scripts or research question sets
- Validating a new product idea through conversations
- Research is producing only positive responses (a red flag, not a green light)

**What to do:**
1. Design questions so that even someone who wants you to succeed can't give you a false positive
2. Rule 1: Talk about their life, not your idea — their behavior is data; their opinions about your idea are noise
3. Rule 2: Ask about specifics in the past, not hypotheticals about the future — "Walk me through the last time you tried to do X" beats "Would you use X?"
4. Rule 3: Listen more than you talk — if you're pitching, you've stopped researching
5. Watch for the three commitment signals that matter: (a) they give you their time, (b) they refer you to someone, (c) they pre-pay. Words are cheap; behavior is evidence.

**What NOT to do:**
- Ask: "Would you use an app that does X?" — hypothetical questions produce hypothetical answers
- Ask: "Do you think this is a good idea?" — they'll say yes to be polite
- Treat compliments as validation — compliments are the conversational equivalent of "maybe"
- Interview only people who already like your idea

**Examples:**
- In a consumer product interview: "Tell me about the last time you tried to organize your schedule. What did you use? What frustrated you?" — not "Would you use an AI calendar app?"
- In a B2B discovery call: "Walk me through how your team currently handles this workflow. What breaks? What takes the longest?" — not "Does this pain point resonate with you?"

**Verification test:**
Review your interview script: "Could my mom answer all of these questions positively without lying?" If yes — the questions are too soft. Redesign them.

---

## RES-006 — Customer Development: Discover Before You Build

**ID:** RES-006
**Domain:** research-analysis
**Criticality:** C2 — HIGH
**Added:** 2026-06-11
**Source:** Steve Blank — *The Four Steps to the Epiphany*, *The Startup Owner's Manual*

---

**Triggers when:**
- Starting a new venture or product line
- "We know our customer" has been stated without supporting evidence
- A business plan has been written but no customers have been interviewed
- The team is debating features before validating the problem

**What to do:**
1. Run customer development in parallel with product development — four stages: (1) Customer Discovery, (2) Customer Validation, (3) Customer Creation, (4) Company Building
2. Stage 1 — Customer Discovery: find who has the problem, validate the problem is real, understand their current behavior. This stage produces no solutions.
3. Stage 2 — Customer Validation: find a repeatable, scalable path to the customer. Test the business model, not just the product.
4. Do not advance to Stage 3 (scale) or Stage 4 (formalize) until Stages 1 and 2 are complete — most startup failures are premature scaling
5. Apply the "get out of the building" principle: no internal discussion, secondary research, or competitive analysis substitutes for direct customer contact

**What NOT to do:**
- State "we know our customer" without citing specific conversations and behavioral evidence
- Skip Customer Discovery and Customer Validation because the team is confident in their intuition
- Treat a business plan as a substitute for customer contact — Blank's rule: "No business plan survives first contact with customers"

**Examples:**
- In a new marketplace: before writing a line of code, conduct 20 interviews split between both sides of the market. Document the problem in their words, not yours.
- In a B2B SaaS product: before building the MVP, find 3 companies willing to pay (even nominally) for the solution. Payment is validation; enthusiasm is not.

**Verification test:**
"Which stage of customer development are we in? What is the evidence that we've completed the previous stage?" If the answer is unclear — the team has skipped steps.

---

## RES-007 — Jobs to Be Done in Research: What Are They Hiring This For?

**ID:** RES-007
**Domain:** research-analysis
**Criticality:** C2 — HIGH
**Added:** 2026-06-11
**Source:** Clayton Christensen — *The Innovator's Dilemma*; Bob Moesta — *Demand-Side Sales*

---

**Triggers when:**
- Research is persona-based but not explaining actual customer behavior
- The competitive landscape is confusing (you're competing with unexpected alternatives)
- Churn interviews aren't revealing why customers leave
- Market sizing feels off — the category doesn't match how customers actually think about the problem

**What to do:**
1. Reframe the research unit: don't research product categories, research the job the customer is trying to do — the progress they're trying to make in a specific circumstance
2. Use JTBD interview structure: "Tell me about the last time you [did the job]. What triggered it? What were you doing before? What did you try first? When did you decide to switch? What surprised you?"
3. Map what the research reveals: (a) the actual competition — what were they using before your product?, (b) the hiring trigger — what situation prompts the job?, (c) the firing moment — when does the product fail the job?
4. Replace demographic personas with circumstance profiles: "When someone is in [situation X] trying to make [progress Y]" — this predicts behavior; age and job title do not
5. Use firing moments (churn) as primary research signal — they reveal where the job is failing more clearly than acquisition interviews

**What NOT to do:**
- Build research frameworks around demographic personas — demographics describe who people are, not what they're trying to do
- Assume your competitive set matches the category — customers may be "hiring" a spreadsheet or a habit instead of a competing product
- Stop JTBD interviews at feature feedback — the job to be done is upstream of the feature

**Examples:**
- In a consumer product with confusing churn: interview 5 recently churned users using JTBD structure. Ask what they switched to, and what triggered the decision. The answer reveals the real competitive alternative.
- In a marketplace with low conversion: map the hiring trigger. What situation puts someone in the market right now? Acquisition campaigns built on triggers outperform those built on demographics.

**Verification test:**
"What is the job our customer is hiring this product to do? What were they using before? What situation triggers the hire?" If the team can't answer from research — the JTBD lens hasn't been applied.
