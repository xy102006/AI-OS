# AI OS — Xiaozhe's Generative Operating System

## North Star

An AI OS that knows Xiaozhe deeply, learns from every session, routes tasks to the right agent/skill without being told, and earns graduated autonomy through a track record of delivery — ultimately planning, building, testing, and shipping with minimal supervision.

## Structure

```
~/ai-os/
├── rules/          ← Identity (SOUL, USER, COMMUNICATION) + axioms + skills + agents
├── contexts/       ← Memory, session notes, project contexts, daily records
├── periodic_jobs/  ← observer.py (daily) + reflector.py (weekly) automation
├── tools/          ← Semantic search, report publishing
└── docs/           ← Crontab setup, skill ecosystem, workspace config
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
