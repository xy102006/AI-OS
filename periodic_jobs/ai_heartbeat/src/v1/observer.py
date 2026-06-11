#!/usr/bin/env python3
"""
L1 Observer Agent — daily heartbeat.
Scans git changes in WORKSPACE_ROOT, extracts behavioral observations,
appends to contexts/memory/OBSERVATIONS.md in traffic-light format.

Runs daily at 11pm CT via cron. Idempotent: skips if today's entry exists.
"""
import os
import sys
import argparse
from datetime import datetime
from pathlib import Path

# Load .env from AIOS_ROOT
_repo_root = Path(__file__).resolve().parent.parent.parent.parent.parent
sys.path.insert(0, str(Path(__file__).parent))

try:
    from dotenv import load_dotenv
    load_dotenv(_repo_root / ".env")
except ImportError:
    pass  # python-dotenv optional; rely on shell env in cron

from ai_client import create_client

AIOS_ROOT      = Path(os.environ.get("AIOS_ROOT",      str(_repo_root)))
WORKSPACE_ROOT = Path(os.environ.get("WORKSPACE_ROOT", "/Users/xyang/Mywork_vscode"))
KB_PATH        = AIOS_ROOT / "periodic_jobs/ai_heartbeat/docs/KNOWLEDGE_BASE.md"
OBS_PATH       = AIOS_ROOT / "contexts/memory/OBSERVATIONS.md"

PROMPT_TEMPLATE = """\
You are the L1 Observer agent for an AI OS heartbeat system.

Your job: scan recent git activity in the workspace and extract behavioral observations about the developer's working patterns, skills growth, and coding behavior. Persist the observations to disk.

=== PATHS ===
SOP / Knowledge Base : {kb_path}
Workspace root       : {workspace_root}
Observations file    : {obs_path}
Target date          : {target_date}

=== STEP 1 — READ THE SOP ===
Read the Knowledge Base file at the path above. It defines the observation format, traffic-light rules (🔴/🟡/🟢), and what makes a good observation.

=== STEP 2 — IDEMPOTENCY CHECK ===
Read {obs_path}. If a "Date: {target_date}" entry already exists, stop immediately and respond:
  "Idempotent skip: entry for {target_date} already exists in OBSERVATIONS.md"
Do NOT write anything.

=== STEP 3 — SCAN GIT CHANGES ===
Run git commands to scan changes in {workspace_root} from {target_date}:
  git -C {workspace_root} log --since="{target_date} 00:00:00" --until="{target_date} 23:59:59" --all --oneline
  git -C {workspace_root} diff --stat HEAD~1 HEAD 2>/dev/null || true

Explore subdirectories if they are separate git repos:
  find {workspace_root} -maxdepth 2 -name ".git" -type d

For each repo with activity, run:
  git -C <repo_path> log --since="{target_date} 00:00:00" --oneline --all

=== STEP 4 — WRITE OBSERVATIONS ===
Append to {obs_path} using this format (see SOP for full spec):

  Date: {target_date}

  🔴/🟡/🟢 [Domain] Brief title of observation
  - Context: what happened
  - Signal: what this tells us about the developer
  - Potential axiom: (optional) if this could become a rule

Use shell append to avoid loading the full file:
  Use the Write/Edit tool to append to the file, or use bash: echo "..." >> {obs_path}

Domains: engineering, debugging, shipping, communication, product, testing, research

=== STEP 5 — SCOPE CONSTRAINT ===
You are L1 ONLY. Do NOT:
- Modify any files in {aios_root}/rules/
- Promote observations to axioms or soul/user/communication files
- Perform garbage collection

That is L2 Reflector's job (runs weekly).

=== STEP 6 — REPORT ===
When done, briefly summarize: how many observations you wrote and their priority levels.
""".strip()


def main():
    parser = argparse.ArgumentParser(description="L1 Observer Agent — daily heartbeat")
    parser.add_argument(
        "date", nargs="?",
        default=datetime.now().strftime("%Y-%m-%d"),
        help="Target date YYYY-MM-DD (default: today)",
    )
    parser.add_argument(
        "--dry-run", action="store_true",
        help="Print the prompt without running the agent",
    )
    args = parser.parse_args()

    target_date = args.date

    # Idempotency: fast-path check before invoking agent
    if OBS_PATH.exists():
        content = OBS_PATH.read_text(encoding="utf-8")
        if f"Date: {target_date}" in content:
            print(f"Idempotent skip: entry for {target_date} already exists in OBSERVATIONS.md")
            return

    prompt = PROMPT_TEMPLATE.format(
        kb_path=KB_PATH,
        workspace_root=WORKSPACE_ROOT,
        obs_path=OBS_PATH,
        target_date=target_date,
        aios_root=AIOS_ROOT,
    )

    if args.dry_run:
        print("=== DRY RUN — prompt that would be sent to agent ===")
        print(prompt)
        return

    print(f"[observer] Running L1 Observer for {target_date}...")
    client = create_client()
    response = client.run_agent(prompt)
    print("[observer] Agent complete.")
    print(response)


if __name__ == "__main__":
    main()
