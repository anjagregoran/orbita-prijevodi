// All editable text lists for the site live here.

const SERVICES = [
  {
    name: "Certified translations",
    slug: "ovjereni-prijevodi",
    short: "With the court interpreter’s stamp and signature",
    text: "Our trusted court interpreters prepare your official documents quickly and carefully. The translation is bound together with the original or a copy of it, and the court interpreter’s stamp and signature guarantee that it corresponds fully to the original document.",
    items: ["School certificates and diplomas", "Birth and marriage certificates", "Work permits", "Court register extracts", "Expert opinions and expert witness reports", "Medical reports"]
  },
  {
    name: "Written translations",
    slug: "pisani-prijevodi",
    short: "General and specialist texts from every field",
    text: "Entrust us with general and specialist texts, manuscripts, subtitles, websites and software. Specialist texts are handled by translators who know the field and its terminology, and for English, German, Italian, Slovenian and Serbian we also offer translation using CAT tools.",
    items: ["Specialist and technical texts", "Websites", "Software", "Subtitles", "Manuscripts"]
  },
  {
    name: "Interpreting",
    slug: "usmeni-prijevodi",
    short: "Simultaneous, consecutive and whispered",
    text: "Leave the spoken word at your events to interpreters with extensive experience and an outstanding command of the language. We also provide court interpreters at the notary’s office or in court, escort interpreting and interpreting in several languages on the same day.",
    items: ["Conferences and seminars", "Business meetings and negotiations", "Trade fairs and presentations", "Board meetings and annual general meetings", "Notaries and courts"]
  },
  {
    name: "Language editing and proofreading",
    slug: "lektoriranje",
    short: "Linguistic and stylistic polishing before publication",
    text: "A language editor refines the language and style of the text and corrects spelling, punctuation and typographical errors. We recommend that every text intended for the public is reviewed by an experienced language editor before publication.",
    items: ["Language editing of original texts", "Translation review", "Proofreading before print"]
  },
  {
    name: "Obtaining documents",
    slug: "ishodenje-dokumenata",
    short: "Application, translation, Apostille and delivery",
    text: "Do you need a document from Croatia, or are you preparing one for use abroad? We help you submit applications and collect documents and, if needed, arrange the certified translation, authentication and delivery.",
    items: ["Obtaining Croatian documents for clients abroad, such as certificates of no criminal record and birth and marriage certificates", "Help obtaining school and university certificates for work or study", "Help for companies obtaining court register extracts for doing business abroad", "Help filling in applications and guidance on drawing up a power of attorney", "Submitting applications and collecting documents on your behalf where the institution allows it", "Apostille and other authentications for clients who live in another city or country", "Certified translation of the document and, if needed, of any attached certifications", "Delivery of originals and certified translations within Croatia and abroad"]
  },
  {
    name: "CVs and cover letters",
    slug: "asistiranje-u-pisanju-teksta",
    short: "An application that makes you stand out from other candidates",
    text: "We help you choose and write a CV and cover letter tailored to your experience, education, interests and goals, and if you wish, we also translate them into a foreign language.",
    items: ["Curriculum vitae (CV)", "Cover letter", "Translation into a foreign language"]
  },
  {
    name: "Study and work abroad",
    slug: "pisanje-dokumentacije-za-studij-i-zaposlenje-u-inozemstvu",
    short: "Essays and application documents",
    text: "Our experts studied abroad themselves. Through one-to-one consultations, they guide you in preparing essays and application documents and in the kind of professional writing that today’s workplaces expect.",
    items: ["University admission essays", "Scholarship applications", "Business correspondence", "One-to-one consultations"]
  },
  {
    name: "Specialist texts",
    slug: "pisanje-u-raznim-profesionalnim-podrucjima",
    short: "Writing tailored to your field",
    text: "We bring together experts in writing texts in the social sciences, technical fields and natural sciences. We adapt the structure, vocabulary and style of each text to its field, from describing methodology to presenting results.",
    items: ["Academic and professional papers", "Describing methodology and results", "Requests and applications", "Writing mentoring"]
  },
  {
    name: "Marketing copy",
    slug: "marketinski-tekstovi",
    short: "For print, radio, television and the internet",
    text: "We write with care for your company’s identity and the medium in which the copy will appear. We also help businesses promote themselves further on the market, from writing project proposals to producing advertising copy.",
    items: ["Adverts", "Brochures and catalogues", "Invitations and price lists", "Website copy"]
  }
];

