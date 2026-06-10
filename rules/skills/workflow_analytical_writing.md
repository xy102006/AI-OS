# Analytical Writing Workflow

## Metadata

- **Type:** Workflow
- **Use when:** Converting research material into judgment-rich, external-facing analysis (newsletter, article, memo)
- **Prerequisite:** Deep Research Survey Workflow (Phase 1–3 complete)
- **Adapted from:** grapeot/context-infrastructure (translated + adapted for Xiaozhe's newsletter and content context)

---

## When to Use

After deep research is complete (facts gathered and verified), load this skill to go from "verified material" to "analysis with a point of view."

The core problem this skill solves: research is thorough but the writing reads like an AI summary — it lacks the author's analytical lens and judgment framework.

**Internal mode articles** (for yourself or shared-context collaborators) usually don't need this full workflow. Start from Phase D directly — write conclusions, evidence, and open questions.

---

## Thesis Catalog: Core Analytical Lenses

Before writing any external article, scan this list and identify which lenses are relevant. A typical article uses 1–3 combined.

### L1: Feedback Loop Judgment

A system's capability ceiling depends on whether it can perceive its own output and self-correct. Closed-loop systems can self-iterate; open-loop systems depend on humans to compensate.

**Applicable when:** Analysis involves AI system reliability, automation level, or "why does the demo look great but real usage doesn't work?"

### L2: Bottleneck Shift Judgment

When one component's cost drops dramatically, system bottleneck shifts to the next slowest component. Optimizing a non-bottleneck doesn't improve the system. In AI: after code generation cost trends to zero, bottleneck shifts to verification, judgment, and taste.

**Applicable when:** Subject claims to "make X faster/cheaper/easier" — ask where the bottleneck shifted.

### L3: Consensus Ceiling Judgment

LLM's default output is consensus. Training mechanisms (next-token prediction + RLHF safety alignment) push toward the mean. Differentiation and depth come from injecting non-consensus personal context, not from switching to a better model.

**Applicable when:** Analysis involves "can AI do X?" capability boundary questions, or any evaluation of AI output quality.

### L4: Technology Genealogy Tracing

Any new release didn't appear from nothing. Tracing its predecessors locates its true position on an evolutionary trajectory — distinguishing "genuinely new" from "productization of an existing path."

**Applicable when:** Subject is a newly released product, technology, or standard that needs positioning in its evolution.

**How to apply:**
1. Identify 2–4 predecessors: What problem did this solve? How did people solve it before? What was the core limitation of the prior generation?
2. Map the generational evolution: what each generation solved, what it left behind
3. Position the current subject: which prior generation's problem did it solve? What new problem does it leave?
4. Project the next step: based on current unresolved problems, what might the next generation look like?

### L5: Narrative vs. Reality Divergence

Media/vendor narrative usually focuses on the wrong dimension. The article's core work is redirecting readers from where the narrative focuses to what's actually important.

**Applicable when:** Almost always. Ask: what is most people's first reaction to this topic? What does that first reaction miss?

**How to apply:**
1. Extract the mainstream narrative (one sentence)
2. Identify the dimension the narrative focuses on
3. Identify the ignored dimension (use Tier 3–4 evidence + selected analytical lenses)
4. Construct the thesis: the article's core argument is this redirection — "you think the key is X, but the real key is Y, because [evidence/mechanism]"

### L6: Value Reallocation After Friction Removal

When a tool eliminates execution friction, competitive advantage shifts from "who executes fastest" to "who has better judgment." Tool mastery value decreases; taste and direction-sense value increases.

**Applicable when:** Subject involves "AI made some type of work easier" — ask where value shifted.

---

## Phase A: Lens Matching

**Input:** Research Phase 1–3 output (scratchpad, verified claims, source index)

1. Scan the Thesis Catalog (L1–L6). For each, mark: strong (main argument line), supporting (backs a specific point but not main), not relevant.
2. Search for existing related writing in `contexts/survey_sessions/` and `rules/axioms/`. Note specific file paths and relevant sections.
3. Check if Xiaozhe mentioned related thinking in the conversation. If so, these are the strongest anchor points for the thesis.

**Output:** Write to scratchpad `## Analytical Lens Selection` section.

---

## Phase B: Technology Genealogy Tracing

**Trigger:** Only when L4 is marked as strong or supporting in Phase A. Otherwise skip.

1. Based on research material, identify 2–4 predecessors. For each: what problem did it solve? What was its core limitation? Where was the break to the next generation?
2. Draw the generational evolution line. Confirm causal chain between generations.
3. Position current subject: which prior limitation did it solve? What will it itself leave unresolved?

**Output:** Write to scratchpad `## Genealogy` section.

---

## Phase C: Narrative Reframe

1. **Extract mainstream narrative:** Summarize most people's first reaction in one sentence (based on Tier 1–2 and media sources)
2. **Identify the narrative's dimension:** Where does this mainstream interpretation focus attention? What are its implicit assumptions?
3. **Identify the ignored dimension:** Based on Tier 3–4 evidence and Phase A lenses, what dimensions are more critical but ignored?
4. **Construct thesis:** One sentence — "Most people think [X], but the real key is [Y], because [evidence/mechanism]"

Note: not every article needs to "refute" the mainstream narrative. Sometimes the narrative is correct but shallow; the article's work is to "push it one layer deeper," not flip direction.

**Output:** Write to scratchpad `## Narrative Reframe` section.

---

## Phase D: Thesis Formation + Skeleton

1. Synthesize Phase A–C output. Write complete thesis statement (2–3 sentences). Must: be understandable to a smart person unfamiliar with details; contain a specific judgment (not "this is complex and worth watching"); point to a judgment framework readers can reuse in other contexts.

2. Decide reader mode and time dimension:
   - `mode`: `internal` or `external`
   - Target reader
   - Time dimension: short-term relevant / long-term significance / currently not relevant to most readers

3. Design argument skeleton: 3–5 points outlining the argument path. For each, note which analytical lens (L1–L6) it uses and its evidence source (which Tier 3–4 evidence supports it).

4. Penetration check:
   - Does each major positive judgment have at least one Tier 3+ independent evidence source?
   - Will the time dimension judgment be explicitly stated in the opening?
   - Are demo and real usage scenarios distinguished?
   - Does the skeleton read like "author wrote this based on their own framework" or "AI summarized a search"?

**Output:** Scratchpad `## Thesis & Skeleton` section.

---

## Phase E: Writing

**Read `rules/COMMUNICATION.md` before writing.** Not as a post-writing checklist — read it before starting. Rules loaded before writing produce correct sentences from the start; post-writing patches only catch surface keywords.

**Cognitive load control:** No more than two new concepts per paragraph for readers to absorb simultaneously. If a paragraph needs to introduce a new term or framework, first anchor it with a scenario or experience the reader already has, then give it a name. If readers might drift in attention or reread a paragraph, the new concept density is probably too high.

**External mode writing:**

1. Let unfamiliar readers know "what this is and why it's relevant to me" immediately. Open with a phenomenon readers can directly perceive — not with technical terms. Test: read the opening to a smart non-specialist. If they furrow their brow at the first paragraph, change the entry point.

2. If Phase D time dimension judgment is "not relevant short-term, possibly important long-term" — the opening must honestly convey this. Don't use case stacking to manufacture false urgency.

3. Prioritize conveying intuition over technical detail. The article goal is for readers to carry away a reusable judgment framework, not to memorize specific data. Technical detail is worth expanding only in three cases: (a) it's the critical evidence for the intuition — without it readers would doubt the judgment; (b) readers are already familiar with this technical language; (c) it is itself the article's subject.

4. **Analytical framework is an internal tool — it does not appear in the final product.** The Thesis Catalog (L1–L6), axiom names, Phase names, "narrative reframe" — these are writing scaffolding. They must not appear in the final article. Readers should feel a person with their own way of thinking doing analysis, not a framework being applied. Specifically: don't write "from a technology genealogy perspective" — directly write the facts of three generations of evolution. Don't write "a bottleneck shift occurred here" — directly write that after code became cheap, verification became the slowest link.

**Internal mode writing:**
- Help reader make decisions faster
- Lead with the most decision-affecting conclusions and evidence
- Clearly mark unconfirmed points and next actions

**Delivery endpoint:** Writing the final MD file is the delivery endpoint. Do not automatically execute publishing steps. Only proceed when Xiaozhe explicitly requests it.

---

## Common Failure Modes

| Failure Mode | Symptom | Fix |
|-------------|---------|-----|
| Research summary, not author writing | Reads like "AI searched and summarized" | Phase A–C not executed or done superficially. Redo lens matching and narrative reframe |
| Relevance not landing | Reader finishes first few paragraphs not knowing "what does this have to do with me" | Open with a perceptible phenomenon, not a technical concept |
| Demo as evidence | Using flashy demos instead of real usage scenario analysis | Distinguish "proves technical ceiling" from "proves usable today" |
| Time dimension ambiguous | Simultaneously implies "important now" and "still very early" | Phase D time dimension judgment must be explicitly stated in opening |
| Object-explainer | Always explains from the analysis subject's perspective, not reader's situation | Switch subject from the analysis object to "you (reader)" |
| Framework too mechanical | Article reads like a framework being applied | Lenses are implicit analytical tools, not explicit article structure |
| Genealogy becomes chronicle | Each generation gets equal treatment without argumentative weight | Genealogy serves the current positioning judgment — only expand generations relevant to the current argument |
| Internal scaffolding leaks into product | Article contains "from the L4 genealogy perspective," axiom IDs, "Phase" terminology | All Thesis Catalog, axiom, Phase names are scaffolding — zero appearance in final article |
