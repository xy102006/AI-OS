# Skill Evaluation: no-mistakes

**Repo:** https://github.com/kunchenguid/no-mistakes  
**Version evaluated:** v1.26.0  
**Evaluation date:** 2026-06-11  
**Decision:** ADOPT  
**Installed at:** `~/.local/bin/no-mistakes`

---

## What It Does

`no-mistakes` is a standalone binary that acts as a git proxy remote with a 7-stage quality pipeline. Instead of `git push origin`, you push to `git push no-mistakes`. The binary runs the pipeline in an isolated git worktree and only forwards approved code upstream.

**7 stages:**

| Stage | Description |
|---|---|
| 1. intent | Validates the change matches its stated purpose |
| 2. rebase | Rebases on latest main, surfaces conflicts before push |
| 3. review | AI-powered code review of the diff |
| 4. test | Runs the project's test suite |
| 5. document | Checks docs/README are updated if APIs changed |
| 6. lint | Runs linter, auto-fixes safe issues |
| 7. push+PR+CI | Pushes approved code, opens PR, monitors CI |

**Auto-fix:** Applies safe fixes (formatting, typos) without asking.  
**Ask-user:** Surfaces judgment calls that need a human decision.  
**Blocked:** Halts pipeline for critical issues with specific explanation.

---

## Gap Analysis vs. AI OS Existing Skills

| Gap | Status before | Status after |
|---|---|---|
| Pre-push quality gate | None — direct git push | Covered by no-mistakes pipeline |
| Automated code review | Manual via /review | Covered by Stage 3 |
| Lint enforcement | Manual | Covered by Stage 6 |
| CI monitoring after push | Manual | Covered by Stage 7 |
| Document verification | Not enforced | Covered by Stage 5 |

---

## Decision Rationale

**ADOPT** because:
1. Fills a genuine gap — no existing skill covers pre-push quality verification
2. Agent-agnostic — works with any AI backend, not Claude-specific
3. Non-invasive — acts as a git remote, doesn't modify any project files
4. Self-contained binary — no Python deps, no server, no config files
5. Already installed (`~/.local/bin/no-mistakes v1.26.0`)

---

## Setup Per Repo

```bash
# Run once per project repo:
cd <project-path>
no-mistakes init

# Usage: replace git push origin with:
git push no-mistakes
```

---

## When to Invoke

Activate `no-mistakes` (via `~/.claude/agents/no-mistake.md`) when:
- Any production deployment
- Database schema migration
- Auth or security code change
- Payment or financial data
- User says "no mistakes" or "make sure this is right"
- Any change that would take > 1 hour to roll back

---

## Integration with Domain Agents

The `no-mistake` spawnable agent (`.claude/agents/no-mistake.md`) invokes domain agents during Stage 3 (review):
- Security-relevant changes → security-engineer reviews SEC1-SEC4
- Data migrations → data-engineer reviews DAT2-DAT3
- API changes → backend-architect reviews BKD6 backward-compat
- Frontend changes → frontend-engineer checks Core Web Vitals

---

## Limitations

- Requires git repository (not usable for non-git projects)
- `no-mistakes init` must be run per repo before use
- Stage 3 (review) quality depends on the AI backend's judgment
