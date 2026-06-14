# AI OS

**The blank-slate problem:** Claude out of the box knows nothing about you. Every session you re-explain who you are, what you're building, and how you like to work. You manually invoke the right tool if you remember it exists. Nothing carries over. You get a capable assistant with amnesia and no accountability.

AI OS is a personal operating system built on top of Claude Code that eliminates all of that. It gives Claude a stable identity, automatic skill routing, cross-session memory, and a growing library of verified personal commands — so every session starts from a known state, not zero.

---

## What's in the box

```
~/ai-os/
├── AGENTS.md              # session-start protocol, loaded by ~/CLAUDE.md
├── rules/
│   ├── SOUL.md            # AI identity and behavioral baseline
│   ├── USER.md            # deep user profile (background, goals, blind spots)
│   ├── COMMUNICATION.md   # response style and format rules
│   └── axioms/            # 131-axiom expert library (Hormozi, Fogg, Cialdini…)
├── dotclaude/
│   ├── commands/          # 5 TDD-verified personal slash-commands
│   ├── agents/            # 14 VP-layer domain agents
│   └── skills/            # vendored skills (agent-browser, impeccable, skill-router…)
├── contexts/memory/       # auto-memory index, trust ledger, CHECKPOINT.md
├── sync.sh                # pulls Claude's in-session edits back into the repo
└── SKILLS.lock            # skill manifest — tracked like a package registry
```

`~/CLAUDE.md` is 6 lines. It loads `~/ai-os/AGENTS.md`. Everything else flows from there.

---

## The 4 things that matter

**1. Identity layer that persists**
`SOUL.md`, `USER.md`, and `COMMUNICATION.md` give Claude a stable personality and deep context about the user — background, active projects, blind spots, north star. The AI doesn't start as a blank slate; it starts as a briefed collaborator.

**2. Automatic skill routing**
[hussi9/skill-router](https://github.com/hussi9/skill-router) intercepts every task with a 3-question triage (BROKEN / BUILD / OPERATE) and routes to the right skill without being told. 95.2% routing accuracy. Say "I need a spec" — the router finds `/agent-brief` automatically.

**3. Cross-session memory (CoALA 4-tier)**
- `MEMORY.md` — always-on typed procedural rules and preferences
- `supermemory` MCP — episodic memory with cross-session semantic search
- `gbrain` MCP — code-indexed symbol-level memory
- `CHECKPOINT.md` — working task state, written at session end, restored at start

Nothing lost between sessions.

**4. TDD-verified custom skills**
5 personal slash-commands built with RED-GREEN-REFACTOR applied to documentation: run the agent *without* the skill first to observe failure modes, then write a spec that explicitly closes those loopholes. Skills are tracked in `SKILLS.lock` with version and test status.

---

## Before / after

**Before AI OS** — a well-crafted prompt written by someone who knows what they're doing:

> You are an experienced product manager with deep expertise in e-commerce UX and conversion optimization. I am building an online store and need a structured product spec for my checkout flow. My store targets US customers purchasing premium consumer goods. I am non-technical, so please avoid implementation jargon and focus on the customer experience. Use this exact output format: Goal (one sentence), Not in scope (explicit exclusions only), Success criteria (numbered, testable, in "When [condition], [result]" form), Risks and unknowns, Open questions, and Execution order (numbered atomic steps). Keep the spec short enough to read in 2 minutes. Do not add timeline estimates. Do not infer features I didn't mention. Do not recommend platforms or vendors — if there's an undecided choice, add it as Open question #1. Focus on the MVP checkout experience only.

**After AI OS:**

> Write a spec for my checkout flow.

Same output. No prompt engineering required. The OS already knows the output format, the constraints, the user's context, and which skill to invoke. A vague prompt delivers what a fully-engineered one used to.

---

## What jobs this OS does

AI OS covers the full workflow — from raw idea to shipped feature — without requiring the user to know which tool to pick at each step.

**Turn raw ideas into specs**
Got a voice memo, a brain dump, or a half-formed idea? `/agent-brief` converts any unstructured input into a structured spec (goal, success criteria, risks, open questions, execution order) — without hallucinating features, adding timelines, or making platform recommendations. The router triggers it automatically on any vague or conversational input.

**Research before you build**
`last30days` surfaces live social signals from Reddit, HN, X, and Polymarket — what people are actually saying about a topic right now, not what an LLM memorized. `deep-research` runs a structured multi-source investigation with adversarial verification and cited output. Both feed directly into `/agent-brief` when the task calls for it.

**Evaluate build vs. buy decisions**
`/vendor-eval` scores any tool, service, or platform across 6 dimensions (functional fit, technical fit, TCO, security, vendor health, operational cost) and returns a weighted recommendation with go/no-go verdict. No more gut-feel tool decisions.

**Build features with guardrails**
`feature-dev` gates development through 7 phases: Discovery → Codebase Exploration → Clarifying Questions → Architecture Design → Implementation → Quality Review → Summary. `frontend-design` commits to a bold aesthetic before writing a line of code. Neither starts without a brief.

**Audit what you have**
`/ecomm-audit` scores a store or page across 7 conversion dimensions (trust signals, product clarity, pricing, CTA, checkout friction, mobile, performance) — each 0–10 against industry benchmarks — and returns a SHIP-READY / NEEDS WORK / BLOCKED verdict. It doubles as a launch gate (7.0+ overall, no dimension below 6).

**Harden agents before deploying them**
`/prompt-harden` stress-tests any agent system prompt against 5 adversarial personas (boundary pusher, ambiguous requester, edge case finder, prompt injector, confused user) before it goes to production. Returns a READY / NEEDS REVISION / BLOCKED verdict with specific failure modes and a revised prompt.

**Save and restore session state**
`/context-checkpoint` writes `CHECKPOINT.md` in 6 terse sections at session end. The next session restores full context in seconds — no re-onboarding, no re-explanation. Combined with supermemory and gbrain, state is never lost.

**Get a second opinion from a VP**
14 domain agents are on call: VP of Product, VP of Bizdev, VP of Engineering, VP of Growth, VP of Marketing, Backend Architect, Security Engineer, Data Engineer, DevOps/SRE, QA Engineer, and more. Each brings a distinct lens. Route to them through the orchestration agent or invoke directly.

---

## Stack

| Layer | What |
|---|---|
| Core | Claude Code CLI |
| Managed skills | GStack (~40 skills) + superpowers plugin (14 skills) |
| Routing | hussi9/skill-router |
| Custom commands | 5 personal slash-commands (TDD-verified) |
| Agents | 14 VP-layer domain agents |
| Automation | `observer.py` (daily) + `reflector.py` (weekly axiom PRs) |

---

## Install

```bash
git clone git@github.com:xy102006/AI-OS.git ~/ai-os
bash ~/ai-os/install.sh          # copies dotclaude/ → ~/.claude/
npm install -g gstack            # installs ~40 managed skills
```

Then add one line to `~/CLAUDE.md`:
```
Read and follow ~/ai-os/AGENTS.md immediately.
```

---

## What's next

- Multi-machine sync via `dotclaude/` + GitHub Actions
- Observation → axiom pipeline fully automated (no human review step)
- Public skill template for the broader Claude Code community

---

**v1.0.0** — 2026-06-13
