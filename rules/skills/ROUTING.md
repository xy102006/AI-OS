# Skill Routing — Task Taxonomy

Maps task types to the right skill/agent/axiom combination. When a request comes in, match it here first.

---

## Routing Table

| Task Type | Primary Skill | Agent | Axioms to Load | Notes |
|-----------|--------------|-------|---------------|-------|
| New feature / new product / new idea | ce-brainstorm → ce-plan → ce-work | Plan | product-building | ALWAYS route new ideas through ce-brainstorm first (WHAT to build), then ce-plan (HOW), then ce-work (execute). After execution: ce-compound to document learnings. User + entire team uses this loop for every new idea. Superpowers `brainstorming` and `writing-plans` are SECONDARY — only invoke if ce-plan surfaces a gap. Never as first step. |
| Code review (any significant change) | /ce-code-review + /code-review + /review (parallel) → coordinator synthesizes | coordinator | — | Run all three independently. Debate/compare findings. Release ONE consolidated report. Never single-skill review. |
| Plan review (after ce-plan has run) | /plan-ceo-review / /plan-eng-review / /autoplan | — | — | Review tools for an existing plan. Do NOT invoke during plan creation — ce-plan runs first. |
| Bug / unexpected behavior | systematic-debugging / /investigate | Explore | ENG-001 | Get a stack trace first |
| Mobile / environment-specific bug | systematic-debugging | Explore | ENG-001 | ENG-001 mandatory — platform divergence is a root cause problem |
| Code review | code-review / /review | — | engineering | Check correctness, not style |
| Security review | security-review / /cso | — | — | OWASP + STRIDE |
| Writing (Xiaozhe's voice) | — | writing-agent | communication | CARE format + What→So What→Now What |
| What people actually say about X right now (last 30 days) | last30days skill | — | — | Invoke /last30days <topic>. Searches Reddit, X, YouTube, HN, Polymarket, GitHub in parallel. Use for: trend research, pre-meeting intel, product sentiment, what communities are saying. Requires API keys for X/YouTube/TikTok (setup wizard on first run). |
| Deep research / multi-source report | deep-research skill | — | — | Invoke /deep-research. Always: scratchpad first, hidden-assumption check, search before synthesizing, cite every claim, embed visuals, update existing file (never recreate). |
| Market research / competitive analysis | deep-research skill | — | research-analysis | Same as deep research. Cross-language search. Cite sources. |
| System design / architecture | brainstorming | Plan | planning-architecture | Never design during execution |
| Shipping / deployment | /ship | — | shipping | Tests → review → push → PR |
| QA / browser testing | /qa | — | testing | Real browser, not mocked |
| Agentic browser interaction (multi-step, auth, data extraction) | agent-browser skill | frontend-engineer / qa-test-engineer | FE2, FE3 | Use snapshot+ref model; agent-browser vitals for LCP/INP verification |
| React component debugging (re-renders, hydration, Suspense) | agent-browser skill | frontend-engineer | FE1, FE3 | `agent-browser open --enable react-devtools` + react tree/inspect/renders |
| Performance / health check | /health | — | — | Before and after major changes |
| Claude Code questions | — | claude-code-guide | — | API, SDK, hooks, slash commands |
| Frontend task with visual/aesthetic dimension | Load DES1-DES10 axioms + invoke impeccable skill | frontend-engineer | DES1-DES10, FE1-FE10 | Two-layer system: DES1-DES10 = interaction principles (always); impeccable = anti-slop + execution quality (when visual dimension exists). Declare brand vs. product register first. |
| UI design from scratch — brand register (landing pages, marketing, campaigns) | impeccable skill → brand.md | frontend-engineer | DES1-DES10 | Invoke impeccable. Declare brand register. Run two-pass slop test. Font selection procedure (reflex-reject list). OKLCH. Optional 3 dials: DESIGN_VARIANCE (how experimental, 0–10) · MOTION_INTENSITY (how animated, 0–10) · VISUAL_DENSITY (how dense, 0–10). |
| UI design for product/app — product register (dashboards, tools, app UI) | impeccable skill → product.md | frontend-engineer | DES1-DES10 | Invoke impeccable. Declare product register. Goal: earned familiarity. 8-state interaction coverage required per component. |
| New repo evaluation | ADVISOR.md protocol | — | — | 5-step skill advisor |
| Priority review | — | — | — | Prompt every 2-4 weeks |

---

## Decision Logic

1. **Is there a debug-related symptom?** → Load ENG-001 first. Get evidence before writing any fix.
2. **Is there a new feature, product, or idea?** → ce-brainstorm first. Never skip to code.
3. **Is the request vague?** → Plan mode. Ask clarifying questions before routing.
4. **Does the task span multiple domains?** → List candidates, don't pick silently.
5. **Is there an external repo to evaluate?** → Run ADVISOR.md protocol.
6. **Connecting to any external website, API, or tool?** → CLI-first. Discovery chain: (1) check printing-press-library catalog (`/printing-press-library`) → (2) search `printingpress.dev/search?q=all` → (3) create CLI with `/printing-press` skill (~45 min, user supervision) → (4) MCP only if no CLI exists or CLI creation isn't feasible. Never use raw web calls when a CLI exists.
7. **Just finished solving something non-trivial?** → Run ce-compound to document the learning while context is fresh. Knowledge compounds.

---

## Conflict Resolution

When two skills could apply:
1. Process skills (brainstorming, debugging) take priority over implementation skills
2. State the candidates and ask: "This could be [A] or [B]. I recommend [A] because [reason]. Proceed?"
