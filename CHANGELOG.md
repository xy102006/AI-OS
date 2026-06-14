# CHANGELOG

## v1.0.0 — 2026-06-13

### Skill routing + TDD-verified custom skills

**Skill router installed (hussi9/skill-router)**
- Universal 3-question routing engine: BROKEN → FIX, BUILD → build/research/create, OPERATE → manage/audit/close
- 95.2% routing accuracy vs blind skill recall
- Iron Rule: no Edit/Write/Task executes until announced skill is invoked
- `SKILL.personal.md` created with 6 named chains: agent-brief, ecomm-audit, vendor-eval, prompt-harden, research-live (last30days), research-deep (deep-research)
- Design cluster split rule: feature work → frontend-design; craft redesign → impeccable; HTML artifact → design-html; exploration → design-shotgun
- Retired /context-save and /context-restore — replaced by /context-checkpoint

**5 custom commands — TDD-verified**
- `/agent-brief` — converts voice/brain dumps to structured SPEC.md. RED-GREEN-REFACTOR complete. 6 loopholes found and closed (platform recommendations, timeline estimates, inferred exclusions, etc.)
- `/context-checkpoint` — saves session state to CHECKPOINT.md in 6 terse sections. 5 loopholes closed (resume prompts, narrative prose, section renames, etc.)
- `/ecomm-audit` — 7-dimension conversion readiness audit with numeric scores + SHIP-READY/NEEDS WORK/BLOCKED verdict. 6 loopholes closed (categorical substitutes, missing quick wins distinction, etc.). Phase 2 gate: 7.0+ overall, no dimension below 6
- `/vendor-eval` — 6-dimension build/buy/integrate scoring. DRAFT (baseline test pending first real use)
- `/prompt-harden` — 5-persona adversarial stress test for agent prompts. DRAFT (baseline test pending first real use)

**Marketplace plugins enabled**
- `feature-dev@claude-plugins-official` — 7-phase gated feature development (Discovery → Summary)
- `frontend-design@claude-plugins-official` — single-pass creative UI design with committed aesthetic

**Archived**
- `agent-verifier` — orphaned Python virtualenv skill with zero connection to Phase 2 work; moved to `dotclaude/skills/_archive/`

**Infrastructure**
- `sync.sh` extended to sync `commands/` → `dotclaude/commands/`
- `SKILLS.lock` updated: agent-verifier archived, skill-router + 5 custom commands registered
- GitHub Issue #21 filed: Gap 3 activation ritual (BJ Fogg Tiny Habits, first /agent-brief trigger)

---

## v0.9.4 — 2026-06-13
Register printing-press-library discovery skill (255 CLI catalog, managed via npx skills).

## v0.9.3 — 2026-06-13
Register last30days skill (mvanhorn/last30days-skill v3.3.2) — live social signal research.

## v0.9.2 — 2026-06-13
Migrate PM behavioral guardrails from pm-os-config into USER.md.

## v0.9.1 — 2026-06-13
Absorb deep_research_agent methodology into vendored deep-research skill.

## v0.9.0 — 2026-06-12
Document agent-browser hidden capabilities; sync memory.

## v0.8.0 — 2026-06-12
Apply caveman-compress to 5 hot prose files; add CAVEMAN.md allowlist.

## v0.7.0 — 2026-06-12
Add dotclaude/ versioning, install.sh, sync.sh, SKILLS.lock.

## v0.6.x — 2026-06-12
VP layer, ACOS, 131-axiom library, VP structural disagreement protocol, skill routing (impeccable, agent-browser).

## v0.5.0 — 2026-06-11
Multi-agent framework + 80-axiom library.

## v0.4.0 — 2026-06-11
Rewrite ai_heartbeat to use Claude Code CLI backend.

## v0.3.0 — 2026-06-10
Phase 2.5: context-infra integration, memory consolidation.

## v0.2.0 — 2026-06-10
Axiom library: 22 enriched axioms across 8 domains.

## v0.1.0 — 2026-06-10

### Initial build

- Created `~/ai-os/` directory structure
- Initialized git repository
- Cloned base files from grapeot/context-infrastructure: observer.py, reflector.py, periodic_jobs/, tools/semantic_search/, docs/
- Wrote `rules/SOUL.md` — AI identity, behavioral baseline, operating principles, trust model
- Wrote `rules/USER.md` — Xiaozhe's full profile, background, working style, active tracks, expert sources
- Wrote `rules/COMMUNICATION.md` — CARE format, output defaults, behavioral guardrails, hard communication rules
- Replaced `~/CLAUDE.md` with thin 6-line loader pointing to `~/ai-os/rules/`
- Created `contexts/memory/trust-ledger.md` — all domains initialized at L1
- Created `contexts/memory/OBSERVATIONS.md` — empty, ready for observer.py
- Created `contexts/project_contexts/space-shooter.md` — migrated from memory
- Created `rules/axioms/INDEX.md` — empty, ready for Phase 2
- Created `.env.example` with required environment variables

### Source
Session: 2026-06-10 generative-ai-os-initial-build [setup L1]
