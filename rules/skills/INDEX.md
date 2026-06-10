# Skills Index

Master directory of all available skills. See ROUTING.md for task-to-skill mapping.

## Built-in Skills (Claude Code)

| Skill | Trigger | Purpose |
|-------|---------|---------|
| update-config | Configuring harness, permissions, env vars, hooks | OS configuration |
| verify | Running the app to verify a change works | QA |
| code-review | Reviewing diffs for correctness bugs | Review |
| loop | Recurring tasks on an interval | Automation |
| claude-api | Building/optimizing Claude API apps | Development |
| run | Launching the project app | Development |
| security-review | Security review of pending changes | Review |

## Superpowers Skills

| Skill | Trigger | Purpose |
|-------|---------|---------|
| brainstorming | Before creative work / building features | Design |
| writing-plans | Multi-step tasks before touching code | Planning |
| executing-plans | Run implementation with review checkpoints | Execution |
| test-driven-development | Before implementation code | Quality |
| systematic-debugging | Bugs, test failures, unexpected behavior | Debugging |
| dispatching-parallel-agents | 2+ independent tasks in parallel | Orchestration |
| requesting-code-review | Completing major features | Review |
| verification-before-completion | Before claiming work is done | Quality |

## GStack Skills (Selected)

| Skill | Trigger | Purpose |
|-------|---------|---------|
| /review | Pre-landing PR review | Review |
| /investigate | Systematic root-cause debugging | Debugging |
| /qa | Real browser bug finding + fixing | Quality |
| /ship | Tests, review, push, open PR | Shipping |
| /health | Code quality dashboard | Analysis |
| /cso | OWASP Top 10 + STRIDE security audit | Security |

## Agent Types

| Agent | Use For |
|-------|---------|
| claude-code-guide | Claude Code questions, API usage, SDK help |
| Explore | Fast file/symbol/codebase search |
| Plan | Designing implementation strategy |
| general-purpose | Anything that doesn't need specialization |
