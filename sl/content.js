// All editable text lists for the site live here.

const SERVICES = [
  {
    name: "Sodni prevodi",
    slug: "ovjereni-prijevodi",
    short: "Z žigom in podpisom sodnega tolmača",
    text: "Prevode uradnih dokumentov za vas hitro in skrbno pripravijo naši preverjeni sodni tolmači. Prevod se zveže z izvirnikom ali njegovo kopijo, tolmač pa z žigom in podpisom jamči, da se ujema z izvirnim dokumentom.",
    items: ["Spričevala in diplome", "Rojstni in poročni listi", "Delovna dovoljenja", "Izpiski iz sodnega registra", "Strokovna in izvedenska mnenja", "Zdravniški izvidi"]
  },
  {
    name: "Pisni prevodi",
    slug: "pisani-prijevodi",
    short: "Splošna in strokovna besedila z vseh področij",
    text: "Zaupajte nam splošna in strokovna besedila, rokopise, podnapise, spletne strani in programsko opremo. Strokovna besedila prevzamejo prevajalci, ki poznajo področje in njegovo terminologijo, za angleščino, nemščino, italijanščino, slovenščino in srbščino pa ponujamo tudi delo z orodji CAT.",
    items: ["Strokovna in tehnična besedila", "Spletne strani", "Programska oprema", "Podnapisi", "Rokopisi"]
  },
  {
    name: "Ustno prevajanje",
    slug: "usmeni-prijevodi",
    short: "Simultano, konsekutivno in šepetano",
    text: "Za tolmačenje na svojih dogodkih izberite izkušene tolmače z odličnim znanjem jezikov. Zagotovimo tudi sodnega tolmača pri notarju ali na sodišču, spremstvo tolmača in tolmačenje v več jezikih na isti dan.",
    items: ["Konference in seminarji", "Poslovni sestanki in pogajanja", "Sejmi in predstavitve", "Seje in letne skupščine", "Notar in sodišče"]
  },
  {
    name: "Lektoriranje in korektura",
    slug: "lektoriranje",
    short: "Jezikovna in slogovna dodelava pred objavo",
    text: "Lektor besedilo jezikovno in slogovno dodela ter popravi napake v pravopisu, rabi ločil in tipografiji. Priporočamo, da vsako besedilo, namenjeno javnosti, pred objavo pregleda izkušen lektor.",
    items: ["Lektoriranje izvirnih besedil", "Pregled prevodov", "Korektura pred tiskom"]
  },
  {
    name: "Pridobivanje dokumentov",
    slug: "ishodenje-dokumenata",
    short: "Vloga, prevod, potrdilo apostille in dostava",
    text: "Potrebujete dokument s Hrvaške ali ga pripravljate za uporabo v tujini? Pomagamo pri oddaji vlog in prevzemu dokumentov ter po potrebi organiziramo sodni prevod, nadoveritev in dostavo.",
    items: ["Pridobivanje hrvaških dokumentov za stranke v tujini, na primer potrdil o nekaznovanosti ter rojstnih in poročnih listov", "Pomoč pri pridobivanju šolskih in fakultetnih potrdil za zaposlitev ali študij", "Pomoč podjetjem pri pridobivanju izpiskov iz sodnega registra za poslovanje v tujini", "Pomoč pri izpolnjevanju vlog in navodila za sestavo pooblastila", "Oddaja vlog in prevzem dokumentov v vašem imenu, kadar ustanova to dopušča", "Nadoveritev s potrdilom apostille in druge oblike nadoveritve za stranke, ki živijo v drugem mestu ali državi", "Sodni prevod dokumenta in po potrebi priloženih overitev", "Dostava izvirnikov in sodnih prevodov na Hrvaškem in v tujini"]
  },
  {
    name: "Življenjepisi in motivacijska pisma",
    slug: "asistiranje-u-pisanju-teksta",
    short: "Prijava, s katero izstopate med kandidati",
    text: "Pomagamo vam izbrati ustrezno obliko ter sestaviti življenjepis in motivacijsko pismo, prilagojena vašim izkušnjam, izobrazbi, interesom in ciljem, po želji pa ju tudi prevedemo v tuji jezik.",
    items: ["Življenjepis (CV)", "Motivacijsko pismo", "Prevod v tuji jezik"]
  },
  {
    name: "Študij in delo v tujini",
    slug: "pisanje-dokumentacije-za-studij-i-zaposlenje-u-inozemstvu",
    short: "Eseji in prijavna dokumentacija",
    text: "Naši strokovnjaki so se tudi sami šolali v tujini. Na individualnih posvetih vas vodijo pri pripravi esejev in prijavne dokumentacije ter vam pomagajo razvijati pisno izražanje, ki se danes pričakuje na delovnem mestu.",
    items: ["Eseji za vpis na univerzo", "Prijave za štipendije", "Poslovna korespondenca", "Individualni posveti"]
  },
  {
    name: "Strokovna besedila",
    slug: "pisanje-u-raznim-profesionalnim-podrucjima",
    short: "Pisanje, prilagojeno stroki",
    text: "Združujemo strokovnjake za pisanje besedil z družboslovnih, tehničnih in naravoslovnih področij. Besedilo po strukturi, besedišču in slogu prilagodimo stroki, od opisa metodologije do predstavitve rezultatov.",
    items: ["Znanstvena in strokovna dela", "Opis metodologije in rezultatov", "Prošnje in prijave", "Mentorstvo pri pisanju"]
  },
  {
    name: "Marketinška besedila",
    slug: "marketinski-tekstovi",
    short: "Za tisk, radio, televizijo in splet",
    text: "Besedila pišemo s posluhom za identiteto vašega podjetja in medij, v katerem bodo objavljena. Podjetjem pomagamo tudi pri nadaljnji predstavitvi na trgu, od pisanja projektov do oglasnih besedil.",
    items: ["Oglasi", "Brošure in katalogi", "Vabila in ceniki", "Besedila za spletne strani"]
  }
];

