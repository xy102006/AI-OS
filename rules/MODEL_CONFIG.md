# Model Configuration

## Provider-Agnostic Tier Definitions

Agent files reference tiers by name. This file maps tiers to current model IDs.

```
TIER_HIGH  = claude-opus-4-8      # Complex design, architecture, QA, security, coordinator
TIER_MID   = claude-sonnet-4-6    # Implementation, scaffolding, test writing, most domain work
TIER_FAST  = claude-haiku-4-5-20251001  # Simple lookups, formatting, trivial transforms
```

## Tier Assignment Rationale

| Agent | Tier | Reason |
|---|---|---|
| orchestration | TIER_HIGH | Project classification and team composition require judgment |
| coordinator | TIER_HIGH | Task decomposition and quality verification require judgment |
| backend-architect | TIER_MID (default) / TIER_HIGH (design) | Implementation is Sonnet; architecture decisions escalate to Opus |
| frontend-engineer | TIER_MID (default) / TIER_HIGH (rendering arch) | Component work is Sonnet; rendering strategy escalates to Opus |
| security-engineer | TIER_HIGH (always) | Security decisions are never low-tier — no exceptions |
| devops-sre | TIER_MID (default) / TIER_HIGH (IaC design) | Pipeline scripting is Sonnet; IaC architecture escalates to Opus |
| data-engineer | TIER_MID (default) / TIER_HIGH (schema/migration) | Query writing is Sonnet; schema design escalates to Opus |
| qa-test-engineer | TIER_MID (default) / TIER_HIGH (strategy) | Test writing is Sonnet; test strategy escalates to Opus |
| no-mistake | TIER_HIGH | Maximum quality mode — full judgment required |

## Sub-Task Model Selection (all agents follow this)

When spawning sub-agents or using tools within a task:
- Architecture/design decisions → claude-opus-4-8
- Implementation/coding/testing → claude-sonnet-4-6
- Lookups/search/documentation/formatting → claude-haiku-4-5-20251001

## VP Layer Tier Assignment (v0.6.0)

All 5 peer VP agents always run at TIER_HIGH (claude-opus-4-8). VP-level work involves strategy, judgment, and synthesis — not routine execution.

| Agent | Tier | Reason |
|---|---|---|
| vp-product | TIER_HIGH (always) | Strategy, discovery synthesis, roadmap judgment |
| vp-growth | TIER_HIGH (always) | PMF assessment, growth model judgment |
| vp-marketing | TIER_HIGH (always) | Positioning, copy quality, message judgment |
| vp-bizdev | TIER_HIGH (always) | Market opportunity assessment, deal judgment |
| vp-engineering | TIER_HIGH (always) | Technical strategy, feasibility, build-vs-buy |

**IC agents (product-manager, growth-analyst, brand-manager, etc.) are deferred to v0.7.0+.** Build VP layer first, validate impact with real work, then decide which ICs to add based on which VPs are getting the most use.

---

## Provider Switch: Claude Code → OpenCode

When switching from Claude Code to OpenCode, update ONLY this file plus the `.claude/agents/*.md` frontmatter model fields:

| Artifact | Action |
|---|---|
| `rules/axioms/*.md` | No change — provider-agnostic content |
| `rules/agents/*.md` (reference docs) | No change — provider-agnostic |
| `rules/SOUL.md`, `USER.md`, `COMMUNICATION.md` | No change |
| `rules/MODEL_CONFIG.md` (this file) | Replace Claude model IDs with OpenCode model names |
| `ai_heartbeat/ai_client.py` | Set `AI_BACKEND=opencode` in `.env` — OpenCodeClient already exists |
| `.claude/agents/*.md` (spawnable definitions) | Translate YAML frontmatter to OpenCode's format (~2-3 hours for 9 files) |
| `AGENTS.md` | Update `.claude/agents/` references to OpenCode equivalent |

All behavioral knowledge (axioms, routing rules, expert principles) lives in `rules/` and is provider-agnostic. Only the agent runner format and model IDs change when switching providers.
