# Axioms: Shipping

---

## SHP-001 — Feature Flags: Merge Now, Release Later

**ID:** SHP-001
**Domain:** shipping
**Added:** 2026-06-10
**Source:** Martin Fowler — Feature Toggles (martinfowler.com/articles/feature-toggles.html); Google and Facebook CI/CD practices; LaunchDarkly best practices

---

**Triggers when:**
- A feature takes more than 1–2 days to build
- Multiple features are being developed in parallel
- A feature is risky or needs controlled rollout
- The phrase "we'll merge when it's done" appears in planning

**What to do:**
1. Wrap incomplete features in a feature flag from day one — code merges to main immediately, feature is off until ready
2. Flag naming: descriptive and removable — `enable_image_personalization`, not `flag_001`
3. Gate the flag at the entry point only — not scattered throughout the code
4. Remove the flag once the feature is fully rolled out — flag debt accumulates fast
5. For risky features: roll out to 1% → 10% → 50% → 100% with monitoring at each stage

**What NOT to do:**
- Keep branches open for weeks because "the feature isn't ready to merge"
- Wrap too much code in a flag — the flag should gate a user experience, not toggle internal logic
- Leave old flags in the code after rollout — they become dead code mines
- Roll out to 100% without a staged rollout for anything touching payments, auth, or core flows

**Verification test:**
Is any feature currently on a branch more than 2 days old? If yes — is it behind a flag? If not — it should be.

---

## SHP-002 — Ship Small, Get Signal, Iterate

**ID:** SHP-002
**Domain:** shipping
**Added:** 2026-06-10
**Source:** Sam Parr & Shaan Puri — My First Million (launch and learn); Alex Hormozi — *$100M Offers* (offer testing before scaling); Eric Ries — *Lean Startup* (build-measure-learn loop)

---

**Triggers when:**
- About to launch a new product, feature, or business
- A launch is being delayed because "it's not ready"
- The scope of a launch keeps expanding
- Xiaozhe is in "polish before launch" mode
- The question is "when should we ship?"

**What to do:**
1. Define the minimum shippable thing — the version that lets you get signal, not the version you're proud of
2. Ship before it feels ready. Waiting for "ready" means waiting for a feeling, not a standard. The standard is: "Can users do the core thing this is supposed to do?"
3. Set a hard ship date. Work backward from it. Scope to fit. Don't scope-in and push the date.
4. Get signal immediately after ship: talk to users, watch recordings, read data. Don't wait for a sprint cycle.
5. Iterate on the signal. Second ship is always better than first ship because you have real data.

**What NOT to do:**
- Polish before validating — polish is for after PMF
- Wait until all features are ready before launching any of them
- Ship without a plan to get immediate user feedback (how will you know if it worked?)
- Treat launch as an end state — launch is a beginning, not a finish line

**Examples:**
- In a content product: ship with a minimal set of categories. Watch how users interact. Before expanding, find out what drove or blocked engagement with the initial set.
- In a newsletter or content series: ship the first issue before the "perfect format" is figured out. Send to a small audience. Read the responses. Adjust.

**Verification test:**
Before any launch: "What is the one thing we're trying to learn from this ship?" If there's no learning objective — add one. "Ship and see what happens" is not a learning objective.
