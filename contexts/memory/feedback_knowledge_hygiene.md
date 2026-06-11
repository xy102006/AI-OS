---
name: feedback-knowledge-hygiene
description: Project-specific insights must be abstracted into universal principles before entering axiom/knowledge files — never let active project details contaminate rules/axioms/
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 7c1d25fc-6670-498f-b04e-a3c626207b36
---

Xiaozhe's explicit instruction (2026-06-11): Project-specific examples in axiom files create compounding cleanup debt. Every project worked on would contaminate the principle library. Over time, axioms stop being universal distilled wisdom and become project notes. Avoid this permanently by abstracting at the point of writing.

## The Rule

**contexts/memory/OBSERVATIONS.md** — CAN contain project-specific context. That's its job. Observer.py writes raw observations here; project names, specific bugs, concrete examples are all fine.

**rules/axioms/*.md and rules/agents/*.md** — Must contain ONLY universal, project-agnostic principles. Never write active project names (Magic Picks, Space Shooter, etc.) or employer names into these files.

## The Abstraction Transform

Before writing any axiom or principle, transform the project-specific observation into its universal form:

| Project-specific (WRONG) | Universal principle (RIGHT) |
|---|---|
| "Magic Picks: preload image grid above the fold" | "In image-heavy products: preload above-the-fold images before any other resource" |
| "Space Shooter: unit test for score calculation" | "In a game: unit test for pure math functions like score calculation" |
| "Magic Picks: ship with 3 categories only" | "In an MVP: ship with the smallest viable feature set, not the full vision" |

**Rule of thumb:** If you remove the project name and the principle still makes sense universally, it's ready to write. If the principle only makes sense in context of the specific project, keep abstracting.

## Reflector.py Must Enforce This

When reflector.py promotes observations to axiom files, it must include an explicit abstraction step in its prompt: strip project names and extract the universal principle before writing. Otherwise the heartbeat loop re-contaminates axiom files on every weekly cycle.

## When This Was Discovered

Session 2026-06-11: audit of ~/ai-os/rules/axioms/ found 9 files with Magic Picks/Space Shooter examples. These had been written during early axiom seeding when specific project examples were used for illustration. Cleanup became a Step 0 task in v0.6.0.

**How to apply:** At the moment of writing any axiom or principle (manually or via heartbeat), apply the abstraction transform. The plan file can freely use project-specific context (it's a working document). The knowledge files cannot.

**Related:** [[feedback-plan-mode-first]]
