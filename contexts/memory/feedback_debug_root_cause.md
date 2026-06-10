---
name: feedback-debug-root-cause
description: "Require causal evidence (stack trace, property trap) before writing any fix; symptom-chasing loops are a failure mode"
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 29d1585e-eb66-4452-bc51-1676781d3840
---

Before writing a fix, obtain proof of the exact execution path that creates the bad state — a stack trace, a property trap (Object.defineProperty), or a breakpoint. Console.log values show *what* (correlation); stack traces show *why* (causality). Without causality evidence, fixes address symptoms and the bad state recurs on the next trigger.

**Why:** In the space shooter project, player body was being disabled on every enemy bullet hit due to a Phaser callback argument order quirk. Multiple respawn and i-frame fixes were applied before obtaining a stack trace that showed `collideSpriteVsGroup → CollisionManager.js:17 → disableBody(player)`. The trace made the root cause unambiguous in seconds. All prior fixes were wasted effort.

**How to apply:**
- When a fix doesn't hold across attempts: stop adding fixes, add instrumentation instead.
- For "how did this state get set?" questions: use `Object.defineProperty` setter traps, not console.log polling.
- After a fix, ask: "can the original code path still re-create this bad state?" If yes, the root cause is still present.
- Verify third-party API contracts (argument order, callback signatures) before assuming they work as expected — read source or check with a stack trace.

**Phaser scene transition bugs — mandatory first step:**
Before touching ANY code in a "scene doesn't transition" bug: wrap the destination scene's `create()` in try-catch with `console.error`. Get the stack trace first. The crash in `create()` is what prevents the scene from appearing — fixing the caller (the scene that calls `scene.start()`) is wasted effort if the destination is crashing.

**Confirmed suspect = follow through:**
If code inspection identifies a bug candidate (e.g. "HUDScene has stale listeners — no cleanup"), treat it as confirmed until ruled out by evidence. Do not deprioritize a known suspect in favor of simpler fixes elsewhere. "I know about it" is not a fix — it's a liability if it turns out to be the real cause.
