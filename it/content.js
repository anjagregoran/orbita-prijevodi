// All editable text lists for the site live here.

const SERVICES = [
  {
    name: "Traduzioni giurate",
    slug: "ovjereni-prijevodi",
    short: "Con timbro e firma del traduttore giurato",
    text: "Le traduzioni dei Vostri documenti ufficiali vengono preparate in modo rapido e accurato dai nostri traduttori giurati di fiducia. La traduzione viene unita all’originale o a una sua copia e il traduttore garantisce con timbro e firma che è conforme al documento originale.",
    items: ["Pagelle e diplomi", "Certificati di nascita e di matrimonio", "Permessi di lavoro", "Estratti del registro delle imprese", "Pareri specialistici e perizie", "Referti medici"]
  },
  {
    name: "Traduzioni scritte",
    slug: "pisani-prijevodi",
    short: "Testi generali e specialistici di ogni settore",
    text: "Affidateci testi generali e specialistici, manoscritti, sottotitoli, siti web e software. Sui testi specialistici lavorano traduttori che conoscono il settore e la sua terminologia, e per l’inglese, il tedesco, l’italiano, lo sloveno e il serbo offriamo anche la traduzione con strumenti CAT.",
    items: ["Testi specialistici e tecnici", "Siti web", "Software", "Sottotitoli", "Manoscritti"]
  },
  {
    name: "Interpretariato",
    slug: "usmeni-prijevodi",
    short: "Simultanea, consecutiva e chuchotage",
    text: "Affidate la traduzione orale durante i Vostri eventi a interpreti di grande esperienza e con un’eccezionale padronanza delle lingue. Mettiamo a disposizione anche un interprete giurato dal notaio o in tribunale, l’interpretazione di accompagnamento e più lingue nella stessa giornata.",
    items: ["Conferenze e seminari", "Riunioni d’affari e trattative", "Fiere e presentazioni", "Sedute e assemblee annuali", "Notaio e tribunale"]
  },
  {
    name: "Revisione e correzione di bozze",
    slug: "lektoriranje",
    short: "Rifinitura linguistica e stilistica prima della pubblicazione",
    text: "Il revisore perfeziona il testo dal punto di vista linguistico e stilistico e corregge gli errori di ortografia, punteggiatura e tipografia. Consigliamo di far controllare a un revisore esperto qualsiasi testo destinato al pubblico prima della pubblicazione.",
    items: ["Revisione di testi originali", "Revisione di traduzioni", "Correzione di bozze prima della stampa"]
  },
  {
    name: "Reperimento di documenti",
    slug: "ishodenje-dokumenata",
    short: "Domanda, traduzione, apostille e consegna",
    text: "Vi serve un documento dalla Croazia o lo state preparando per l’uso all’estero? Vi aiutiamo a presentare la domanda e a ritirare i documenti e, se necessario, organizziamo la traduzione giurata, la legalizzazione e la consegna.",
    items: ["Reperimento di documenti croati per clienti all’estero, ad esempio certificati penali, certificati di nascita e di matrimonio", "Assistenza per ottenere certificati scolastici e universitari per lavoro o studio", "Assistenza alle aziende per ottenere estratti del registro delle imprese per l’attività all’estero", "Assistenza nella compilazione delle domande e indicazioni per la redazione della procura", "Presentazione delle domande e ritiro dei documenti a Vostro nome, quando l’ente lo consente", "Apostille e altre legalizzazioni per clienti che vivono in un’altra città o in un altro Paese", "Traduzione giurata del documento e, se necessario, delle autenticazioni allegate", "Consegna di originali e traduzioni giurate in Croazia e all’estero"]
  },
  {
    name: "Curriculum vitae e lettere di presentazione",
    slug: "asistiranje-u-pisanju-teksta",
    short: "Una candidatura che Vi distingue dagli altri candidati",
    text: "Vi aiutiamo a scegliere e a redigere un curriculum e una lettera di presentazione su misura per la Vostra esperienza, la Vostra formazione, i Vostri interessi e obiettivi e, se lo desiderate, li traduciamo anche in una lingua straniera.",
    items: ["Curriculum vitae (CV)", "Lettera di presentazione", "Traduzione in lingua straniera"]
  },
  {
    name: "Studio e lavoro all’estero",
    slug: "pisanje-dokumentacije-za-studij-i-zaposlenje-u-inozemstvu",
    short: "Saggi e documentazione di candidatura",
    text: "I nostri esperti hanno studiato a loro volta all’estero. Con consulenze individuali Vi guidano nella preparazione di saggi e documentazione di candidatura e nella scrittura professionale che oggi ci si aspetta sul posto di lavoro.",
    items: ["Saggi di ammissione all’università", "Candidature per borse di studio", "Corrispondenza commerciale", "Consulenze individuali"]
  },
  {
    name: "Testi specialistici",
    slug: "pisanje-u-raznim-profesionalnim-podrucjima",
    short: "Una scrittura adatta al settore",
    text: "Riuniamo esperti nella redazione di testi nelle scienze sociali, tecniche e naturali. Adattiamo il testo al settore per struttura, lessico e stile, dalla descrizione della metodologia alla presentazione dei risultati.",
    items: ["Articoli scientifici e specialistici", "Descrizione di metodologia e risultati", "Domande e candidature", "Mentoring nella scrittura"]
  },
  {
    name: "Testi di marketing",
    slug: "marketinski-tekstovi",
    short: "Per stampa, radio, televisione e internet",
    text: "Scriviamo i testi con attenzione all’identità della Vostra azienda e al mezzo in cui vengono pubblicati. Affianchiamo le aziende anche nella loro ulteriore presentazione sul mercato, dalla redazione di progetti ai testi pubblicitari.",
    items: ["Pubblicità", "Brochure e cataloghi", "Inviti e listini prezzi", "Testi per siti web"]
  }
];

