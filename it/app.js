const $ = (s) => document.querySelector(s);

// Always start at the top after a refresh, but follow a link that points to a section (e.g. "Zatražite ponudu" on another page)
history.scrollRestoration = "manual";
const arrive = performance.getEntriesByType("navigation")[0]?.type === "reload" ? "" : location.hash;
if (location.hash) history.replaceState(null, "", location.pathname);
scrollTo(0, 0);

// Typewriter line above the headline
const typed = $("#typed"), calm = matchMedia("(prefers-reduced-motion: reduce)").matches;
let typeTimer;
function typeLine(text) {
  clearTimeout(typeTimer);
  typed.textContent = "";
  if (calm) { typed.textContent = text; return; }
  (function type() {
    typed.textContent = text.slice(0, typed.textContent.length + 1);
    if (typed.textContent.length < text.length) typeTimer = setTimeout(type, 40 + Math.random() * 50);
  })();
}

// The light bulb in the header: each press lights it and retypes the first screen in the next language
const bulb = $("#bulb"), hero = $(".hero"), heroLangs = Object.keys(HERO_I18N);
if (location.search.includes("warm")) hero.classList.add("warm");
// Each language version of the page starts the first screen in its own language
const startLang = Math.max(0, heroLangs.indexOf(document.documentElement.lang));
let heroLang = startLang;
typeTimer = setTimeout(() => typeLine(HERO_I18N[heroLangs[heroLang]].typed), 700);
bulb.addEventListener("click", () => {
  bulb.classList.remove("pull"); void bulb.offsetWidth; bulb.classList.add("pull");
  heroLang = (heroLang + 1) % heroLangs.length;
  const code = heroLangs[heroLang], t = HERO_I18N[code];
  bulb.classList.toggle("on", heroLang !== startLang);
  hero.classList.toggle("lit", heroLang !== startLang);
  $("#bulbLang").textContent = t.name;
  if (scrollY > 80) scrollTo({ top: 0, behavior: "smooth" });
  hero.classList.add("swap");
  typeLine(t.typed);
  setTimeout(() => {
    $("#hLabel").textContent = t.label;
    $("#hHead").innerHTML = `${t.head[0]}<wbr><em>${t.head[1]}</em>${t.head[2]}`;
    $("#hHead").lang = code;
    $("#hCta1").textContent = t.cta1;
    $("#hCta2").textContent = t.cta2;
    $("#hF1").textContent = t.f1;
    $("#hF2").textContent = t.f2;
    $("#hF3").textContent = t.f3;
    $("#hF4").textContent = t.f4;
    hero.classList.remove("swap");
  }, 260);
});

// Nav
const nav = $("#nav"), burger = $("#burger"), navLinks = $("#navLinks");
const heroEl = $(".hero");
const onScroll = () => {
  nav.classList.toggle("scrolled", scrollY > 20);
  nav.classList.toggle("on-dark", scrollY < heroEl.offsetHeight - 70);
};
addEventListener("scroll", onScroll, { passive: true });
onScroll();
burger.addEventListener("click", () => {
  const open = navLinks.classList.toggle("open");
  burger.classList.toggle("open", open);
  burger.setAttribute("aria-expanded", open);
});
navLinks.addEventListener("click", () => { navLinks.classList.remove("open"); burger.classList.remove("open"); });

// Services
const svcList = $("#svcList"), svcPanel = $("#svcPanel");
const svcHome = svcPanel.parentElement;
let svcCurrent = 0;
function showService(i) {
  svcCurrent = i;
  const s = SERVICES[i];
  [...svcList.children].forEach((li, n) => li.classList.toggle("active", n === i));
  svcPanel.innerHTML = `
    <p class="label">${String(i + 1).padStart(2, "0")} / ${String(SERVICES.length).padStart(2, "0")}</p>
    <h3>${s.name}</h3>
    <p>${s.text}</p>
    <ul>${s.items.map((x) => `<li>${x}</li>`).join("")}</ul>
    <a class="svc-more" href="${s.slug}/">Maggiori informazioni sul servizio</a><br>
    <a class="pill pill-ink" href="#ponuda" data-svc="${s.name}">Richiedete un preventivo per questo servizio</a>`;
  // On phones the details open right under the tapped service, like an accordion
  if (innerWidth < 900) svcList.children[i].appendChild(svcPanel);
  else if (svcPanel.parentElement !== svcHome) svcHome.appendChild(svcPanel);
  svcPanel.classList.remove("in");
  void svcPanel.offsetWidth;
  svcPanel.classList.add("in");
}
SERVICES.forEach((s, i) => {
  const li = document.createElement("li");
  li.innerHTML = `<button role="tab"><span class="svc-name">${s.name}</span><span class="svc-short">${s.short}</span></button>`;
  li.firstChild.addEventListener("click", () => {
    showService(i);
    if (innerWidth < 900) svcPanel.scrollIntoView({ behavior: "smooth", block: "nearest" });
  });
  li.firstChild.addEventListener("mouseenter", () => { if (innerWidth >= 900) showService(i); });
  svcList.appendChild(li);
});
showService(0);

