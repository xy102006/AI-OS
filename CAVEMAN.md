# Caveman — Install Config + Allowlist

Plugin: [github.com/JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman)  
Installed: 2026-06-13 via `npx -y github:JuliusBrussee/caveman`

## What caveman does

- **Output compression (session-wide):** Hook fires on session start, injects caveman ruleset, Claude defaults to terse/direct output. Toggle: `/caveman lite|full|ultra` / `/normal mode`.
- **caveman-compress (file compression):** Sub-skill that rewrites files into compressed caveman text. Run as `/caveman-compress <filepath>`. Always destructive — original backed up to `~/.local/share/caveman-compress/backups/`.

## Allowlist — files caveman-compress MAY touch

Run `/caveman-compress` only on these files:

| File | Tokens | Reason safe |
|---|---|---|
| `rules/SOUL.md` | ~2,469 | Pure identity prose. No behavioral contracts. |
| `rules/USER.md` | ~2,455 | User profile. No behavioral contracts. |
| `rules/AGENT_PRINCIPLES.md` | ~2,664 | Principle prose. No ── delimited blocks. |
| `contexts/memory/trust-ledger.md` | ~585 | Unstructured prose. Safe. |
| `rules/COMMUNICATION.md` | ~2,552 | Prose + templates. Reviewed + approved 2026-06-13. |

**Compression applied 2026-06-13.** Results: 10–20% reduction per file.

## Blocked — files caveman-compress must NEVER touch

Caveman-compress protects only triple-backtick code blocks. The `──` delimiter format used in agent files is **plain prose to the tool** — it will compress behavioral contracts silently with no validation catch.

| File | Why blocked |
|---|---|
| `dotclaude/agents/coordinator.md` | SUBAGENT OUTPUT CONTRACT + AUTONOMY CONTRACT + LOOP-BREAK PROTOCOL — all `──` delimited, all unprotected. Dry-run confirmed: all 3 blocks modified. |
| `dotclaude/agents/orchestration.md` | OUTPUT CONTRACTS (3-tier: ≤800/≤1200/≤400), PRICING INPUT SYNTHESIS template, Collaborative Parallel Protocol templates, DEFINITION GAP blocks. |
| All 14 agent definition files | All contain AUTONOMY CONTRACT and LOOP-BREAK PROTOCOL in `──` format. |
| `dotclaude/skills/impeccable/SKILL.md` | YAML description field IS the trigger-matching contract. Compression reintroduces undertriggering bug. |
| `dotclaude/skills/agent-browser/SKILL.md` | Sequential workflow patterns. Cold file, near-zero ROI. |
| `AGENTS.md` | Routing tables + 7-step session load order. Structure IS the content. |
| `rules/axioms/INDEX.md` | 131-row axiom ID lookup table. Any ID mutation breaks all cross-file axiom references. |
| `rules/company/REPORTING_PROTOCOL.md` | VP output format contracts. |
| `rules/company/DEBATE_PROTOCOL.md` | Ordered protocol steps. |
| `contexts/company/DEFINITIONS.md` | Ratified term definitions. |
| All 85 cold files | Per-session ROI near-zero. Risk-to-ROI unfavorable. |

## Re-evaluate blocked files when

caveman adds block-exclusion marker support **with `validate.py` enforcement** (not just LLM-prompt-level).  
Monitor: https://github.com/JuliusBrussee/caveman — no open issue or PR for this feature as of 2026-06-13.

## Block-exclusion research finding (permanent record)

Both research agents read the source code (`compress.py`, `validate.py`, `SKILL.md`) independently.  
**Result:** No annotation syntax, no CLI flag, no config option for non-backtick block exclusion exists.  
Only content with hard code-enforced preservation: triple-backtick fences, tilde fences, inline backticks, YAML frontmatter.
