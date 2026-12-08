---
name: minimized-ppt
description: >-
  Apply the "图大字少字大" (big figures, sparse words, large type) academic
  presentation standard when creating, drafting, revising, or reviewing
  PowerPoint (.pptx) decks, Journal Club (JC) talks, lab progress updates, or
  course presentations. Enforces exact 16:9 typography floors, bullet-free copy,
  dual visual themes, progressive slide builds, and automated style + render gating.
---

# `minimized-ppt`: 图大字少字大 Academic Slide Standard

## 1. Hard Quantitative Budgets

- **Canvas**: `13.333" × 7.50"` (16:9 widescreen). If revising an existing deck with height `H` (e.g. `20" × 11.25"`), multiply all `pt` values below by `H / 7.5`.
- **Figure Dominance**: **45–75%** of slide area on data/evidence slides. Every interior slide carries a primary visual artifact (except Cover, Concept Overlay, or a structured 2×2 summary grid).
- **Text Budget**: Target **≤ 120 chars/slide** on figure slides (hard cap **≤ 200 chars**); **3–10 words / 1–2 short lines** per point. Structured 2×2 Take-Home cards may reach ~350–450 chars.
- **Whitespace**: Preserve **25–35%** breathing room; zero multi-sentence paragraph walls.

## 2. Typography & Copy Rules (`16:9 基准字号表`)

### Font Family
- **Primary Latin / English**: **`Arial`** across all slides (compatible with `Aptos`).
- **Chinese / Bilingual Parentheticals**: **`Microsoft YaHei`** (or `Noto Sans CJK SC`) paired with `Arial` — clean sans-serif only; replace `Calibri`, `等线`, and `宋体`.
- **Code / CLI** (only when essential): `Courier New` inside a structured panel; never leave unstyled CLI strings floating in corners.
- **Cover Exception**: Editorial serif allowed only on dark/illustrated feature covers.

### Normalized 16:9 (`13.333" × 7.50"`) Size Floor Table
| Zone / Role | Target Size | Hard Floor | Styling & Placement |
| :--- | :--- | :--- | :--- |
| Cover Title | `44–54 pt` Bold | `40 pt` | High-contrast hero block |
| Cover Subtitle / Meta | `24–28 pt` | `20 pt` | Regular/Bold, author & date clean |
| Top Banner Title (`白底通栏`, default) | `28–32 pt` Bold | `26 pt` | White `#FFFFFF` in `#004D80` bar (`0.75"` H); 3-slot grid: Roman section (L), title (C), page no. (R) in `#B9CADA` |
| Dark Archival Title (`深炭档馆`, optional) | `21–24 pt` Bold | `20 pt` | `#FFFCF3` declarative takeaway flush-left under `11 pt` Bold `#D8B67E` eyebrow + `11 pt` `#B8AEA0` `NN / TT` counter |
| Quick JC White Title (lightweight) | `28 pt` Bold | `26 pt` | Black top-left (`2 Results – PCA`) + optional `20 pt` bold takeaway + `14 pt` gray page no. bottom-right |
| In-Slide Subhead / Bottom Takeaway | `20–24 pt` Bold | `20 pt` | Major section lead up to `28 pt` Bold (`The Challenge:`); 1-line bottom conclusion |
| **Hero Inline Number / KPI Callout** | **`36–44 pt` Bold** | `32 pt` | Semantic accent color (`half`, `~190×`, `98.2%`, `First`) |
| **Body Text** | **`16–20 pt`** | **`16 pt`** | Prefer `18–20 pt` on sparse data/JC slides; **`1.35–1.5×`** line spacing (`150%` light, `118–135%` compact cards) |
| Compact Table / Secondary Label | `13.5–15 pt` | **`13 pt`** | Booktabs 3-line minimal tables or dense figure callouts only |
| Footer Citation | `11–13 pt` Italic | `11 pt` | `Author et al., Year, Journal.` bottom corner; omit if no external source; clean punctuation |

### Copywriting & Emphasis Mechanics
- **Default Language**: Match the presentation's target language (English or Chinese); for English academic decks, add Chinese parentheticals only for rare clinical/anatomical terms.
- **Bullet-Free by Default**: Replace standard PowerPoint bullets with standalone short phrases (`1.5×` spacing), arrow chains (`A → B → C`), a thick left vertical accent bar (`0.06"` W) beside a 1–2 line thesis, stacked giant KPI + 2–3 word label, or numbered badges (`01`–`04`).
- **Semantic Highlighting**: Bold + semantic accent color on **2–4 anchor keywords or numbers per slide**. Keep emphasis surgical: avoid full-line bolding, underlines, or neon colors (`#FFFF00`, `#FF25FF`).
- **Actionable Takeaway**: Pair every data slide with either a declarative action title (`深炭档馆`) or a bold `20–21 pt` 1-line bottom conclusion (`白底通栏`).

