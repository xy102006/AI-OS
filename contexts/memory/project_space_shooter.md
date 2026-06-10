---
name: project-space-shooter
description: "Space shooter game at /Users/xyang/Mywork_vscode/space shooter game — Phaser 3 + Vite, milestone tracker and architecture notes"
metadata: 
  node_type: memory
  type: project
  originSessionId: 29d1585e-eb66-4452-bc51-1676781d3840
---

Vite dev server runs on port 5173 (5174 if 5173 busy). Playwright test browser: `/Users/xyang/Library/Caches/ms-playwright/chromium-1223/chrome-mac-arm64/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing` with gstack playwright at `/Users/xyang/.claude/skills/gstack/node_modules/playwright`.

**Milestone status:**
- M1 (core mechanics): COMPLETE — fly, shoot, die, score
- M1 fixes: COMPLETE — death overlay (YOU DIED), difficulty selector (Easy/Normal/Hard), gradual ramp
- M2 (level progression): COMPLETE — WaveManager (3 scripted levels), boss with 2 phases, 5 powerup types + PowerupManager, VictoryScene level chaining, BossIntroScene

**M3 still needed:** particles, pause (P key), high score persistence (already started via localStorage), bomb counter max 3, mobile touch controls, asteroids hazard, sound settings, post-FX vignette.

**Why:** audio files are not yet provided by user — game runs silently without crashing (null-safe guards throughout, loaderror suppressed in PreloadScene).

**How to apply:** When asked to continue or fix the game, read current file state first; M2 architecture is solid.
