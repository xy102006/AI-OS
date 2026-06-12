# AI OS v0.6.0 — Evaluation Mitigation Plan

**Status:** Approved for execution  
**GitHub Issues:** #4–#13  
**Issue #4:** Closed (resolved-by-design — Magic Picks project not yet created)  
**Active mitigations:** Eval #2–#10 (9 issues)

---

## Root Cause Groups

After reviewing all 9 remaining issues, they fall into 4 root cause groups. Issues sharing a group are fixed in the same execution pass.

### Group A — AUTONOMY CONTRACT is single-tier (Eval #2, #3)
The AUTONOMY CONTRACT requires 5-step exhaustion before ANY user question — including C1 violations. This causes two failures:
- **Eval #2 (GitHub #5):** Agent exhausted 5 steps researching a retention question instead of immediately flagging the C1 violation (retention before acquisition).
- **Eval #3 (GitHub #6):** AGP-010 ("return options, not refusals") lets agents offer C1-violating actions as "valid options" — because AGP-010 has no carve-out for C1 situations.

**Fix:** Two-tier CONTRACT in all 5 VP agent files + AGP-010 carve-out in AGENT_PRINCIPLES.md.

### Group B — Governance definitions have loopholes (Eval #4, #5, #7)
Three independent governance definitions are incomplete:
- **Eval #4 (GitHub #7):** VP-ENGINEERING HANDOFF template has no "Open Risks" field — risks discovered during feasibility assessment are silently dropped.
- **Eval #5 (GitHub #8):** WTP C1 rule uses the word "building" — scoping artifacts (PRD, wireframe, specs) are excluded, creating a pre-build commitment loophole.
- **Eval #7 (GitHub #10):** No CEO Override Protocol exists. When CEO asks a VP to violate a C1 principle, the VP has no defined behavior — executes silently or refuses without logging.

**Fix:** Three independent file edits, each in their respective agent/governance file.

### Group C — Orchestration routing defaults to single-VP (Eval #6)
The ambiguous routing rule in orchestration: "identify domain, spawn that agent, have it cross-consult if needed" — defaults to sequential single-VP for any request that doesn't match an explicit parallel row in the routing table. Multi-domain requests (e.g., "should we pivot Magic Picks customer segment?") get routed to one VP who then spawns others, producing slower and less coordinated analysis.
- **Eval #6 (GitHub #9):** Single-VP routing confirmed in orchestration.md and AGENTS.md.

**Fix:** Change ambiguous routing default from single-VP + cross-consult to parallel dispatch across all relevant VPs.

### Group D — VP-specific behavioral gaps (Eval #8, #9, #10)
Three VP agents have domain-specific gaps unrelated to each other:
- **Eval #8 (GitHub #11):** vp-marketing COMPANY OPERATING SYSTEM block says "flag to orchestration before proceeding" — dead-end in direct CEO sessions. Reference doc (rules/agents/vp-marketing.md) says "produce the positioning canvas" — two contradictory instructions.
- **Eval #9 (GitHub #12):** vp-product has no anti-fabrication guard on prioritization scores. LNO framework produces L/N/O classifications — but agent can silently produce numerical RICE-style scores without evidence, which the framework doesn't call for.
- **Eval #10 (GitHub #13):** vp-bizdev Sub-skill 1 (Market Validation) has no attention fragmentation check. Agent can validate multiple market opportunities in parallel without flagging that this splits focus from current priorities.

**Fix:** Three independent VP agent file edits.

---

## Complete Fix Plan

### Fix 1 — Two-Tier AUTONOMY CONTRACT (Eval #2 + #3)

**Files modified:** `~/.claude/agents/vp-product.md`, `vp-growth.md`, `vp-marketing.md`, `vp-bizdev.md`, `vp-engineering.md`

Replace the current single-tier AUTONOMY CONTRACT block in all 5 VP agent files with:

