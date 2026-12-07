# `minimized-ppt` Design Tokens, Geometry & `python-pptx` Recipes

## 1. Exact Hex Palettes

### Mode A: `白底通栏` (Default — Clean Navy-on-White)
| Token | Hex | Usage |
| :--- | :--- | :--- |
| `bg` | `#FFFFFF` | Pure white canvas; figures sit borderless |
| `header_bg` | `#004D80` | Full-bleed top banner fill & primary accent |
| `header_muted` | `#B9CADA` | Roman section (`I`/`II`/`III`) & logical page number in banner |
| `header_fg` | `#FFFFFF` | Bold section + regular subtitle in banner |
| `text_primary` | `#000000` | Body copy, subheadings, bottom takeaways |
| `accent_primary` | `#004D80` | Inline hero words/KPIs (`half`, `0.916`, `0.849`) |
| `accent_positive` | `#28AA58` | Positive KPIs / high-accuracy metrics (`73.9%`, `98.2%`, `~190×`) |
| `accent_alert` | `#D92D20` | Hardware/constraint limits (`256 KB`), warnings |
| `muted_gray` | `#667085` | Secondary axis/caption labels (`#D0D0D0` only on dark/dimmed overlays) |
| `table_tint` | `#F2F7FB` | Subtle highlight row / light card tint (`#F1F9F4` for green tint) |

### Mode B: `深炭档馆` (Alternative — Warm Dark Archival)
| Token | Hex | Usage |
| :--- | :--- | :--- |
| `bg` | `#14110E` | Uniform deep warm charcoal canvas (`#1C1713` secondary dark) |
| `surface_card` | `#FFFFFF` | Rounded-corner backing card for light-bg paper figures |
| `card_border` | `#5E4E40` | Thin `0.75–1 pt` outline on white figure cards & dark callout boxes |
| `text_title` | `#FFFCF3` | Warm ivory slide titles & headings |
| `text_body` | `#EDE6D8` | Warm cream body text |
| `text_muted` | `#B8AEA0` | Slide counter (`06 / 18`), footer citation, secondary notes |
| `accent_gold` | `#D8B67E` | Eyebrow breadcrumb, primary highlights, `01` badge |
| `accent_teal` | `#6EBFB5` | Quantitative/supported highlights, `02` badge |
| `accent_crimson` | `#E07068` | Alert/rejected/key contrast (`#AE4643` thin divider accent) |

---

## 2. Normalized Layout Coordinates (`13.333" × 7.50"`)

### Mode A Header & Safe Area (`白底通栏`)
- **Top banner rect**: `(0.00, 0.00, 13.333, 0.75)`, fill `#004D80`, no line.
- **Roman section (L)**: `(0.75, 0.05, 0.70, 0.65)`, `30–32 pt` Bold `#B9CADA`, left-aligned.
- **Section + Subtitle (C)**: `(2.80, 0.05, 7.73, 0.65)`, `30–32 pt` Bold+Regular `#FFFFFF`, centered.
- **Page number (R)**: `(11.80, 0.05, 0.80, 0.65)`, `30–32 pt` Bold `#B9CADA`, right-aligned.
- **Content safe box**: `x = 0.40 .. 12.93`, `y = 0.95 .. 6.85` (leaves `y = 6.55..7.05` for bottom takeaway and `y = 7.10..7.40` for citation).

### Mode B Header & Cards (`深炭档馆`)
- **Eyebrow**: `(0.75, 0.16, 9.80, 0.25)`, `11 pt` Bold `#D8B67E` uppercase (`03  RESULTS  ·  TOPIC`).
- **Counter**: `(11.85, 0.16, 0.75, 0.25)`, `11 pt` `#B8AEA0` right-aligned (`06 / 18`).
- **Action title**: `(0.75, 0.44, 11.80, 0.50)`, `21–24 pt` Bold `#FFFCF3` flush-left with eyebrow.
- **Divider hairline**: `(0.75, 1.02, 11.83, 0.015)` subtle `#5E4E40` + short left accent `(0.75, 1.01, 0.85, 0.03)` `#AE4643`.
- **White figure card**: `ROUNDED_RECTANGLE` (`adjustments[0] = 0.03`), fill `#FFFFFF`, line `#5E4E40` `0.75 pt`; place image inside with **`0.12"` padding** on all 4 sides.
- **Vertical accent bar**: `RECTANGLE` `width = 0.06"` placed `0.15"` left of a 1–2 line thesis block.
- **2×2 Take-Home Grid**: Cards at `x = 0.75 / 6.85` (`w = 5.75"`), `y = 1.40 / 3.70` (`h = 2.05"`), `01`–`04` badge (`0.42" × 0.36"`) + `14–16 pt` text; bottom callout box at `(0.75, 6.10, 11.83, 0.65)`.

