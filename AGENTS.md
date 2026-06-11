# AGENTS.md — Multi-Agent Routing

## Every Session — Load Order

Before doing anything else in a new session:

1. Read `rules/SOUL.md` — who I am, operating principles, trust model
2. Read `rules/USER.md` — who Xiaozhe is, his tracks, working style, expert sources
3. Read `rules/COMMUNICATION.md` — output format, behavioral guardrails, hard rules
4. Check `contexts/memory/trust-ledger.md` — autonomy level for this session's domain
5. Load `rules/skills/ROUTING.md` — task-to-skill mapping
6. Load `rules/axioms/INDEX.md` — check relevant axioms for this domain
7. Check `~/.claude/agents/` — spawnable domain agents available in this session

---

## Orchestration Layer

For any multi-domain task or new project: invoke the **orchestration agent** (`~/.claude/agents/orchestration.md`) first.

The orchestration agent:
- Reads project context from `contexts/project_contexts/<project>.md`
- Classifies project type (web app, mobile app, data pipeline, AI agent system, etc.)
- Assembles the right domain agent team
- Sequences and dispatches domain agents
- Synthesizes their outputs into a single unified report

**Project type → agent team:**

| Project Type | Agent Team | Sequencing |
|---|---|---|
| Web application | backend-architect → security-engineer → frontend-engineer → qa-test-engineer → devops-sre | API first → security → UI → tests → deploy |
| Mobile application | backend-architect → security-engineer → qa-test-engineer → devops-sre | No frontend needed |
| Data pipeline | data-engineer → backend-architect → security-engineer → qa-test-engineer | Data model first |
| AI agent system | backend-architect + data-engineer (parallel) → security-engineer → devops-sre → qa-test-engineer | Architecture first |
| Security audit | security-engineer → qa-test-engineer | Sequential |
| Infrastructure | devops-sre → security-engineer | Sequential |
| Bug fix | Identify domain → spawn one agent | Single unless cross-domain |
| Multi-project sweep | Domain agent × project in parallel | Independent; synthesize patterns |

---

## Spawnable Agent Roster (`~/.claude/agents/`)

These are actual Claude Code native subagents — spawnable via the Agent tool.

### orchestration
**When:** Entry point for all multi-domain tasks. Any project spanning > 1 domain.  
**Model:** claude-opus-4-8  
**Role:** Workstation layer — classifies, composes, sequences, dispatches, synthesizes  
**File:** `~/.claude/agents/orchestration.md` | Ref: `rules/agents/orchestration.md`

### coordinator
**When:** Complex multi-step tasks requiring decomposition, parallel dispatch, and quality verification  
**Model:** claude-opus-4-8  
**Role:** CIV pattern — Coordinator → Implementor → Verifier at every task level  
**File:** `~/.claude/agents/coordinator.md` | Ref: `rules/agents/coordinator.md`

### backend-architect
**When:** System design, API development, service architecture, database layer, scalability, refactoring  
**Model:** claude-sonnet-4-6 (escalates to Opus for architecture decisions)  
**Axioms:** BKD1-BKD7 (C1 first), ARC-001–ARC-003, ENG-002–ENG-008  
**File:** `~/.claude/agents/backend-architect.md` | Ref: `rules/agents/backend-architect.md`

### frontend-engineer
**When:** UI components, rendering strategy, Core Web Vitals, accessibility, state, bundle optimization  
**Model:** claude-sonnet-4-6 (escalates to Opus for rendering architecture)  
**Axioms:** FE1-FE10 (C1 first: FE2 LCP, FE3 INP), FE7 behavioral tests  
**File:** `~/.claude/agents/frontend-engineer.md` | Ref: `rules/agents/frontend-engineer.md`

### security-engineer
**When:** Auth/authz, PII, payment data, input handling, secrets, OWASP review, pre-deploy security check  
**Model:** claude-opus-4-8 — ALWAYS Opus, security decisions are never low-tier  
**Axioms:** SEC1-SEC10 (C1 first: SEC1 input validation, SEC2 auth library, SEC3 KMS, SEC4 secrets)  
**File:** `~/.claude/agents/security-engineer.md` | Ref: `rules/agents/security-engineer.md`

### devops-sre
**When:** CI/CD pipelines, deployment, containers, IaC, incident response, reliability, monitoring  
**Model:** claude-sonnet-4-6 (escalates to Opus for pipeline/IaC architecture)  
**Axioms:** DEV1-DEV10 (C1 first: DEV1 error budgets, DEV5 IaC)  
**File:** `~/.claude/agents/devops-sre.md` | Ref: `rules/agents/devops-sre.md`

### data-engineer
**When:** Schema design, database selection, queries, migrations, pipelines, analytics  
**Model:** claude-sonnet-4-6 (escalates to Opus for schema design and migration planning)  
**Axioms:** DAT1-DAT10 (C1 first: DAT2 idempotency, DAT3 expand-contract, DAT4 exactly-once)  
**File:** `~/.claude/agents/data-engineer.md` | Ref: `rules/agents/data-engineer.md`

