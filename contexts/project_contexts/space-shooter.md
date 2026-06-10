# Project: Space Shooter

**Tech stack:** Phaser 3 + Vite  
**Location:** `/Users/xyang/Mywork_vscode/space shooter game`  
**Dev server:** Port 5173 (5174 if busy)

## Milestone Status

| Milestone | Status | Notes |
|-----------|--------|-------|
| M1 — Core mechanics | COMPLETE | Fly, shoot, die, score |
| M1 fixes | COMPLETE | YOU DIED overlay, difficulty selector (Easy/Normal/Hard), gradual ramp |
| M2 — Level progression | COMPLETE | WaveManager (3 scripted levels), boss with 2 phases, 5 powerup types + PowerupManager, VictoryScene level chaining, BossIntroScene |
| M3 — Polish + mobile | NOT STARTED | See below |

## M3 Remaining

- Particles
- Pause (P key)
- High score persistence (localStorage, already started)
- Bomb counter max 3
- Mobile touch controls
- Asteroids hazard
- Sound settings
- Post-FX vignette
- Audio files not yet provided — game runs silently, null-safe guards in place

## Key Lessons Learned (from debugging sessions)

**Root cause first, always.** Player body was being disabled on every enemy bullet hit due to a Phaser callback argument order quirk. Multiple respawn and i-frame fixes were tried before a stack trace showed `collideSpriteVsGroup → CollisionManager.js:17 → disableBody(player)`. The trace made root cause unambiguous in seconds.

This principle is now encoded in `rules/axioms/debugging.md` as ENG-001.

## Playwright Test Config

Browser: `/Users/xyang/Library/Caches/ms-playwright/chromium-1223/chrome-mac-arm64/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing`  
GStack playwright: `/Users/xyang/.claude/skills/gstack/node_modules/playwright`

## Next Session Start

Read current file state first before coding. M2 architecture is solid — don't refactor without reason.