const LANGUAGES = [
  "Hrvaščina", "Angleščina", "Nemščina", "Italijanščina", "Francoščina", "Španščina", "Srbščina", "Bosanščina",
  "Slovenščina", "Ruščina", "Bolgarščina", "Makedonščina", "Albanščina", "Češčina", "Slovaščina", "Poljščina",
  "Madžarščina", "Grščina", "Portugalščina", "Ukrajinščina", "Švedščina", "Nizozemščina", "Danščina", "Norveščina", "Finščina", "Litovščina",
  "Turščina", "Hebrejščina", "Arabščina", "Japonščina", "Kitajščina", "Perzijščina", "Romunščina", "Latinščina"
];

const QUOTES = [
  {
    text: "S prevajalsko agencijo Orbita sodelujemo že dlje časa. Orbita je izjemno zanesljiv in strokovno podkovan partner, ki se takoj odzove in na katerega se lahko vedno zaneseš. Vse poteka profesionalno in v dogovorjenem roku.",
    who: "Robert Šefman", role: "IT, Petrol d.d., Ljubljana"
  },
  {
    text: "Imeli smo precej obsežno besedilo za prevod, navodila za uporabo in garancijske liste. Izbrali smo jih na priporočilo in z opravljenim delom smo zelo zadovoljni.",
    who: "Primož Prosen", role: "produktni vodja, Euroton d.o.o."
  },
  {
    text: "V prevajalski agenciji Orbita smo dobili vso potrebno podporo. Izkazali so se kot zelo prilagodljiv in zanesljiv poslovni partner, ki je odličen pri iskanju rešitev za najtežje in najbolj zapletene probleme.",
    who: "Anita Satler", role: "direktorica, AKTA Co d.o.o."
  },
  {
    text: "Ne le da so nalogo opravili takoj, temveč so celotnemu delu dodali še globljo razsežnost. Z osebnim pristopom delo spreminjajo v sodelovanje. V izjemno veselje mi je sodelovati z Orbito.",
    who: "Zoran Mandić", role: "tehnični direktor, Inspirion d.o.o."
  },
  {
    text: "Obrnila sem se na agencijo Orbita in v zelo kratkem času prejela odlično pripravljen življenjepis in motivacijsko pismo s prevodom v nemščino. Navdušilo me je, kako prilagodljivi so bili in kako so upoštevali moje potrebe.",
    who: "AMB", role: "zdravnica"
  },
  {
    text: "Osebno sem zelo zadovoljen s temeljito izdelanim življenjepisom, ki so mi ga pripravili v agenciji Orbita. Profesionalno, podrobno, hitro in cenovno sprejemljivo.",
    who: "Milan Drenovac", role: "pomorščak"
  }
];

// Country flag shown next to each language
const FLAGS = {
  "Hrvaščina": "hr", "Angleščina": "gb", "Nemščina": "de", "Italijanščina": "it", "Francoščina": "fr", "Španščina": "es",
  "Srbščina": "rs", "Bosanščina": "ba", "Slovenščina": "si", "Ruščina": "ru", "Bolgarščina": "bg", "Makedonščina": "mk",
  "Albanščina": "al", "Češčina": "cz", "Slovaščina": "sk", "Poljščina": "pl", "Madžarščina": "hu", "Grščina": "gr",
  "Portugalščina": "pt", "Ukrajinščina": "ua", "Švedščina": "se", "Nizozemščina": "nl", "Danščina": "dk", "Norveščina": "no", "Finščina": "fi", "Litovščina": "lt",
  "Turščina": "tr", "Hebrejščina": "il", "Arabščina": "sa", "Japonščina": "jp", "Kitajščina": "cn", "Perzijščina": "ir",
  "Romunščina": "ro", "Latinščina": "va"
};

