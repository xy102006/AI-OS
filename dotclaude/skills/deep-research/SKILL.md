---
name: deep-research
description: "Deep research harness — fan-out web searches, fetch sources, adversarially verify claims, synthesize a cited report. When the user wants a deep, multi-source, fact-checked research report on any topic. BEFORE invoking, check if the question is specific enough to research directly — if underspecified (e.g., 'what car to buy' without budget/use-case/region), ask 2-3 clarifying questions to narrow scope. Then pass the refined question as args, weaving the answers in."
allowed-tools:
  - WebSearch
  - WebFetch
  - Bash(python3 *)
  - Bash(python *)
  - Write
  - Edit
  - Read
---

# deep-research

Multi-source research harness. Fan-out searches → adversarially verify → synthesize a visual, cited report.

## Before you start — three checks

**1. Hidden assumption check.** Before searching anything: what is the user really asking? What hidden assumptions does the question carry? Are those assumptions correct? State them explicitly. Example: "Why is X the best?" assumes X is the best — verify that first.

**2. Criteria check.** What does a *good* answer look like for this specific question? Define it before producing anything. Factual depth? Visual clarity? Actionable recommendation? Comparative table? Set the bar, then meet it.

**3. Scope check.** If the question is underspecified (no budget, no region, no time frame, no use case), ask 2–3 clarifying questions before searching. A narrow question gets a better answer than a broad one.

---

## Workflow

### Step 1 — Create scratchpad

```
Write scratchpad.md
```

Use it as a working document throughout: initial plan, search queries tried, dead ends, sources found, outline draft. Update it as you go. It is *not* the final report — it is your thinking space and progress log.

### Step 2 — Search first, think second

Never generate from memory for claims that may change over time. Search first, synthesize after. Rules:
- Fan out: run multiple independent search queries, not just one
- Cross-language: don't limit to the user's language — search in the most information-rich language available (English for global topics, Chinese for China-specific, etc.), then translate back
- Bias toward reading the actual content, not just search result summaries — use WebFetch on the most relevant pages
- Always record the source URL for every claim

### Step 3 — Create the report outline

Before filling in content, draft the section structure. A good outline prevents you from writing prose into a hole. Get the skeleton right, then add evidence.

### Step 4 — Fill in with evidence

Work section by section. For each section:
- Search for evidence specifically for that section
- Cite every non-obvious claim
- If something is uncertain because you haven't looked yet → look before writing "may" or "unclear"

### Step 5 — Multi-pass review

After the draft is complete:
1. Read each section: is anything uncertain or hedged ("may", "might", "unclear")?
2. For each uncertainty: is it because the information doesn't exist, or because you didn't search for it?
3. If the latter: search for it now. Fill the gap. Don't leave placeholders.

### Step 6 — Visual output

Make the report visual:
- Use tables for comparisons
- Use Python + matplotlib/pandas to generate charts where data supports it, save as `.png`, embed with `![](path/to/image.png)`
- Prefer embedded images over "see attached" or file paths in prose
- Structure with headers, callout boxes, summary tables

```python
import matplotlib.pyplot as plt
# For Chinese labels:
plt.rcParams['font.sans-serif'] = ['Arial Unicode MS', 'SimHei', 'Noto Sans CJK SC']
```

### Step 7 — Update, never recreate

When revising based on feedback:
- Update the existing report file with Edit or Write
- Never verbally narrate the changes ("I updated section 3 to...")
- Never create a second file with a new name
- The updated file IS the answer

---

## Source citation format

End the report with a Sources section. Every claim that isn't common knowledge needs a source. Include: title, URL, date accessed (if date-sensitive).

---

## Anti-patterns

| Wrong | Right |
|---|---|
| Generate from memory for factual claims | Search first |
| Only search in the user's language | Search in the best language for the topic |
| Leave "unclear" without trying to clarify | Search until it's clear or confirmed unknowable |
| Create new file when revising | Edit the existing file |
| Verbally narrate what you changed | Just make the change |
| Skip the scratchpad | Always create scratchpad.md first |
| Assume the question is well-formed | Check hidden assumptions before starting |
