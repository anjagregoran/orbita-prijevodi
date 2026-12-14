// All editable text lists for the site live here.

const SERVICES = [
  {
    name: "Beglaubigte Übersetzungen",
    slug: "ovjereni-prijevodi",
    short: "Mit Stempel und Unterschrift eines beeidigten Dolmetschers",
    text: "Ihre amtlichen Dokumente übersetzen unsere bewährten beeidigten Dolmetscher schnell und sorgfältig. Die Übersetzung wird mit dem Original oder einer Kopie fest verbunden, und der Dolmetscher bestätigt mit Stempel und Unterschrift, dass sie mit dem Originaldokument übereinstimmt.",
    items: ["Zeugnisse und Diplome", "Geburts- und Heiratsurkunden", "Arbeitserlaubnisse", "Handelsregisterauszüge", "Fachliche Stellungnahmen und Sachverständigengutachten", "Ärztliche Befunde"]
  },
  {
    name: "Schriftliche Übersetzungen",
    slug: "pisani-prijevodi",
    short: "Allgemeine Texte und Fachtexte aus allen Bereichen",
    text: "Vertrauen Sie uns allgemeine Texte und Fachtexte, Manuskripte, Untertitel, Websites und Software an. Fachtexte übernehmen Übersetzer, die das jeweilige Gebiet und seine Terminologie kennen, und für Englisch, Deutsch, Italienisch, Slowenisch und Serbisch übersetzen wir auf Wunsch auch mit CAT-Tools.",
    items: ["Fachtexte und technische Texte", "Websites", "Software", "Untertitel", "Handschriften"]
  },
  {
    name: "Mündliche Übersetzungen",
    slug: "usmeni-prijevodi",
    short: "Simultan-, Konsekutiv- und Flüsterdolmetschen",
    text: "Überlassen Sie das gesprochene Wort bei Ihren Veranstaltungen Dolmetschern mit großer Erfahrung und hervorragenden Sprachkenntnissen. Außerdem stellen wir Gerichtsdolmetscher für Termine beim Notar oder vor Gericht, bieten Begleitdolmetschen an und decken auch mehrere Sprachen am selben Tag ab.",
    items: ["Konferenzen und Seminare", "Geschäftsbesprechungen und Verhandlungen", "Messen und Präsentationen", "Sitzungen und Jahreshauptversammlungen", "Notar und Gericht"]
  },
  {
    name: "Lektorat und Korrektorat",
    slug: "lektoriranje",
    short: "Sprachliche und stilistische Überarbeitung vor der Veröffentlichung",
    text: "Der Lektor überarbeitet den Text sprachlich und stilistisch und korrigiert Fehler in Rechtschreibung, Zeichensetzung und Typografie. Wir empfehlen, jeden Text, der an die Öffentlichkeit geht, vor der Veröffentlichung von einem erfahrenen Lektor prüfen zu lassen.",
    items: ["Lektorat von Originaltexten", "Prüfung von Übersetzungen", "Korrektorat vor dem Druck"]
  },
  {
    name: "Erwirkung von Dokumenten",
    slug: "ishodenje-dokumenata",
    short: "Antrag, Übersetzung, Apostille und Versand",
    text: "Sie benötigen ein Dokument aus Kroatien oder bereiten eines für die Verwendung im Ausland vor? Wir helfen Ihnen beim Einreichen des Antrags und beim Abholen der Dokumente. Bei Bedarf sorgen wir auch für die Erstellung der beglaubigten Übersetzung, Überbeglaubigung und Zustellung der Dokumente.",
    items: ["Erwirkung kroatischer Dokumente für Kunden im Ausland, etwa von Bescheinigungen über die Straffreiheit sowie von Geburts- und Heiratsurkunden", "Hilfe bei der Beschaffung von Schul- und Hochschulbescheinigungen für Beruf oder Studium", "Hilfe für Unternehmen bei der Beschaffung von Handelsregisterauszügen für die Geschäftstätigkeit im Ausland", "Hilfe beim Ausfüllen von Anträgen und Hinweise zur Verfassung einer Vollmacht", "Einreichung von Anträgen und Abholung von Dokumenten in Ihrem Namen, wenn die zuständige Stelle dies zulässt", "Apostille und andere Überbeglaubigungen für Kunden, die in einer anderen Stadt oder einem anderen Land leben", "Beglaubigte Übersetzung des Dokuments und bei Bedarf der beigefügten Beglaubigungen", "Versand von Originalen und beglaubigten Übersetzungen innerhalb Kroatiens und ins Ausland"]
  },
  {
    name: "Lebensläufe und Motivationsschreiben",
    slug: "asistiranje-u-pisanju-teksta",
    short: "Eine Bewerbung, mit der Sie sich von anderen Kandidaten abheben",
    text: "Wir helfen Ihnen, die passende Form für Ihren Lebenslauf und Ihr Motivationsschreiben zu wählen und sie auf Ihre Erfahrung, Ihre Ausbildung, Ihre Interessen und Ihre Ziele zuzuschneiden. Auf Wunsch übersetzen wir sie auch in eine Fremdsprache.",
    items: ["Lebenslauf (CV)", "Motivationsschreiben", "Übersetzung in eine Fremdsprache"]
  },
  {
    name: "Studium und Beruf im Ausland",
    slug: "pisanje-dokumentacije-za-studij-i-zaposlenje-u-inozemstvu",
    short: "Essays und Bewerbungsunterlagen",
    text: "Unsere Fachleute haben selbst im Ausland eine Schule oder Hochschule besucht. In individuellen Beratungsgesprächen begleiten sie Sie bei der Vorbereitung von Essays und Bewerbungsunterlagen sowie beim professionellen Schreiben, das heute im Berufsleben erwartet wird.",
    items: ["Essays für die Hochschulzulassung", "Stipendienbewerbungen", "Geschäftskorrespondenz", "Individuelle Beratung"]
  },
  {
    name: "Fachtexte",
    slug: "pisanje-u-raznim-profesionalnim-podrucjima",
    short: "Texte, zugeschnitten auf Ihr Fachgebiet",
    text: "Bei uns arbeiten Fachleute für das Verfassen von Texten in den Sozial-, Technik- und Naturwissenschaften. Aufbau, Wortschatz und Stil von Texten passen wir dem jeweiligen Fach an, von der Beschreibung der Methodik bis zur Darstellung der Ergebnisse.",
    items: ["Wissenschaftliche Arbeiten und Facharbeiten", "Beschreibung von Methodik und Ergebnissen", "Anträge und Bewerbungen", "Schreibmentoring"]
  },
  {
    name: "Marketingtexte",
    slug: "marketinski-tekstovi",
    short: "Für Printmedien, Radio, Fernsehen und Internet",
    text: "Wir schreiben Texte mit Gespür für die Identität Ihres Unternehmens und für das Medium, in dem sie erscheinen. Außerdem unterstützen wir Unternehmen bei ihrem weiteren Marktauftritt, vom Verfassen von Projektbeschreibungen bis zu Werbetexten.",
    items: ["Werbung", "Broschüren und Kataloge", "Einladungen und Preislisten", "Texte für Websites"]
  }
];

