# Agent Installation Guide (`AGENT_INSTALL.md`)

> Instructions for AI coding agents (Antigravity, Claude Code, Codex, Cursor, Windsurf, etc.) to install and verify the `minimized-ppt` skill automatically on behalf of the user.

## Step 1: Locate Your Agent's Skills Directory

Detect the active agent environment and pick the matching skills root (ask the user only if ambiguous):

| Agent / Tool | Typical Global Skills Directory |
| :--- | :--- |
| Antigravity | `~/.gemini/config/skills/` |
| Claude Code | `~/.claude/skills/` |
| Codex | `~/.codex/skills/` |
| Cursor | `~/.cursor/skills/` |
| Project-local (any agent) | `<project>/.agents/skills/` or `<project>/.claude/skills/` |

Target directory for this skill: `<SKILLS_DIR>/minimized-ppt`.

## Step 2: Fetch & Copy the `minimized-ppt/` Folder

Clone this repository into a temporary folder and copy `minimized-ppt/` into `<SKILLS_DIR>/minimized-ppt`:

```bash
git clone --depth 1 https://github.com/26kyo/minimized-ppt.git /tmp/minimized-ppt-install
mkdir -p "<SKILLS_DIR>"
cp -r /tmp/minimized-ppt-install/minimized-ppt "<SKILLS_DIR>/minimized-ppt"
rm -rf /tmp/minimized-ppt-install
```

*(On Windows PowerShell, use `Copy-Item -Recurse` into the user's home skills path.)*

If `<SKILLS_DIR>/minimized-ppt` already exists, confirm with the user before overwriting.

## Step 3: Set Up the Python Runtime

1. Check if `uv` is available (`uv --version`):
   - **If `uv` is installed**: no virtual environment is needed. `minimized-ppt/scripts/audit_ppt_style.py` contains PEP 723 inline dependencies (`python-pptx`, `Pillow`) and runs directly via `uv run`.
   - **If `uv` is NOT installed**: create a self-contained venv inside the skill folder:
     ```bash
     python3 -m venv "<SKILLS_DIR>/minimized-ppt/.venv"
     "<SKILLS_DIR>/minimized-ppt/.venv/bin/pip" install -r "<SKILLS_DIR>/minimized-ppt/requirements.txt"
     ```
     *(Windows: `"<SKILLS_DIR>\minimized-ppt\.venv\Scripts\pip.exe" install -r "<SKILLS_DIR>\minimized-ppt\requirements.txt"`)*

## Step 4: Verify Installation & Optional Pairing

1. Verify the style auditor runs cleanly:
   ```bash
   uv run "<SKILLS_DIR>/minimized-ppt/scripts/audit_ppt_style.py" 2>&1 || true
   ```
   *(Expected: prints `Usage: audit_ppt_style.py <deck.pptx>` with zero `ModuleNotFoundError`.)*
2. **Optional visual render gate dependencies**:
   - Check whether `soffice` (LibreOffice) and `pdftoppm` (Poppler) are installed for PNG visual inspection.
   - Optionally pair with [`26kyo/office-skill`](https://github.com/26kyo/office-skill) for one-command `office_read.py --render` previews and token-compact `.pptx` inspection.
   - If the user also generates custom publication charts or vector diagrams to embed in slides, optionally pair with [`26kyo/plotting-skill`](https://github.com/26kyo/plotting-skill) (not bundled in this repository).

## Step 5: Report Completion

Confirm to the user:
1. Where the skill was installed (`<SKILLS_DIR>/minimized-ppt`).
2. Which runtime mode is active (`uv run` or `.venv`).
3. Whether `soffice`/`pdftoppm` (and optional `office-skill`) are ready for visual render gating.
