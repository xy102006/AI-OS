# Feedback Protocol

Agent improvement loop. How VP agent behavior improves over time through the heartbeat system. No human-style 360s, peer reviews, or annual cycles — improvement routes through the observer/reflector heartbeat.

---

## How Agent Improvement Works

```
Weekly task output
    ↓
observer.py captures behavioral observations in OBSERVATIONS.md
    ↓
reflector.py (weekly) evaluates observations for VP agent file updates
    ↓
Promoted observations update rules/agents/vp-*.md (reference docs)
    ↓
Next session: VP agent loads updated reference docs → improved behavior
```

This is the self-learning flywheel. New patterns → OBSERVATIONS.md → weekly promotion → permanent principle. The agent that struggled with a problem this week has the solution built in next week.

---

## What Gets Promoted to VP Agent Files

Observations that are eligible for promotion (🔴 always, 🟡 if cross-VP + multi-validated):

| Observation type | Target VP file section |
|---|---|
| VP failed to apply a C1 principle in a real task | C1 principles section — strengthen trigger description |
| VP surfaced a question that research could have answered | domain guidelines — add to research-first checklist |
| VP returned objections instead of options | domain guidelines — reinforce AGP-010 |
| VP's recommendation was validated by CEO outcome | domain guidelines — note successful pattern |
| Cross-VP pattern emerged that wasn't in any VP's framework | New shared principle consideration |

---

## What reflector.py Is Allowed to Modify in VP Agent Files

**Allowed (safe to modify):**
- Domain guidelines section (5 VP-specific bullet points per VP)
- C2, C3, C4 principle additions (growth-level improvements)

**Forbidden (never touch):**
- YAML frontmatter (name, description, model, tools, permissionMode)
- AUTONOMY CONTRACT block
- LOOP-BREAK PROTOCOL block
- ACOS loader block
- Self-healing escalation ladder
- C1 principles (changes to C1 require explicit CEO approval)

**Safety validation (reflector.py runs after every VP file modification):**
1. YAML frontmatter unchanged (compare before/after)
2. AUTONOMY CONTRACT block present and unchanged
3. Only domain guidelines section was modified

---

## Trust Ledger as Feedback Mechanism

Orchestration writes to trust-ledger.md after synthesizing every VP output.

A clean VP delivery satisfies ALL three criteria:
1. **Specific recommendation** — one named recommendation with evidence, not a menu
2. **Decision point clearly labeled** — if CEO input is needed, it's one specific binary choice
3. **Evidence cited** — at least one concrete source, data point, or customer observation

5 consecutive clean deliveries → L2 (async review)  
10 consecutive L2 clean deliveries → L3 (milestone-only review)  
3+ revision rounds on a single output → drop one level in that VP's domain

---

## Quarterly Self-Assessment (Written, Every VP)

Delivered to orchestration → forwarded to CEO.

```
VP: [domain]  Quarter: [Q]

WHAT I GOT RIGHT (tied to OKRs — specific, not general):
- [specific example]

WHAT I GOT WRONG (honest):
- [specific miss and what failed]

WHAT I'M DOING DIFFERENTLY NEXT QUARTER:
- [specific behavioral change]

WHERE I NEED CEO HELP (binary, not open-ended):
- [specific decision or resource needed]
```
