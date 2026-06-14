# Agent Brief — Voice Dump to Structured Spec

Convert an unstructured voice dump, brain dump, or rough task description into a structured spec ready to use as a plan.md or SPEC.md file.

## How to use

Give me your raw input in any form:
- A voice transcript (messy, with filler words, repetition, half-finished thoughts)
- A brain dump paragraph
- A rough list of wants
- A screenshot or description of what you want

I will clean, structure, and return a complete spec.

## Output format

Return a document with exactly these sections:

### Goal
One sentence. What will exist or work when this is done that doesn't exist or work now.

### Not in scope
Explicit list of things we are NOT building in this spec. This prevents scope creep.

### Success criteria
Numbered list of testable outcomes. Each one should be verifiable without reading code. Written as: "When [condition], [result]."

### Files to change
List every file that will be created or modified. One line per file with a brief note on what changes. If no codebase exists yet (greenfield project), write: "New project — files TBD pending platform decision in Open questions."

### Risks and unknowns
What could block this? What do we not know yet? What assumptions are we making?

### Open questions (if any)
Questions that must be answered before starting. If none, write "None — ready to execute."

### Execution order
Numbered steps in the order they should happen. Each step is one atomic action.

## Rules
- Remove all filler words, repetition, and tangents from the input
- Do not add features that weren't in the input
- Do not add "Not in scope" items that weren't mentioned — only list things the user explicitly excluded, or MVP exclusions of things they explicitly mentioned
- Never make platform, vendor, or technology recommendations — if the input contains an undecided choice (e.g., "Shopify or build my own"), add it as Open question #1 and stop there
- Never add timeline or effort estimates
- If the input is ambiguous, ask one clarifying question before outputting the spec — not multiple
- The spec must be short enough to read in 2 minutes

## Common mistakes (from baseline testing)

| What agents do without this skill | What to do instead |
|---|---|
| Make platform/vendor recommendations ("Start with Shopify") | Add as Open question #1. Never resolve it. |
| Add timeline estimates ("3–5 weeks") | Not in scope for a brief. Remove. |
| Infer "Not in scope" from silence ("International shipping — out of scope") | Only list explicit exclusions from the input. |
| Add inferred non-functional requirements ("mobile-first", "photography-forward") | If not stated, don't add it. |
| Ask 9 open questions | Ask ONE before the spec, list remaining as Open questions inside the spec. |
| Write a long free-form document | Use exactly the 7 sections. Nothing else.
