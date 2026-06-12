# AI OS — Xiaozhe's Generative Operating System

## North Star

An AI OS that knows Xiaozhe deeply, learns from every session, routes tasks to the right agent/skill without being told, and earns graduated autonomy through a track record of delivery — ultimately planning, building, testing, and shipping with minimal supervision.

## Installation (new machine)

**Requirement:** This repo must live at `~/ai-os/`. The agents and session scripts hardcode that path.

```bash
git clone git@github.com:xiaozheyang/ai-os.git ~/ai-os
cd ~/ai-os
bash install.sh           # copies dotclaude/ → ~/.claude/ (agents + vendored skills)
npm install -g gstack     # install managed gstack skills (~108 files)
```

Then point your `~/CLAUDE.md` (or `~/.claude/CLAUDE.md`) at `~/ai-os/AGENTS.md`:
```
Read and follow `~/ai-os/AGENTS.md` immediately.
```

**Keeping in sync:** Claude modifies agent files during sessions. Run `bash sync.sh` (or let the git pre-commit hook do it) before each commit to pull those edits back into the repo.

**Upgrading vendored skills:** See `SKILLS.lock` for upgrade commands per skill.

## Structure

```
~/ai-os/
├── dotclaude/      ← Versioned source for ~/.claude/ (agents + vendored skills)
│   ├── agents/     ← 14 domain agents (coordinator, orchestration, VP-layer, engineering)
│   └── skills/     ← Vendored skills: agent-browser, impeccable, agent-verifier
├── rules/          ← Identity (SOUL, USER, COMMUNICATION) + axioms + skills + agents
├── contexts/       ← Memory, session notes, project contexts, daily records
├── periodic_jobs/  ← observer.py (daily) + reflector.py (weekly) automation
├── tools/          ← Semantic search, report publishing
├── docs/           ← Crontab setup, skill ecosystem, workspace config
├── install.sh      ← Copy dotclaude/ → ~/.claude/ (run on new machine)
├── sync.sh         ← Copy ~/.claude/ → dotclaude/ (capture Claude's in-session edits)
└── SKILLS.lock     ← Vendored skill versions + managed package install commands
```

## Version

v0.1.0 — Initial build (identity layer, directory structure, base automation scripts)  
v1.0.0 target — Automation running, trust ledger active, axiom library seeded (20+ axioms)

## Session Rituals

Every session: start ritual loads context → end ritual commits session note + updates trust ledger.  
See `rules/SOUL.md` for the full protocol.

## Automation

- **Daily (11pm CT):** observer.py scans git diffs → writes observations to `contexts/memory/OBSERVATIONS.md`
- **Weekly (Sunday 8am CT):** reflector.py proposes axiom updates as a GitHub PR
- See `docs/CRONTAB.md` for setup

## GitHub

Private repo: `xiaozheyang/ai-os`  
Automated changes go through PR. Identity changes (SOUL/USER/COMM) = direct commit with CHANGELOG entry.
