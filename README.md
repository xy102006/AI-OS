# AI OS

**The blank-slate problem:** Claude out of the box knows nothing about you. Every session you re-explain who you are, what you're building, and how you like to work. You manually invoke the right tool if you remember it exists. Nothing carries over. You get a capable assistant with amnesia and no accountability.

AI OS is a personal operating system built on top of Claude Code that eliminates all of that. It gives Claude a stable identity, automatic skill routing, cross-session memory, a compound engineering execution standard, and a growing knowledge flywheel — so every session starts from a known state and every completed task makes the next one faster.

---

## What's in the box

```
~/ai-os/
├── AGENTS.md                    # session-start protocol + 5 universal agent rules
├── CHANGELOG.md                 # version history
├── SKILLS.lock                  # skill manifest — CE + Pocock + GStack + custom
├── rules/
│   ├── SOUL.md                  # AI identity, behavioral baseline, session rituals
│   ├── USER.md                  # deep user profile (background, goals, blind spots)
│   ├── COMMUNICATION.md         # response style and format rules
│   ├── company/
│   │   └── TASK_TIERS.md        # 3 task tiers + failure taxonomy + model routing
│   ├── agents/
│   │   ├── coordinator.md       # CIV pattern + CE standard + review synthesis protocol
│   │   └── orchestration.md     # entry point, tier classification, team assembly
│   ├── skills/
│   │   └── ROUTING.md           # task→skill routing table + ROUTE-INV-01–11 invariants
│   └── axioms/                  # 131-axiom expert library (Hormozi, Fogg, Cialdini…)
├── dotclaude/
│   ├── commands/                # 5 TDD-verified personal slash-commands
│   ├── agents/                  # 14 domain agents (VP layer + engineering)
│   └── skills/                  # vendored skills (agent-browser, impeccable, skill-router…)
├── contexts/
│   ├── memory/                  # auto-memory, trust ledger, CHECKPOINT.md, OBSERVATIONS.md
│   ├── project_contexts/        # per-project state files
│   └── company/                 # DECISION_LOG.md — settled decisions agents cannot relitigate
└── periodic_jobs/
    ├── observer.py              # daily: captures new patterns from session transcripts
    └── reflector.py             # weekly: promotes recurring patterns → axiom files
```

`~/CLAUDE.md` is 6 lines. It loads `~/ai-os/AGENTS.md`. Everything else flows from there.

---

## Three-tier skill hierarchy

Every task routes through three skill layers in order. Each layer fills gaps the layer above doesn't cover.

```
Tier 1 — Compound Engineering (CE)         ← default spine for all work
  36 skills. Core loop: ce-strategy → ce-brainstorm → ce-plan → ce-work → ce-compound
  Philosophy: 80% plan, 20% execute. Every solution gets documented.

Tier 2 — Matt Pocock skills                ← fills CE gaps, zero overlap
  29 skills. Key fills:
    /grill-with-docs     → domain vocabulary before a new system task
    /tdd                 → TDD enforcer (fires before ce-work; requires ≥1 passing test)
    /zoom-out            → codebase map for unfamiliar code
    /prototype           → throwaway POC before committing to a solution
    /to-prd + /to-issues → issue tracking from a ce-plan output
    /improve-codebase-architecture → broad refactoring sweep
    /diagnose            → hard bug specialist when ce-debug is exhausted
    /review              → spec-alignment in multi-skill code review

Tier 3 — GStack (~40 skills)               ← fills remaining gaps
  Browser QA, security audit, ship/deploy, analytics, iOS QA, Lavish artifacts

Fallback — in-house OS custom commands     ← last resort only
  /agent-brief, /context-checkpoint, /ecomm-audit, /vendor-eval, /prompt-harden
```

---

## Task complexity tiers

Every implementation task is classified before any agent is dispatched. Tier determines which CE chain runs and which model handles planning.

