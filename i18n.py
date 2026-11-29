# English, German, Slovenian and Italian versions of the main pages, made from the Croatian ones.
# Run by build_pages.py at the very end (SERVICES, SITE and V are defined there).
#
# Croatian stays the source. Every block of text on a page is looked up in i18n/<lang>.json
# ({"Croatian text": "translation"}). Anything without a translation stays Croatian and is listed in
# i18n/missing-<lang>.txt, so a change to the Croatian text never silently leaves an old translation behind.
# i18n/segments.json is rewritten on every build: it is the full list of texts to translate.
import html as _html, json, os, posixpath, re
from urllib.parse import urlsplit, quote as _q
from lxml import html as LH, etree

I18N = "i18n"
LANGS = {  # code: (name in its own language, flag, og:locale, word for "language")
    "hr": ("Hrvatski", "hr", "hr_HR", "Jezik"),
    "en": ("English", "gb", "en_GB", "Language"),
    "de": ("Deutsch", "de", "de_DE", "Sprache"),
    "sl": ("Slovenščina", "si", "sl_SI", "Jezik"),
    "it": ("Italiano", "it", "it_IT", "Lingua"),
}
OTHER = ["en", "de", "sl", "it"]
SCOPE = [""] + [s["slug"] + "/" for s in SERVICES] + ["usluge/", "kontakt/", "cesta-pitanja/", "pravne-informacije/", "zastita-privatnosti/"]
SCOPE_ABS = {"/" + p for p in SCOPE}
JS_FILES = ["content.js", "app.js", "form.js", "consent.js"]
FLAG = "https://cdn.jsdelivr.net/npm/flag-icons@7.2.3/flags/1x1/{}.svg"

# Short texts inside the scripts (the content.js lists are collected automatically)
JS_STRINGS = [
    "Više o usluzi", "Zatražite ponudu za ovu uslugu",
    "Upišite ime i prezime kako bismo znali kome odgovaramo.",
    "Upišite e-poštu ili broj telefona kako bismo Vam mogli poslati ponudu.",
    "Provjerite adresu e-pošte.",
    "Možete priložiti najviše ${MAX_FILES} datoteka.",
    "Datoteke su zajedno veće od 20 MB. Pošaljite ih u dva upita ili e-poštom.",
    "Šaljemo upit…",
    "Hvala! Upit je poslan, a ponudu ćemo Vam poslati najkasnije unutar ${within}.",
    "pola sata",
    "Slanje trenutačno nije uspjelo. Pošaljite nam dokument na info@orbitaprijevodi.com ili WhatsAppom na 098 163 19 30.",
    "Usmeno prevođenje", "Lektura i korektura",
    "Kolačići",
    "Pomažu nam vidjeti kako posjetitelji pronalaze stranicu i koliko su uspješni naši oglasi. Analitičke i oglasne kolačiće uključujemo samo uz Vašu privolu.",
    "Više o tome", "Samo nužni", "Prihvaćam sve",
]
NAV_SHORT = {"en": {"/cesta-pitanja/": "FAQ"}, "de": {"/cesta-pitanja/": "FAQ"}, "it": {"/cesta-pitanja/": "FAQ"}}
WA_HR = "Poštovani, šaljem fotografije dokumenta za ponudu prijevoda."

INLINE = {"a", "strong", "em", "b", "i", "span", "br", "small", "wbr", "sup", "sub", "abbr", "u", "s", "mark", "time"}
SKIP = {"script", "style", "noscript", "svg", "canvas", "template", "datalist"}
ATTRS = ("alt", "aria-label", "placeholder", "title", "data-svc")
LETTER = re.compile(r"[^\W\d_]", re.U)


def norm(s):
    return " ".join(s.split())


def inner(el):
    s = _html.escape(el.text or "", quote=False)
    for c in el:
        s += etree.tostring(c, encoding=str, method="html", with_tail=True)
    return norm(s)


def is_inline(el):
    if not isinstance(el.tag, str):
        return True  # comments
    return el.tag in INLINE and el.get("translate") != "no" and all(is_inline(c) for c in el)


