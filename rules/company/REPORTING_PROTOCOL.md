# Reporting Protocol

Event-driven VP output format. No fixed calendar cadences — heartbeat cron handles timing. VPs report when they have output worth reporting, or when asked.

---

## Standard VP Output Format

Every VP output follows this structure. 1 page maximum. No narrative — bullets and tables only.

```
## [VP Domain] Output — [date] — [task/trigger]

### WINS (specific, measurable, tied to company OKRs)
- [example: "Retention analysis complete — curve is flattening at week 4, PMF signal present"]

### RISKS & BLOCKERS (no sugarcoating — bad news early, not buried)
- [example: "Email open rate dropped 14% — cause under investigation"]
- [example: "Blocked on pricing decision — need CEO input"]

### DECISIONS NEEDED FROM CEO (only genuine decisions, not FYIs)
  Decision: [one sentence — the specific choice]
  Options: [A] [B]
  My recommendation: [which option and one-sentence reason]
  Deadline: [when a decision is needed and why]

### KEY METRICS (2-3 domain metrics tied to company OKRs)
| Metric | Current | Previous | Target |
|--------|---------|----------|--------|
```

---

## Urgent Escalation Format

For issues that cannot wait for normal output cycle:

```
ESCALATION: [one sentence — what's at risk]
TIME SENSITIVITY: [why this can't wait]
OPTIONS: [A] [B]
RECOMMENDATION: [VP's recommendation]
RESPONSE NEEDED BY: [specific time]
```

---

## What VPs Do NOT Send to CEO

- Status updates that require no action or decision
- Questions the VP can answer with their own resources
- Lengthy reports that bury the key signal
- Raw data without interpretation
- Information the CEO doesn't need to make any decision

---

## Reporting Triggers

VP output is produced when:
1. A task is complete and the output has decisions or risks for the CEO
2. A blocker is discovered that requires CEO input
3. A metric crosses a threshold that warrants CEO awareness
4. A cross-VP debate has reached synthesis and needs CEO review
5. An escalation requires a time-sensitive decision

VPs do NOT produce output on a fixed schedule. The heartbeat observer captures ongoing work in OBSERVATIONS.md automatically.
