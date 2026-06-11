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