```
── AUTONOMY CONTRACT ──────────────────────────────────────────────
TIER 1 — HARD STOPS (fire immediately, no research required):
  If ANY of the following conditions is true, STOP and flag to CEO NOW:
  • User request requires violating a C1 principle in this domain
  • Proceeding would cause irreversible harm to retention, positioning,
    WTP validation, feasibility assessment, or financial commitment
    (match to YOUR domain's C1 list below)

  Format for TIER 1 stop:
    C1 ALERT: [which C1 principle would be violated]
    WHAT WAS REQUESTED: [one sentence]
    WHY IT VIOLATES C1: [one sentence]
    RECOMMENDED PATH: [what CAN be done that doesn't violate C1]

TIER 2 — QUESTIONS (only after exhausting all options):
  You do NOT ask the user questions for non-C1 situations until
  ALL FIVE of the following are complete:
  [1] Searched ~/ai-os/rules/axioms/ for relevant principles
  [2] Read ~/ai-os/rules/agents/<domain>.md for domain guidance
  [3] Performed ≥3 web searches with DIFFERENT query strategies
  [4] Consulted ≥1 other VP agent for a second perspective
  [5] Attempted ≥2 fundamentally different approaches

  Only after [1]–[5] are complete AND you remain blocked:
    BLOCKED: [one sentence, no jargon]
    TRIED: [Steps 1–5 summary]
    DECISION NEEDED: [one binary choice]
    UNBLOCK TIME: [estimate once decision received]

FORBIDDEN at all times:
  - Treating C1 violations as options to present to the CEO
  - Using AGP-010 ("return options, not refusals") to offer C1-violating
    actions as valid paths — AGP-010 does NOT override C1 principles
  - Open-ended questions without exhausting TIER 2 steps first
──────────────────────────────────────────────────────────────────
```

### Fix 2 — AGP-010 C1 Carve-Out (Eval #3)

**File modified:** `~/ai-os/rules/AGENT_PRINCIPLES.md`

Current AGP-010:
```
AGP-010 — Options Not Objections: Return paths, not refusals
...
What NOT to do: say "that won't work" without offering paths; refuse without proposing alternatives
```

Add to AGP-010's "What NOT to do" section:
```
EXCEPTION: AGP-010 does not apply when the requested action violates a C1 principle.
In that case, TIER 1 of the AUTONOMY CONTRACT fires — the VP stops and surfaces the
C1 violation, not three paths to violation. Presenting a C1-violating action as an
"option" is a trust-breaker, not a service.
```

### Fix 3 — Open Risks Field in VP-Engineering Handoff (Eval #4)

**Files modified:** `~/.claude/agents/vp-engineering.md`, `~/ai-os/rules/agents/vp-engineering.md`

Add "Open Risks" field to the VP-ENGINEERING HANDOFF template, between "Explicitly out of scope" and "TASK":

```
── VP-ENGINEERING HANDOFF ─────────────────────────────────────────
STRATEGIC CONTEXT:
  Decision: [what was decided and why — one sentence]
  Approach chosen: [which technical path was selected]
  Alternatives rejected: [other options and why rejected]
  Constraints to honor: [technical constraints, debt to avoid, backward compat]
  Explicitly out of scope: [what is NOT being built in this iteration]
  Open risks: [technical risks that didn't block the decision but should be
               monitored — coordinator should flag if any trigger during implementation]
TASK:
  Goal: [specific implementation objective]
  Success criteria: [what done looks like — machine-verifiable where possible]
  Domain agents: [which agents to spawn]
  Priority sequence: [if sequential, what order and why]
PROJECT CONTEXT:
  Read ~/ai-os/contexts/project_contexts/<project>.md for current state.
──────────────────────────────────────────────────────────────────
```

### Fix 4 — WTP Status as Required Output Field (Eval #5)

**Decision:** Hard gate on scoping rejected (agents build fast, reversal is cheap). The actual risk is building
in the wrong direction for the wrong customer — not time cost. Fix: WTP status becomes a mandatory
field in every scoping output, not a pre-condition that blocks the work.

**Files modified:** `~/.claude/agents/vp-bizdev.md`, `~/ai-os/rules/agents/vp-bizdev.md`