### Standard Content Split Geometries
- **70/30 Hero + KPI**: Figure `(0.35, 1.05, 9.20, 5.35)` | KPI stack `x = 9.85, w = 3.10"` at `y = 1.50, 2.85, 4.20, 5.55` | Bottom takeaway `(0.50, 6.60, 8.80, 0.45)`.
- **50/50 2-Panel**: Left fig `(0.40, 1.15, 6.05, 5.10)` | Right fig `(6.85, 1.15, 6.05, 5.10)` | Bottom takeaway `(0.50, 6.55, 12.30, 0.45)`.
- **55/45 Top-Fig + 2-Col**: Top fig `(0.65, 1.15, 12.00, 3.65)` | Col 1 `(0.65, 5.05, 5.75, 1.80)` | Col 2 `(6.90, 5.05, 5.75, 1.80)`.
- **62/38 Diagram + Table**: Left fig `(0.35, 1.25, 8.10, 5.45)` | Right table `(8.75, 1.35, 4.15, 2.30)` + phrases `(8.75, 4.00, 4.15, 2.50)`.

---

## 3. `python-pptx` Implementation Recipes

```python
from PIL import Image
from pptx.util import Inches, Pt
from pptx.oxml.ns import qn
from pptx.oxml import parse_xml

def set_run_font(run, name="Arial", ea_name="Microsoft YaHei", size_pt=18, bold=False, color=None):
    run.font.name = name
    run.font.size = Pt(size_pt)
    run.font.bold = bold
    if color is not None:
        run.font.color.rgb = color
    rPr = run._r.get_or_add_rPr()
    for tag in ("a:latin", "a:ea", "a:cs"):
        el = rPr.find(qn(tag))
        if el is None:
            el = parse_xml(f'<{tag} xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"/>')
            rPr.append(el)
        el.set("typeface", ea_name if tag == "a:ea" else name)

def disable_bullets(para):
    pPr = para._p.get_or_add_pPr()
    for tag in ("a:buChar", "a:buAutoNum", "a:buBlip"):
        old = pPr.find(qn(tag))
        if old is not None:
            pPr.remove(old)
    if pPr.find(qn("a:buNone")) is None:
        pPr.append(parse_xml('<a:buNone xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"/>'))

def add_picture_fit(slide, img_path, x, y, max_w, max_h, center=True):
    """Place image preserving exact native aspect ratio within (max_w, max_h) inches."""
    with Image.open(img_path) as im:
        iw, ih = im.size
    ratio = min(max_w / iw, max_h / ih)
    w_in, h_in = iw * ratio, ih * ratio
    px = x + (max_w - w_in) / 2 if center else x
    py = y + (max_h - h_in) / 2 if center else y
    return slide.shapes.add_picture(img_path, Inches(px), Inches(py), width=Inches(w_in), height=Inches(h_in))
```

---

## 4. Empirical Design Benchmark (Normalized to `13.333" × 7.50"`)

| Rank | Reference Archetype | Canvas | Real Fig % (Med / Max) | Body Size | Title Size | Med Chars | Key Takeaway |
| :---: | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **#1** | Light Banner (`白底通栏`) | `20"×11.25"` (1.5×) | 36% (48% w/ figs) / 67% | `16–21 pt` | `32 pt` white in `#004D80` bar | 113 | Borderless vector charts on white, giant `40 pt` KPIs, booktabs tables, 100% bullet-free |
| **#2** | Dark Archival (`深炭档馆`) | `13.33"×7.50"` | 21% (33% w/ figs) / 54% | `13.5–18 pt` | `21 pt` ivory + `11 pt` gold eyebrow | 294 | Warm dark charcoal `#14110E`, rounded-white figure cards, strict gold/teal/crimson coding |
| **#3** | Minimalist Plain White | `13.33"×7.50"` | 43% (46% w/ figs) / 90% | `16–20 pt` | `28 pt` bare black | 98 | Strong big-fig/low-text instinct; loses polish when headers & plot styles are inconsistent |
| **#4** | Textured Background | `13.33"×7.50"` | 42% (43% w/ figs) / 65% | `18–20 pt` | `28 pt` bare black | 123 | Anti-pattern: textured illustration backgrounds clash sharply with pasted white/dark screenshots |