const LANGUAGES = [
  "Croatian", "English", "German", "Italian", "French", "Spanish", "Serbian", "Bosnian",
  "Slovenian", "Russian", "Bulgarian", "Macedonian", "Albanian", "Czech", "Slovak", "Polish",
  "Hungarian", "Greek", "Portuguese", "Ukrainian", "Swedish", "Dutch", "Danish", "Norwegian", "Finnish", "Lithuanian",
  "Turkish", "Hebrew", "Arabic", "Japanese", "Chinese", "Persian", "Romanian", "Latin"
];

const QUOTES = [
  {
    text: "We have been working with the Orbita translation agency for quite some time now. They are an exceptionally reliable partner with real expertise, one that responds straight away and that you can always count on. Everything is handled professionally and within the agreed deadline.",
    who: "Robert Šefman", role: "IT, Petrol d.d., Ljubljana"
  },
  {
    text: "We had quite a large volume of text to translate: user manuals and warranty cards. We chose them on recommendation and are very happy with the work they did.",
    who: "Primož Prosen", role: "Product Manager, Euroton d.o.o."
  },
  {
    text: "At the Orbita translation agency, we received all the support we needed. They proved to be a very flexible and reliable business partner, excellent at finding solutions to the toughest and most complex problems.",
    who: "Anita Satler", role: "Director, AKTA Co d.o.o."
  },
  {
    text: "Not only did they complete the task straight away, they also added a deeper dimension to the whole project. With their personal approach, they turn a job into a real collaboration. It is a genuine pleasure to work with Orbita.",
    who: "Zoran Mandić", role: "Technical Director, Inspirion d.o.o."
  },
  {
    text: "I contacted the Orbita agency and, within a very short time, received a superbly written CV and cover letter with a translation into German. I was delighted by their flexibility and the individual attention they gave to my needs.",
    who: "AMB", role: "Doctor"
  },
  {
    text: "Personally, I am very pleased with the thorough CV that Orbita prepared for me. It was professional, detailed, quick and reasonably priced.",
    who: "Milan Drenovac", role: "Seafarer"
  }
];

// Country flag shown next to each language
const FLAGS = {
  "Croatian": "hr", "English": "gb", "German": "de", "Italian": "it", "French": "fr", "Spanish": "es",
  "Serbian": "rs", "Bosnian": "ba", "Slovenian": "si", "Russian": "ru", "Bulgarian": "bg", "Macedonian": "mk",
  "Albanian": "al", "Czech": "cz", "Slovak": "sk", "Polish": "pl", "Hungarian": "hu", "Greek": "gr",
  "Portuguese": "pt", "Ukrainian": "ua", "Swedish": "se", "Dutch": "nl", "Danish": "dk", "Norwegian": "no", "Finnish": "fi", "Lithuanian": "lt",
  "Turkish": "tr", "Hebrew": "il", "Arabic": "sa", "Japanese": "jp", "Chinese": "cn", "Persian": "ir",
  "Romanian": "ro", "Latin": "va"
};