const LANGUAGES = [
  "Croato", "Inglese", "Tedesco", "Italiano", "Francese", "Spagnolo", "Serbo", "Bosniaco",
  "Sloveno", "Russo", "Bulgaro", "Macedone", "Albanese", "Ceco", "Slovacco", "Polacco",
  "Ungherese", "Greco", "Portoghese", "Ucraino", "Svedese", "Olandese", "Danese", "Norvegese", "Finlandese", "Lituano",
  "Turco", "Ebraico", "Arabo", "Giapponese", "Cinese", "Persiano", "Rumeno", "Latino"
];

const QUOTES = [
  {
    text: "Collaboriamo con l’agenzia di traduzioni Orbita già da molto tempo. È un partner estremamente affidabile e competente, che risponde subito e su cui si può sempre contare. Tutto si svolge in modo professionale e nei tempi concordati.",
    who: "Robert Šefman", role: "IT, Petrol d.d., Lubiana"
  },
  {
    text: "Avevamo un testo piuttosto corposo da tradurre: istruzioni per l’uso e certificati di garanzia. Li abbiamo scelti su raccomandazione e siamo molto soddisfatti del lavoro svolto.",
    who: "Primož Prosen", role: "Product Manager, Euroton d.o.o."
  },
  {
    text: "Nell’agenzia di traduzioni Orbita abbiamo trovato tutto il supporto di cui avevamo bisogno. Si sono dimostrati un partner commerciale molto flessibile e affidabile, bravissimo a trovare soluzioni ai problemi più difficili e complessi.",
    who: "Anita Satler", role: "direttrice, AKTA Co d.o.o."
  },
  {
    text: "Non solo hanno portato subito a termine l’incarico, ma hanno dato a tutto il lavoro una dimensione più profonda. Con il loro approccio personale trasformano il lavoro in una collaborazione. È un vero piacere lavorare con Orbita.",
    who: "Zoran Mandić", role: "direttore tecnico, Inspirion d.o.o."
  },
  {
    text: "Mi sono rivolta all’agenzia Orbita e in tempi brevissimi ho ricevuto un curriculum e una lettera di presentazione fatti benissimo, con la traduzione in tedesco. Mi hanno colpito la flessibilità e l’attenzione personale alle mie esigenze.",
    who: "AMB", role: "medico"
  },
  {
    text: "Personalmente sono molto soddisfatto del CV accurato che mi hanno preparato all’agenzia Orbita. Professionale, dettagliato, rapido e a un prezzo onesto.",
    who: "Milan Drenovac", role: "marittimo"
  }
];

// Country flag shown next to each language
const FLAGS = {
  "Croato": "hr", "Inglese": "gb", "Tedesco": "de", "Italiano": "it", "Francese": "fr", "Spagnolo": "es",
  "Serbo": "rs", "Bosniaco": "ba", "Sloveno": "si", "Russo": "ru", "Bulgaro": "bg", "Macedone": "mk",
  "Albanese": "al", "Ceco": "cz", "Slovacco": "sk", "Polacco": "pl", "Ungherese": "hu", "Greco": "gr",
  "Portoghese": "pt", "Ucraino": "ua", "Svedese": "se", "Olandese": "nl", "Danese": "dk", "Norvegese": "no", "Finlandese": "fi", "Lituano": "lt",
  "Turco": "tr", "Ebraico": "il", "Arabo": "sa", "Giapponese": "jp", "Cinese": "cn", "Persiano": "ir",
  "Rumeno": "ro", "Latino": "va"
};