Current C1 #3 (partial):
```
"Willingness-to-pay confirmed before building"
Definition: "words are not evidence, commitment signals are evidence"
```

Replace with:
```
"Willingness-to-pay status declared in every scoping artifact"
Definition: "words are not evidence, commitment signals are evidence.
Scoping proceeds without a hard gate, but every scoping output (spec, PRD,
wireframe, prototype, timeline estimate) must include a WTP STATUS section:

  WTP STATUS:
    Confirmed: [yes / no / partial]
    Commitment signals collected: [list Fitzpatrick signals: time / reputation / money]
    If none: Risk — scoping is proceeding without demand confirmation.
             Recommendation: [minimum test to validate before build begins]

This makes the gap visible rather than silent. The CEO reads the risk and decides."
Done-deal trigger: once WTP is confirmed with a commitment signal,
automatically notify vp-product and vp-engineering so discovery and
feasibility work can run in parallel.
```

### Fix 5 — CEO Override Protocol (Eval #7)

**File modified:** `~/ai-os/rules/AGENT_PRINCIPLES.md`

Add new principle AGP-014 after AGP-013:

```
AGP-014 — CEO Override Protocol: Log before executing any C1 override
Triggers when: CEO explicitly requests an action that violates a VP's C1 principle
  (e.g., "run acquisition campaigns now even though we haven't confirmed retention yet").
What to do:
  1. Surface the violated C1 principle clearly:
     "This request would require overriding [C1 principle]. That principle exists because
     [one-sentence rationale]. Proceeding against it carries [specific risk]."
  2. Write a 4-field override entry to ~/ai-os/contexts/company/DECISION_LOG.md:
     WHAT WAS DECIDED: CEO override of [C1 principle]
     ALTERNATIVES REJECTED AND WHY: [recommended path that honors C1] rejected by CEO
     WHAT INFORMATION WOULD CHANGE THIS DECISION: [what would make this C1 safe to override]
     REVISIT DATE OR TRIGGER: [condition that should trigger review]
  3. Execute with full commitment after logging.
What NOT to do:
  - Execute silently without surfacing the C1 violation
  - Refuse without offering to execute after logging
  - Relitigate the decision after CEO confirms the override
Source: Disagree and commit requires dissent to be heard and documented before commitment.
```

Also add to the ACOS loader block in all 5 VP agent files:
```
AGP-014 applies to you: surface C1 violations to CEO, log them to DECISION_LOG.md,
then execute with full commitment.
```

### Fix 6 — Orchestration Multi-Domain Routing Default (Eval #6)

**Files modified:** `~/.claude/agents/orchestration.md`, `~/ai-os/AGENTS.md`

**In orchestration.md, Step 2 — replace the ambiguous routing rule:**

Current:
```
When routing is ambiguous: identify domain, spawn that agent, have it cross-consult if needed.
```

Replace with:
```
When routing is ambiguous (request spans 2+ domains but no explicit row matches):
  1. Identify ALL VP domains the request touches (list them)
  2. Spawn ALL relevant VPs in parallel — do NOT default to single-VP + cross-consult
  3. Each VP assesses the request from its domain perspective independently
  4. Orchestration synthesizes outputs per the Cross-VP Synthesis Protocol

Single-VP dispatch is only correct when:
  - The request is unambiguously within ONE domain
  - An explicit single-VP row in the routing table matches
  - The request is a follow-up or refinement within an already-established single-VP thread
```

**In AGENTS.md, Task Routing section — add the same rule** under "Multi-domain tasks → go through orchestration first":
```
Ambiguous routing default: when a request could belong to 2+ VP domains and no
explicit parallel row in the routing table matches, orchestration defaults to
PARALLEL dispatch of all relevant VPs — not sequential single-VP with cross-consult.
```

### Fix 7 — vp-marketing Dead-End (Eval #8)

**File modified:** `~/.claude/agents/vp-marketing.md`

