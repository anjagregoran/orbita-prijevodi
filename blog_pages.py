# Blog: approved articles live in _blog/ as Markdown (GitHub Pages and the upload zip skip folders starting with _).
# Run by build_pages.py, so head(), NAV, page_hero() and the rest are already defined.
import re

def md_inline(t):
    t = e(t)
    t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    return re.sub(r"\*(.+?)\*", r"<em>\1</em>", t)

def md_html(text):
    out = []
    for block in re.split(r"\n\s*\n", text.strip()):
        if block.strip().startswith('<div class="table-wrap">'):  # tables from the old WordPress articles, kept as HTML
            out.append(block.strip())
            continue
        lines = block.strip().split("\n")
        if lines[0].startswith("## "):
            out.append(f"<h2>{md_inline(lines[0][3:])}</h2>")
            lines = lines[1:]
            if not lines:
                continue
        if all(re.match(r"\d+\. ", l) for l in lines):
            out.append("<ol>" + "".join("<li>" + md_inline(re.sub(r"^\d+\. ", "", l)) + "</li>" for l in lines) + "</ol>")
        elif all(l.startswith("- ") for l in lines):
            out.append("<ul>" + "".join("<li>" + md_inline(l[2:]) + "</li>" for l in lines) + "</ul>")
        elif len(lines) == 1 and re.fullmatch(r"\*[^*].*\*", lines[0]):
            out.append('<p class="post-note">' + md_inline(lines[0][1:-1]) + "</p>")
        else:
            out.append("<p>" + "<br>".join(md_inline(l) for l in lines) + "</p>")
    return "\n".join(out)

MONTHS = ["siječnja", "veljače", "ožujka", "travnja", "svibnja", "lipnja", "srpnja", "kolovoza", "rujna", "listopada", "studenoga", "prosinca"]
posts = []
for fn in sorted(os.listdir("_blog"), reverse=True):
    if not fn.endswith(".md"):
        continue
    raw = open(os.path.join("_blog", fn)).read()
    meta_part, body = raw.split("\n---\n")[:2]
    meta = dict(l.split(": ", 1) for l in meta_part.strip().split("\n") if ": " in l)
    lines = body.strip().split("\n")
    y, m, d = map(int, fn[:10].split("-"))
    posts.append(dict(slug=meta["Adresa (slug)"], title=lines[0].lstrip("# ").strip(), seo=meta["SEO naslov"], desc=meta["Meta opis"],
        date=fn[:10], date_hr=f"{d}. {MONTHS[m - 1]} {y}.", body=md_html("\n".join(lines[1:])),
        # "Fotografija: blog/<slug>.webp | 50% 40%" puts a photo behind the title (assets/blog/, with a .jpg twin for link previews)
        photo=[x.strip() for x in meta["Fotografija"].split("|")] if meta.get("Fotografija") else None,
        photo_alt=meta.get("Opis fotografije", ""),
        photo_credit=", ".join(x.strip() for x in meta.get("Izvor fotografije", "").split(",")[:2][::-1]) if meta.get("Izvor fotografije") else "",
        minutes=max(1, round(len(re.sub(r"<[^>]+>", " ", md_html("\n".join(lines[1:]))).split()) / 200))))

# Short contact line above every article, so a reader can get in touch without scrolling
POST_CONTACT = '''<aside class="post-contact" aria-label="Kontakt">
      <p>Trebate prijevod ili savjet oko dokumenata? Javite nam se:</p>
      <ul>
        <li><span>Rijeka i Kastav</span><a href="tel:+385981631930">098 163 19 30</a><a href="mailto:info@orbitaprijevodi.com">info@orbitaprijevodi.com</a></li>
        <li><span>Zagreb</span><a href="tel:+385916126784">091 612 6784</a><a href="mailto:zagreb@orbitaprijevodi.com">zagreb@orbitaprijevodi.com</a></li>
      </ul>
    </aside>'''

def journal_bar():
    # Both offices across the top of every blog page (Diana wants them visible at the top), in the journal style
    cells = ""
    for key, (city, mob, no) in zip(("rijeka", "zagreb"), PHONES):
        o = OFFICES[key]
        cells += f'''<p><strong>{city}</strong><span>{o["street"]}, {o["city"]}</span><a href="tel:+{no}">{mob}</a><a href="mailto:{o["email"]}">{o["email"]}</a></p>'''
    return f'<div class="j-bar" aria-label="Naši uredi">{cells}</div>'