// Languages
const langs = $("#langs"), langInput = $("#langInput"), langEmpty = $("#langEmpty");
const plain = (s) => s.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/đ/g, "d");
LANGUAGES.forEach((l) => {
  const li = document.createElement("li");
  li.innerHTML = `<button type="button"><img src="https://cdn.jsdelivr.net/npm/flag-icons@7.2.3/flags/1x1/${FLAGS[l]}.svg" alt="" width="24" height="24" loading="lazy">${l}</button>`;
  li.firstChild.addEventListener("click", () => {
    form.elements.to.value = l;
    $("#ponuda").scrollIntoView({ behavior: "smooth" });
  });
  langs.appendChild(li);
  $("#langList").insertAdjacentHTML("beforeend", `<option value="${l}">`);
});
langInput.addEventListener("input", () => {
  const q = plain(langInput.value.trim());
  let shown = 0;
  [...langs.children].forEach((li) => {
    const hit = plain(li.textContent).includes(q);
    li.hidden = !hit;
    if (hit) shown++;
  });
  langEmpty.hidden = shown > 0;
});

// Testimonials
const stage = $("#quoteStage");
let q = 0, qTimer;
function showQuote(i) {
  q = (i + QUOTES.length) % QUOTES.length;
  const t = QUOTES[q];
  stage.classList.remove("in");
  setTimeout(() => {
    stage.innerHTML = `<blockquote>${t.text}</blockquote><p class="who"><strong>${t.who}</strong>${t.role}</p>`;
    $("#qCount").textContent = `${q + 1} / ${QUOTES.length}`;
    stage.classList.add("in");
  }, 250);
  clearInterval(qTimer);
  qTimer = setInterval(() => showQuote(q + 1), 8000);
}
$("#qPrev").addEventListener("click", () => showQuote(q - 1));
$("#qNext").addEventListener("click", () => showQuote(q + 1));
showQuote(0);

// Quote form
const form = $("#quoteForm"), chips = $("#svcChips");
SERVICES.forEach((s) => {
  chips.insertAdjacentHTML("beforeend", `<label class="chip"><input type="checkbox" name="svc[]" value="${s.name}"><span>${s.name}</span></label>`);
});
document.addEventListener("click", (e) => {
  const a = e.target.closest("[data-svc]");
  if (!a) return;
  chips.querySelectorAll("input").forEach((c) => (c.checked = c.value === a.dataset.svc));
  form.dispatchEvent(new Event("svc"));
  if (a.dataset.doc) form.elements.msg.value = `Documento: ${a.dataset.doc}`;
});


// Reveal on scroll
const io = new IntersectionObserver((entries) => {
  entries.forEach((en) => { if (en.isIntersecting) { en.target.classList.add("shown"); io.unobserve(en.target); } });
}, { threshold: 0.12 });
document.querySelectorAll(".reveal").forEach((el) => io.observe(el));

// Floating button hides once the form is on screen
const floatCta = $(".float-cta"), seen = new Set();
new IntersectionObserver((entries) => {
  entries.forEach((en) => en.isIntersecting ? seen.add(en.target) : seen.delete(en.target));
  floatCta.classList.toggle("hide", seen.size > 0);
}, { threshold: 0.05 }).observe($("#ponuda"));
// The first screen already has its own button, so the floating one waits until it is passed
new IntersectionObserver(([en]) => { en.isIntersecting ? seen.add(en.target) : seen.delete(en.target); floatCta.classList.toggle("hide", seen.size > 0); }, { threshold: 0.35 }).observe($(".hero"));
// Move the service details between accordion and side panel when the window crosses the phone width
addEventListener("resize", () => { const phone = innerWidth < 900, inSide = svcPanel.parentElement === svcHome; if (phone === inSide) showService(svcCurrent); });

