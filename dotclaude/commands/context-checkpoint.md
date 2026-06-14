# Context Checkpoint — Save Session State

Save the current session state so the next session can restore context instantly without re-explanation.

## What to capture

Create or update a file called `CHECKPOINT.md` in the current working directory with the following sections:

### 1. Current task
What we are building or fixing right now. One paragraph. Include the specific goal, not the background.

### 2. Files in flight
List every file that was created, modified, or read in this session with a one-line note on what changed and why.

### 3. Decisions made
Every non-obvious decision made this session: what we chose, what we rejected, and the reason. Do not list obvious or default choices.

### 4. Blockers and open questions
Any unresolved issue, decision deferred, or question that must be answered to continue. One bullet per item.

### 5. Next action
The single most important thing to do when resuming. Be specific enough that a new session can start it without asking.

### 6. Context for next session
Any context that would be lost without explicit capture: error messages seen, URLs visited, credentials used (placeholder only — never hardcode secrets), tool versions that matter.

## How to restore

At the start of the next session, say: "Read CHECKPOINT.md and resume where we left off."

## Format

Write CHECKPOINT.md in plain markdown. No prose — bullets and short sentences only. Optimized for fast scanning, not reading.

Use exactly the 6 section headings listed above. Do not add extra sections, resume prompts, meta-commentary, or formatting explanations. The file is a state dump, not a document.

## Common mistakes (from baseline testing)

| What agents do without this skill | What to do instead |
|---|---|
| Add a "ready-to-paste resume prompt" at the end | Not in spec. Omit entirely. The How to restore line is for the human, not the file. |
| Write narrative prose summarizing the session | Terse bullets only. One fact per bullet. No paragraphs. |
| Skip or rename sections | Use exactly the 6 headings. No additions, deletions, or renames. |
| Capture credentials or API keys verbatim | Placeholders only. Never hardcode secrets. |
| Describe what the checkpoint captures | Write the actual state, not meta-commentary about it. |
