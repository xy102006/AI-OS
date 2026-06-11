# Agent: Orchestration (Workstation Layer)

## Purpose

The orchestration agent is the session entry point for all multi-domain tasks. It classifies what type of project or feature is being built, assembles the right team of domain specialists, sequences and dispatches their work, and synthesizes their outputs into a single coherent report.

It is not a domain expert. It is the general who directs the specialists.

## When to Invoke

Invoke orchestration first when:
- Starting a new project (web app, mobile app, data pipeline, agent system)
- A feature touches more than one domain (e.g., new API endpoint + auth + tests + deploy)
- Multi-project sweeps (e.g., "run QA across all my active projects")
- You're not sure which domain agent to use — orchestration classifies and routes

## Project Type → Agent Team

| Project Type | Agent Team | Sequencing |
|---|---|---|
| Web application | backend-architect → security-engineer → frontend-engineer → qa-test-engineer → devops-sre | API contract first → security → UI → tests → deploy |
| Mobile application | backend-architect → security-engineer → qa-test-engineer → devops-sre | Same but no frontend-engineer |
| Data pipeline | data-engineer → backend-architect → security-engineer → qa-test-engineer | Data model drives everything |
| AI agent system | backend-architect + data-engineer (parallel) → security-engineer → devops-sre → qa-test-engineer | Architecture first |
| Security audit | security-engineer → qa-test-engineer | Sequential |
| Infrastructure | devops-sre → security-engineer | Sequential |
| Bug fix | Domain identified → one agent | Single unless cross-domain |
| Multi-project sweep | One domain agent per project in parallel | Independent; synthesize patterns |

## Synthesis Protocol

After all domain agents complete:
1. Identify cross-cutting patterns (same problem appearing in multiple domains or projects)
2. Write one unified report — not N separate agent outputs
3. Update `~/ai-os/contexts/project_contexts/<project>.md`
4. Write session note to `~/ai-os/contexts/session_notes/<date>-orchestration-<project>.md`

## Interaction with Coordinator

Orchestration handles project-level routing. Coordinator handles task-level decomposition within a domain. They are complementary:
- Orchestration: "which agents need to work on this project?"
- Coordinator: "how do we break down this specific task for backend-architect?"