const LANGUAGES = [
  "Kroatisch", "Englisch", "Deutsch", "Italienisch", "Französisch", "Spanisch", "Serbisch", "Bosnisch",
  "Slowenisch", "Russisch", "Bulgarisch", "Mazedonisch", "Albanisch", "Tschechisch", "Slowakisch", "Polnisch",
  "Ungarisch", "Griechisch", "Portugiesisch", "Ukrainisch", "Schwedisch", "Niederländisch", "Dänisch", "Norwegisch", "Finnisch", "Litauisch",
  "Türkisch", "Hebräisch", "Arabisch", "Japanisch", "Chinesisch", "Persisch", "Rumänisch", "Latein"
];

const QUOTES = [
  {
    text: "Mit dem Übersetzungsbüro Orbita arbeiten wir schon seit Längerem zusammen. Orbita ist ein äußerst zuverlässiger und fachkundiger Partner, der sofort Anfragen beantwortet und auf den man sich immer verlassen kann. Alles läuft professionell und termingerecht ab.",
    who: "Robert Šefman", role: "IT, Petrol d.d., Ljubljana"
  },
  {
    text: "Wir sollten einen recht umfangreichen Text übersetzen lassen: Bedienungsanleitungen und Garantiescheine. Wir haben uns auf Empfehlung für Orbita entschieden und sind mit der geleisteten Arbeit sehr zufrieden.",
    who: "Primož Prosen", role: "Produktmanager, Euroton d.o.o."
  },
  {
    text: "Beim Übersetzungsbüro Orbita haben wir die Unterstützung bekommen, die wir brauchten. Das Team hat sich als sehr flexibler und zuverlässiger Geschäftspartner erwiesen, der in der Lage ist, Lösungen selbst für die schwierigsten und komplexesten Probleme zu finden.",
    who: "Anita Satler", role: "Geschäftsführerin, AKTA Co d.o.o."
  },
  {
    text: "Sie haben die Aufgabe nicht nur sofort gelöst, sondern der ganzen Arbeit auch eine tiefere Dimension verliehen. Mit ihrem persönlichen Ansatz machen sie aus einem Auftrag eine echte Zusammenarbeit. Es ist mir eine große Freude, mit Orbita zu arbeiten.",
    who: "Zoran Mandić", role: "Technischer Direktor, Inspirion d.o.o."
  },
  {
    text: "Ich habe mich an das Büro Orbita gewandt und in sehr kurzer Zeit einen hervorragend gestalteten Lebenslauf und ein Motivationsschreiben samt Übersetzung ins Deutsche erhalten. Die Flexibilität und das individuelle Eingehen auf meine Bedürfnisse haben mich begeistert.",
    who: "AMB", role: "Ärztin"
  },
  {
    text: "Ich bin persönlich sehr zufrieden mit dem sorgfältig erstellten Lebenslauf, den das Büro Orbita für mich angefertigt hat. Professionell, ausführlich, schnell und zu einem fairen Preis.",
    who: "Milan Drenovac", role: "Seemann"
  }
];