def direct_text(el):
    return norm((el.text or "") + "".join((c.tail or "") for c in el))


# ---- links -------------------------------------------------------------------------------------

def resolve(href, base):
    """Relative link on the page at directory `base` -> absolute site path (None if external)."""
    if not href or href.startswith(("#", "mailto:", "tel:", "viber:", "data:", "javascript:")):
        return None
    u = urlsplit(href)
    if u.scheme or u.netloc:
        return None
    path = u.path
    if not path:
        return None
    is_dir = path.endswith("/") or path in (".", "..")
    ab = posixpath.normpath(posixpath.join(base, path))
    if is_dir:
        ab = ab.rstrip("/") + "/"
    return ab + (f"?{u.query}" if u.query else "") + (f"#{u.fragment}" if u.fragment else "")


def relative(target, from_dir):
    m = re.match(r"([^?#]*)(.*)", target)
    path, rest = m.group(1), m.group(2)
    r = posixpath.relpath(path.rstrip("/") or "/", from_dir.rstrip("/") or "/")
    if path.endswith("/"):
        r = "./" if r == "." else r + "/"
    return r + rest


def lang_target(ab, lang):
    """Where a link from a page in `lang` should go."""
    m = re.match(r"([^?#]*)(.*)", ab)
    path, rest = m.group(1), m.group(2)
    if path in SCOPE_ABS or path.lstrip("/") in JS_FILES:
        return f"/{lang}{path}{rest}"
    if path.startswith("/sudski-tumac"):  # Croatian ad pages: send to the languages section instead
        return f"/{lang}/#jezici"
    if path in ("/prijevodi-rijeka/", "/prijevodi-zagreb/"):
        return f"/{lang}/kontakt/"
    return ab


LINK_ATTRS = ("href", "src", "action")
URL_IN_STYLE = re.compile(r"url\(([^)]+)\)")


def absolutize(tree, base):
    for el in tree.iter():
        if not isinstance(el.tag, str):
            continue
        for a in LINK_ATTRS:
            ab = resolve(el.get(a), base)
            if ab:
                el.set(a, ab)
        st = el.get("style")
        if st and "url(" in st:
            el.set("style", URL_IN_STYLE.sub(lambda m: f"url({resolve(m.group(1).strip(chr(39) + chr(34)), base) or m.group(1)})", st))


def relink(tree, lang, new_dir):
    for el in tree.iter():
        if not isinstance(el.tag, str):
            continue
        for a in LINK_ATTRS:
            v = el.get(a)
            if v and v.startswith("/"):
                el.set(a, relative(lang_target(v, lang), new_dir))
        st = el.get("style")
        if st and "url(/" in st:
            el.set("style", URL_IN_STYLE.sub(lambda m: f"url({relative(m.group(1), new_dir)})" if m.group(1).startswith("/") else m.group(0), st))


# ---- segments ----------------------------------------------------------------------------------

def walk(el, found):
    """Collect (kind, element, key) for every piece of text: whole blocks keep their inline tags."""
    if not isinstance(el.tag, str) or el.tag in SKIP or el.get("translate") == "no":
        return
    for a in ATTRS:
        v = el.get(a)
        if v and LETTER.search(v):
            found.append(("attr:" + a, el, norm(v)))
    if el.tag == "meta" and el.get("content") and (el.get("name") == "description" or el.get("property") in ("og:title", "og:description")):
        found.append(("attr:content", el, norm(el.get("content"))))
    if el.tag == "input" and el.get("type") == "hidden" and el.get("name") == "service" and el.get("value"):
        found.append(("attr:value", el, norm(el.get("value"))))
    kids = [c for c in el if isinstance(c.tag, str)]
    blocky = any(not is_inline(c) for c in kids)
    if not blocky and direct_text(el) and LETTER.search(el.text_content()) and len(norm(el.text_content())) > 1:
        found.append(("inner", el, inner(el)))
        for d in el.iter():  # attributes inside inline children (e.g. a title)
            if d is not el and isinstance(d.tag, str):
                for a in ATTRS:
                    v = d.get(a)
                    if v and LETTER.search(v):
                        found.append(("attr:" + a, d, norm(v)))
        return
    if blocky:
        if el.text and LETTER.search(el.text):
            found.append(("text", el, norm(el.text)))
        for c in kids:
            if c.tail and LETTER.search(c.tail):
                found.append(("tail", c, norm(c.tail)))
    for c in kids:
        walk(c, found)


