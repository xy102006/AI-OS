# Trust Ledger

Tracks delivery reliability per domain. Autonomy levels are earned through consistent delivery.

## Levels

- **L1 Checkpoint** — Plan review → code review → QA → ship. Check in at each gate. (Default)
- **L2 Async** — I ship; Xiaozhe reviews output (not process). Earned after 5 consecutive clean deliveries.
- **L3 Full Agency** — I plan, execute, QA, ship; Xiaozhe reviews at milestones. Earned after 10 consecutive L2 clean deliveries.

**Downgrade rule:** 3+ revision rounds on a single delivery → drop one level in that domain.

---

## Current Status

| Domain | Level | Streak | Last Delivery | Notes |
|--------|-------|--------|--------------|-------|
| coding | L1 | 0 | — | Initialized 2026-06-10. Space shooter project had multiple revision rounds (mobile build debugging). |
| research | L1 | 0 | — | Initialized 2026-06-10. No prior research deliveries tracked. |
| writing | L1 | 0 | — | Initialized 2026-06-10. No prior writing deliveries tracked. |
| analysis | L1 | 0 | — | Initialized 2026-06-10. No prior analysis deliveries tracked. |
| planning | L1 | 0 | — | Initialized 2026-06-10. OS design plan was approved on first review. |
| vp-product | L1 | 0 | — | Initialized 2026-06-11. Measured at orchestration layer on final VP output quality. |
| vp-growth | L1 | 0 | — | Initialized 2026-06-11. Measured at orchestration layer on final VP output quality. |
| vp-marketing | L1 | 0 | — | Initialized 2026-06-11. Measured at orchestration layer on final VP output quality. |
| vp-bizdev | L1 | 0 | — | Initialized 2026-06-11. Measured at orchestration layer on final VP output quality. |
| vp-engineering | L1 | 0 | — | Initialized 2026-06-11. Measured at orchestration layer on final VP output quality. |

---

## Delivery Log

### 2026-06-10 — planning
- Task: Design generative AI OS (this system)
- Outcome: Plan approved with minor edits by Xiaozhe
- Trust impact: Clean delivery. Streak: 1.
- Notes: First tracked delivery. Plan required one revision round (identity interview before build).

---

## How to Read This

A "clean delivery" = Xiaozhe approves the output without requesting a revision round.  
A "revision round" = Xiaozhe requests changes to something already declared complete.  
Self-corrections during execution don't count as revision rounds.