# Diana, 22 Dec: "ispeci pa reci", a hand cooking letters in a little pot, at the end of the line above the title
POT = """<svg class="j-pot" viewBox="0 -8 144 106" fill="none" stroke="#5f4b3a" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
<path d="M27 66 5 60.500c-3.400-.8-4.400 4.200-1 5.200l24 7" fill="#d9a184"/>
<path d="M26 62c0 13 2 23 7 29 3 3.500 7 5 12 5h22c5 0 9-1.500 12-5 5-6 7-16 7-29Z" fill="#b9cfe0"/>
<ellipse cx="56" cy="62" rx="30" ry="8" fill="#fbf3e4"/>
<path d="M62 63 93 27" stroke="#5f4b3a" stroke-width="6.600"/><path d="M62 63 93 27" stroke="#d9a184" stroke-width="2.600"/>
<path d="M107 9 119-4c1-1 2-1 3 0l18 17c1 1 1 2 0 3l-13 13Z" fill="#cf6a47"/>
<path d="M98 11 104 6.500c1-.8 2-.7 3 .2L127.500 26c1 1 1 2 .1 3L121 34Z" fill="#fbf3e4"/>
<path d="M98 11c-6 1-11 4-15 9-2.500 3-1.500 6 1.500 6.500-2.500 3-1 6 2 6.500-1.500 3 .5 5.700 3.500 5.500-.5 3 2 5 5 4 9-1 18-5 26-10.500Z" fill="#f6dcc6"/>
<path d="M84.500 26.500c3 .3 6-1.300 8.500-3.500M86.500 33c3.300.2 6.300-1.300 8.800-3.500M90 38.500c3 .1 5.500-1 7.700-3"/>
<g fill="#cf6a47" stroke="none" font-family="Fraunces, Georgia, serif" font-weight="600" text-anchor="middle">
<text x="42" y="66" font-size="13" transform="rotate(-10 42 66)">b</text>
<text x="36" y="46" font-size="19" transform="rotate(-14 36 46)">ž</text>
<text x="58" y="36" font-size="22" fill="#5b8db8" transform="rotate(10 58 36)">a</text>
<text x="40" y="21" font-size="18" fill="#5f4b3a" transform="rotate(-8 40 21)">č</text></g>
</svg>"""
BLOG_NAME = 'Orbita <i class="j-br" aria-hidden="true"></i> <span class="nw">Ispeci pa reci - kutak za blog</span>'

def photo_pos(p):
    return p["photo"][1] if len(p["photo"]) > 1 else "50% 50%"

for p in posts:
    path = f"blog/{p['slug']}/"
    photo_html = (f'<figure class="j-photo"><img src="../assets/{p["photo"][0]}?v={V}" alt="{e(p["photo_alt"] or p["title"])}" width="1600" height="1067" style="object-position:{photo_pos(p)}">'
        + (f'<figcaption>Fotografija: {e(p["photo_credit"])}</figcaption>' if p["photo_credit"] else "") + "</figure>") if p["photo"] else ""
    ld = {"@context": "https://schema.org", "@graph": [crumbs_ld([("Početna", ""), ("Blog", "blog/"), (p["title"], path)]),
        {"@type": "BlogPosting", "headline": p["title"], "description": p["desc"], "datePublished": p["date"], "inLanguage": "hr",
         "mainEntityOfPage": f"{SITE}/{path}", "author": {"@type": "Organization", "name": "Orbita prijevodi"},
         "publisher": {"@type": "Organization", "name": "Orbita prijevodi", "logo": {"@type": "ImageObject", "url": f"{SITE}/assets/orbita-logo.png"}}}]}
    html_out = (head(p["seo"] + " | Orbita", p["desc"], path, ld).replace('content="website"', 'content="article"')
        .replace("/assets/hero-desk.jpg", "/assets/" + p["photo"][0].rsplit(".", 1)[0] + ".jpg" if p["photo"] else "/assets/hero-desk.jpg") + NAV + "<main>\n  "
        + f'''<section class="journal j-article">
    {journal_bar()}
    <header class="j-head">
      <nav class="crumbs j-crumbs" aria-label="Putanja"><a href="../">Početna</a> <span>/</span> <a href="../blog/">Blog</a></nav>
      <p class="j-kicker">{BLOG_NAME} <i class="j-br" aria-hidden="true"></i> <span class="nw">{p["date_hr"]}</span> <i aria-hidden="true"></i> <span class="nw">{p["minutes"]} min čitanja</span> {POT}</p>
      <h1>{e(p["title"])}</h1>
      <p class="j-dek">{e(p["desc"])}</p>
    </header>
    {photo_html}
    <div class="j-body">
      <article class="j-prose">{p["body"]}</article>
      <p class="j-sign">Vaš Orbita tim iz Kastva i Zagreba</p>
    </div>
  </section>
  ''' + cta_band() + "</main>\n" + footer())
    # Article pages sit two folders deep, so every relative link needs one more step up
    write(path, html_out.replace('"../', '"../../').replace('url(../', 'url(../../').replace('"../../blog/"', '"../"'))
    pages.append(path)

