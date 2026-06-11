# Axioms: Debugging

---

## ENG-001 — Obtain Causal Evidence Before Writing Any Fix

**ID:** ENG-001  
**Domain:** engineering/debugging  
**Added:** 2026-06-10  
**Last validated:** 2026-06-10  
**Source:** Distilled from a game project debugging case (player invincibility bug); validated against mobile build debugging failures; complements ENG-005 and ENG-006  

---

**Triggers when:**
- A bug recurs after a fix has been applied
- The bug is in unfamiliar territory (new library, new system, new codebase area)
- You're about to write a fix based on reading code alone, without a trace
- You've applied more than one fix to the same symptom without resolving it
- The error message or visible symptom could have multiple causes
- A scene, component, or feature "doesn't work" without a specific error
- Mobile build failure, environment-specific behavior, or platform-specific bug

**What to do:**
1. STOP writing fixes
2. Add instrumentation: `Object.defineProperty` setter trap (for "how did this value change?"), try-catch with `console.error` in the crash point (for "what throws?"), or a stack trace trigger at the suspected entry point
3. Get a stack trace that shows the exact execution path creating the bad state
4. Read the trace. Identify the root cause — not the symptom, not the entry point, the CAUSE
5. Write the fix for the cause. Not the symptom.
6. Ask: "Can the original code path still re-create this bad state after my fix?" If yes, the root cause is still present

**What NOT to do:**
- Do not apply multiple sequential fixes to the same symptom without getting a trace first
- Do not read code and guess — guesses cost time; traces cost seconds
- Do not fix the caller when the callee is crashing (e.g., fix the scene that calls `scene.start()` when the destination scene's `create()` is throwing)
- Do not treat `console.log` of values as equivalent to a stack trace — values show WHAT (correlation), traces show WHY (causality)
- Do not skip this process because the area seems familiar

**Specific application — Phaser scene transition bugs:**  
Before touching ANY code in a "scene doesn't transition" bug: wrap the destination scene's `create()` in try-catch with `console.error`. Get the stack trace first. The crash in `create()` is what prevents the scene from appearing — fixing the caller is wasted effort if the destination is crashing.

**Specific application — third-party library bugs:**  
Verify API contracts (argument order, callback signatures) before assuming they work as expected. Read source or check with a stack trace. Phaser's collision callback passes `(object1, object2)` but the meaning depends on which call triggered it.

**Examples:**

*Game engine — player state bug (canonical case):*  
Player invincibility was being removed on every bullet hit. Multiple respawn and i-frame fixes were applied. Root cause discovered via stack trace: `collideSpriteVsGroup → CollisionManager.js:17 → disableBody(player)`. The trace made it unambiguous in seconds. All prior fixes were addressing symptoms.

*Mobile build — behavioral divergence:*  
Mobile build exhibited different behavior from desktop. Instead of reading code and guessing environmental differences, the correct first step was: add try-catch around the suspected divergence point, trigger the mobile-specific code path, get a trace. Skipping this led to multiple failed fixes.

**Verification test:**  
After applying a fix: can you re-trigger the original failure condition? If yes — the root cause is still present. A fix that can't pass this check isn't a fix.

---

## ENG-005 — Reverse Debug Mindset: Start From the Desired End State

**ID:** ENG-005
**Domain:** engineering/debugging
**Added:** 2026-06-10
**Source:** context-infrastructure M02 (adapted); complements ENG-001

---

**Triggers when:**
- Debugging feels like chasing a moving target — each fix reveals a new symptom
- The system's current behavior is understood but the gap to correct behavior is unclear
- Multiple sequential fixes have been applied without convergence
- It's unclear what "fixed" actually looks like

**What to do:**
1. Define the desired end state concretely: "The system should do X when Y happens." Write it down.
2. Verify the desired state is achievable: is there any evidence it ever worked correctly? What does a working example look like?
3. Work backward from desired state: "For the system to produce X, what must be true at step N-1? At step N-2?"
4. Find the exact divergence point: where does the actual execution path depart from the path required to reach the desired state?
5. Fix the divergence point — not the symptom observed at the surface.

**What NOT to do:**
- Start debugging by asking "what went wrong?" — this orients toward the symptom, not the destination
- Fix toward "less broken" without defining "fixed" first
- Chase symptoms backward without anchoring to what the successful path requires

**Why this complements ENG-001:**
ENG-001 says "get causal evidence before writing any fix." ENG-005 says "define the destination before running." Both are required for systematic debugging. ENG-001 prevents guessing the mechanism; ENG-005 prevents optimizing toward the wrong goal.

**Examples:**
- In a game: instead of "why isn't the enemy spawning?" ask "what does correct enemy spawning look like? What must be true in the update loop for that to happen? Where does the actual execution diverge?"
- In an API integration: instead of "why doesn't the data load?" ask "what does a successful response look like? What must be true in the fetch call for that response to arrive?"

**Verification test:**
Before writing a fix: can you describe the desired end state in one sentence without reference to the current broken behavior? If not — define the destination first.

---

## ENG-006 — Systematic Debugging: Hypothesis Testing

**ID:** ENG-006
**Domain:** engineering/debugging
**Added:** 2026-06-10
**Source:** context-infrastructure X02 (adapted); complements ENG-001 and ENG-005

---

**Triggers when:**
- The root cause is not immediately obvious
- Multiple possible explanations exist
- A fix was applied but the behavior didn't change
- "I think it might be..." reasoning is guiding the approach

**What to do:**
1. Form a hypothesis: "I believe the root cause is X because Y."
2. Design the minimal test to confirm or refute this specific hypothesis — not a general investigation, a targeted probe.
3. Execute the test and observe the result.
4. If the test confirms: fix the identified root cause. If it refutes: revise the hypothesis and repeat.
5. Never apply a fix before the hypothesis is confirmed by a test.

**What NOT to do:**
- Apply fixes based on hunches and watch if anything changes
- Run a test that can't actually distinguish between two competing hypotheses
- Confirm the hypothesis by looking for supporting evidence — design the test to refute it. If it can't be refuted, it's not confirmed.
- Skip the test because "I'm pretty sure about this one"

**Examples:**
- "The scene transition isn't working — hypothesis: destination scene's `create()` is throwing." Test: wrap `create()` in try-catch. If no exception caught → hypothesis refuted, revise. If exception caught → hypothesis confirmed, fix the crash.
- "API call failing — hypothesis: wrong endpoint URL." Test: log the exact URL being called before the request. Compare to documented endpoint.

**Verification test:**
Before applying any fix: can you name the hypothesis being tested and the specific observation that would confirm or refute it? If you can't answer both — the debugging is still in the hunch phase.
