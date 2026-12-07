import io
import os
import subprocess
import sys
import tempfile
import unittest
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(REPO_ROOT, "minimized-ppt", "scripts", "audit_ppt_style.py")


def _make_png(path, width=400, height=300, color=(0, 77, 128)):
    im = Image.new("RGB", (width, height), color)
    im.save(path, format="PNG")


def _run_auditor(pptx_path):
    res = subprocess.run(
        [sys.executable, SCRIPT, pptx_path],
        capture_output=True,
        text=True,
        check=True,
    )
    lines = [ln for ln in res.stdout.strip().splitlines() if ln]
    summary = lines[0]
    rows = [ln.split("\t") for ln in lines[2:]]
    return summary, rows


class TestAuditPptStyle(unittest.TestCase):
    def test_compliant_16_9_deck(self):
        with tempfile.TemporaryDirectory() as tmp:
            img_path = os.path.join(tmp, "fig.png")
            deck_path = os.path.join(tmp, "good.pptx")
            _make_png(img_path, 800, 450)

            prs = Presentation()
            prs.slide_width = Inches(13.333)
            prs.slide_height = Inches(7.5)
            blank = prs.slide_layouts[6]

            # Slide 1: Cover
            s1 = prs.slides.add_slide(blank)
            tb1 = s1.shapes.add_textbox(Inches(1), Inches(2), Inches(11), Inches(2))
            r1 = tb1.text_frame.paragraphs[0].add_run()
            r1.text = "Clean Cover Title"
            r1.font.name = "Arial"
            r1.font.size = Pt(48)

            # Slide 2: Big figure + sparse 18pt body
            s2 = prs.slides.add_slide(blank)
            hdr = s2.shapes.add_textbox(Inches(0.5), Inches(0.1), Inches(10), Inches(0.6))
            hr = hdr.text_frame.paragraphs[0].add_run()
            hr.text = "Results: Clean Layout"
            hr.font.name = "Arial"
            hr.font.size = Pt(28)

            s2.shapes.add_picture(img_path, Inches(0.5), Inches(1.1), width=Inches(8.0), height=Inches(4.5))
            body = s2.shapes.add_textbox(Inches(8.8), Inches(1.5), Inches(4.0), Inches(2.0))
            br = body.text_frame.paragraphs[0].add_run()
            br.text = "190x faster runtime"
            br.font.name = "Arial"
            br.font.size = Pt(18)

            prs.save(deck_path)
            summary, rows = _run_auditor(deck_path)
            self.assertIn("flagged=0", summary)
            self.assertEqual(rows[1][5], "OK")

    def test_detects_violations(self):
        with tempfile.TemporaryDirectory() as tmp:
            img_path = os.path.join(tmp, "fig.png")
            deck_path = os.path.join(tmp, "bad.pptx")
            _make_png(img_path, 800, 400)

            prs = Presentation()
            prs.slide_width = Inches(13.333)
            prs.slide_height = Inches(7.5)
            blank = prs.slide_layouts[6]

            # Cover + interior slide with violations + end slide
            prs.slides.add_slide(blank)
            s2 = prs.slides.add_slide(blank)
            # Squished image (native 2:1, placed 1:1)
            s2.shapes.add_picture(img_path, Inches(0.5), Inches(1.2), width=Inches(2.0), height=Inches(2.0))
            # Small stray font + bullet wall
            tb = s2.shapes.add_textbox(Inches(3.0), Inches(1.5), Inches(6.0), Inches(4.0))
            for i in range(6):
                p = tb.text_frame.paragraphs[0] if i == 0 else tb.text_frame.add_paragraph()
                p._p.get_or_add_pPr().append(
                    p._p._new_buChar() if hasattr(p._p, "_new_buChar") else __import__("pptx.oxml", fromlist=["parse_xml"]).parse_xml(
                        '<a:buChar xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" char="•"/>'
                    )
                )
                r = p.add_run()
                r.text = f"Dense bullet {i}"
                r.font.name = "Calibri"
                r.font.size = Pt(11)
            # Stray single lowercase char placeholder
            stray = s2.shapes.add_textbox(Inches(1.0), Inches(4.0), Inches(2.0), Inches(1.0))
            sr = stray.text_frame.paragraphs[0].add_run()
            sr.text = "s"
            sr.font.name = "Arial"
            sr.font.size = Pt(18)

            prs.slides.add_slide(blank)
            prs.save(deck_path)

            summary, rows = _run_auditor(deck_path)
            self.assertIn("flagged=1", summary)
            flags = rows[1][5]
            for expected in ("SMALL_TEXT", "LOW_FIG", "STRAY_FONT", "ASPECT_SQUISH", "STRAY_PH", "BULLET_WALL"):
                self.assertIn(expected, flags)

    def test_scaled_20x11_25_canvas_normalizes_24pt_to_16pt(self):
        with tempfile.TemporaryDirectory() as tmp:
            img_path = os.path.join(tmp, "fig.png")
            deck_path = os.path.join(tmp, "scaled.pptx")
            _make_png(img_path, 800, 450)

            prs = Presentation()
            prs.slide_width = Inches(20.0)
            prs.slide_height = Inches(11.25)
            blank = prs.slide_layouts[6]

            prs.slides.add_slide(blank)
            s2 = prs.slides.add_slide(blank)
            s2.shapes.add_picture(img_path, Inches(1.0), Inches(2.0), width=Inches(12.0), height=Inches(6.75))
            tb = s2.shapes.add_textbox(Inches(13.5), Inches(2.5), Inches(5.5), Inches(3.0))
            r = tb.text_frame.paragraphs[0].add_run()
            r.text = "24pt raw equals 16pt normalized"
            r.font.name = "Arial"
            r.font.size = Pt(24)

            prs.save(deck_path)
            summary, rows = _run_auditor(deck_path)
            self.assertIn("scale=0.667", summary)
            self.assertEqual(rows[1][3], "16.0")
            self.assertEqual(rows[1][5], "OK")


if __name__ == "__main__":
    unittest.main()
