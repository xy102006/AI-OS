# Decision Log

Permanent record of significant company-level decisions and their reasoning. Never garbage-collected. Agents read this before relitigating any past decision.

**Purpose:** Without a decision log, agents relitigate settled questions. With it, agents can read the reasoning and apply it without escalating.

---

## Format (4-field entry for every significant decision)

```
## [Decision title] — [date]

WHAT WAS DECIDED:
[One sentence. The specific choice made.]

ALTERNATIVES REJECTED AND WHY:
- [Option A]: rejected because [specific reason]
- [Option B]: rejected because [specific reason]

WHAT INFORMATION WOULD CHANGE THIS DECISION:
[If X happens, or if we learn Y, revisit this decision]

REVISIT DATE OR TRIGGER:
[Specific date, or: "Revisit if [condition] occurs"]
```

---

## Decision Log

*(Entries added here as decisions are made. Chronological order, newest at bottom.)*

## AI OS Architecture: Native Claude Code Agents — 2026-06-11

WHAT WAS DECIDED:
Use Claude Code's native `.claude/agents/*.md` subagent system exclusively. No external multi-agent frameworks.

ALTERNATIVES REJECTED AND WHY:
- LangGraph: adds framework complexity, not Claude Code-native, no direct integration
- AutoGen v0.4+: Python-only, no Claude Code integration
- CrewAI: OpenAI-centric wiring, not compatible with Claude Code subscription
- Claude Squad: AGPL license creates commercial risk; dependency on external OSS project

WHAT INFORMATION WOULD CHANGE THIS DECISION:
If Claude Code drops native subagent support, or if a framework emerges that is both Claude-native and adds capabilities not available in native agents.

REVISIT DATE OR TRIGGER:
Revisit if Claude Code native subagent system is deprecated or if external framework reaches feature parity with meaningful productivity advantage.

---

## ACOS: VP-Peer Architecture (5 peer VPs, CoS as orchestration) — 2026-06-11

WHAT WAS DECIDED:
5 peer VPs (product, growth, marketing, bizdev, engineering) plus orchestration as Chief of Staff. Engineering is a peer VP at the strategy table, not a subordinate execution layer. Coordinator + domain agents are vp-engineering's internal execution tools.

ALTERNATIVES REJECTED AND WHY:
- VP layer with IC subordinates built simultaneously: deferred to v0.7.0+ to validate VP layer first before scaling
- Engineering as subordinate executor: rejected because technical feasibility must be a peer input to product/business decisions, not a downstream constraint

WHAT INFORMATION WOULD CHANGE THIS DECISION:
If VP agents prove to have too much overlap with the IC tasks (generating IC-level output directly), the IC layer may stay deferred indefinitely. If VP agents are clearly insufficient for execution-level tasks, IC layer accelerates.

REVISIT DATE OR TRIGGER:
Revisit after 30 days of v0.6.0 VP agent usage — which VPs are being used most, and what tasks are falling through?

---

## CE + Pocock + GStack: Full Methodology Migration — 2026-06-14

WHAT WAS DECIDED:
Adopt CE + Pocock + GStack as a three-tier skill hierarchy for all engineering work, executed as a full methodology migration (Option B), requiring CEO approval + CHANGELOG + DECISION_LOG entries per AGENTS.md Safety block.

ALTERNATIVES REJECTED AND WHY:
- Option A (config edit): rejected — OS already partially mandated CE (AGENTS.md lines 304–305); treating further changes as "config" would bypass Safety block governance and skip critical validation gates identified by 4-reviewer Engineering Review Board
- In-house OS skills as primary: rejected — CE skills tested and proven in real projects; in-house skills have not been tested via real projects (user directive: use CE by default unless gaps)
- CE-only (no Pocock): rejected — CE has 5 documented gaps (domain language, issue tracking, unfamiliar code context, prototyping, specialist debugging); Pocock fills these with zero overlap confirmed by skills analysis
- Single-skill code review: rejected — opinion laundering risk; 3 independent reviews + separate synthesis coordinator required
- Full chain on all tasks: rejected — overhead kills small tasks; 3 complexity tiers required before execution

WHAT INFORMATION WOULD CHANGE THIS DECISION:
- 10-task parallel trial (Phase 9) shows CE loses on ≥2 of 4 metrics → CE becomes optional-default instead of mandatory
- ce-debug validation (Phase 10) fails ENG-001 enforcement → systematic-debugging returns as co-equal, not demoted
- Pocock skills introduce breaking changes in a future version → version pinning policy activates, upgrade treated as migration event

REVISIT DATE OR TRIGGER:
Revisit after Phase 9 (10-task trial) and Phase 10 (ce-debug validation) both complete. Both gates must pass before migration is considered fully landed.