LD_TEXT = ("name", "description", "serviceType", "areaServed")


def ld_strings(obj, out, key=None):
    if isinstance(obj, dict):
        if obj.get("@type") == "FAQPage":
            return
        for k, v in obj.items():
            ld_strings(v, out, k)
    elif isinstance(obj, list):
        for v in obj:
            ld_strings(v, out, key)
    elif isinstance(obj, str) and key in LD_TEXT and LETTER.search(obj) and len(obj) > 2:
        out.append(obj)


def ld_translate(obj, tr, lang, key=None):
    if isinstance(obj, dict):
        return {k: ld_translate(v, tr, lang, k) for k, v in obj.items()}
    if isinstance(obj, list):
        return [ld_translate(v, tr, lang, key) for v in obj]
    if isinstance(obj, str):
        if key in LD_TEXT and LETTER.search(obj) and len(obj) > 2:
            return tr(obj)
        if key in ("url", "item", "@id") and obj.startswith(SITE + "/"):
            p = "/" + obj[len(SITE) + 1:]
            return SITE + lang_target(p, lang) if p in SCOPE_ABS else obj
    return obj


def parse(doc):
    return LH.document_fromstring(doc)


def page_dir(p, lang=None):
    return "/" + (f"{lang}/" if lang else "") + p


def collect(doc, p):
    tree = parse(doc)
    absolutize(tree, page_dir(p))
    found = []
    walk(tree, found)
    keys = [k for _, _, k in found]
    for s in tree.iter("script"):
        if s.get("type") == "application/ld+json":
            out = []
            ld_strings(json.loads(s.text), out)
            keys += [norm(x) for x in out]
    return keys


def js_content_strings(src):
    """Texts in content.js before the hero block (which is already in every language)."""
    region = src[: src.index("const HERO_I18N")]
    skip = set(re.findall(r'(?:slug|who):\s*"([^"]*)"', region))
    out = []
    for m in re.finditer(r'"((?:[^"\\]|\\.)*)"', region):
        t = m.group(1)
        if t in skip or re.fullmatch(r"[a-z]{2}", t) or not LETTER.search(t):
            continue
        out.append(t)
    return out


# ---- language menu -----------------------------------------------------------------------------

def switcher(lang, p, here):
    name, flag, _, word = LANGS[lang]
    items = ""
    for L in ["hr"] + OTHER:
        if p in SCOPE:
            target = page_dir(p, None if L == "hr" else L)
        else:  # Croatian-only page (city, blog): other languages go to their home page
            target = page_dir(p) if L == "hr" else page_dir("", L)
        cur = ' aria-current="true"' if L == lang else ""
        items += (f'<li><a href="{relative(target, here)}" hreflang="{L}" lang="{L}"{cur}>'
                  f'<img src="{FLAG.format(LANGS[L][1])}" alt="" width="20" height="20">{LANGS[L][0]}</a></li>')
    return (f'<details class="lang-switch" translate="no"><summary aria-label="{word}: {name}">'
            f'<img src="{FLAG.format(flag)}" alt="" width="20" height="20"><span>{lang.upper()}</span></summary>'
            f'<ul>{items}</ul></details>')


def alternates(p):
    links = f'<link rel="alternate" hreflang="hr" href="{SITE}/{p}">'
    links += "".join(f'<link rel="alternate" hreflang="{L}" href="{SITE}/{L}/{p}">' for L in OTHER)
    links += f'<link rel="alternate" hreflang="x-default" href="{SITE}/{p}">'
    return "<!--ALT-->" + links + "<!--/ALT-->"