| Tier | Signal | ce-plan model | CE chain |
|---|---|---|---|
| **T1 — Patch** | Single-file, bug fix, config | Sonnet (direct) | ce-plan → /tdd gate → ce-work → ce-simplify-code → ce-commit |
| **T2 — Feature** | Multi-file, new component, endpoint | **Opus** via coordinator | ce-brainstorm → ce-plan → ce-doc-review → /tdd gate → ce-work → multi-skill review → ce-commit-push-pr → ce-compound |
| **T3 — System** | Greenfield, cross-system, architecture | **Opus** via orchestration → coordinator | grill-with-docs → ce-strategy → ce-brainstorm → ce-plan → /to-prd → /to-issues → /tdd gate → ce-work → multi-skill review → ce-commit-push-pr → /land-and-deploy → ce-compound |

**Model rule:** Opus plans, Sonnet executes. `/ce-plan` invoked directly from a Sonnet session is Tier 1 only. For Tier 2 and Tier 3, the request routes through the `coordinator` agent (Opus), which calls ce-plan internally. `ce-work` and implementation are then delegated to Sonnet domain agents.

---

## How code gets reviewed

Every significant code change runs three reviewers independently in parallel — never a single-skill review.

```
ce-code-review   → CE lens: compound engineering principles, simplicity, documentation
/code-review     → GStack lens: correctness bugs, efficiency, reuse
/review (Pocock) → Spec-alignment lens: does implementation match original intent?

One reviewer is designated adversarial: finds what the others missed.
  → Its output goes directly to the user, bypassing synthesis.

Separate synthesis coordinator (not the implementation coordinator):
  → Section 1: ce-code-review verbatim
  → Section 2: /code-review verbatim
  → Section 3: /review verbatim
  → Section 4: synthesis — conflicts resolved by protocol
       Security findings (any reviewer) → non-negotiable block
       Correctness conflicts → most specific evidence wins
       Style conflicts → existing codebase patterns win
```

Security-touching changes (auth, PII, input handling, external APIs) require `/cso` (OWASP + STRIDE) to complete before synthesis.

---

## The knowledge flywheel

Every completed task feeds back into the OS. Nothing is discarded.

```
ce-work completes
    ↓
ce-compound  →  docs/solutions/<task>.md  (project-level: what was solved and how)
    ↓
observer.py (daily)  →  contexts/memory/OBSERVATIONS.md  (patterns across sessions)
    ↓
reflector.py (weekly)  →  rules/axioms/<domain>.md  (universal principles)
    ↓
next task loads axioms → better plan → better output
```

The OS gets measurably smarter each week without any manual curation step.

---

## The 5 always-on rules

Wired into every agent — main session, VP agents, coordinator, domain agents. No exceptions.

1. **ce-plan required for all new work** — ce-brainstorm defines WHAT; ce-plan defines HOW. No new work starts without ce-plan output. Superpowers `brainstorming` and `writing-plans` are secondary (only if ce-plan surfaces a gap).
2. **CLI first** — external service or API → CLI > MCP > raw web. Discovery: printing-press-library → printingpress.dev → /printing-press skill → MCP last resort.
3. **Multi-skill code review** — 3 reviewers parallel, separate synthesis coordinator, one adversarial reviewer direct to user.
4. **Plan review skills only after a plan exists** — /plan-ceo-review, /autoplan, etc. are review tools, not creation tools.
5. **Task tier classification before dispatch** — no agent is dispatched without a tier. Tier determines CE chain and model assignment.

---

## Model assignment

| Role | Model | Reason |
|---|---|---|
| orchestration (Chief of Staff) | claude-opus-4-8 | Project classification, team assembly, synthesis |
| coordinator | claude-opus-4-8 | Task decomposition, ce-plan (Tier 2+), review synthesis |
| vp-engineering, vp-product, vp-growth, vp-marketing, vp-bizdev | claude-opus-4-8 | Strategy-level decisions; peer to CEO |
| security-engineer | claude-opus-4-8 | Security decisions are never low-tier |
| no-mistake | claude-opus-4-8 | Pre-push quality pipeline |
| backend-architect, frontend-engineer, qa-test-engineer, data-engineer, devops-sre | claude-sonnet-4-6 | Implementation and coding |
| Lookups / formatting | claude-haiku-4-5 | Cheapest tier for retrieval-only work |

