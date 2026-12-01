# Word files for Diana's team: one per language, Croatian on the left and the translation on the right, in page order.
# Every text appears once. Track Changes is switched on in the files, so corrections typed in the right column show up by themselves.
# Run: python3 i18n/export_word.py      (row number = position in i18n/segments.json; H1, H2... = first screen texts in content.js)
import html, json, os, re, subprocess, zipfile
from xml.sax.saxutils import escape
from lxml import html as LH

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(root)
LIVE = "https://anjagregoran.github.io/orbita-prijevodi/"
LANGS = {"en": ("engleski", "en-GB"), "de": ("njemački", "de-DE"), "sl": ("slovenski", "sl-SI"), "it": ("talijanski", "it-IT")}
segs = json.load(open("i18n/segments.json", encoding="utf-8"))

js = open("content.js", encoding="utf-8").read()
i = js.index("const HERO_I18N"); j = js.index("};", i)
HERO = json.loads(subprocess.run(["node", "-e", "eval('var H='+require('fs').readFileSync(0,'utf8'));process.stdout.write(JSON.stringify(H))"],
                                 input=js[js.index("{", i):j + 1], capture_output=True, text=True, check=True).stdout)

NAMES = {"/": "Početna stranica", "/usluge/": "Usluge", "/kontakt/": "Kontakt", "/cesta-pitanja/": "Česta pitanja",
         "/pravne-informacije/": "Pravne informacije", "/zastita-privatnosti/": "Zaštita privatnosti",
         "/prijevodi-rijeka/": "Rijeka i Kastav", "/prijevodi-zagreb/": "Zagreb", "/blog/": "Blog"}

# What each text is (heading, button, Google description...), read from the Croatian pages
norm = lambda s: " ".join(s.split())
KIND = {}
ORDER = []
def kind(key, k):
    KIND.setdefault(norm(key), k)
for where in dict.fromkeys(w for s in segs for w in s["where"] if w.startswith("/")):
    ORDER.append(where)
    doc = LH.parse(("." + where + "index.html")).getroot()
    if where not in NAMES:
        NAMES[where] = norm(doc.xpath('//nav[@class="crumbs"]//*[@aria-current]')[0].text_content())
    for el in doc.iter():
        if not isinstance(el.tag, str):
            continue
        if el.tag == "title": kind(el.text or "", "naslov u Googleu")
        if el.tag == "meta" and el.get("content"):
            kind(el.get("content"), "opis u Googleu" if el.get("name") == "description" else "naslov pri dijeljenju" if el.get("property") == "og:title" else "opis pri dijeljenju")
        for a, n in (("alt", "opis slike"), ("aria-label", "oznaka za čitače zaslona"), ("placeholder", "primjer u polju obrasca"), ("title", "oznaka na prijelaz mišem")):
            if el.get(a): kind(el.get(a), n)
        t = {"h1": "glavni naslov", "h2": "naslov", "h3": "podnaslov", "button": "gumb", "summary": "pitanje", "label": "polje obrasca"}.get(el.tag)
        if not t and el.tag == "a": t = "gumb" if "pill" in (el.get("class") or "") else "poveznica"
        if t:
            inner = html.escape(el.text or "", quote=False) + "".join(LH.tostring(c, encoding="unicode") for c in el)
            kind(inner, t); kind(el.text_content(), t)
META = ("naslov u Googleu", "opis u Googleu", "naslov pri dijeljenju", "opis pri dijeljenju")
HEADS = ("glavni naslov", "naslov", "podnaslov", "pitanje")

SHARED = "Zajednički dijelovi (izbornik, podnožje i tekstovi koji se ponavljaju)"
LISTS = "Početna stranica: popisi (usluge, jezici, preporuke klijenata)"
SCRIPTS = "Obrazac, kolačići i poruke"
sections = {}
for n, s in enumerate(segs):
    pages = [w for w in s["where"] if w.startswith("/")]
    sec = SHARED if len(pages) >= 4 else pages[0] if pages else LISTS if s["where"][0] == "content.js" else SCRIPTS
    sections.setdefault(sec, []).append((n, s))
order = ["/", LISTS, SHARED] + [w for w in ORDER if w != "/"] + [SCRIPTS]
order = [o for o in order if o in sections]
assert sum(len(v) for v in sections.values()) == len(segs) and set(order) == set(sections)

