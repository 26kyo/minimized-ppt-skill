#!/usr/bin/env python3
# /// script
# requires-python = ">=3.9"
# dependencies = [
#   "python-pptx>=1.0.0",
#   "Pillow>=10.0.0",
# ]
# ///
"""Audit a .pptx deck against the minimized-ppt standard (compact TSV output)."""

import io
import re
import sys
from PIL import Image
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE

NS_A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
NS_P = "{http://schemas.openxmlformats.org/presentationml/2006/main}"
ALLOWED_LATIN = {"Arial", "Liberation Sans", "Helvetica", "Courier New", "Aptos", "Aptos Bold", "Aptos Italics"}
ALLOWED_CJK = {"Microsoft YaHei", "微软雅黑", "Noto Sans CJK SC", "PingFang SC"}
STRAY_PH_RE = re.compile(r"^[a-z]$")


def _lvl_sz(style_el, lvl):
    if style_el is None:
        return None
    ppr = style_el.find(f"{NS_A}lvl{lvl + 1}pPr")
    if ppr is not None:
        dr = ppr.find(f"{NS_A}defRPr")
        if dr is not None and "sz" in dr.attrib:
            return int(dr.attrib["sz"]) / 100.0
    return None


def resolve_font_info(prs, slide, shape, para, run):
    rpr = run._r.find(f"{NS_A}rPr")
    ppr = para._p.find(f"{NS_A}pPr")
    lvl = int(ppr.attrib.get("lvl", "0")) if ppr is not None else 0

    latin = None
    ea = None
    for pr in (rpr, ppr.find(f"{NS_A}defRPr") if ppr is not None else None):
        if pr is not None:
            if latin is None:
                el = pr.find(f"{NS_A}latin")
                if el is not None and el.attrib.get("typeface"):
                    latin = el.attrib["typeface"]
            if ea is None:
                el = pr.find(f"{NS_A}ea")
                if el is not None and el.attrib.get("typeface"):
                    ea = el.attrib["typeface"]

    sz = None
    if rpr is not None and "sz" in rpr.attrib:
        sz = int(rpr.attrib["sz"]) / 100.0
    if sz is None and ppr is not None:
        dr = ppr.find(f"{NS_A}defRPr")
        if dr is not None and "sz" in dr.attrib:
            sz = int(dr.attrib["sz"]) / 100.0
    if sz is None:
        txb = shape._element.find(f".//{NS_P}txBody")
        if txb is not None:
            sz = _lvl_sz(txb.find(f"{NS_A}lstStyle"), lvl)
    if sz is None:
        nv = shape._element.find(f".//{NS_P}nvPr/{NS_P}ph")
        ph_type = nv.attrib.get("type", "body") if nv is not None else None
        ph_idx = nv.attrib.get("idx") if nv is not None else None
        if nv is not None:
            for lsh in slide.slide_layout.shapes:
                lnv = lsh._element.find(f".//{NS_P}nvPr/{NS_P}ph")
                if lnv is not None and (
                    (ph_idx is not None and lnv.attrib.get("idx") == ph_idx)
                    or (ph_type and lnv.attrib.get("type") == ph_type)
                ):
                    ltx = lsh._element.find(f".//{NS_P}txBody")
                    if ltx is not None:
                        sz = _lvl_sz(ltx.find(f"{NS_A}lstStyle"), lvl)
                        if sz is not None:
                            break
        if sz is None:
            tx_styles = slide.slide_layout.slide_master._element.find(f"{NS_P}txStyles")
            if tx_styles is not None:
                key = "titleStyle" if ph_type in ("title", "ctrTitle") else (
                    "bodyStyle" if ph_type in ("body", "subTitle", "obj") else "otherStyle"
                )
                sz = _lvl_sz(tx_styles.find(f"{NS_P}{key}"), lvl)
    if sz is None:
        sz = _lvl_sz(prs._element.find(f"{NS_P}defaultTextStyle"), lvl)
    return sz or 18.0, latin, ea


