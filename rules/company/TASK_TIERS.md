# Task Complexity Tiers + Failure Taxonomy

Used by: coordinator.md, orchestration.md, ROUTING.md
Effective: 2026-06-14 (v1.1.0)

Every task must be classified before any agent is dispatched. Tier classification is not optional — it determines which CE chain subset runs and prevents overhead on small tasks and under-engineering on large ones.

---

## Task Complexity Tiers

### Tier 1 — Patch
**Signal:** Single-file change, bug fix, config update, dependency bump, small copy change.
**Model for ce-plan:** Active session model (Sonnet acceptable — patch plans are straightforward).

**CE chain:**
```
ce-plan [Sonnet ok] → /tdd gate (≥1 passing test) → ce-work → ce-simplify-code → ce-commit
```

Skip: ce-strategy, grill-with-docs, ce-brainstorm, ce-doc-review, /to-prd, /to-issues, multi-skill review, /land-and-deploy.

**Classification cues:** "fix the bug", "update the config", "change one file", "rename", "add missing import".

---

### Tier 2 — Feature
**Signal:** New component, new API endpoint, UI change, multi-file change, new integration.
**Model for ce-plan:** Opus — route through the `coordinator` agent. Do NOT invoke `/ce-plan` directly from a Sonnet session. The coordinator runs claude-opus-4-8 and invokes ce-plan internally.

**CE chain:**
```
[coordinator (Opus)] ce-brainstorm → ce-plan → ce-doc-review → /tdd gate → ce-work
  → ce-simplify-code → [ce-debug if failures] → multi-skill review → ce-commit-push-pr → ce-compound
```

Skip: ce-strategy, grill-with-docs (unless code is unfamiliar — then /zoom-out first), /to-prd, /to-issues, /land-and-deploy.

**Classification cues:** "add a feature", "build a component", "new endpoint", "integrate X", "implement Y".

---

### Tier 3 — System
**Signal:** New product, cross-system architectural change, multi-team scope, greenfield project, foundational infrastructure.
**Model for ce-plan:** Opus — route through `orchestration` → `coordinator`. Never invoke `/ce-plan` directly. Orchestration (Opus) runs ce-strategy first; coordinator (Opus) runs ce-plan.

**CE chain:**
```
[orchestration (Opus)] grill-with-docs → ce-strategy →
[coordinator (Opus)] ce-brainstorm → ce-plan → ce-doc-review → /to-prd → /to-issues
  → /tdd gate → ce-work → ce-simplify-code → [ce-debug if failures]
  → multi-skill review → ce-commit-push-pr → /land-and-deploy → ce-compound
```

**Classification cues:** "new product", "redesign the architecture", "cross-system", "greenfield", "foundational".

---

## Tier Classification Protocol

When in doubt, classify DOWN (simpler tier). Upgrading mid-task is allowed when scope expands. Downgrading mid-task requires coordinator approval.

| Question | If yes → |
|---|---|
| Does this touch more than 3 files across more than 1 domain? | Tier 2 or 3 |
| Does this change a public API contract or database schema? | Tier 2 or 3 |
| Does this require coordination with another agent team or VP? | Tier 3 |
| Is this greenfield or a new product? | Tier 3 |
| Single file, no schema change, no API change? | Tier 1 |

---

## Failure Taxonomy

Three failure tiers for skill chain execution. Every output validation gate checks for all three.

### Hard Stop
**Definition:** The skill errors out, returns a non-zero exit code, or produces no output.

**Response:**
1. Do not proceed to the next skill in the chain.
2. Surface the error to the user with: which skill failed, what error, what input it received.
3. Invoke ce-debug to diagnose the failure before retrying.

### Soft Degradation
**Definition:** The skill completes but signals low confidence, produces an incomplete output, or explicitly flags unresolved questions.

**Response:**
1. Do not silently continue to the next skill.
2. Surface the uncertainty: which output is low-confidence, what is unresolved.
3. Pause for human review OR route to the appropriate specialist (e.g., if ce-plan flags architectural uncertainty → vp-engineering review).
4. Only continue after the uncertainty is resolved or explicitly accepted.

### Silent Drift
**Definition:** The skill completes and outputs look correct, but contain errors or misalignments that are undetectable from surface inspection alone.

**Response (prevention — these gates must exist):**

| Transition | Gate |
|---|---|
| /tdd → ce-work | Assert ≥1 passing test before ce-work starts |
| ce-plan → ce-work | Assert plan contains: goal, sub-tasks, output contract, invariants |
| ce-work → ce-code-review | Compress context; reload from disk artifacts, not accumulated chain |
| ce-code-review → ce-commit | All three reviewers must produce non-empty output; synthesis section must resolve all security findings |

**If a gate fails:** treat as Soft Degradation (not Hard Stop) — surface and pause, do not abort entirely unless it's a security finding or test failure.

---

## Context Budget by Tier

These are estimates. The key is: context accumulates. Do not let it drift silently.

| Tier | Estimated token accumulation by ce-code-review | Compression required? |
|---|---|---|
| Tier 1 | < 20k | No |
| Tier 2 | 30–60k | Yes — compress after ce-plan |
| Tier 3 | 60–100k+ | Yes — compress after ce-plan AND after ce-work |

Compression method: write summary artifact to docs/solutions/ or session scratch file. Load summary slice at next skill, not full chain.