// First-screen text in other languages (the light bulb in the header steps through them)
const HERO_I18N = {
  hr: { f1: "jezika", f2: "vrsta usluga", f3: "Vrlo kratki rokovi", f4: "Stalna dostupnost", name: "Hrvatski", label: "Prevoditeljska agencija", typed: "Mi prevodimo. Vi osvajate svijet.", head: ["Riječima ", "povezujemo", " svjetove."], lead: "Od pisanih, stručnih i ovjerenih prijevoda do usmenog prevođenja, lekture i podrške u pisanju tekstova (životopisa): pružamo cjelovitu jezičnu podršku prilagođenu Vašim potrebama i (vrlo kratkim) rokovima. Uz stalnu dostupnost i cjelovitu jezičnu pokrivenost (sukladno Vašim potrebama, osigurat ćemo prevoditelja i za jezik koji još nismo prevodili), Vaša potraga za savršenim jezičnim partnerom završava ovdje.", cta1: "Zatražite ponudu", cta2: "Pogledajte usluge" },
  en: { f1: "languages", f2: "services", f3: "Very short turnaround times", f4: "Always available", name: "English", label: "Translation agency", typed: "We translate. You conquer the world.", head: ["With words, we ", "connect", " worlds."], lead: "From written, specialised and certified translations to interpreting, proofreading and help with writing texts (CVs): we offer complete language support tailored to your needs and (very short) deadlines. With constant availability and complete language coverage (if you need it, we will find a translator even for a language we have not translated before), your search for the perfect language partner ends here.", cta1: "Request a quote", cta2: "See our services" },
  de: { f1: "Sprachen", f2: "Leistungen", f3: "Sehr kurze Lieferzeiten", f4: "Immer erreichbar", name: "Deutsch", label: "Übersetzungsbüro", typed: "Wir übersetzen. Sie erobern die Welt.", head: ["Mit Worten ", "verbinden", " wir Welten."], lead: "Von schriftlichen, fachlichen und beglaubigten Übersetzungen über Dolmetschen und Lektorat bis hin zur Unterstützung beim Verfassen von Texten (Lebensläufen): Wir bieten Ihnen umfassende sprachliche Unterstützung, abgestimmt auf Ihre Bedürfnisse und (sehr kurzen) Fristen. Dank ständiger Erreichbarkeit und umfassender Sprachabdeckung (bei Bedarf finden wir auch für eine Sprache, die wir bisher noch nicht übersetzt haben, einen Übersetzer) endet Ihre Suche nach dem perfekten Sprachpartner hier.", cta1: "Angebot anfordern", cta2: "Leistungen ansehen" },
  it: { f1: "lingue", f2: "servizi", f3: "Tempi brevissimi", f4: "Sempre disponibili", name: "Italiano", label: "Agenzia di traduzioni", typed: "Noi traduciamo. Voi conquistate il mondo.", head: ["Con le parole ", "uniamo", " mondi."], lead: "Dalle traduzioni scritte, specialistiche e giurate all'interpretariato, alla revisione dei testi e al supporto nella loro redazione (curriculum vitae): offriamo un'assistenza linguistica completa, su misura per le Vostre esigenze e per i Vostri tempi (anche brevissimi). Grazie alla disponibilità costante e a una copertura linguistica completa (se necessario, troveremo un traduttore anche per una lingua che non abbiamo ancora tradotto), la Vostra ricerca del partner linguistico perfetto finisce qui.", cta1: "Richiedete un preventivo", cta2: "Scoprite i servizi" },
  sl: { f1: "jezikov", f2: "vrst storitev", f3: "Zelo kratki roki", f4: "Stalna dosegljivost", name: "Slovenščina", label: "Prevajalska agencija", typed: "Mi prevajamo. Vi osvajate svet.", head: ["Z besedami ", "povezujemo", " svetove."], lead: "Od pisnih, strokovnih in sodnih prevodov do tolmačenja, lektoriranja in pomoči pri pisanju besedil (življenjepisov): nudimo celovito jezikovno podporo, prilagojeno vašim potrebam in (zelo kratkim) rokom. Ker smo vedno dosegljivi in pokrivamo vse jezike (po potrebi bomo zagotovili prevajalca tudi za jezik, ki ga še nismo prevajali), se vaše iskanje popolnega jezikovnega partnerja konča tukaj.", cta1: "Zaprosite za ponudbo", cta2: "Oglejte si storitve" }
};