PLACE = {"${MAX_FILES}": "[broj]", "${within}": "[vrijeme]", "${a.dataset.doc}": "[naziv dokumenta]"}
def runs(text, lang, bold=False, size=None):
    """Text with <em> shown in italics, <br> as a line break and every other tag left out."""
    for k, v in PLACE.items():
        text = text.replace(k, v)
    out, it, b = [], False, bold
    for part in re.split(r"(<[^>]+>)", text):
        if part.startswith("<"):
            m = part.lower()
            if m.startswith("<br"): out.append("<w:r><w:br/></w:r>")
            elif m.startswith(("<em", "<i>")): it = True
            elif m.startswith(("</em", "</i>")): it = False
            elif m.startswith(("<strong", "<b>")): b = True
            elif m.startswith(("</strong", "</b>")): b = bold
            continue
        part = html.unescape(part)
        if part:
            out.append(f'<w:r><w:rPr>{"<w:b/>" if b else ""}{"<w:i/>" if it else ""}{f"<w:sz w:val=%s/>" % chr(34).join(["", str(size), ""]) if size else ""}<w:lang w:val="{lang}"/></w:rPr><w:t xml:space="preserve">{escape(part)}</w:t></w:r>')
    return "".join(out)

W = (780, 6900, 6900)
def cell(w, body, fill=None):
    return f'<w:tc><w:tcPr><w:tcW w:w="{w}" w:type="dxa"/>{f"<w:shd w:val=%sclear%s w:color=%sauto%s w:fill=%s{fill}%s/>" % ((chr(34),) * 6) if fill else ""}</w:tcPr>{body}</w:tc>'
def para(r, style="Cell"):
    return f'<w:p><w:pPr><w:pStyle w:val="{style}"/></w:pPr>{r}</w:p>'
def plain(t, lang="hr-HR"):
    return f'<w:r><w:rPr><w:lang w:val="{lang}"/></w:rPr><w:t xml:space="preserve">{escape(t)}</w:t></w:r>'

def row(num, tag, hr, tr, lang):
    bold = tag in HEADS
    tagp = para(plain(tag), "Tag") if tag else ""
    return ('<w:tr><w:trPr><w:cantSplit/></w:trPr>' + cell(W[0], para(plain(str(num)), "Num"))
            + cell(W[1], tagp + para(runs(hr, "hr-HR", bold))) + cell(W[2], (para(plain(" "), "Tag") if tag else "") + para(runs(tr, lang, bold))) + "</w:tr>")

def table(rows, head):
    h = "".join(cell(w, para(plain(t), "Head"), "F0E9DC") for w, t in zip(W, ("br.", "Hrvatski", head)))
    return ('<w:tbl><w:tblPr><w:tblW w:w="%d" w:type="dxa"/><w:tblBorders>' % sum(W)
            + "".join(f'<w:{s} w:val="single" w:sz="4" w:space="0" w:color="D9D2C4"/>' for s in ("top", "left", "bottom", "right", "insideH", "insideV"))
            + '</w:tblBorders><w:tblLayout w:type="fixed"/><w:tblCellMar><w:top w:w="60" w:type="dxa"/><w:left w:w="110" w:type="dxa"/><w:bottom w:w="60" w:type="dxa"/><w:right w:w="110" w:type="dxa"/></w:tblCellMar></w:tblPr>'
            + "<w:tblGrid>" + "".join(f'<w:gridCol w:w="{w}"/>' for w in W) + "</w:tblGrid>"
            + f'<w:tr><w:trPr><w:cantSplit/><w:tblHeader/></w:trPr>{h}</w:tr>' + "".join(rows) + "</w:tbl>")