def put_switcher(doc, lang, p, here):
    return re.sub(r"<!--LANG-->.*?<!--/LANG-->", lambda m: "<!--LANG-->" + switcher(lang, p, here) + "<!--/LANG-->", doc, flags=re.S)


def put_alternates(doc, p):
    doc = re.sub(r"<!--ALT-->.*?<!--/ALT-->\n?", "", doc, flags=re.S)
    return re.sub(r'(<link rel="canonical"[^>]*>\n)', lambda m: m.group(1) + alternates(p) + "\n", doc, count=1)


# ---- build -------------------------------------------------------------------------------------

def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def save(path, text):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def html_path(p):
    return p + "index.html" if p else "index.html"


# 1. Croatian pages: language menu everywhere it has a place, hreflang links on the translated ones
for root, dirs, files in os.walk("."):
    dirs[:] = [d for d in dirs if not d.startswith((".", "_")) and d not in OTHER and d not in ("assets", "i18n", "ai-photo-candidates")]
    if "index.html" not in files:
        continue
    p = "" if root == "." else root[2:] + "/"
    doc = read(os.path.join(root, "index.html"))
    if "<!--LANG-->" not in doc:
        continue
    doc = put_switcher(doc, "hr", p, page_dir(p))
    if p in SCOPE:
        doc = put_alternates(doc, p)
    save(os.path.join(root, "index.html"), doc)

# 2. Everything that needs translating, in page order
seen, segments = set(), []
def add(key, where):
    if key in seen:
        for s in segments:
            if s["hr"] == key and where not in s["where"]:
                s["where"].append(where)
                break
        return
    seen.add(key)
    segments.append({"hr": key, "where": [where]})

hr_docs = {p: read(html_path(p)) for p in SCOPE}
for p in SCOPE:
    for k in collect(hr_docs[p], p):
        add(k, "/" + p)
content_src = read("content.js")
for t in js_content_strings(content_src):
    add(t, "content.js")
for t in JS_STRINGS:
    add(t, "scripts")
add(WA_HR, "WhatsApp message")
os.makedirs(I18N, exist_ok=True)
save(f"{I18N}/segments.json", json.dumps(segments, ensure_ascii=False, indent=1))

HERO = None  # first-screen texts that already exist in every language (content.js HERO_I18N)
try:
    import subprocess
    HERO = json.loads(subprocess.run(["node", "-e", 'const s=require("fs").readFileSync("content.js","utf8");const i=s.indexOf("const HERO_I18N");'
                                       'const j=s.indexOf("};",i);eval("var H="+s.slice(s.indexOf("{",i),j+1));process.stdout.write(JSON.stringify(H))'],
                                      capture_output=True, text=True, check=True).stdout)
except Exception as err:
    print("i18n: could not read HERO_I18N:", err)