// Decorative letters drift a little as the page scrolls
const glyphs = [...document.querySelectorAll(".glyph")];
if (!matchMedia("(prefers-reduced-motion: reduce)").matches) {
  const drift = () => glyphs.forEach((gl) => {
    const r = gl.parentElement.getBoundingClientRect();
    gl.style.transform = `translateY(${(r.top - innerHeight / 2) * gl.dataset.speed}px)`;
  });
  addEventListener("scroll", drift, { passive: true });
  drift();
}

// Hang the bulb on a longer cord, right above the last "o" of "povezujemo" (the highlighted word)
function placeLamp() {
  const cord = bulb.querySelector(".cord");
  cord.style.height = "";
  if (innerWidth <= 900) { bulb.style.left = ""; return; }
  const word = $("#hHead em")?.firstChild;
  if (!word || !word.length) return;
  const range = document.createRange();
  range.setStart(word, word.length - 1);
  range.setEnd(word, word.length);
  const o = range.getBoundingClientRect();
  const glass = bulb.querySelector("svg").getBoundingClientRect(), box = bulb.getBoundingClientRect();
  // A little left of the letter, hanging just above the headline (the slogan now sits under the globe)
  const headTop = $("#hHead").getBoundingClientRect().top;
  let glassLeft = o.left + o.width / 2 - 66 - glass.width / 2, bottom = o.top;
  if (cord.offsetHeight + headTop - 10 - glass.bottom >= 40) bottom = headTop - 10;
  // Lengthen the cord so the glass ends just above that line, clear of tall letters in every language
  const cordH = Math.max(40, cord.offsetHeight + bottom - glass.bottom);
  // On short screens the shortest cord still reaches the headline: then hang the glass just right of the text on that line
  const gTop = glass.top + cordH - cord.offsetHeight, gBottom = gTop + glass.height;
  const all = document.createRange(); all.selectNodeContents($("#hHead"));
  const hit = [...all.getClientRects()].filter(r => r.width && r.bottom > gTop && r.top < gBottom && r.right > glassLeft && r.left < glassLeft + glass.width);
  if (hit.length) glassLeft = Math.max(...hit.map(r => r.right)) + 24;
  bulb.style.left = `${glassLeft - (glass.left - box.left) - nav.getBoundingClientRect().left}px`;
  cord.style.height = `${cordH}px`;
}

// Keep the coffee cup just right of the headline on every desktop screen shape (MacBooks crop the photo more)
const CUP_LEFT = 0.452, heroBg = $("#heroBg"), heroImg = new Image();
// Path from the stylesheet link, so it also works on the language versions (/en/ and the rest)
heroImg.src = document.querySelector('link[href*="styles.css"]').getAttribute("href").replace(/styles\.css.*$/, "") + "assets/hero-desk.webp?v=81";
function placeHeroBg() {
  if (!heroBg) return;
  heroBg.style.backgroundPosition = heroBg.style.maskImage = heroBg.style.webkitMaskImage = "";
  const em = $("#hHead em");
  if (innerWidth <= 900 || !em || !heroImg.naturalWidth) return;
  const W = heroBg.offsetWidth, H = heroBg.offsetHeight, k = 1.1;
  const dispW = heroImg.naturalWidth * Math.max(W / heroImg.naturalWidth, H / heroImg.naturalHeight);
  const textRight = e => { const r = document.createRange(); r.selectNodeContents(e); return r.getBoundingClientRect().right; };
  const target = Math.max(...[...document.querySelectorAll("#hHead, .hero-cta")].map(textRight)) + 24;
  // Screen x of a point = W - (W - x) * k, because the layer is scaled 1.1 from its right edge
  const need = W - (W - target) / k - CUP_LEFT * dispW;
  // Up to 130px of the photo's left edge may come into view; it fades into the dark wood colour there
  const left = Math.min(130, Math.max(W - dispW, need));
  heroBg.style.backgroundPosition = `${left}px 50%`;
  const fade = left > 0 ? `linear-gradient(90deg, transparent ${left}px, #000 ${left + 140}px)` : "";
  heroBg.style.maskImage = heroBg.style.webkitMaskImage = fade;
}
// The six hero facts stay on one line on computers: tighten the spacing, then the letters, until they fit
const facts = $(".hero-foot");
function fitFacts() {
  if (!facts) return;
  facts.style.letterSpacing = facts.style.fontSize = "";
  if (innerWidth <= 900) return;
  const lines = () => { const t = [...facts.children].map(c => c.getBoundingClientRect().top); return Math.max(...t) - Math.min(...t) > 12 ? 2 : 1; };
  let fs = parseFloat(getComputedStyle(facts).fontSize);
  for (const ls of [0.12, 0.1, 0.08]) { if (lines() === 1) return; facts.style.letterSpacing = ls + "em"; }
  while (lines() > 1 && fs > 9.5) { fs -= 0.5; facts.style.fontSize = fs + "px"; }
}
function placeHero() { placeHeroBg(); placeLamp(); fitFacts(); }
heroImg.addEventListener("load", placeHeroBg);
document.fonts.ready.then(placeHero);
addEventListener("resize", placeHero);

