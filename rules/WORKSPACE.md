# WORKSPACE.md — File Routing Table

Before searching for any file, check this table. A quick lookup here tells you exactly where to look — no broad glob/grep needed.

If you discover a new directory or project not listed here, add it.

---

## Primary Directories

| Location | What Lives Here |
|----------|----------------|
| `~/ai-os/` | Everything OS-related: rules, axioms, skills, contexts, session notes, trust ledger, all memory |
| `~/Mywork_vscode/` | All coding projects |
| `~/Documents/` | Personal documents (PDFs, reference docs, contracts, etc.) |
| `~/.claude/` | Claude Code settings; auto-memory is a symlink → `~/ai-os/contexts/memory/` |

---

## ~/ai-os/ Subdirectory Map

| Path | Contents |
|------|---------|
| `~/ai-os/rules/` | Identity (SOUL.md), user profile (USER.md), communication rules (COMMUNICATION.md), this file |
| `~/ai-os/rules/axioms/` | Decision principles — indexed in INDEX.md |
| `~/ai-os/rules/skills/` | Skill files: workflows, best practices, protocols |
| `~/ai-os/contexts/memory/` | Trust ledger, observations log; also the target of the Claude Code auto-memory symlink |
| `~/ai-os/contexts/session_notes/` | Per-session notes (YYYY-MM-DD-topic.md) |
| `~/ai-os/contexts/project_contexts/` | Active project state files |
| `~/ai-os/contexts/survey_sessions/` | Deep research survey reports |
| `~/ai-os/periodic_jobs/` | Observer and reflector automation scripts |

---

## ~/Mywork_vscode/ Projects

All active coding projects live here. Run `ls ~/Mywork_vscode/` to see current projects.

---

## Document Lookup Protocol

When you need a document (PDF, reference doc, contract, etc.) that isn't in a coding project:

1. Check `~/Documents/` first
2. If not found — **ask Xiaozhe to place it in `~/Documents/`** before proceeding

Do not search blindly across the filesystem. Ask and wait.

---

## Memory System Routing

Claude Code auto-memory reads from `~/.claude/projects/-Users-xyang-Mywork-vscode/memory/`, which is a symlink to `~/ai-os/contexts/memory/`. All memory files are physically stored in `~/ai-os/` and tracked in git.

When writing new memory entries:
- Write files to `~/ai-os/contexts/memory/`
- Update `~/ai-os/contexts/memory/MEMORY.md` index
