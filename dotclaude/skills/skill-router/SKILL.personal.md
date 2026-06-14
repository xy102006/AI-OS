---
name: skill-router-personal
description: Personal routing overrides for xyang — custom signals and named chains. Wins over the core table (CSS cascade model).
---

# Personal Routing Overrides — xyang AI-OS

These rules are checked BEFORE the core routing table. First match wins (case-insensitive substring).

---

## Named Chains

chains:

  - name: agent-brief
    when: "brief|spec|voice dump|brain dump|rough idea|vague task|new task|what should i build|i want to|i need to build|convert this to a spec|turn this into"
    chain: agent-brief
    model: sonnet
    note: Fires on any unstructured or vague input. Output is SPEC.md.

  - name: ecomm-audit
    when: "audit the store|review the store|ecomm audit|conversion rate|checkout flow|product page score|store ready|phase 2 gate|ecommerce score"
    chain: ecomm-audit
    model: sonnet
    note: Fires on any e-commerce store quality check. Phase 2 gate threshold 7.0+ overall.

  - name: vendor-eval
    when: "build vs buy|vendor eval|should i use|which platform|tool evaluation|evaluate this tool|supplier|compare tools|buy or build|integrate or build"
    chain: vendor-eval
    model: sonnet
    note: Fires on any build/buy/integrate decision. Returns weighted score + go/no-go.

  - name: prompt-harden
    when: "harden|stress test prompt|adversarial test|before deploying agent|agent prompt ready|prompt safe|test the prompt"
    chain: prompt-harden
    model: sonnet
    note: Fires before any agent system prompt goes to production. Returns READY/NEEDS REVISION/BLOCKED.

  - name: research-live
    when: "what are people saying|last 30 days|social sentiment|trending|what does reddit say|what does twitter say|what does the market say|live signal|recent buzz|community opinion"
    chain: last30days
    model: sonnet
    note: Fires for live social research. Runs Python engine — not a web search.

  - name: research-deep
    when: "research|deep research|deep dive|fact check|multi-source|what is the best|compare options|industry analysis|comprehensive report|cited report"
    chain: deep-research
    model: sonnet
    note: Fires for structured multi-source research with adversarial verification.

---

## Custom Routing Signals

These signals override or extend the core routing table rows.

### BUILD PATH additions

| Signal | Skill | Note |
|--------|-------|------|
| e-commerce feature / store page | `agent-brief → feature-dev` | Always brief first — no coding background means vague inputs are the norm |
| product research / market research | `last30days → agent-brief` | Live signal first, then brief the findings into a spec |
| supplier / tool decision | `vendor-eval` | Any build/buy/integrate decision routes here before any implementation |

### OPERATE PATH additions

| Signal | Skill | Note |
|--------|-------|------|
| store quality check / launch check | `ecomm-audit` | Phase 2 gate: 7.0+ overall, no dimension below 6 |
| agent ready to ship | `prompt-harden → verification-before-completion` | Always harden before deploying any agent system prompt |
| session ending / context pressure | `context-checkpoint` | End of every session — writes CHECKPOINT.md |

---

## Design Cluster Split Rule

When a task involves frontend design, resolve ambiguity with this cascade:

1. **Feature work** (building a page/component as part of a feature) → `frontend-design`
2. **High-craft redesign** (explicit request to polish, redesign, make it beautiful) → `impeccable`
3. **HTML artifact / visual** (Lavish page, report, explainer) → `gstack:/design-html`
4. **Exploring multiple design options** → `gstack:/design-shotgun`

Never use both `frontend-design` and `impeccable` on the same task. Pick one aesthetic philosophy per project.

---

## Retired Commands (do not route here)

- `/context-save` (GStack) → RETIRED. Use `/context-checkpoint` instead.
- `/context-restore` (GStack) → RETIRED. Read CHECKPOINT.md directly.

---

## User Profile Context

- No coding background — always prefer gated skills (feature-dev, brainstorming) over direct implementation
- Phase 2 goal: e-commerce store by Aug 8 → /agent-brief and /ecomm-audit are critical path
- LSSBB background — thinks in process flows, not skill catalogs. BROKEN/BUILD/OPERATE maps to DMAIC.
- Always brief first when input is vague (which is the default for voice-driven work)