// First-screen text in other languages (the light bulb in the header steps through them)
const HERO_I18N = {
  hr: { f1: "jezika", f2: "vrsta usluga", f3: "Vrlo kratki rokovi", f4: "Stalna dostupnost", name: "Hrvatski", label: "Prevoditeljska agencija", typed: "Mi prevodimo. Vi osvajate svijet.", head: ["Riječima ", "povezujemo", " svjetove."], lead: "Od pisanih, stručnih i ovjerenih prijevoda do usmenog prevođenja, lekture i podrške u pisanju tekstova (životopisa): pružamo cjelovitu jezičnu podršku prilagođenu Vašim potrebama i (vrlo kratkim) rokovima. Uz stalnu dostupnost i cjelovitu jezičnu pokrivenost (sukladno Vašim potrebama, osigurat ćemo prevoditelja i za jezik koji još nismo prevodili), Vaša potraga za savršenim jezičnim partnerom završava ovdje.", cta1: "Zatražite ponudu", cta2: "Pogledajte usluge" },
  en: { f1: "languages", f2: "services", f3: "Very short deadlines", f4: "Always available", name: "English", label: "Translation agency", typed: "We translate. You conquer the world.", head: ["With words, we ", "connect", " worlds."], lead: "From written, specialised and certified translations to interpreting, proofreading and help with writing texts (CVs): we offer complete language support tailored to your needs and (very short) deadlines. With constant availability and complete language coverage (if you need it, we will find a translator even for a language we have not translated before), your search for the perfect language partner ends here.", cta1: "Request a quote", cta2: "See our services" },
  de: { f1: "Sprachen", f2: "Leistungen", f3: "Sehr kurze Fristen", f4: "Immer erreichbar", name: "Deutsch", label: "Übersetzungsbüro", typed: "Wir übersetzen. Sie erobern die Welt.", head: ["Worte ", "verbinden", " Welten."], lead: "Von schriftlichen, fachlichen und beglaubigten Übersetzungen über Dolmetschen und Lektorat bis hin zur Unterstützung beim Verfassen von Texten (Lebensläufen): Wir bieten Ihnen umfassende sprachliche Unterstützung, abgestimmt auf Ihre Bedürfnisse und (sehr kurzen) Fristen. Dank ständiger Erreichbarkeit und umfassender Sprachabdeckung (bei Bedarf finden wir auch für eine Sprache, die wir bisher noch nicht übersetzt haben, einen Übersetzer) endet Ihre Suche nach dem perfekten Sprachpartner hier.", cta1: "Angebot anfordern", cta2: "Leistungen ansehen" },
  it: { f1: "lingue", f2: "servizi", f3: "Tempi brevissimi", f4: "Sempre disponibili", name: "Italiano", label: "Agenzia di traduzioni", typed: "Noi traduciamo. Voi conquistate il mondo.", head: ["Con le parole ", "uniamo", " mondi."], lead: "Dalle traduzioni scritte, specialistiche e giurate all'interpretariato, alla revisione dei testi e al supporto nella loro redazione (curriculum vitae): offriamo un'assistenza linguistica completa, su misura per le Vostre esigenze e per i Vostri tempi (anche brevissimi). Grazie alla disponibilità costante e a una copertura linguistica completa (se necessario, troveremo un traduttore anche per una lingua che non abbiamo ancora tradotto), la Vostra ricerca del partner linguistico perfetto finisce qui.", cta1: "Richiedete un preventivo", cta2: "Scoprite i servizi" },
  sl: { f1: "jezikov", f2: "vrst storitev", f3: "Zelo kratki roki", f4: "Stalna dosegljivost", name: "Slovenščina", label: "Prevajalska agencija", typed: "Mi prevajamo. Vi osvajate svet.", head: ["Z besedami ", "povezujemo", " svetove."], lead: "Od pisnih, strokovnih in sodnih prevodov do tolmačenja, lektoriranja in pomoči pri pisanju besedil (življenjepisov): nudimo celovito jezikovno podporo, prilagojeno vašim potrebam in (zelo kratkim) rokom. Ker smo vedno dosegljivi in pokrivamo vse jezike (po potrebi bomo zagotovili prevajalca tudi za jezik, ki ga še nismo prevajali), se vaše iskanje popolnega jezikovnega partnerja konča tukaj.", cta1: "Zahtevajte ponudbo", cta2: "Oglejte si storitve" }
};