def audit_deck(path):
    prs = Presentation(path)
    sw = prs.slide_width / 914400.0
    sh = prs.slide_height / 914400.0
    scale = 7.5 / sh
    slide_area = sw * sh
    n_slides = len(prs.slides)

    rows = []
    flagged = 0
    for idx, slide in enumerate(prs.slides, 1):
        pic_area = 0.0
        n_tables = 0
        struct_shapes = 0
        chars = 0
        min_body_pt = None
        min_nonfooter_pt = None
        bad_fonts = set()
        flags = []
        squish = False
        stray_ph = False
        bullet_wall = False
        long_para = False

        for shape in slide.shapes:
            w = (shape.width or 0) / 914400.0
            h = (shape.height or 0) / 914400.0
            y = (shape.top or 0) / 914400.0
            area = max(0.0, w * h)

            if shape.shape_type == MSO_SHAPE_TYPE.PICTURE:
                if area / slide_area < 0.92:
                    pic_area += area
                    try:
                        with Image.open(io.BytesIO(shape.image.blob)) as im:
                            iw, ih = im.size
                        src = shape._element.find(f".//{NS_P}blipFill/{NS_A}srcRect")
                        if src is not None:
                            iw *= max(0.05, 1.0 - (int(src.attrib.get("l", 0)) + int(src.attrib.get("r", 0))) / 100000.0)
                            ih *= max(0.05, 1.0 - (int(src.attrib.get("t", 0)) + int(src.attrib.get("b", 0))) / 100000.0)
                        if iw > 0 and ih > 0 and w > 0 and h > 0:
                            nat_r = iw / ih
                            plc_r = w / h
                            if abs(nat_r - plc_r) / max(nat_r, plc_r) > 0.08:
                                squish = True
                    except Exception:
                        pass
            elif shape.shape_type == MSO_SHAPE_TYPE.TABLE:
                n_tables += 1
            elif shape.shape_type == MSO_SHAPE_TYPE.AUTO_SHAPE:
                struct_shapes += 1

            if not shape.has_text_frame:
                continue
            raw = shape.text_frame.text.strip()
            if not raw:
                continue

            is_header = y < sh * 0.16 and h < sh * 0.22 and len(raw) < 110
            is_footer = y > sh * 0.85
            if STRAY_PH_RE.match(raw):
                stray_ph = True

            chars += len(re.sub(r"\s+", "", raw))
            bullet_paras = 0

            for para in shape.text_frame.paragraphs:
                ptxt = para.text.strip()
                if not ptxt:
                    continue
                if not is_header and not is_footer and len(ptxt) > 120:
                    long_para = True
                ppr = para._p.find(f"{NS_A}pPr")
                if ppr is not None and (ppr.find(f"{NS_A}buChar") is not None or ppr.find(f"{NS_A}buAutoNum") is not None):
                    bullet_paras += 1

                for run in para.runs:
                    rtxt = run.text.strip()
                    if not rtxt:
                        continue
                    raw_sz, latin, ea = resolve_font_info(prs, slide, shape, para, run)
                    n_sz = round(raw_sz * scale, 1)
                    if not is_footer and idx > 1:
                        min_nonfooter_pt = n_sz if min_nonfooter_pt is None else min(min_nonfooter_pt, n_sz)
                        if not is_header:
                            min_body_pt = n_sz if min_body_pt is None else min(min_body_pt, n_sz)
                        for f in (latin, ea):
                            if f and f not in ALLOWED_LATIN and f not in ALLOWED_CJK:
                                bad_fonts.add(f)

            if bullet_paras >= 6:
                bullet_wall = True

        pic_pct = round(100.0 * pic_area / slide_area, 1)
        if (min_body_pt is not None and min_body_pt < 16.0) or (min_nonfooter_pt is not None and min_nonfooter_pt < 13.0):
            flags.append("SMALL_TEXT")
        if (chars > 220 and pic_pct >= 10.0) or long_para:
            flags.append("TEXT_HEAVY")
        if 1 < idx < n_slides and pic_pct < 25.0 and n_tables == 0 and struct_shapes < 4:
            flags.append("LOW_FIG")
        if bad_fonts:
            flags.append("STRAY_FONT")
        if squish:
            flags.append("ASPECT_SQUISH")
        if stray_ph:
            flags.append("STRAY_PH")
        if bullet_wall:
            flags.append("BULLET_WALL")
        if flags:
            flagged += 1

        min_pt_str = f"{min_body_pt:.1f}" if min_body_pt is not None else "-"
        bf_str = ",".join(sorted(bad_fonts)) if bad_fonts else "-"
        fl_str = ",".join(flags) if flags else "OK"
        rows.append(f"{idx}\t{pic_pct:.1f}\t{chars}\t{min_pt_str}\t{bf_str}\t{fl_str}")

    print(f"# SUMMARY\tcanvas={sw:.2f}x{sh:.2f}\tscale={scale:.3f}\tslides={n_slides}\tflagged={flagged}")
    print("slide\tpic_pct\tchars\tmin_body_pt\tbad_fonts\tflags")
    for r in rows:
        print(r)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.stderr.write("Usage: audit_ppt_style.py <deck.pptx>\n")
        sys.exit(2)
    audit_deck(sys.argv[1])
