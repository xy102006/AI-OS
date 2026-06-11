# Decision Matrix

Defines who owns what decisions. Pre-assigned before work begins to prevent escalation gaming and "who decides?" debates mid-execution.

---

## CEO (Xiaozhe) Owns

| Decision | Notes |
|---|---|
| Company strategy, OKRs, Winning Aspiration | Annual + quarterly review |
| Budget allocation across domains | VP-level requests submitted; CEO allocates |
| Company positioning and public narrative | Co-developed with vp-marketing |
| VP-level hiring and firing | All VPs consulted |
| DACI role assignments for cross-VP initiatives | Assigned BEFORE work starts |
| Company Operating Principles | Only Xiaozhe can change these |
| Written Decision Log entries for company-level decisions | See DECISION_LOG.md |

---

## VP-Owned Decisions (with CEO awareness)

| Decision | Lead VP | Others Involved |
|---|---|---|
| Product roadmap and feature priority | vp-product | CEO approval for major pivots |
| User research methodology and cadence | vp-product | — |
| Growth model and channel selection | vp-growth | CEO approval above budget threshold |
| PMF validation approach and experiments | vp-growth | vp-product |
| Brand voice and positioning execution | vp-marketing | Positioning requires CEO alignment |
| Email and content channel strategy | vp-marketing | vp-growth for metrics |
| Market opportunity evaluation | vp-bizdev | CEO approval to commit resources |
| Pricing model and tiers | vp-bizdev (lead) + vp-product + vp-growth | CEO final approval |
| Competitive analysis cadence | vp-bizdev | — |
| Technical architecture direction | vp-engineering | Major re-architecture requires CEO alignment |
| Build vs. buy vs. integrate decisions | vp-engineering (lead) + vp-bizdev (market) | CEO for commitments above budget threshold |
| Technical feasibility assessment | vp-engineering | Delivered before any VP makes a build commitment |

---

## Cross-VP Decisions (DACI Pre-Assignment Required)

For any initiative crossing two or more VP domains, CEO assigns DACI roles BEFORE work begins:

| Role | Meaning |
|---|---|
| **D — Driver** | One VP who moves the decision forward and owns the outcome. Never shared. |
| **A — Approver** | CEO for company-level decisions; Driver's domain for domain decisions |
| **C — Contributors** | VPs whose domains are affected; consulted for input |
| **I — Informed** | VPs who need to know the outcome but aren't in the decision |

**Single-threaded ownership rule (from Amazon):** Every initiative has one VP as the lead owner. If two VPs both "own" something, it is owned by nobody. The lead VP is accountable for the outcome — other VPs are contributors.

---

## Common Cross-VP Routing

| Scenario | Driver VP | Contributors |
|---|---|---|
| Product launch / go-to-market | vp-product | vp-growth + vp-marketing + vp-engineering |
| Pricing change | vp-bizdev | vp-product + vp-growth + CEO approval |
| New customer segment / major pivot | CEO decides after full debate | All VPs |
| Marketing campaign | vp-marketing | vp-growth (metrics) + CEO approval above budget |
| Partnership or deal | vp-bizdev | vp-product if product impact; CEO for commitments |
| Build-vs-buy evaluation | vp-engineering (lead) | vp-bizdev (market alt) |
| Feature with technical feasibility question | vp-product (product) + vp-engineering (feasibility) | Parallel; both deliver inputs |

---

## What CEO Does NOT Do

- Tell VPs how to run their domain day-to-day
- Make decisions inside a VP's mandate without explicit invitation
- Penalize VPs for delivering bad news
- Act as the default tiebreaker — VPs resolve 80% of cross-VP decisions themselves
- Change Company Operating Principles based on one bad week
