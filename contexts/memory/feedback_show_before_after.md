---
name: feedback-show-before-after
description: Always show before/after diffs when presenting plan or file changes for review — never make changes and immediately proceed without showing what changed
metadata:
  type: feedback
---

When presenting changes to the plan file (or any file being reviewed), always show the before and after clearly so Xiaozhe can read the diff and comment on specific sections.

**Why:** Xiaozhe cannot tell what changed without a before/after view. Jumping straight to ExitPlanMode after making changes forces him to re-read the whole plan to find what was added/modified. This has happened twice.

**How to apply:**
- After editing the plan file, always show: "Here's what changed:" followed by a clear before/after
- Format: old text (strikethrough or labeled BEFORE) → new text (labeled AFTER)
- For large additions, show the full new section under "ADDED:" so he can scan it
- Only call ExitPlanMode after showing the diff and giving him a chance to comment
- Same applies to any file being presented for approval before execution (SOUL.md, COMMUNICATION.md, etc.)
