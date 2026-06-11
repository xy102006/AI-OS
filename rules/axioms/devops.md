# Axioms: DevOps / SRE

---

## DEV1 — Error Budgets Before Feature Roadmaps

**ID:** DEV1
**Domain:** devops/sre
**Criticality:** C1 — CRITICAL
**Added:** 2026-06-11
**Source:** Google SRE Book Ch. 3 — "Embracing Risk"; Betsy Beyer et al. — *Site Reliability Engineering* (O'Reilly)

---

**Triggers when:**
- Setting up a new service for production
- Deciding how much reliability work vs. feature work to schedule
- Planning a sprint that includes both new features and reliability improvements
- After any production incident

**What to do:**
1. Set SLO (Service Level Objective) first: what percentage of requests must succeed? (e.g., 99.9% = 8.7 hours downtime/year allowed)
2. Compute error budget: 100% − SLO = allowed downtime/error rate
3. Track error budget consumption: when budget is spent, reliability work takes priority over features
4. When budget is healthy: feature teams can ship faster
5. Review SLOs quarterly: are they still right for the product?

**What NOT to do:**
- Set "100% uptime" as a goal — it's unachievable and forces false optimization
- Prioritize features during an active error budget burn
- Treat reliability as "someone else's job" (infra team) vs. feature team's responsibility

**Verification test:**
Does this service have a documented SLO? Is the error budget tracked somewhere visible to the team?

---

## DEV2 — Trunk-Based Development + Feature Flags

**ID:** DEV2
**Domain:** devops/sre
**Criticality:** C2 — HIGH
**Added:** 2026-06-11
**Source:** Jez Humble & Dave Farley — *Continuous Delivery*; DORA State of DevOps Report 2023; trunkbaseddevelopment.com

---

**Triggers when:**
- A branch has been open for more than 2 days
- Merge conflicts are appearing frequently
- A "feature branch" is keeping code isolated for weeks
- Setting up a new project's git workflow

**What to do:**
1. All developers commit to main/trunk directly or via short-lived PRs (< 2 days)
2. Features in progress hidden behind feature flags — code in main, feature off until ready
3. Use feature flag service (LaunchDarkly, Unleash, or simple env var) to control rollout
4. Run CI on every commit to main — broken main = stop and fix immediately

**Deployment frequency correlation:** DORA 2023 — elite performers deploy 182x more frequently than low performers. Trunk-based development is the #1 enabling technical practice.

**Verification test:**
Are there branches older than 2 days in this repo? Is there a feature flag system in place?

---

## DEV3 — Canary Deployment with Baseline Comparison

**ID:** DEV3
**Domain:** devops/sre
**Criticality:** C2 — HIGH
**Added:** 2026-06-11
**Source:** Netflix Spinnaker canary analysis; Argo Rollouts; Google SRE Book — "Release Engineering"

---

**Triggers when:**
- Deploying any production code change
- Deploying a configuration change with user-facing impact
- A previous "all-at-once" deploy caused an incident

**What to do:**
1. Route 1% of traffic to new version; keep 99% on previous version
2. Compare canary metrics vs. baseline: error rate, latency p50/p95/p99, business metrics (conversion, etc.)
3. If metrics diverge: automatic rollback
4. If metrics are healthy after 10-30 minutes: promote to 10% → 50% → 100%
5. Never deploy to 100% as first step

**What NOT to do:**
- Deploy directly to 100% of traffic
- Compare canary only to absolute thresholds (error rate < 1%) vs. baseline comparison (canary error rate vs. previous version)
- Skip the canary for "small" or "low-risk" changes — most incidents are from "low-risk" changes

**Verification test:**
Does the deployment pipeline have a canary stage with automated baseline comparison? Or does it go directly to 100%?

---

## DEV4 — Blameless Postmortem Within 48 Hours

**ID:** DEV4
**Domain:** devops/sre
**Criticality:** C3 — MEDIUM
**Added:** 2026-06-11
**Source:** Google SRE Book Ch. 15 — "Postmortem Culture"; John Allspaw — "Blameless PostMortems and a Just Culture" (etsy.com, 2012)

---

**Triggers when:**
- Any production incident occurs (P0 or P1)
- A deploy caused user-visible impact
- A degradation lasted more than 15 minutes
- The same type of incident has happened before

**What to do:**
1. Write postmortem within 48 hours of incident resolution
2. Format: timeline → contributing factors → impact (users affected + duration) → action items (owner + date) → lessons learned
3. No individual blame — focus on system properties that allowed the incident
4. Action items must be trackable: owned by a person, due by a date
5. Share postmortem with the entire team — learning should be collective

**What NOT to do:**
- Write blame-focused postmortems ("Bob pushed bad code")
- Write postmortems without concrete action items
- Skip postmortems for "minor" incidents — patterns emerge from small incidents
- Treat postmortems as disciplinary documents

**Verification test:**
For the last production incident: is there a postmortem? Does it have concrete action items with owners and dates?

---

## DEV5 — Infrastructure Is Code — No Manual Changes

**ID:** DEV5
**Domain:** devops/sre
**Criticality:** C1 — CRITICAL
**Added:** 2026-06-11
**Source:** Kief Morris — *Infrastructure as Code* (O'Reilly, 2nd ed.); Kelsey Hightower — KubeCon keynotes; HashiCorp Terraform documentation

---

**Triggers when:**
- Making any cloud infrastructure change
- Creating or modifying a database instance
- Changing security groups, firewall rules, or IAM roles
- Someone proposes a "quick" manual change in the console

**What to do:**
1. All infrastructure defined in version-controlled IaC: Terraform, Pulumi, AWS CDK, or Bicep
2. Apply changes through CI/CD pipeline — not manual CLI or console
3. Code review for infrastructure changes, same as application code
4. Drift detection: run `terraform plan` (or equivalent) regularly to catch unauthorized manual changes
5. If a manual change was necessary in an emergency: IaC updated before the incident is closed

**What NOT to do:**
- Make "quick" changes in the AWS console, GCP console, or Azure portal
- Apply `terraform apply` from a local developer machine without peer review
- Treat infrastructure as different from application code regarding change management

**Historical pattern:** Configuration drift from manual changes is a contributing factor in 40%+ of cloud infrastructure incidents. The change that caused the incident often happened weeks earlier.

**Verification test:**
Can every infrastructure resource be reproduced from git? Run drift detection and confirm zero drift.

---

## DEV6 — Eliminate Toil Every Quarter

**ID:** DEV6
**Domain:** devops/sre
**Criticality:** C4 — GROWTH
**Added:** 2026-06-11
**Source:** Google SRE Book Ch. 5 — "Eliminating Toil"

---

**Triggers when:**
- The team is spending more than 30% of time on manual operational work
- The same manual task is performed every week or every deploy
- An on-call rotation is dominated by the same type of alert

**What to do:**
1. Define toil: manual, repetitive, automatable work with no lasting engineering value
2. Measure toil: track what percentage of time goes to toil each sprint
3. Set target: toil < 50% of operational work
4. Eliminate one toil category per quarter: identify, automate or eliminate, measure
5. If toil exceeds 50%: the team is doing ops work, not engineering

**Verification test:**
What percentage of this sprint's time went to manual operational tasks? Is there a toil reduction item on the next sprint?

---

## DEV7 — SAST/SCA in CI, Block on Critical

**ID:** DEV7
**Domain:** devops/sre
**Criticality:** C2 — HIGH
**Added:** 2026-06-11
**Source:** Google Project Zero; NIST SSDF (Secure Software Development Framework); OWASP DevSecOps Guideline

---

**Triggers when:**
- Setting up a new CI/CD pipeline
- A CVE is published for a dependency in use
- A security scan finding has been ignored or bypassed

**What to do:**
1. SAST (static analysis): Semgrep, CodeQL, or SonarQube on every PR
2. SCA (dependency CVE): Snyk, Dependabot, or Trivy on every build
3. Secret scanning: GitHub Advanced Security or GitGuardian on every commit
4. Block merge/deploy on critical/high findings — not just warnings
5. Fix critical CVEs before the next deploy, regardless of feature schedule

**Verification test:**
Does the CI pipeline have SAST + SCA + secret scanning? Do critical findings block the deploy?

---

## DEV8 — Secrets via Workload Identity, Never Hardcoded

**ID:** DEV8
**Domain:** devops/sre
**Criticality:** C3 — MEDIUM
**Added:** 2026-06-11
**Source:** GitHub Actions OIDC documentation; GCP Workload Identity Federation; AWS IAM roles for service accounts

---

**Triggers when:**
- Authenticating CI/CD pipeline to cloud services
- A service needs to access AWS/GCP/Azure at runtime
- Long-lived credentials are found in CI/CD environment variables

**What to do:**
1. CI/CD → cloud: use OIDC/workload identity federation — short-lived, no long-lived credentials stored
2. Runtime secrets: AWS Secrets Manager, GCP Secret Manager, or HashiCorp Vault — injected at start, never baked into images
3. Never store cloud credentials in CI/CD environment variables that persist between runs
4. Rotate any long-lived credentials on a schedule; eliminate them when possible

**Verification test:**
Are there long-lived cloud credentials in CI/CD secrets? If yes — migrate to workload identity.

---

## DEV9 — Observability Three Pillars from Day One

**ID:** DEV9
**Domain:** devops/sre
**Criticality:** C3 — MEDIUM
**Added:** 2026-06-11
**Source:** Charity Majors, Liz Fong-Jones, George Miranda — *Observability Engineering* (O'Reilly); honeycomb.io

---

**Triggers when:**
- Shipping any service to production
- Debugging a production issue without adequate data
- The question "what is this service doing right now?" can't be answered

**What to do:**
1. Structured logs: JSON format, with service name, trace ID, user context (not PII), severity
2. Metrics: labeled counters and histograms — latency, error rate, throughput, saturation
3. Distributed traces: trace ID propagated across service calls, spans for external calls
4. All three in place before first production traffic — not added after the first incident

**Verification test:**
For the last production issue: could it have been diagnosed using only the existing logs, metrics, and traces? If not — what was missing?

---

## DEV10 — Chaos Engineering Once Steady State Is Defined

**ID:** DEV10
**Domain:** devops/sre
**Criticality:** C4 — GROWTH
**Added:** 2026-06-11
**Source:** Principles of Chaos Engineering (principlesofchaos.org); Netflix Chaos Monkey; Gremlin

---

**Triggers when:**
- A service has been running in production for 3+ months
- Steady state metrics are well understood
- Disaster recovery has never been tested under real conditions
- Reliability claims have never been verified

**What to do:**
1. Define steady state: what do normal metrics look like?
2. Hypothesize: "if we kill one instance, the service will maintain steady state"
3. Inject failure: kill an instance, introduce latency, fail a dependency
4. Measure: does steady state hold?
5. Start in staging; move to production only with incident response plan ready

**Verification test:**
Has this service ever had a controlled failure injection? Is there a documented steady state definition?