## 3. Visual Theme Selection

- **Default — `白底通栏` (Clean Navy-on-White)**: Pure `#FFFFFF` canvas, `#004D80` navy header & primary accent, `#28AA58` emerald positive/metric accent, `#D92D20` alert/constraint accent. Figures sit **borderless** on white; recolor self-made plots to the navy/blue/green palette.
- **Alternative — `深炭档馆` (Warm Dark Archival)**: Uniform `#14110E` / `#1C1713` dark canvas, `#FFFCF3` / `#EDE6D8` ivory text, `#D8B67E` warm gold primary, `#6EBFB5` teal supported/data, `#E07068` terracotta alert/rejected. Place light-background paper figures inside padded rounded-white cards (`#FFFFFF`, thin `#5E4E40` border); keep photos/cutouts borderless.

## 4. Six Layout Archetypes & Figure Guardrails

1. **Hero Figure + Giant KPIs**: Left 70–75% figure; right stacked `40 pt` colored KPI + `16 pt` short label; optional 1-line bottom takeaway.
2. **2-Panel Harmonized Comparison**: Side-by-side vector charts (~70% height) + bottom `21 pt` Bold 1-line conclusion.
3. **Top Wide Figure + Bottom 2-Column Takeaways**: Multi-panel figure spanning upper 50–55%; two color-headed short phrases below.
4. **Diagram/Evidence + Minimal Booktabs Table**: Left 60–65% architecture/evidence; right 3-line table (`13.5–15 pt`) + 2 short phrases.
5. **Progressive Build (`同页递进`)**: Duplicate the slide and freeze the logical page number to step-reveal items (or fade prior literature visuals to ~15% opacity under bold conceptual keywords) instead of fragile PowerPoint animations.
6. **Structured Text-Only Summary**: Use a 2×2 left-accent-bar grid with `01`–`04` badges + optional bottom bordered box — never naked `(1)`–`(5)` lists floating on empty space.

### Hard Visual Guardrails
- **Aspect Ratio**: Lock native aspect ratio on every image (`add_picture_fit`); never stretch or squish multi-panel plots.
- **Clean Content Canvas**: Keep data-slide backgrounds solid (`#FFFFFF` or uniform `#14110E`); never place textured parchment/landscape watermarks behind scientific figures.
- **Source Consistency**: Redraw workflows as clean native vectors; never mix dark-mode terminal screenshots, browser hover tooltips, or cartoon AI infographics with grayscale journal figures.
- **Scope Boundary**: This skill handles slide layout, typography, theme tokens, and audit gating only — it contains **no** scientific data plotting module. When plots or vector architecture diagrams need redrawing into matching palettes, delegate plotting to [`26kyo/plotting-skill`](https://github.com/26kyo/plotting-skill) (or your preferred plotting script) first.
- **Figure Hygiene**: Crop out embedded micro-KPI strips when elevating metrics to right-hand giant callouts; crop/re-plot illegible micro-font legends; ensure zero title-figure overlap, zero truncated headers, and zero stray placeholder characters.

## 5. Build & Verification Workflow

1. **Plan & Outline**: Pick `白底通栏` (default) or `深炭档馆`, lock `13.333" × 7.50"`, assign each slide an archetype, and verify every slide outline meets the ≤ 200 char budget and carries a takeaway.
2. **Construct Deck**: Load [references/design-tokens.md](./references/design-tokens.md) for exact hex tokens, inch coordinates, and `python-pptx` helpers; build `.pptx` via `uv run` or your Python environment.
3. **Automated Style Gate**: Run [scripts/audit_ppt_style.py](./scripts/audit_ppt_style.py):
   ```bash
   uv run scripts/audit_ppt_style.py <deck.pptx>
   # or: .venv/bin/python scripts/audit_ppt_style.py <deck.pptx>
   ```
   Resolve all `SMALL_TEXT`, `STRAY_FONT`, `ASPECT_SQUISH`, `STRAY_PH`, and unintended `TEXT_HEAVY`/`BULLET_WALL` flags before proceeding.
4. **Visual Gate (`视觉门禁`)**: Render slides to PNG (optionally via `26kyo/office-skill`'s `office_read.py --render`, or directly via `soffice --headless --convert-to pdf` + `pdftoppm -png`), inspect rendered PNGs to confirm zero clipping, overlap, truncation, or aesthetic clash, and clean up temporary preview folders afterwards. Done only when both `audit_ppt_style.py` and visual inspection pass.
