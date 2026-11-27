# Review sheet for Diana's team: one row per Croatian text with every translation beside it.
# Run with a Python that has openpyxl:  python i18n/export_review.py
# Corrections typed into the sheet can be read back by row number (column "#" = position in segments.json).
import json, os, re, html
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

here = os.path.dirname(os.path.abspath(__file__))
segs = json.load(open(os.path.join(here, "segments.json"), encoding="utf-8"))
langs = [("en", "English"), ("de", "Deutsch"), ("sl", "Slovenščina"), ("it", "Italiano")]
tables = {}
for code, _ in langs:
    p = os.path.join(here, f"{code}.json")
    tables[code] = json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}

PAGE_NAMES = {"/": "Početna", "content.js": "Početna (popisi)", "scripts": "Obrazac i kolačići", "WhatsApp message": "WhatsApp poruka"}
def page(where):
    w = where[0]
    return PAGE_NAMES.get(w, w.strip("/").replace("-", " ").capitalize())

def plain(s):
    s = re.sub(r"<br\s*/?>", "\n", s)
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()

wb = Workbook()
ws = wb.active
ws.title = "Prijevodi"
head = ["#", "Stranica", "Hrvatski (izvornik)"] + [n for _, n in langs] + ["Napomena / ispravak"]
ws.append(head)
for i, s in enumerate(segs):
    ws.append([i, page(s["where"]), plain(s["hr"])] + [plain(tables[c].get(s["hr"], "")) for c, _ in langs] + [""])

widths = [6, 22, 48, 48, 48, 48, 48, 36]
for n, w in enumerate(widths, 1):
    ws.column_dimensions[get_column_letter(n)].width = w
bold = Font(bold=True, color="FFFFFF")
fill = PatternFill("solid", fgColor="D65A3D")
for c in ws[1]:
    c.font, c.fill = bold, fill
    c.alignment = Alignment(vertical="center")
for row in ws.iter_rows(min_row=2):
    for c in row:
        c.alignment = Alignment(wrap_text=True, vertical="top")
ws.freeze_panes = "D2"
ws.auto_filter.ref = ws.dimensions

out = os.path.join(here, "Orbita-prijevodi-pregled.xlsx")
wb.save(out)
print("saved", out, len(segs), "rows")