# 3. One folder per language
new_urls = []
for L in OTHER:
    tpath = f"{I18N}/{L}.json"
    table = json.loads(read(tpath)) if os.path.exists(tpath) else {}
    table = {norm(k): v for k, v in table.items()}
    missing = []

    def tr(key, _t=table, _m=missing):
        k = norm(key)
        if k in _t and _t[k].strip():
            return _t[k]
        if k not in _m:
            _m.append(k)
        return key

    for p in SCOPE:
        here = page_dir(p, L)
        tree = parse(hr_docs[p])
        absolutize(tree, page_dir(p))
        found = []
        walk(tree, found)
        for kind, el, key in found:
            t = tr(key)
            if kind == "inner":
                for c in list(el):
                    el.remove(c)
                frag = LH.fragment_fromstring(t, create_parent="div")
                el.text = frag.text
                for c in list(frag):
                    el.append(c)
            elif kind == "text":
                el.text = re.sub(r"\S.*\S|\S", lambda m: t, el.text, count=1, flags=re.S)
            elif kind == "tail":
                el.tail = re.sub(r"\S.*\S|\S", lambda m: t, el.tail, count=1, flags=re.S)
            else:
                el.set(kind[5:], t)
        # First screen of the home page: the texts the lamp already uses for this language
        if p == "" and HERO:
            h = HERO[L]
            for el_id, val in (("hLabel", h["label"]), ("hCta1", h["cta1"]), ("hCta2", h["cta2"]), ("hF1", h["f1"]), ("hF2", h["f2"]), ("hF3", h["f3"]), ("hF4", h["f4"])):
                for el in tree.xpath(f'//*[@id="{el_id}"]'):
                    el.text = val
            for el in tree.xpath('//*[@id="hHead"]'):
                for c in list(el):
                    el.remove(c)
                el.text = h["head"][0]
                em = etree.SubElement(el, "em"); em.text = h["head"][1]; em.tail = h["head"][2]
        # Shorter menu labels where the full words would crowd the header
        for href, label in NAV_SHORT.get(L, {}).items():
            for a in tree.xpath(f'//nav[@id="navLinks"]/a[@href="{href}"]'):
                a.text = label
        # Drop links to the Croatian-only blog
        for a in tree.xpath('//a[@href="/blog/"]'):
            par = a.getparent()
            (par.getparent().remove(par) if par.tag == "li" else par.remove(a))
        # Head: language, canonical, social preview, structured data
        tree.set("lang", L)
        for el in tree.xpath('//link[@rel="canonical"]') + tree.xpath('//meta[@property="og:url"]'):
            attr = "href" if el.tag == "link" else "content"
            el.set(attr, f"{SITE}/{L}/{p}")
        for el in tree.xpath('//meta[@property="og:locale"]'):
            el.set("content", LANGS[L][2])
        for s in tree.iter("script"):
            if s.get("type") == "application/ld+json":
                ld = ld_translate(json.loads(s.text), tr, L)
                faqs = tree.xpath('//details[contains(@class,"faq-item")]')
                def fix_faq(o):
                    if isinstance(o, dict):
                        if o.get("@type") == "FAQPage" and faqs:
                            o["mainEntity"] = [{"@type": "Question", "name": norm(d.find("summary").text_content()),
                                                "acceptedAnswer": {"@type": "Answer", "text": norm(" ".join(c.text_content() for c in d if c.tag != "summary"))}} for d in faqs]
                        for v in o.values():
                            fix_faq(v)
                    elif isinstance(o, list):
                        for v in o:
                            fix_faq(v)
                fix_faq(ld)
                s.text = json.dumps(ld, ensure_ascii=False)
        relink(tree, L, here)
        out = etree.tostring(tree.getroottree(), encoding=str, method="html", doctype="<!doctype html>")
        out = out.replace(_q(WA_HR), _q(tr(WA_HR)))
        out = put_switcher(out, L, p, here)
        save(f"{L}/{html_path(p)}", out + "\n")
        new_urls.append(f"{L}/{p}")

    # Scripts with their texts in this language
    region_end = content_src.index("const HERO_I18N")
    head_part, hero_part = content_src[:region_end], content_src[region_end:]
    for t in sorted(set(js_content_strings(content_src)), key=len, reverse=True):
        head_part = head_part.replace(json.dumps(t, ensure_ascii=False), json.dumps(tr(t), ensure_ascii=False))
    save(f"{L}/content.js", head_part + hero_part)
    for f in JS_FILES[1:]:
        src = read(f)
        for t in sorted(JS_STRINGS, key=len, reverse=True):
            if t in src:  # typographic quotes keep the script's own quote marks intact
                src = src.replace(t, tr(t).replace("'", "’").replace('"', "”").replace("`", "’"))
        save(f"{L}/{f}", src)

    save(f"{I18N}/missing-{L}.txt", "\n".join(missing) + ("\n" if missing else ""))
    print(f"i18n {L}: {len(missing)} texts still in Croatian")

# 4. Sitemap with every language
sm = read("sitemap.xml").replace("</urlset>\n", "".join(f"  <url><loc>{SITE}/{u}</loc></url>\n" for u in new_urls) + "</urlset>\n")
save("sitemap.xml", sm)