def build(code):
    word, lang = LANGS[code]
    tr = {norm(k): v for k, v in json.load(open(f"i18n/{code}.json", encoding="utf-8")).items()}
    rels, links = [], {}
    def link(url, text):
        rid = links.setdefault(url, f"rIdL{len(links) + 1}")
        return f'<w:hyperlink r:id="{rid}"><w:r><w:rPr><w:rStyle w:val="Hyperlink"/></w:rPr><w:t>{escape(text)}</w:t></w:r></w:hyperlink>'
    def title(o): return NAMES.get(o, o)
    body = [para(plain(f"Pregled prijevoda: {word}"), "Title"),
            para(plain("Orbita prijevodi, svi tekstovi internetske stranice osim landing stranica") , "Sub")]
    for t in ("Lijevo je hrvatski tekst, a desno prijevod. Ispravke upišite izravno u desni stupac.",
              "Praćenje promjena već je uključeno, pa će Word sam označiti sve što promijenite. Ništa ne treba posebno bojiti ni objašnjavati.",
              "Što je dobro, samo ostavite. Redove nemojte brisati ni premještati, a brojeve u prvom stupcu nemojte mijenjati.",
              "Svaki je tekst naveden samo jednom, i kada se na stranici pojavljuje na više mjesta. Uglate zagrade, npr. [broj], označavaju podatak koji stranica sama upiše, pa ih ostavite.",
              "Ispod naslova svake cjeline nalazi se poveznica, pa odmah možete vidjeti kako prijevod izgleda na stranici."):
        body.append(f'<w:p><w:pPr><w:pStyle w:val="ListBullet"/></w:pPr>{plain(t)}</w:p>')
    body.append(para(plain("Sadržaj"), "TocHead"))
    for n, o in enumerate(order):
        c = len(sections[o]) + (8 if o == "/" else 0)
        body.append(f'<w:p><w:pPr><w:pStyle w:val="Toc"/></w:pPr><w:hyperlink w:anchor="s{n}"><w:r><w:rPr><w:rStyle w:val="Hyperlink"/></w:rPr><w:t>{escape(title(o))}</w:t></w:r></w:hyperlink></w:p>')
    count = 0
    for n, o in enumerate(order):
        body.append(f'<w:p><w:pPr><w:pStyle w:val="Heading1"/>{"<w:pageBreakBefore/>" if n == 0 else ""}</w:pPr><w:bookmarkStart w:id="{n}" w:name="s{n}"/>{plain(title(o))}<w:bookmarkEnd w:id="{n}"/></w:p>')
        if o.startswith("/") or o in (LISTS, SCRIPTS):
            url = LIVE + code + (o if o.startswith("/") else "/")
            body.append(f'<w:p><w:pPr><w:pStyle w:val="Live"/></w:pPr>{link(url, "Otvorite stranicu: " + url)}</w:p>')
        rows, late = [], []
        if o == "/":
            H, T = HERO["hr"], HERO[code]
            em = lambda h: f"{h[0]}<em>{h[1]}</em>{h[2]}"
            for k, (tag, a, b) in enumerate([("ispisuje se iznad naslova", H["typed"], T["typed"]), ("glavni naslov", em(H["head"]), em(T["head"])), ("gumb", H["cta1"], T["cta1"]), ("gumb", H["cta2"], T["cta2"]),
                                             ("dno prvog zaslona", H["label"], T["label"]), ("dno prvog zaslona", "30+ " + H["f1"], "30+ " + T["f1"]), ("dno prvog zaslona", "9 " + H["f2"], "9 " + T["f2"]),
                                             ("dno prvog zaslona", H["f3"], T["f3"]), ("dno prvog zaslona", H["f4"], T["f4"])], 1):
                rows.append(row(f"H{k}", tag, a, b, lang)); count += 1
        hero_hr = {norm(x) for x in (HERO["hr"]["label"], HERO["hr"]["f1"], HERO["hr"]["f2"], HERO["hr"]["f3"], HERO["hr"]["f4"])}
        for num, s in sections[o]:
            t = tr[norm(s["hr"])]
            assert t.strip()
            tag = KIND.get(norm(s["hr"]), "")
            (late if tag in META else rows).append(row(num, tag, s["hr"], t, lang)); count += 1
        body.append(table(rows + late, word.capitalize()))
        body.append(para("", "Gap"))
    ns = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"'
    doc = f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:document {ns}><w:body>{"".join(body)}<w:sectPr><w:footerReference w:type="default" r:id="rIdF"/><w:pgSz w:w="16838" w:h="11906" w:orient="landscape"/><w:pgMar w:top="1000" w:right="1100" w:bottom="900" w:left="1100" w:header="500" w:footer="450" w:gutter="0"/></w:sectPr></w:body></w:document>'
    def st(i, name, ppr="", rpr="", based="Normal", typ="paragraph", extra=""):
        return f'<w:style w:type="{typ}" w:styleId="{i}"{" w:customStyle=%s1%s" % (chr(34), chr(34)) if i in ("Cell", "Tag", "Num", "Head", "Sub", "TocHead", "Toc", "Live", "Gap") else ""}><w:name w:val="{name}"/>{f"<w:basedOn w:val=%s{based}%s/>" % (chr(34), chr(34)) if based else ""}{extra}<w:qFormat/>{f"<w:pPr>{ppr}</w:pPr>" if ppr else ""}{f"<w:rPr>{rpr}</w:rPr>" if rpr else ""}</w:style>'
    sp = lambda b, a, l=264: f'<w:spacing w:before="{b}" w:after="{a}" w:line="{l}" w:lineRule="auto"/>'
    styles = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:styles {ns}><w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="Calibri" w:hAnsi="Calibri" w:eastAsia="Calibri" w:cs="Calibri"/><w:sz w:val="22"/><w:szCs w:val="22"/><w:lang w:val="hr-HR"/></w:rPr></w:rPrDefault></w:docDefaults>'
        + '<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/><w:qFormat/></w:style>'
        + st("Title", "Title", sp(0, 60), '<w:b/><w:sz w:val="44"/>') + st("Sub", "Sub", sp(0, 260), '<w:color w:val="626973"/><w:sz w:val="24"/>')
        + st("Heading1", "heading 1", "<w:keepNext/>" + sp(360, 40) + '<w:outlineLvl w:val="0"/>', '<w:b/><w:color w:val="B9482D"/><w:sz w:val="30"/>')
        + st("ListBullet", "List Bullet", '<w:numPr><w:ilvl w:val="0"/><w:numId w:val="1"/></w:numPr>' + sp(0, 80))
        + st("TocHead", "TocHead", "<w:keepNext/>" + sp(260, 60), '<w:b/><w:sz w:val="24"/>') + st("Toc", "Toc", sp(0, 20))
        + st("Cell", "Cell", sp(0, 0, 259)) + st("Tag", "Tag", sp(0, 10, 240), '<w:color w:val="8A8F98"/><w:sz w:val="16"/>')
        + st("Num", "Num", sp(0, 0, 259), '<w:color w:val="8A8F98"/><w:sz w:val="18"/>') + st("Head", "Head", sp(0, 0, 240), "<w:b/>")
        + st("Live", "Live", "<w:keepNext/>" + sp(0, 100), '<w:sz w:val="20"/>') + st("Gap", "Gap", sp(0, 0, 240), '<w:sz w:val="8"/>')
        + '<w:style w:type="character" w:styleId="Hyperlink"><w:name w:val="Hyperlink"/><w:rPr><w:color w:val="2A6F9E"/><w:u w:val="single"/></w:rPr></w:style></w:styles>')
    numbering = f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:numbering {ns}><w:abstractNum w:abstractNumId="0"><w:multiLevelType w:val="hybridMultilevel"/><w:lvl w:ilvl="0"><w:start w:val="1"/><w:numFmt w:val="bullet"/><w:lvlText w:val="•"/><w:lvlJc w:val="left"/><w:pPr><w:ind w:left="340" w:hanging="340"/></w:pPr></w:lvl></w:abstractNum><w:num w:numId="1"><w:abstractNumId w:val="0"/></w:num></w:numbering>'
    settings = f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:settings {ns}><w:zoom w:percent="110"/><w:trackRevisions/><w:defaultTabStop w:val="720"/><w:compat><w:compatSetting w:name="compatibilityMode" w:uri="http://schemas.microsoft.com/office/word" w:val="15"/></w:compat></w:settings>'
    footer = f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:ftr {ns}><w:p><w:pPr><w:jc w:val="right"/></w:pPr><w:r><w:rPr><w:color w:val="8A8F98"/><w:sz w:val="18"/></w:rPr><w:t xml:space="preserve">Orbita prijevodi, {word}, str. </w:t></w:r><w:r><w:rPr><w:color w:val="8A8F98"/><w:sz w:val="18"/></w:rPr><w:fldChar w:fldCharType="begin"/></w:r><w:r><w:rPr><w:color w:val="8A8F98"/><w:sz w:val="18"/></w:rPr><w:instrText xml:space="preserve"> PAGE </w:instrText></w:r><w:r><w:fldChar w:fldCharType="separate"/></w:r><w:r><w:rPr><w:color w:val="8A8F98"/><w:sz w:val="18"/></w:rPr><w:t>1</w:t></w:r><w:r><w:fldChar w:fldCharType="end"/></w:r></w:p></w:ftr>'
    R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
    PK = "http://schemas.openxmlformats.org/package/2006"
    rel = f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="{PK}/relationships">' + "".join(f'<Relationship Id="{i}" Type="{R}/{t}" Target="{t2}"/>' for i, t, t2 in (("rIdS", "styles", "styles.xml"), ("rIdN", "numbering", "numbering.xml"), ("rIdT", "settings", "settings.xml"), ("rIdF", "footer", "footer1.xml"))) + "".join(f'<Relationship Id="{i}" Type="{R}/hyperlink" Target="{escape(u)}" TargetMode="External"/>' for u, i in links.items()) + "</Relationships>"
    M = "application/vnd.openxmlformats-officedocument.wordprocessingml"
    types = f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="{PK}/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/>' + "".join(f'<Override PartName="/word/{p}.xml" ContentType="{M}.{c}+xml"/>' for p, c in (("document", "document.main"), ("styles", "styles"), ("numbering", "numbering"), ("settings", "settings"), ("footer1", "footer"))) + "</Types>"
    os.makedirs("i18n/word", exist_ok=True)
    path = f"i18n/word/Orbita prijevodi, pregled, {word}.docx"
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", types)
        z.writestr("_rels/.rels", f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="{PK}/relationships"><Relationship Id="rId1" Type="{R}/officeDocument" Target="word/document.xml"/></Relationships>')
        for n, c in (("document", doc), ("styles", styles), ("numbering", numbering), ("settings", settings), ("footer1", footer)):
            z.writestr(f"word/{n}.xml", c)
        z.writestr("word/_rels/document.xml.rels", rel)
    print(path, count, "redova")

for code in LANGS:
    build(code)