// Country flag shown next to each language
const FLAGS = {
  "Kroatisch": "hr", "Englisch": "gb", "Deutsch": "de", "Italienisch": "it", "Französisch": "fr", "Spanisch": "es",
  "Serbisch": "rs", "Bosnisch": "ba", "Slowenisch": "si", "Russisch": "ru", "Bulgarisch": "bg", "Mazedonisch": "mk",
  "Albanisch": "al", "Tschechisch": "cz", "Slowakisch": "sk", "Polnisch": "pl", "Ungarisch": "hu", "Griechisch": "gr",
  "Portugiesisch": "pt", "Ukrainisch": "ua", "Schwedisch": "se", "Niederländisch": "nl", "Dänisch": "dk", "Norwegisch": "no", "Finnisch": "fi", "Litauisch": "lt",
  "Türkisch": "tr", "Hebräisch": "il", "Arabisch": "sa", "Japanisch": "jp", "Chinesisch": "cn", "Persisch": "ir",
  "Rumänisch": "ro", "Latein": "va"
};

// First-screen text in other languages (the light bulb in the header steps through them)
const HERO_I18N = {
  hr: { f1: "jezika", f2: "vrsta usluga", f3: "Vrlo kratki rokovi", f4: "Stalna dostupnost", name: "Hrvatski", label: "Prevoditeljska agencija", typed: "Mi prevodimo. Vi osvajate svijet.", head: ["Riječima ", "povezujemo", " svjetove."], lead: "Od pisanih, stručnih i ovjerenih prijevoda do usmenog prevođenja, lekture i podrške u pisanju tekstova (životopisa): pružamo cjelovitu jezičnu podršku prilagođenu Vašim potrebama i (vrlo kratkim) rokovima. Uz stalnu dostupnost i cjelovitu jezičnu pokrivenost (sukladno Vašim potrebama, osigurat ćemo prevoditelja i za jezik koji još nismo prevodili), Vaša potraga za savršenim jezičnim partnerom završava ovdje.", cta1: "Zatražite ponudu", cta2: "Pogledajte usluge" },
  en: { f1: "languages", f2: "services", f3: "Very short turnaround times", f4: "Always available", name: "English", label: "Translation agency", typed: "We translate. You conquer the world.", head: ["With words, we ", "connect", " worlds."], lead: "From written, specialised and certified translations to interpreting, proofreading and help with writing texts (CVs): we offer complete language support tailored to your needs and (very short) deadlines. With constant availability and complete language coverage (if you need it, we will find a translator even for a language we have not translated before), your search for the perfect language partner ends here.", cta1: "Request a quote", cta2: "See our services" },
  de: { f1: "Sprachen", f2: "Leistungen", f3: "Sehr kurze Lieferzeiten", f4: "Immer erreichbar", name: "Deutsch", label: "Übersetzungsbüro", typed: "Wir übersetzen. Sie erobern die Welt.", head: ["Mit Worten ", "verbinden", " wir Welten."], lead: "Von schriftlichen, fachlichen und beglaubigten Übersetzungen über Dolmetschen und Lektorat bis hin zur Unterstützung beim Verfassen von Texten (Lebensläufen): Wir bieten Ihnen umfassende sprachliche Unterstützung, abgestimmt auf Ihre Bedürfnisse und (sehr kurzen) Fristen. Dank ständiger Erreichbarkeit und umfassender Sprachabdeckung (bei Bedarf finden wir auch für eine Sprache, die wir bisher noch nicht übersetzt haben, einen Übersetzer) endet Ihre Suche nach dem perfekten Sprachpartner hier.", cta1: "Angebot anfordern", cta2: "Leistungen ansehen" },
  it: { f1: "lingue", f2: "servizi", f3: "Tempi brevissimi", f4: "Sempre disponibili", name: "Italiano", label: "Agenzia di traduzioni", typed: "Noi traduciamo. Voi conquistate il mondo.", head: ["Con le parole ", "uniamo", " mondi."], lead: "Dalle traduzioni scritte, specialistiche e giurate all'interpretariato, alla revisione dei testi e al supporto nella loro redazione (curriculum vitae): offriamo un'assistenza linguistica completa, su misura per le Vostre esigenze e per i Vostri tempi (anche brevissimi). Grazie alla disponibilità costante e a una copertura linguistica completa (se necessario, troveremo un traduttore anche per una lingua che non abbiamo ancora tradotto), la Vostra ricerca del partner linguistico perfetto finisce qui.", cta1: "Richiedete un preventivo", cta2: "Scoprite i servizi" },
  sl: { f1: "jezikov", f2: "vrst storitev", f3: "Zelo kratki roki", f4: "Stalna dosegljivost", name: "Slovenščina", label: "Prevajalska agencija", typed: "Mi prevajamo. Vi osvajate svet.", head: ["Z besedami ", "povezujemo", " svetove."], lead: "Od pisnih, strokovnih in sodnih prevodov do tolmačenja, lektoriranja in pomoči pri pisanju besedil (življenjepisov): nudimo celovito jezikovno podporo, prilagojeno vašim potrebam in (zelo kratkim) rokom. Ker smo vedno dosegljivi in pokrivamo vse jezike (po potrebi bomo zagotovili prevajalca tudi za jezik, ki ga še nismo prevajali), se vaše iskanje popolnega jezikovnega partnerja konča tukaj.", cta1: "Zaprosite za ponudbo", cta2: "Oglejte si storitve" }
};