---

## Before / after

**Before AI OS** — a well-crafted prompt written by someone who knows what they're doing:

> You are an experienced product manager with deep expertise in e-commerce UX and conversion optimization. I am building an online store and need a structured product spec for my checkout flow. My store targets US customers purchasing premium consumer goods. I am non-technical, so please avoid implementation jargon and focus on the customer experience. Use this exact output format: Goal (one sentence), Not in scope (explicit exclusions only), Success criteria (numbered, testable, in "When [condition], [result]" form), Risks and unknowns, Open questions, and Execution order (numbered atomic steps). Keep the spec short enough to read in 2 minutes. Do not add timeline estimates. Do not infer features I didn't mention. Do not recommend platforms or vendors — if there's an undecided choice, add it as Open question #1. Focus on the MVP checkout experience only.

**After AI OS:**

> Write a spec for my checkout flow.

Same output. No prompt engineering required. The OS knows the output format, the constraints, the user's context, and which skill to invoke. A vague prompt delivers what a fully-engineered one used to.

---

## Stack

| Layer | What | Skills |
|---|---|---|
| Core | Claude Code CLI | — |
| Compound Engineering (spine) | EveryInc/compound-engineering-plugin | 36 CE skills (`ce-strategy`, `ce-plan`, `ce-work`, `ce-compound`, …) |
| Gap filler | mattpocock/skills | 29 skills (`/tdd`, `/zoom-out`, `/grill-with-docs`, `/prototype`, `/diagnose`, …) |
| Remaining gaps | GStack v1.58+ | ~40 skills (browser QA, ship, deploy, iOS, security audit, …) |
| Routing | hussi9/skill-router | 3-question triage (BROKEN / BUILD / OPERATE), 95.2% accuracy |
| Custom commands | in-house (TDD-verified) | `/agent-brief`, `/context-checkpoint`, `/ecomm-audit`, `/vendor-eval`, `/prompt-harden` |
| Agents | Claude Code native `.claude/agents/` | 14 agents: 5 VPs + orchestration + coordinator + 6 domain agents + no-mistake |
| Memory | supermemory MCP + gbrain MCP | Episodic (supermemory) + code-indexed (gbrain) cross-session memory |
| Automation | observer.py + reflector.py | Daily observation capture → weekly axiom promotion |

---

## Install

```bash
# 1. Clone the repo
git clone git@github.com:xy102006/AI-OS.git ~/ai-os
bash ~/ai-os/install.sh          # copies dotclaude/ → ~/.claude/

# 2. Install managed skill packages
npm install -g gstack            # ~40 GStack skills
npx skills add EveryInc/compound-engineering-plugin -g  # 36 CE skills
npx skills add mattpocock/skills -g                      # 29 Pocock skills

# 3. Wire the loader
# Add to ~/CLAUDE.md:
# Read and follow ~/ai-os/AGENTS.md immediately.
```

See `SKILLS.lock` for exact versions and upgrade policy. Skill upgrades are planned migration events — never run with `-y` automatically.

---

## Pending validation (Phases 9–11)

The CE methodology is live. Two validation gates must pass before it becomes mandatory:

- **Phase 9:** 10-task parallel trial — CE chain vs. prior OS. CE must win ≥3 of 4 metrics (completion rate, token cost, correctness, correction rate). Starts automatically with next real implementation task.
- **Phase 10:** ce-debug ENG-001 validation on 3 real bugs. Must require causal evidence before proposing a fix on all 3 runs.
- **Phase 11:** systematic-debugging demotion (conditional on Phase 10 pass).

---

**v1.1.1** — 2026-06-14
