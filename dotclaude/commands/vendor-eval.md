# Vendor Evaluation — Build vs Buy vs Integrate

> **DRAFT — baseline test not yet run.** Per writing-skills Iron Law, test on first real use: spawn a subagent without this skill, document what it produces, then compare against the output format below and close any loopholes found.

Evaluate any tool, service, or platform against the current stack using a structured 6-dimension scoring framework.

## Input required

Tell me:
1. **What you're evaluating** — name, URL, what it claims to do
2. **The problem it solves** — what specific gap or job it fills
3. **Current stack context** — what tools you already use that might overlap

## Evaluation framework (6 dimensions)

Score each 1–10. Weight is shown — multiply score × weight for weighted total.

| Dimension | Weight | What to assess |
|---|---|---|
| Functional fit | 40% | Does it do exactly the job? Feature gaps? Workarounds needed? |
| Technical fit | 15% | Integration complexity with current stack. API quality. SDK availability. |
| Operational cost | 10% | Ongoing maintenance burden. Vendor dependency risk. Migration cost if we leave. |
| Security & compliance | 10% | Data residency. SOC 2. GDPR. Secrets handling. |
| Vendor health | 10% | Company stage, funding, team size, community size, GitHub activity. |
| Total cost of ownership | 15% | Pricing at current scale + projected 12-month cost. Compare: buy vs build vs integrate. |

## Build vs buy vs integrate decision

After scoring, explicitly answer:
- **Buy/subscribe:** Use the vendor's hosted solution as-is
- **Integrate open-source:** Self-host or wrap an open-source equivalent
- **Build:** Write it ourselves with AI

For each option, state: effort (hours), cost ($/month), risk (high/medium/low), and recommendation.

## Output format

Return:
1. Scored table (all 6 dimensions with score, weight, weighted score)
2. Total weighted score (out of 10)
3. Build / buy / integrate recommendation with one-paragraph rationale
4. Top 2 risks with the recommended option
5. Decision: go / no-go / defer with condition
