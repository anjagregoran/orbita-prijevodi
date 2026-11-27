# Checks a translation file against i18n/segments.json:  python3 -I i18n/check.py en
# Every Croatian text must have a translation, keep the same HTML tags (links, bold, line breaks)
# and the same ${...} placeholders, and contain no em dash.
import json, re, sys, os

here = os.path.dirname(os.path.abspath(__file__))
lang = sys.argv[1]
segs = [s["hr"] for s in json.load(open(os.path.join(here, "segments.json"), encoding="utf-8"))]
path = os.path.join(here, f"{lang}.json")
tr = json.load(open(path, encoding="utf-8"))
tag = re.compile(r"<[^>]+>")
ph = re.compile(r"\$\{[^}]+\}")
problems = []
for s in segs:
    t = tr.get(s)
    if t is None or not str(t).strip():
        problems.append(("missing", s, ""))
        continue
    if sorted(tag.findall(s)) != sorted(tag.findall(t)):
        problems.append(("tags differ", s, t))
    if sorted(ph.findall(s)) != sorted(ph.findall(t)):
        problems.append(("placeholder differs", s, t))
    if "—" in t:
        problems.append(("em dash", s, t))
extra = [k for k in tr if k not in set(segs)]
for kind, s, t in problems:
    print(f"[{kind}] {s[:120]}\n    -> {t[:120]}")
print(f"{lang}: {len(segs)} texts, {len(problems)} problems, {len(extra)} keys not in segments.json")
sys.exit(1 if problems else 0)