// First-screen text in other languages (the light bulb in the header steps through them)
const HERO_I18N = {
  hr: { f1: "jezika", f2: "vrsta usluga", f3: "Vrlo kratki rokovi", f4: "Stalna dostupnost", name: "Hrvatski", label: "Prevoditeljska agencija", typed: "Mi prevodimo. Vi osvajate svijet.", head: ["Riječima ", "povezujemo", " svjetove."], lead: "Od pisanih, stručnih i ovjerenih prijevoda do usmenog prevođenja, lekture i podrške u pisanju tekstova (životopisa): pružamo cjelovitu jezičnu podršku prilagođenu Vašim potrebama i (vrlo kratkim) rokovima. Uz stalnu dostupnost i cjelovitu jezičnu pokrivenost (sukladno Vašim potrebama, osigurat ćemo prevoditelja i za jezik koji još nismo prevodili), Vaša potraga za savršenim jezičnim partnerom završava ovdje.", cta1: "Zatražite ponudu", cta2: "Pogledajte usluge" },
  en: { f1: "languages", f2: "services", f3: "Very short turnaround times", f4: "Always available", name: "English", label: "Translation agency", typed: "We translate. You conquer the world.", head: ["With words, we ", "connect", " worlds."], lead: "From written, specialised and certified translations to interpreting, proofreading and help with writing texts (CVs): we offer complete language support tailored to your needs and (very short) deadlines. With constant availability and complete language coverage (if you need it, we will find a translator even for a language we have not translated before), your search for the perfect language partner ends here.", cta1: "Request a quote", cta2: "See our services" },
  de: { f1: "Sprachen", f2: "Leistungen", f3: "Sehr kurze Lieferzeiten", f4: "Immer erreichbar", name: "Deutsch", label: "Übersetzungsbüro", typed: "Wir übersetzen. Sie erobern die Welt.", head: ["Mit Worten ", "verbinden", " wir Welten."], lead: "Von schriftlichen, fachlichen und beglaubigten Übersetzungen über Dolmetschen und Lektorat bis hin zur Unterstützung beim Verfassen von Texten (Lebensläufen): Wir bieten Ihnen umfassende sprachliche Unterstützung, abgestimmt auf Ihre Bedürfnisse und (sehr kurzen) Fristen. Dank ständiger Erreichbarkeit und umfassender Sprachabdeckung (bei Bedarf finden wir auch für eine Sprache, die wir bisher noch nicht übersetzt haben, einen Übersetzer) endet Ihre Suche nach dem perfekten Sprachpartner hier.", cta1: "Angebot anfordern", cta2: "Leistungen ansehen" },
  it: { f1: "lingue", f2: "servizi", f3: "Tempi brevissimi", f4: "Sempre disponibili", name: "Italiano", label: "Agenzia di traduzioni", typed: "Noi traduciamo. Voi conquistate il mondo.", head: ["Con le parole ", "uniamo", " mondi."], lead: "Dalle traduzioni scritte, specialistiche e giurate all'interpretariato, alla revisione dei testi e al supporto nella loro redazione (curriculum vitae): offriamo un'assistenza linguistica completa, su misura per le Vostre esigenze e per i Vostri tempi (anche brevissimi). Grazie alla disponibilità costante e a una copertura linguistica completa (se necessario, troveremo un traduttore anche per una lingua che non abbiamo ancora tradotto), la Vostra ricerca del partner linguistico perfetto finisce qui.", cta1: "Richiedete un preventivo", cta2: "Scoprite i servizi" },
  sl: { f1: "jezikov", f2: "vrst storitev", f3: "Zelo kratki roki", f4: "Stalna dosegljivost", name: "Slovenščina", label: "Prevajalska agencija", typed: "Mi prevajamo. Vi osvajate svet.", head: ["Z besedami ", "povezujemo", " svetove."], lead: "Od pisnih, strokovnih in sodnih prevodov do tolmačenja, lektoriranja in pomoči pri pisanju besedil (življenjepisov): nudimo celovito jezikovno podporo, prilagojeno vašim potrebam in (zelo kratkim) rokom. Ker smo vedno dosegljivi in pokrivamo vse jezike (po potrebi bomo zagotovili prevajalca tudi za jezik, ki ga še nismo prevajali), se vaše iskanje popolnega jezikovnega partnerja konča tukaj.", cta1: "Zaprosite za ponudbo", cta2: "Oglejte si storitve" }
};