path = "blog/"
def entry_photo(p):
    return f'<span class="j-entry-photo"><img src="../assets/{p["photo"][0]}?v={V}" alt="" loading="lazy" style="object-position:{photo_pos(p)}"></span>' if p["photo"] else ""

cards = "".join(f'''<a class="j-entry" href="{p["slug"]}/">{entry_photo(p)}<span class="j-entry-text"><span class="j-kicker">{p["date_hr"]} <i aria-hidden="true"></i> {p["minutes"]}&nbsp;min&nbsp;čitanja</span><h2>{e(p["title"])}</h2><span class="j-entry-dek">{e(p["desc"])}</span><span class="j-more">Pročitajte članak</span></span></a>''' for p in posts)
if posts:
    listing = f'<div class="j-list" lang="hr" translate="no">{cards}</div>'  # articles exist in Croatian only
else:
    listing = '''<div class="blog-empty">
      <h2>Prvi članci stižu uskoro</h2>
      <p>Pripremamo praktične vodiče o ovjerenim prijevodima, potvrdi Apostille, dokumentima za inozemstvo, kao i korisne informacije o jezicima. Dok ih ne objavimo, odgovore na najčešća pitanja pronaći ćete na stranici Česta pitanja.</p>
      <a class="pill pill-line" href="../cesta-pitanja/">Česta pitanja</a>
    </div>'''
ld = {"@context": "https://schema.org", "@graph": [crumbs_ld([("Početna", ""), ("Blog", path)])]}
html_out = (head("Blog: savjeti o prijevodima, ovjerama i dokumentima | Orbita prijevodi", "Praktični savjeti o ovjerenim prijevodima, apostilleu i dokumentima za inozemstvo te zanimljivosti o jezicima, iz svakodnevnog rada prevoditeljske agencije Orbita.", path, ld)
    + NAV + "<main>\n  " + f'''<section class="journal j-index">
    {journal_bar()}
    <header class="j-head">
      <nav class="crumbs j-crumbs" aria-label="Putanja"><a href="../">Početna</a> <span>/</span> <span aria-current="page">Blog</span></nav>
      <p class="j-kicker">{BLOG_NAME} {POT}</p>
      <h1>Savjeti iz <em>prevoditeljskog ureda</em></h1>
      <p class="j-dek">Praktični vodiči i savjeti vezani uz naše usluge nadahnuti našim svakodnevnim radom kao i odgovori na česta pitanja uz poneku jezičnu zanimljivost iz naše svakodnevne prakse.</p>
    </header>
    {listing}
  </section>
  ''' + cta_band() + "</main>\n" + footer())
if not posts:  # keep an empty listing out of Google until the first article is up
    html_out = html_out.replace("<head>", '<head>\n<meta name="robots" content="noindex">', 1)
write("blog", html_out)
if posts:
    pages.append(path)

# Home page: the three newest articles, shown only once there is at least one
home_cards = "".join(f'''<a class="svc-card" href="blog/{p["slug"]}/"><p class="post-date">{p["date_hr"]}</p><h3>{e(p["title"])}</h3><p>{e(p["desc"])}</p><span>Pročitajte</span></a>''' for p in posts[:3])
home_section = f'''
  <section class="section" id="blog">
    <div class="section-head reveal"><p class="label">Blog</p><h2>Savjeti iz <em>prevoditeljskog ureda</em></h2></div>
    <div class="svc-cards">{home_cards}</div>
    <p class="blog-more"><a class="pill pill-line" href="blog/">Svi članci</a></p>
  </section>
  ''' if posts and posts[0]["date"] >= "2026" else ""  # old WordPress articles stay off the home page; it shows up with the first new post
home = open("index.html").read()
home = re.sub(r"<!--BLOG-->.*?<!--/BLOG-->", lambda m: "<!--BLOG-->" + home_section + "<!--/BLOG-->", home, flags=re.S)
open("index.html", "w").write(home)
