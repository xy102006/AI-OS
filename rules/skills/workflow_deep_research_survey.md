# Deep Research Survey Workflow

## Metadata

- **Type:** Workflow
- **Use when:** Deep, comprehensive, verifiable research on a topic — market analysis, competitive intelligence, technology evaluation, idea validation
- **Output location:** `contexts/survey_sessions/`
- **Adapted from:** grapeot/context-infrastructure (translated + adapted for Claude Code)

---

## Core Principles

1. **Incentive-aware verification:** A source's value depends on its incentive structure. Vendor narratives are useful but can't self-verify. Every major claim must be traced to independent evidence unrelated to the publisher's interests.
2. **Cross-verification:** Multiple sub-agents covering overlapping topics — disagreements and contradictions expose blind spots.
3. **Traceability:** All citations keep URLs. Key citations keep original excerpts — don't rely only on summaries.
4. **Progressive focus:** Scan the full landscape first, extract claims, then go deep on targeted verification.
5. **Single primary deliverable:** One final report, key intermediate artifacts stored in the session directory.

---

## Source Credibility Hierarchy

| Tier | Type | Signal | How to use |
|------|------|--------|-----------|
| Tier 1 | Vendor docs, official blogs, case studies | Shows how the product wants to be seen | Extract claims; don't use as verification |
| Tier 2 | Press coverage, sponsored reviews, third-party evaluations | Understand market positioning | Supplement narrative understanding; not independent evidence |
| Tier 3 | Independent developer blogs, HN/Reddit discussions, Stack Overflow | Stronger signal but biased sample | Use as verification signal; note community skew |
| Tier 4 | GitHub issues, migration stories, production post-mortems, commit history | Behavioral evidence — people don't migrate without real cost | Highest credibility; use to verify claims and mark limits |

Evidence credibility ascending: attitude expression < use case description < comparison decision records < migration stories < production post-mortems < code/commit-level evidence. Prioritize the latter half.

---

## Two Reader Modes

Select before writing the final report.

**Mode A: Internal (shared-context decision memo)** — Reader is yourself or a collaborator with shared long-term context. Contract: don't repeat shared knowledge; focus on what changes the conclusion, what's most likely to be challenged, what conflicts with prior beliefs. Lead with conclusion, evidence, open questions, and recommended actions.

**Mode B: External (publishable argument, zero assumed context)** — Reader is unknown. Contract: must explicitly answer "why this matters"; must put the most useful judgment in the first few paragraphs; key definitions, comparison frameworks, and scope limits must be written out — not left in the reader's head.

Before selecting: (1) Is the reader known and do they share thick context? (2) Is the primary value faster judgment or full understanding? (3) Does the report stand independently if private background is removed?

---

## Workflow

### Phase 1: Initial Scan + Claim Extraction

**Goal:** Understand the landscape. Distinguish vendor narrative, market narrative, and independent evidence. Extract claims to verify.

**Actions:**

1. Perform 2–3 searches covering:
   - Basic description of the subject (Tier 1 official information)
   - Market evaluation and media coverage (Tier 2 market narrative)
   - Criticism, controversy, known issues (Tier 3–4 signals)
2. Identify 3–5 dimensions for deep research.
3. **Claim extraction:** From Tier 1–2 sources, list key claims (performance, use cases, cost, advantages). For each claim, identify the verification channel: which Tier 3–4 source could confirm or refute it? Build the verification tasks into Phase 2 sub-agent prompts.

**Output:** Write to `tmp/<session_slug>/scratchpad.md`:

```markdown
## Claim Extraction

| Claim | Source (Tier) | Verification Channel | Status |
|-------|---------------|---------------------|--------|
| "Zero-config, out of the box" | Tier 1 official docs | GitHub issues for setup pain; Reddit for migration stories | Pending |
| "Lower cost than competitors" | Tier 1 official blog | Production post-mortems; independent benchmarks | Pending |
```

### Phase 2: Dimension Split + Parallel Research

**Goal:** Multi-angle deep research, simultaneously verifying Phase 1 claims.

**Splitting principle:** 3–5 dimensions. Each dimension covers a topic AND verifies specific claims. Dimensions must have ≥50% overlap so different agents can find the same information interpreted differently or contradictory conclusions.

**Design dimensions by evidence function, not just topic:**

- Official narrative (Tier 1–2): product self-definition, official cases, pricing logic
- Independent usage experience (Tier 3): developer usage logs, community discussion, comparison decisions
- Failures and limits (Tier 3–4): known issues, GitHub issues, constraints, criticism
- Migration behavior (Tier 4): records of users switching to/from competitors and why

**For each sub-agent prompt, specify:**
1. The specific dimension to research
2. Relevant claims from Phase 1 claim extraction (require Tier 3–4 evidence to support or refute)
3. Prioritize behavioral evidence (migration, production issues, commit history) over attitude expressions (praise/criticism)
4. Must return URLs and original excerpts (not just summaries)
5. May cover overlapping dimensions (intentional)

Use the `dispatching-parallel-agents` skill to run 3–5 sub-agents simultaneously.

### Phase 3: Integration + Cross-Verification

**Goal:** Find contradictions. Compare claims across source tiers. Form credible conclusions.

**Actions:**

1. Compare sub-agent results, focusing on:
   - Information found by multiple agents → high credibility
   - Single-source information → flag source, note for verification
   - Contradictory information → mark explicitly, analyze the reason
2. For each Phase 1 claim, check verification status:
   - Independent Tier 3–4 evidence exists → mark as verified, record source
   - Only Tier 1–2 sources → mark as "vendor source only, not independently verified"; don't present as fact
   - Tier 3–4 contradicts Tier 1–2 → use Tier 3–4, record the contradiction
3. For major contradictions: run targeted follow-up research.

### Phase 4: Writing

After Phase 1–3 completes:

**If external-facing analysis article** → load `workflow_analytical_writing.md`, start from Phase A.

**If internal memo** → skip full analytical writing process. Write directly: lead with the most decision-affecting conclusions and evidence, leave open questions and next actions clearly marked. Read `rules/COMMUNICATION.md` before writing.

**Shared format requirements:**
- Markdown
- All citations with absolute URLs
- Key citations include original excerpts
- For external articles: important sources inline in body text, not only at the end

**Output location:** `contexts/survey_sessions/<topic>_survey_YYYYMMDD.md`

**Delivery endpoint:** Writing the final MD file is the delivery endpoint. Do not automatically continue to publishing steps. Only execute publishing if Xiaozhe explicitly requests it.

---

## Common Research Dimensions Reference

| Subject | Possible Dimensions |
|---------|-------------------|
| Product/service | Feature evaluation, price comparison, user cases, negative feedback, competitive analysis |
| Company/organization | Business model, market position, reputation, controversies, financials |
| Technology/tool | Technical principles, usage experience, applicable scenarios, limitations, alternatives |
| Idea/concept | Consensus level, authority backing, opposing voices, real-world application, timeline accuracy |

---

## Common Pitfalls

| Pitfall | Counter |
|---------|---------|
| Only finding positive information | Explicitly search for "criticism," "negative review," "problems," "limitations" |
| Single-source findings | Require sub-agents to find multiple independent sources |
| Over-summarizing, losing detail | Require original excerpts, not just summaries |
| Dimensions too clean, no overlap | Intentionally blur dimension edges |
| Sub-agent returns shallow results | Emphasize "depth," "specific," "original text" in prompt |
| Research becomes vendor marketing summary | Phase 1 claim extraction → Phase 2 evidence-function dimensions → Phase 3 verification status check |