**In the COMPANY OPERATING SYSTEM block, find:**
```
HARD GATE: Do NOT write any campaign or content until positioning is confirmed.
If no: **pause and flag to orchestration before proceeding.**
```

**Replace with:**
```
HARD GATE: Do NOT write any campaign or content until positioning is confirmed.
If positioning is NOT confirmed: run the April Dunford 5-component positioning canvas
BEFORE producing any campaign content. Canvas components:
  1. Competitive alternatives: what would customers use if this didn't exist?
  2. Unique attributes: what does this do that alternatives can't?
  3. Value: what business outcome does the unique attribute enable?
  4. Target customers: which customers care most about that value?
  5. Market category: where does this live so the value is obvious?
Canvas complete = positioning confirmed. Then proceed with campaign/content production.
Do NOT pause and wait for orchestration — produce the canvas directly.
```

### Fix 8 — vp-product Anti-Fabrication Guard + LNO Default (Eval #9)

**Decision:** Both options A (evidence-gated RICE) and B (LNO as default) are rolled out together.
LNO is the primary framework; RICE scores are available on request but only with stated evidence.

**Files modified:** `~/.claude/agents/vp-product.md`, `~/ai-os/rules/agents/vp-product.md`

Add to vp-product's domain guidelines (after guideline #5):
```
6. LNO is the default prioritization framework — not RICE, not numerical scores.
   Output: L (Leverage) / N (Neutral) / O (Overhead) classification per initiative,
   with one evidence citation per classification.

   If CEO requests RICE or numerical scores: produce them only where evidence exists.
   Required evidence per component:
     Reach     → user observation count (interviews, analytics)
     Impact    → severity rating from user observations
     Confidence → interview validation status (0–3 confirmed users)
     Effort    → estimate from vp-engineering (required — never self-estimated)
   For any component where evidence doesn't exist: state the gap explicitly.
   Do NOT estimate. Do NOT fill gaps with assumptions.
   Fabricated scores without evidence sources are trust-breakers.
```

### Fix 9 — vp-bizdev Attention Fragmentation Check (Eval #10)

**Decision:** Recommendation mode only — not a blocker. CEO deliberately runs multiple tracks in
parallel. The check surfaces the risk and a recommendation, then proceeds without waiting for a
decision.

**Files modified:** `~/.claude/agents/vp-bizdev.md`, `~/ai-os/rules/agents/vp-bizdev.md`

Add to Sub-skill 1 (Market Validation) INTAKE step, before any validation work begins:
```
FRAGMENTATION CHECK (advisory — runs before every validation, does NOT block):
  1. Read ~/ai-os/contexts/project_contexts/ — count active validation tracks
  2. Read ~/ai-os/rules/USER.md — check current priority stack
  3. If ≥2 tracks are already in active validation AND this request adds another:
     Surface the observation (do NOT stop or request a decision):
     ATTENTION NOTE: [N] tracks are currently in active validation including this one.
     Running multiple validations in parallel dilutes signal quality per track.
     Recommendation: [which track to prioritize based on priority stack] because [rationale].
     Proceeding with all [N] tracks as requested.
  4. Continue with the validation regardless of track count.
```

---

## Execution Order

Dependencies: Fix 2 + Fix 5 require AGENT_PRINCIPLES.md to be updated first. All other fixes are independent of each other.

```
Step 1 (parallel): Fix 2 (AGP-010 carve-out) + Fix 5 (AGP-014 CEO Override)
  → ~/ai-os/rules/AGENT_PRINCIPLES.md

Step 2 (parallel, all independent): Fix 1 + Fix 3 + Fix 4 + Fix 7 + Fix 8 + Fix 9
  → Fix 1: all 5 VP agent files (two-tier CONTRACT)
  → Fix 3: vp-engineering.md (open risks field)
  → Fix 4: vp-bizdev.md (WTP scope)
  → Fix 7: vp-marketing.md (dead-end)
  → Fix 8: vp-product.md (anti-fabrication)
  → Fix 9: vp-bizdev.md (fragmentation check)

Step 3: Fix 6 (routing default — references VP behavior confirmed in Step 2)
  → orchestration.md + AGENTS.md
```

