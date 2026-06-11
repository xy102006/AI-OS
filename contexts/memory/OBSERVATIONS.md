# OBSERVATIONS.md

This file is written by `periodic_jobs/ai_heartbeat/src/v0/observer.py` (daily, 11pm CT).

Each entry is tagged 🔴 High / 🟡 Medium / 🟢 Low based on reuse value and behavioral significance.

Format:
```
Date: YYYY-MM-DD

🔴/🟡/🟢 [Domain] Observation
- Context: what was happening
- Signal: what this tells us
- Potential axiom: proposed principle (if high-value)
```

---

<!-- Observer writes below this line -->

Date: 2026-06-10

🟡 [debugging] Diagnosed removeAllListeners() as cross-level state corruption root cause
- Context: 4th commit (11:10 AM) isolated that calling removeAllListeners() during scene shutdown was destroying event listeners for subsequent levels, breaking Level 2 joystick
- Signal: Developer can trace event listener lifecycle bugs in Phaser/JS — non-obvious teardown ordering issue correctly identified and surgically fixed (14 lines changed in GameScene.js)
- Potential axiom: In Phaser multi-scene games, prefer targeted removeListener() over removeAllListeners() in shutdown hooks to avoid cross-scene state leakage.

🟢 [engineering] User-persona-anchored design decision (target: kids 6–10)
- Context: feat commit message explicitly frames auto-fire + full-screen joystick as design choices for a 6–10 year old user persona; BOMB button given 88×88 hit area and emoji label
- Signal: Developer anchors UX decisions to a concrete demographic, not abstract preference — shows product thinking alongside implementation.

🟢 [testing] E2E tests updated in-band with feature and fix commits
- Context: tests/e2e/phase5/touchControls.spec.js modified in the feat commit (new auto-fire + full-screen tests) and again in the BOMB button fix commit — not deferred to a separate PR
- Signal: Test discipline is maintained even during midnight rapid-iteration sessions; tests treated as part of the feature, not a follow-on task.