$("#year").textContent = new Date().getFullYear();

// Language menu in the header: close it when clicking elsewhere or pressing Escape
document.addEventListener("click", (e) => { document.querySelectorAll(".lang-switch[open]").forEach((d) => { if (!d.contains(e.target)) d.open = false; }); });
document.addEventListener("keydown", (e) => { if (e.key === "Escape") document.querySelectorAll(".lang-switch[open]").forEach((d) => { d.open = false; }); });

// Client names move in rows, every other row the opposite way. Only the names near the screen are kept in the page, so long lists stay light.
if (!matchMedia("(prefers-reduced-motion: reduce)").matches) document.querySelectorAll(".marquee").forEach((strip, r) => {
  const track = strip.firstElementChild, names = [...track.children].map((s) => s.textContent), speed = r % 2 ? 0.05 : -0.05;
  const span = (i) => { const s = document.createElement("span"); s.textContent = names[((i % names.length) + names.length) % names.length]; return s; };
  let head = 0, next = 0, x = 0, last = 0, hover = false, seen = true;
  const fill = () => { while (!track.firstChild || track.scrollWidth - track.firstChild.offsetWidth < strip.clientWidth + 400) track.append(span(next++)); };
  track.replaceChildren(); fill();
  document.fonts.ready.then(fill);
  addEventListener("resize", fill);
  strip.addEventListener("mouseenter", () => { hover = true; });
  strip.addEventListener("mouseleave", () => { hover = false; });
  new IntersectionObserver(([e]) => { seen = e.isIntersecting; }).observe(strip);
  requestAnimationFrame(function move(t) {
    const dt = Math.min(t - last, 50); last = t;
    if (seen && !hover) {
      x += dt * speed;
      if (speed < 0 && -x >= track.firstChild.offsetWidth) { x += track.firstChild.offsetWidth; track.firstChild.remove(); head++; fill(); }
      if (speed > 0 && x > 0) {
        const s = span(--head); track.prepend(s); x -= s.offsetWidth;
        while (track.children.length > 3 && track.scrollWidth - s.offsetWidth - track.lastChild.offsetWidth > strip.clientWidth + 400) { track.lastChild.remove(); next--; }
      }
      track.style.transform = `translateX(${x}px)`;
    }
    requestAnimationFrame(move);
  });
});

// Came here from a service page: tick that service in the form and go straight to the linked section
try {
  const svc = sessionStorage.getItem("orbitaSvc");
  sessionStorage.removeItem("orbitaSvc");
  if (svc && arrive === "#ponuda") { chips.querySelectorAll("input").forEach((c) => (c.checked = c.value === svc)); form.dispatchEvent(new Event("svc")); }
} catch {}
if (/^#[\w-]+$/.test(arrive) && document.querySelector(arrive)) {
  const go = () => document.querySelector(arrive).scrollIntoView({ behavior: "instant" });
  let moved = false;
  ["wheel", "touchstart", "keydown", "mousedown"].forEach((t) => addEventListener(t, () => { moved = true; }, { once: true, passive: true }));
  go();
  addEventListener("load", () => { if (!moved) go(); });
  document.fonts.ready.then(() => { if (!moved) go(); });
}
