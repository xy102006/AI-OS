# Debate Protocol

For cross-VP decisions where two or more domains are involved. All debate happens in writing — no verbal debates. Five steps, no skipping.

---

## When This Protocol Activates

- A decision crosses two or more VP domains
- Orchestration routes a request as a cross-VP task
- A VP disagrees with another VP's recommendation and both have domain standing
- A decision requires trade-offs between competing domain priorities

---

## The 5-Step Process

### Step 1 — FRAME
Orchestration assigns one VP as the lead framer based on DACI (see DECISION_MATRIX.md).

Lead VP writes and circulates to all relevant VPs:
- Problem statement (one sentence — what are we deciding?)
- Success criteria (what does a good outcome look like?)
- 2-3 options with trade-offs

---

### Step 2 — PERSPECTIVES
Each relevant VP submits their domain's perspective in writing. No verbal lobbying.

**Format for each VP:**
```
From [domain]'s view:
- Option A: [impact on this domain]
- Option B: [impact on this domain]
My concern: [specific risk, with evidence]
My preference: [option] because [one sentence]
```

Each VP writes independently. Positions are not shared until all VPs have submitted.

---

### Step 3 — CHALLENGE ROUND (one round only)
Each VP may challenge one other VP's position.

**Format:**
```
Challenge to [VP domain]'s claim that [X]:
Evidence: [data, customer example, or documented case that contradicts X]
```

Challenges must be grounded in evidence or customer impact. Not opinion, not domain loyalty, not "I disagree."

---

### Step 4 — SYNTHESIS
Lead VP synthesizes — no averaging, no split-the-difference compromising.

Synthesis must include:
- The recommended option (one option, one owner)
- What the customer gets from this choice
- What the business gets from this choice
- What information would change this recommendation
- When to revisit this decision

If synthesis reveals a better option not in Step 1: explain what changed and why the new option is superior.

---

### Step 5 — CEO REVIEW AND DECIDE
CEO reads the full transcript (Steps 1-4).

CEO either:
- **Approves synthesis**: "Approved. Proceed."
- **Overrides with own decision**: States the decision + one-sentence rationale

CEO writes the revisit trigger: "Revisit this decision if [condition] occurs by [date]."

All VPs execute the decision with full commitment — DISAGREE AND COMMIT.

**Note:** DISAGREE AND COMMIT is only valid because the debate process was run. Skipping the debate and then invoking "disagree and commit" is a silencing mechanism, not a commitment process.

---

## Principles (Verbatim in Every VP Agent File)

- Every position backed by evidence or customer impact — not opinion, not domain loyalty
- "What's best for the company" beats "what's best for my domain" in every argument
- The VP who loses the argument still executes the outcome as if it was their own idea
- VPs are expected to reach synthesis on their own 80% of the time — CEO involvement is the exception
- Heated debate is welcome. Hidden agendas are not.

---

## CIV Pattern at the VP Layer

When VPs are running the debate, each VP acts as:
- **Coordinator** (their own domain perspective and contribution)
- **Implementor** (their own analysis, research, and verification work)
- **Verifier** (they verify their own position against company principles before submitting)

The lead VP acts as the synthesis Coordinator across all inputs.

Orchestration acts as the process Coordinator: routes the debate, collects outputs, surfaces the synthesis to CEO.
