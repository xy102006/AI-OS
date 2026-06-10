# AI Programming Mindset

## Metadata

- **Type:** Best Practice
- **Use when:** AI-assisted programming, non-technical builder working with AI agents
- **Adapted from:** grapeot/context-infrastructure (translated + adapted for Xiaozhe's context as a non-technical solo builder)

---

## The "70% Problem": Diagnosis and Fix

### What it is

The common AI programming experience where AI gets 70% done but the last 30% is endless problems. Root cause: **the self-iteration feedback loop is broken.**

1. **AI can't perceive whether output meets expectations** — no "eyes" to see the result
2. **Success standards are too vague** — no clear definition of "good," so AI doesn't know which direction to iterate

### Fix

**1. Open perception channels for AI:**
- Let AI see execution results (screenshots, logs, test output)
- Provide visual feedback when UI is involved
- Return complete output after executing commands — don't summarize

**2. Establish clear success criteria:**
- Define "what good looks like" — not just "it runs"
- Quantitative metrics beat subjective descriptions
- Provide reference examples or expected output format

---

## Reasoning Models vs. Agentic Workflows

These are complementary, not substitutes.

**Reasoning Model:** Strong at deep analysis, complex reasoning, planning. Stateless — its "reflection" cannot perceive external world changes. When thinking ends, the world has already changed.

**Agentic Workflow:** Strong at coordinating execution, tool calls, state management.

**Recommended architecture:** Hybrid — Reasoning model for deep analysis and planning; Agentic workflow for coordinated execution and state management; external orchestration for overall process control.

---

## What to Keep vs. What to Delegate

As AI capability grows, be explicit about what stays human and what gets delegated.

**Can delegate:**
- Information collection, format cleanup
- Repetitive coding, document generation
- Exploratory prototypes

**Must keep human:**
- Forming your own opinion
- Defining the problem and success criteria
- Value judgments on critical decisions
- Final quality review of all output

---

## "Intuition" Over "Procedure" — When the Threshold Flips

For complex semantic tasks, LLM "black-box intuition" may be more robust and efficient than explicit logic code.

When a task involves:
- Complex semantic understanding
- Multi-factor trade-offs
- Judgment calls with blurry boundaries

LLM end-to-end processing may outperform explicit rules. This is a paradigm shift from "procedural thinking" to "intuitive thinking" — recognize when you've crossed this threshold and stop writing rules.

---

## Filesystem as Natural State Machine

Core design principle for local Agent mode:
- Filesystem is the most reliable state persistence layer
- State change = file operation — naturally auditable and reversible
- Avoids the complexity of "in-memory state + manual persistence"

---

## AI Programming Core Decisions

**1. Define success criteria before writing code**
- Build tests as the feedback loop
- "What is good" — not just "does it run"
- Tests are navigation signals for AI

**2. Let agents handle their own corner cases**
- Don't prescribe every step — let AI decide the implementation path
- Focus on whether output meets expectations, not whether the process was "correct"
- Result determinism beats process determinism

**3. Divide and conquer when context saturates**
- Break into sub-agents with single responsibilities
- Each handles one clear piece
- Aggregate at the end rather than stuffing everything into one context

**4. Prompts are self-bootstrapping**
- Let AI iterate and improve its own prompts
- Don't define every step — define the goal
- AI is leverage: 2-minute prompt unlocks 45 minutes of AI work

---

## Common Pitfalls

**Productivity trap:** Optimizing micro-token costs at the expense of developer focus and flow state = premature optimization. Don't break your thinking to save tokens.

**Context decay:** Periodically consolidate methodology. Avoid losing hard-won understanding between sessions. Write session notes — this is what `contexts/session_notes/` is for.

**Over-scripting agents:** The more detailed the procedural instructions, the less the agent can adapt. Provide goals and context; let agents figure out the path.
