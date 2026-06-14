# CHANGELOG

## v1.1.0 — 2026-06-14

### CE + Pocock + GStack — Full Methodology Migration

**CEO approval:** Granted 2026-06-14. Decision: Option B — full methodology migration. See DECISION_LOG.md.

**Phase 1 — Installed: mattpocock/skills (29 skills)**
- grill-with-docs, tdd, zoom-out, prototype, to-prd, to-issues, improve-codebase-architecture, diagnose, ubiquitous-language, triage, grill-me, handoff, teach, write-a-skill, and 15 additional skills
- All 29 installed globally via `npx skills add mattpocock/skills -g -y`, symlinked to Claude Code

**Phase 2 — Three-tier skill hierarchy established**
- CE (default/spine): ce-strategy → ce-brainstorm → ce-plan → ce-work → ce-compound
- Pocock (gap filler): domain language, issue tracking, unfamiliar code, prototyping, specialist debugging
- GStack (remaining gaps): browser QA, security audit, ship/deploy, analytics
- In-house OS skills: fallback only

**Phase 2 — Task complexity tiering introduced (rules/company/TASK_TIERS.md)**
- Tier 1 (Patch): single-file change — minimal CE chain
- Tier 2 (Feature): multi-file change — standard CE chain
- Tier 3 (System): cross-system — full CE chain

**Phase 2 — Failure taxonomy defined (rules/company/TASK_TIERS.md)**
- Hard stop: skill errors out → halt, surface to user
- Soft degradation: low-confidence output → pause for review gate
- Silent drift: plausible but wrong → output validation gates at key chain transitions

**Phase 3 — coordinator.md updated**
- IMPLEMENTOR phase: CE execution standard per tier; full context-passing contract
- /tdd → ce-work gate: ≥1 passing test required before ce-work executes
- Context compression: mandatory after ce-plan and after ce-work
- Review synthesis: separate coordinator instance; 4-section report; conflict resolution protocol; /cso gate for security-touching changes

**Phase 4 — orchestration.md updated**
- Context phase (Tier 3 only): ce-strategy + grill-with-docs before dispatch
- CE implementation standard in all dispatch instructions
- Tier signal passed to domain agents on dispatch

**Phase 5 — ROUTING.md rewritten**
- Fixed 8 stale rows (bug routing, architecture, QA, frontend design, deployment)
- Added 5 new Pocock rows (zoom-out, prototype, ubiquitous-language, diagnose, improve-codebase-architecture)
- Added tier routing signals to all rows
- Added ROUTE-INV-01 through ROUTE-INV-10 behavioral invariants
- NOTE: systematic-debugging NOT yet demoted — conditional on ce-debug ENG-001 validation (Phase 10)

**Phase 6 — CLAUDE.md + SOUL.md + AGENTS.md updated**
- CLAUDE.md: Pocock skills section added; superpowers test-driven-development demoted ⚠ SECONDARY
- SOUL.md: ce-compound added to session-end ritual before session note
- AGENTS.md: Tier 5 universal rule — task complexity classification before dispatch

**Phase 7 — SKILLS.lock updated**
- mattpocock/skills entry added with install metadata and version pinning note

**Pending validation gates (Phases 9–11 — require real project work)**
- Phase 9: 10-task parallel trial (CE vs current OS) — CE must win ≥3/4 metrics before mandatory
- Phase 10: ce-debug ENG-001 validation on 3 real bugs
- Phase 11: systematic-debugging demotion (conditional on Phase 10 pass)

---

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
