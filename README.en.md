<p align="center">
  <a href="README.md">简体中文</a> | <strong>English</strong>
</p>

# minimized-ppt

**A "Big Figures, Sparse Words, Large Type" (`图大字少字大`) academic PowerPoint design standard and automated style auditor for AI coding agents.**

Cross-platform across **Linux / WSL / macOS / Windows**. Encodes strict 16:9 typography floors, bullet-free copywriting, two cohesive color themes, slide-duplication progressive builds, and a mandatory script + visual render gate so agents stop generating bullet walls and default template clutter.

---

## Showcase (Sanitized Decks Built with This Skill)

<table>
  <tr>
    <td width="50%" align="center">
      <a href="assets/showcase-01-architecture.png"><img src="assets/showcase-01-architecture.png" alt="Vector System Architecture" width="100%"/></a><br/>
      <sub><b>1. Light Banner · 3-Stage Vector Architecture + Accent-Bar Columns</b><br/>Visual-first layout, borderless vector diagram, 16 pt+ concise takeaways</sub>
    </td>
    <td width="50%" align="center">
      <a href="assets/showcase-02-benchmark-kpi.png"><img src="assets/showcase-02-benchmark-kpi.png" alt="Benchmark Chart and Giant KPIs" width="100%"/></a><br/>
      <sub><b>2. 70/30 Hero Chart + Giant Colored KPIs + Bottom Takeaway</b><br/>Log-scale benchmark plot + 40 pt semantic metrics + 1-line conclusion</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <a href="assets/showcase-03-progressive-step.png"><img src="assets/showcase-03-progressive-step.png" alt="6-Step Progressive Stepper and Evidence Split" width="100%"/></a><br/>
      <sub><b>3. 6-Step Progressive Header + Zoomed Callout + JSON Panel</b><br/>Animation-free slide progression, high-contrast callout & rule strip</sub>
    </td>
    <td width="50%" align="center">
      <a href="assets/showcase-04-evidence-grid.png"><img src="assets/showcase-04-evidence-grid.png" alt="2x3 Visual Evidence Card Grid" width="100%"/></a><br/>
      <sub><b>4. Minimalist Header · 2×3 Visual Evidence Card Grid</b><br/>Crisp cropped examples + color-coded before/after checks</sub>
    </td>
  </tr>
</table>

---

## One-Prompt Install (Let Your Agent Install It)

Paste this prompt to your AI Agent (Antigravity, Claude Code, Codex, Cursor, etc.):

> Please read https://raw.githubusercontent.com/26kyo/minimized-ppt/main/AGENT_INSTALL.md , install the `minimized-ppt` skill for me, run the verification check, and report the result.

---

## Core Standard Overview (`13.333" × 7.50"` 16:9 Baseline)

| Dimension | Hard Budget & Design Rules |
| :--- | :--- |
| **Font Family** | **`Arial`** (or `Aptos`) for Latin; **`Microsoft YaHei`** / `Noto Sans CJK SC` for CJK; replace `Calibri`, `DengXian`, and `SimSun` |
| **Body Floor** | **`16–20 pt`** (**`16 pt` hard floor**, prefer `18–20 pt` on sparse slides), `1.35–1.5×` line spacing; compact tables/labels `≥ 13 pt` |
| **Hero Anchors** | Giant KPIs / inline hero words **`36–44 pt` Bold**; slide titles `28–32 pt` (Light Banner) or `21–24 pt` action title (Dark Archival) |
| **Figure & Text Ratio** | **45–75%** figure area on data slides; target `≤ 120` chars/slide (`≤ 200` hard cap); **25–35%** whitespace |
| **Bullet-Free Copy** | Replace bullet walls with short standalone phrases, arrow chains (`→`), vertical accent bars, `01–04` cards, or booktabs tables |
| **Dual Themes** | Default **`白底通栏` (Light Navy-on-White)**: `#FFFFFF` + `#004D80` banner + borderless figures<br>Optional **`深炭档馆` (Warm Dark Archival)**: `#14110E` canvas + padded rounded-white cards |
| **Dual Quality Gates** | 1) `audit_ppt_style.py` compact TSV flags (`SMALL_TEXT`, `TEXT_HEAVY`, `LOW_FIG`, `STRAY_FONT`, `ASPECT_SQUISH`, `STRAY_PH`, `BULLET_WALL`)<br>2) Render slides to PNG and inspect visually for zero clipping, overlap, or distortion |

---

## Manual Install & Tests

1. Copy `minimized-ppt/` into your agent's skills directory (e.g., `~/.gemini/config/skills/minimized-ppt`, `~/.claude/skills/minimized-ppt`, `~/.codex/skills/minimized-ppt`, or `~/.cursor/skills/minimized-ppt`).
2. **With [`uv`](https://docs.astral.sh/uv/) (recommended)**: PEP 723 dependencies are embedded in the script:
   ```bash
   uv run minimized-ppt/scripts/audit_ppt_style.py your_deck.pptx
   ```
3. **Without `uv`**:
   ```bash
   python3 -m venv minimized-ppt/.venv
   minimized-ppt/.venv/bin/pip install -r minimized-ppt/requirements.txt
   minimized-ppt/.venv/bin/python minimized-ppt/scripts/audit_ppt_style.py your_deck.pptx
   ```
4. **Run unit tests** (dynamically builds minimal `.pptx` fixtures in a temp directory):
   ```bash
   uv run --with python-pptx --with Pillow python3 -m unittest discover -s tests -v
   ```

---

## Scope, Optional Integrations & Credits

- **Scope Boundary**: Clean-room **MIT-licensed** implementation focused strictly on presentation layout, typography budgets, and audit gating. It does **not** bundle a scientific data plotting module.
- **Recommended Companion — [`26kyo/office-skill`](https://github.com/26kyo/office-skill) (optional)**: Provides `office_read.py --render` for token-compact `.pptx` inspection and one-command PNG visual gating (standard `LibreOffice` + `pdftoppm` works standalone as well).
- **Scientific Plotting (optional external workflow)**: When custom publication plots are needed in matching slide palettes, pair with any scientific plotting workflow (the author pairs it locally with a separate plotting skill inspired by `nature-figure` and [`ChenLiu-1996/figures4papers`](https://github.com/ChenLiu-1996/figures4papers); **no** code, templates, or third-party assets from those plotting projects are included in this repository).
- **Open-Source Dependencies**: `python-pptx` (MIT), `Pillow` (HPND), plus optional `LibreOffice` (MPL-2.0) and `Poppler` (GPL) for visual rendering.
