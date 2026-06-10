# Axioms: Debugging

---

## ENG-001 — Obtain Causal Evidence Before Writing Any Fix

**ID:** ENG-001  
**Domain:** engineering/debugging  
**Added:** 2026-06-10  
**Last validated:** 2026-06-10  
**Source:** Space shooter project (session 2024), distilled from player invincibility bug; validated against mobile build debugging failures  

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

*Space shooter — player invincibility bug (the canonical case):*  
Player was getting invincibility removed on every bullet hit. Multiple respawn and i-frame fixes were applied. Root cause discovered via stack trace: `collideSpriteVsGroup → CollisionManager.js:17 → disableBody(player)`. The trace made it unambiguous in seconds. All prior fixes were addressing symptoms.

*Mobile build — behavioral divergence:*  
Mobile build exhibited different behavior from desktop. Instead of reading code and guessing environmental differences, the correct first step was: add try-catch around the suspected divergence point, trigger the mobile-specific code path, get a trace. Skipping this led to multiple failed fixes.

**Verification test:**  
After applying a fix: can you re-trigger the original failure condition? If yes — the root cause is still present. A fix that can't pass this check isn't a fix.
