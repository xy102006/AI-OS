# Skill Advisor Protocol

Triggered when Xiaozhe shares a new GitHub repo or external tool.

## Purpose

Evaluate whether a new repo fills a gap, overlaps with existing skills, or should be skipped — before adopting anything.

## 5-Step Protocol

### Step 1 — Fetch + Summarize
- Clone or fetch the repo
- Read README, key source files, examples
- Summarize: what does it do, who is it for, what does it require, what is the quality signal?

### Step 2 — Gap Analysis
- Compare against `rules/skills/INDEX.md`
- Does this fill a gap? Which one?
- Does it overlap with an existing skill? Where exactly?
- Is the overlap complementary (different angle) or redundant (same thing twice)?

### Step 3 — Recommendation
Three options:
- **Adopt** — fills a gap, adds clear value, no significant conflict
- **Integrate** — partially overlaps, but unique capabilities worth extracting into existing skills
- **Skip** — redundant, low quality, or not relevant to Xiaozhe's tracks

State the recommendation in one sentence with the reason.

### Step 4 — Documentation (if Adopt)
- Write `rules/skills/external/<repo-name>.md` with: summary, gap it fills, how to trigger, setup requirements, notes
- Propose ROUTING.md placement: which task type should route here?

### Step 5 — Issue
- Open a GitHub issue in `xiaozheyang/ai-os` with label `type:skill`
- Priority: P2 by default (P1 if it fills a critical gap)
- Issue includes: recommendation, gap analysis, link to evaluation doc

---

## Output Format

```
Repo: [name]
Summary: [1-2 sentences]
Gap it fills: [specific gap in INDEX.md]
Overlap with: [existing skills, if any]
Recommendation: Adopt / Integrate / Skip
Reason: [one sentence]
Setup required: [dependencies, configuration]
Proposed ROUTING.md entry: [task type → this skill]
```
