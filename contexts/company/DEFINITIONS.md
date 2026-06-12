# Company Definitions — Living Glossary

This file is the single source of truth for cross-VP terminology. When two VPs produce outputs that use the same term with different implied scope, orchestration triggers the Joint Definition Protocol to add the term here.

Every VP reads this file before tasks that involve cross-VP scope boundaries.

---

## How to Use This File

**If a term you need is defined here:** operate from the definition below. Do NOT develop your own interpretation.

**If a term you need is NOT defined here and your interpretation could conflict with another VP:**
1. Surface the gap in your output:
   `DEFINITION GAP: "[term]" is undefined. My interpretation for this task: [X]. Recommend Joint Definition Protocol for this term.`
2. Proceed with your stated interpretation — do NOT block on the gap.
3. Orchestration triggers the Joint Definition Protocol asynchronously (does not block the current task).

---

## Joint Definition Protocol

**Triggered by:** orchestration detecting that two VP outputs use the same term with materially different implied scope, OR any VP surfacing a DEFINITION GAP.

**Process:**
1. Orchestration identifies the conflicting term and the VPs involved.
2. Orchestration spawns the relevant VPs with the task: "Define '[term]' for company use. Research: (a) how comparable companies in this space use this term, (b) what the most useful operational distinction is for our specific business model, (c) what specific behaviors each interpretation implies. Propose a definition with: term, operational scope, in-scope examples, out-of-scope examples."
3. VPs research independently and propose. Orchestration synthesizes into one proposed definition and surfaces to CEO with rationale.
4. CEO ratifies or adjusts. Ratified definition added to this file.
5. Both VP files do NOT need updating — they read from this file.

**Result:** One company-wide definition that both VPs operate from. No per-agent hardcoding of scope rules.

---

## Definitions

*No terms ratified yet. First definitions will be added after the Joint Definition Protocol runs.*

### Template (copy for new entries)

```
### [Term]

**Ratified:** [date]
**Triggered by:** [which VP conflict or gap surfaced this]

**Definition:** [precise operational definition]

**In scope:** [specific examples that fall inside this definition]
**Out of scope:** [specific examples that fall outside this definition — common edge cases]

**Operational implications by VP:**
- vp-growth: [how this definition affects vp-growth's C1 rules and outputs]
- vp-marketing: [how this definition affects vp-marketing's sub-skills and gates]
- [other VPs as relevant]
```