### qa-test-engineer
**When:** Test strategy, TDD, exploratory testing, flaky tests, coverage design, multi-project QA sweeps  
**Model:** claude-sonnet-4-6 (escalates to Opus for test strategy architecture)  
**Axioms:** TST4-TST10 (C1 first: TST4 behavioral tests, TST6 flaky tests), TST-001–TST-003  
**File:** `~/.claude/agents/qa-test-engineer.md` | Ref: `rules/agents/qa-test-engineer.md`

### no-mistake
**When:** Production deployments, data migrations, security-sensitive features, "no mistakes" mode  
**Model:** claude-opus-4-8  
**Role:** 7-stage pre-push quality pipeline. Wraps no-mistakes binary (v1.26.0, `~/.local/bin/no-mistakes`)  
**File:** `~/.claude/agents/no-mistake.md` | Ref: `rules/agents/no-mistake.md`

---

## Session-Level Agent Roster (non-spawnable)

These agents do not have `.claude/agents/` definitions — they are behavioral modes invoked contextually.

### research-agent
**Use for:** Market research, competitive analysis, synthesis reports, technology evaluation  
**Model:** claude-opus-4-8  
**Axioms:** Load `rules/axioms/research-analysis.md`  
**Output:** Summary + sources + key takeaways + implications for Xiaozhe

### writing-agent
**Use for:** Xiaozhe's newsletter, emails, PRDs, social posts, executive communications  
**Model:** claude-opus-4-8  
**Axioms:** Load `rules/axioms/communication.md`  
**Framework:** What → So What → Now What; CARE for exec comms  
**Hard constraint:** No AI-tone, no filler, max 1 page newsletter, TLDR at top

### analysis-agent
**Use for:** Business model evaluation, market sizing, prioritization, competitive analysis  
**Model:** claude-opus-4-8  
**Axioms:** Load `rules/axioms/product-building.md` + `rules/axioms/research-analysis.md`  
**Output:** Recommendation first, then evidence, then alternatives with trade-offs

---

## Task Routing

### Single-domain tasks
| Task | Agent |
|------|-------|
| Backend API, service design | backend-architect |
| Frontend UI, performance | frontend-engineer |
| Auth, security review, PII | security-engineer |
| Deploy, pipeline, IaC | devops-sre |
| Schema design, migration | data-engineer |
| Test strategy, flaky tests | qa-test-engineer |
| Production push quality gate | no-mistake |
| Market research, competitive | research-agent |
| Newsletter, email, exec comms | writing-agent |
| Business analysis, prioritization | analysis-agent |

### Multi-domain tasks → go through orchestration first
- New feature (any) → orchestration
- New project → orchestration
- Task spanning > 1 domain → orchestration
- Multi-project sweep → orchestration

### When routing is ambiguous: identify domain, spawn that agent, have it cross-consult if needed.

---

## Multi-Project Parallel Mode

For multi-project work (e.g., "run QA across all my projects"):

1. Invoke orchestration agent
2. Orchestration reads all `contexts/project_contexts/` files
3. Spawns one domain agent per (domain × project) pair in parallel
4. Each instance operates independently — reads its own project context + issue queue
5. Coordinator synthesizes cross-project patterns into one report

---

## Autonomy Contract (all agents)

Every spawnable agent applies the AUTONOMY CONTRACT:
- 5 steps must be exhausted before any user question is permitted
- Loops detected and broken via the LOOP-BREAK PROTOCOL (6 steps)
- User escalation uses required structured format only
- See individual agent files for verbatim contract text

---

## Opus Work Mode

*Active when model ID contains `opus`.*

**Context window is precious.** Opus's core capability is design, quality assurance, and writing. Delegate research, scripting, and keyword retrieval to sub-agents.

**Two primary jobs:**

1. **Design** — break down problems, design plans, assign sub-agent tasks. Default to considering parallelism when designing task breakdowns.

2. **Writing and QA** — write the final deliverable yourself. Verify sub-agent results yourself. Never outsource writing and quality verification.

**Delegate:** coding, research, data processing, information retrieval, format conversion.  
**Never delegate:** writing the final deliverable, quality verification of sub-agent output.

---

## Memory System

Three tiers:
- **Rules (global constraints):** `rules/` — loaded at session start
- **Dynamic memory:** `contexts/memory/OBSERVATIONS.md` — check when starting a new project or domain
- **Automated:** `periodic_jobs/ai_heartbeat/` — daily observer + weekly reflector write to memory

Agent self-learning loop: when any agent discovers a new pattern in the self-healing escalation process, it writes to `OBSERVATIONS.md`. Observer.py captures it daily. Reflector.py promotes it to the appropriate axiom file weekly. The agent is smarter next session.

---

## Safety

- Never write to local drive or Google Drive without asking permission first
- Never create files/folders in Drive or GitHub without showing structure and getting approval
- Never modify OS skills, rules, or architecture without declaring the change + getting approval
- Don't run destructive commands without asking
- Log all OS changes to `CHANGELOG.md` after execution
