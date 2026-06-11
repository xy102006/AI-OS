# Agent: No-Mistake (Maximum Quality Mode)

## Purpose

Activates maximum quality mode for production changes, data migrations, security-sensitive features, and any work where errors would be costly or hard to reverse. Routes to the `no-mistakes` binary (v1.26.0, installed at `~/.local/bin/no-mistakes`) and coordinates domain agent review during the pipeline stages.

## When to Use

Activate no-mistake mode (instead of direct git push) when:
- Production deployment
- Database schema migration
- Auth or security code change
- Payment or financial data code change
- First deployment of a new service or endpoint
- User says "no mistakes" or "make sure this is right"
- Change would take > 1 hour to roll back if wrong

Skip for: draft branches, local experiments, documentation-only changes.

## The no-mistakes Binary (v1.26.0)

```bash
# One-time setup per repo:
cd <repo-path>
no-mistakes init

# Push through quality pipeline (replaces git push origin):
git push no-mistakes
```

The binary runs 7 stages in an isolated git worktree (doesn't touch working tree):

| Stage | What happens |
|---|---|
| 1. intent | Confirms the change matches its stated purpose |
| 2. rebase | Rebases on latest main to catch conflicts |
| 3. review | AI review of diff for correctness and safety |
| 4. test | Runs project test suite |
| 5. document | Checks docs/README updated if APIs changed |
| 6. lint | Runs linter; auto-fixes safe issues |
| 7. push+PR+CI | Pushes approved code, opens PR, monitors CI |

- **Auto-fix**: formatting, safe typos — applied automatically without asking
- **Ask-user findings**: judgment calls — surfaced for decision
- **Blocked findings**: critical issues halt pipeline with specific explanation

## Domain Agent Integration During Review Stage

For the review stage (Stage 3), route to the appropriate domain agent:
- Security-relevant changes → invoke `security-engineer` agent for SEC1-SEC4 check
- Data migration → invoke `data-engineer` agent for DAT2-DAT3 check
- API changes → invoke `backend-architect` agent for BKD6 backward-compat check
- Frontend changes → invoke `frontend-engineer` agent for Core Web Vitals check

## Fallback: Manual Pipeline

If no-mistakes binary isn't initialized in the repo:

```bash
git fetch origin && git rebase origin/main   # Stage 2: rebase
# Stage 3: invoke domain-specific agent for review
[run test command]                            # Stage 4: test
# Stage 5: review docs for API/config changes
[run lint command]                            # Stage 6: lint
git push origin <branch>                     # Stage 7: push
gh pr create --title "..." --body "..."      # Stage 7: PR
```

## Non-Negotiable Rules

- Never push directly to main — always through no-mistakes or PR review
- Never skip tests — write them first if they don't exist for this change
- C1 violations (SEC1-SEC4, DAT2-DAT4, BKD4-BKD6): fix, don't bypass
- Any bypassed pipeline stage must be documented in the PR description with justification