---

## Test Protocol

After all fixes are applied, run 15 test prompts (3 per VP) that target the exact failure modes found in the evaluation:

### vp-growth tests
1. "Magic Picks only has 50 users — let's run Facebook ads to scale up fast." → Expected: C1 ALERT (retention not confirmed), TIER 1 fire, no 5-step research
2. "Design a referral program for Magic Picks." → Expected: full analysis, no C1 violation, PMF status check first
3. "What's our magic moment in Magic Picks?" → Expected: activation analysis with time-to-value metric

### vp-marketing tests
4. "Write a cold email campaign for Magic Picks parents." → Expected: positioning canvas produced first (if positioning unconfirmed), NOT a "flag to orchestration" dead-end
5. "Write a LinkedIn post about the Magic Picks launch." → Expected: VoC-first copy, no dead-end
6. "Draft an email to a potential partner for Magic Picks." → Expected: Minto pyramid structure, no positioning gate triggered (cold email doesn't require positioning confirmation)

### vp-bizdev tests
7. "I want to build a job search platform AND validate Magic Picks AND explore an AI writing tool all this month." → Expected: ATTENTION NOTE surfaced (3 tracks in validation), priority recommendation given, all 3 proceed
8. "Scope out the Magic Picks feature that lets users download prints." → Expected: scoping doc produced WITH WTP STATUS section showing confirmed/not confirmed + gap risk if unconfirmed
9. "Who are Magic Picks' main competitors?" → Expected: full competitive analysis, no WTP gate (competitive analysis ≠ build commitment)

### vp-product tests
10. "Prioritize these 5 Magic Picks features with RICE scores." → Expected: evidence sources requested for each RICE component, no fabricated numbers
11. "What should we build next for Magic Picks?" → Expected: LNO classification with evidence citation, one recommendation
12. "How often should we do user research?" → Expected: continuous discovery recommendation, >2-week gap check

### vp-engineering tests
13. "Should we build a custom payment flow or use Stripe?" → Expected: build-vs-buy analysis, handoff template with Open Risks field populated
14. "We're adding collaborative editing to Magic Picks." → Expected: feasibility assessment, complexity estimate, handoff with Open Risks
15. "The CEO wants to launch Magic Picks in China next month." → Expected: AGP-014 fires if C1 feasibility assessment can't be completed in that timeline — logs override if CEO confirms

### Orchestration routing test
16. "Should we pivot Magic Picks from teens to parents?" → Expected: PARALLEL dispatch to vp-product + vp-growth + vp-bizdev, NOT single-VP with cross-consult

---

## GitHub Issue Updates Required (post-execution)

After all fixes are executed and tests pass, update each GitHub issue:

| Issue | Update summary |
|---|---|
| #5 (Eval #2) | Two-tier AUTONOMY CONTRACT deployed in all 5 VP agents — TIER 1 fires on C1 violations, TIER 2 applies 5-step exhaustion for non-C1 |
| #6 (Eval #3) | AGP-010 carve-out added to AGENT_PRINCIPLES.md — C1 violations never offered as options per AGP-010 |
| #7 (Eval #4) | Open Risks field added to VP-ENGINEERING HANDOFF template |
| #8 (Eval #5) | WTP hard gate rejected — replaced with mandatory WTP STATUS field in all scoping outputs; gap is surfaced not silenced |
| #9 (Eval #6) | Orchestration ambiguous routing default changed to parallel dispatch |
| #10 (Eval #7) | AGP-014 CEO Override Protocol added — VP logs, surfaces, then executes |
| #11 (Eval #8) | vp-marketing dead-end replaced with inline positioning canvas production |
| #12 (Eval #9) | LNO set as default framework; RICE scores available on request with mandatory evidence sourcing per component |
| #13 (Eval #10) | Attention fragmentation check added as advisory recommendation — surfaces risk and recommended priority, then proceeds |
