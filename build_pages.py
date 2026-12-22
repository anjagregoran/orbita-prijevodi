"""Builds the separate pages (services, cities, FAQ, contact) and sitemap.xml.

Each page lives in its own folder (e.g. ovjereni-prijevodi/index.html) so the
addresses match the old WordPress site and keep what Google already knows.
Run:  python3 build_pages.py
"""
import json, os, html, re
from urllib.parse import quote

SITE = "https://www.orbitaprijevodi.com"
V = "185"  # bump together with ?v= in index.html

BLOG_NAV = '\n    <a href="../blog/">Blog</a>'
BLOG_LI = '<li><a href="../blog/">Blog</a></li>'

PHONES = [("Rijeka", "098 163 19 30", "385981631930"), ("Zagreb", "091 612 6784", "385916126784")]
WA_TEXT = quote("Poštovani, šaljem fotografije dokumenta za ponudu prijevoda.")
AVAILABLE = "U vezi s prijevodima i ostalim našim uslugama možete s nama stupiti u kontakt u bilo koje doba pozivom ili slanjem SMS, Viber ili WhatsApp poruke ili e-pošte."
PRICE = "Cijena se obračunava po kartici teksta, a točan iznos dobit ćete u neobvezujućoj ponudi nakon što pregledamo dokument."
SEND_PHOTO = "Dokument možete skenirati ili fotografirati mobitelom. Ako ga fotografirate, položite ga na ravnu površinu i fotografirajte odozgo, pazeći da fotografija bude oštra i da sav tekst bude jasno vidljiv (čitljiv)."

# Diana's wording for proofreading (29 Nov 2026)
EDITABLE = "Dokument(e) za koji(e) Vam je potrebna lektura trebate obvezno poslati u editabilnom elektroničkom obliku, na jedan od sljedećih načina: e-poštom na info@orbitaprijevodi.com ili na zagreb@orbitaprijevodi.com, putem obrasca na stranici, Viberom ili WhatsAppom na 098 163 19 30 ili 091 612 6784."

# Questions that fit on almost every page
Q_SEND = ("Kako Vam mogu poslati dokument(e)?", f"E-poštom na info@orbitaprijevodi.com ili na zagreb@orbitaprijevodi.com, putem obrasca na stranici, Viberom ili WhatsAppom na 098 163 19 30 ili 091 612 6784, ili ga možete donijeti osobno u jedan od naših ureda. {SEND_PHOTO}")
Q_PRICE = ("Kako se obračunava cijena?", "Cijena (ovjerenog) pisanog prijevoda obračunava se po kartici teksta, a točan iznos dobit ćete u neobvezujućoj ponudi nakon što pregledamo dokument. Cijena usmenog prevođenja obračunava se za svaki započeti sat, a tome se pridodaje i cijena tehničke opreme, ako je klijent zatraži. Ostale usluge obračunavaju se personalizirano, ovisno o potrebama svakog klijenta.")
Q_LANG = ("Na koje jezike prevodite?", "Prevodimo s/na više od 30 jezika, od engleskog, njemačkog, talijanskog i slovenskog do japanskog, kineskog i arapskog. Ako sudskog tumača, odnosno prevoditelja nema u Republici Hrvatskoj, osigurat ćemo ga u inozemstvu.")
Q_WHEN = ("Kada ste dostupni?", "Slobodno nas u bilo koje doba kontaktirajte u vezi s bilo kojom uslugom koju nudimo:\n• nazovite nas na 098 163 19 30 ili 091 612 6784,\n• pošaljite nam poruku (SMS, Viber, WhatsApp),\n• pošaljite e-poštu na info@orbitaprijevodi.com ili zagreb@orbitaprijevodi.com,\n• ispunite obrazac na stranici,\n• javite nam se Viberom ili WhatsAppom na 098 163 19 30 ili 091 612 6784.")
Q_CERT = ("Što je ovjereni prijevod?", "Ovjereni prijevod izrađuje sudski tumač, osoba s diplomom, izvrsnim poznavanjem stranog jezika i položenim ispitom za sudskog tumača, koju imenuje ministar nadležan za poslove pravosuđa u Republici Hrvatskoj. Prijevod se uvezuje s izvornim dokumentom ili njegovom (ovjerenom) preslikom, a tumač pečatom i potpisom jamči da je istovjetan izvorniku.")
Q_ORIGINAL = ("Trebam li donijeti original dokumenta?", "Za ponudu je dovoljna jasna fotografija ili sken dokumenta. Prijevod se zatim uvezuje s originalom ili ovjerenom kopijom (koje donosite na uvez prilikom preuzimanja prijevoda), odnosno običnom preslikom (elektroničkom verzijom dokumenta), ovisno o tome što traži institucija kojoj ga predajete. Ako ste na udaljenoj lokaciji, sve možemo obaviti i putem pošte tako da uvežemo s kopijom (koju nam pošaljete u elektroničkom obliku) ili nam poštom pošaljete original (ako je nužno potreban uvez s originalom), a ovjereni uvezani prijevod potom šaljemo na Vašu adresu u Hrvatskoj ili inozemstvu.")

SERVICES = [
  dict(slug="ovjereni-prijevodi", name="Ovjereni prijevodi",
    title="Ovjereni prijevodi sudskih tumača | Rijeka, Kastav i Zagreb",
    desc="Ovjereni prijevodi svjedodžbi, diploma, rodnih i vjenčanih listova, izvadaka iz sudskog registra i medicinskih nalaza. Sudski tumači za više od 30 jezika, uredi u Rijeci i Zagrebu.",
    h1=("Ovjereni prijevodi ", "sudskih tumača"),
    lead="Službene dokumente za Vas brzo i uredno pripremaju naši provjereni sudski tumači, uz službeno priznat pečat i potpis.",
    body=[
      "Ovjereni prijevodi posebna su vrsta prijevoda koje izrađuju sudski tumači. To su osobe s diplomom i iznimnim poznavanjem stranog jezika, s položenim ispitom za sudskog tumača, koje rješenjem imenuje ministar nadležan za poslove pravosuđa u Republici Hrvatskoj.",
      "Ovjereni prijevod uvezuje se s originalom, ovjerenom ili običnom preslikom izvornog dokumenta, a sudski tumač pečatom i potpisom jamči da je prevedeni tekst istovjetan izvorniku.",
      "Ovjerene prijevode svih vrsta dokumenata za Vas pripremaju naši provjereni sudski tumači, koji iza sebe imaju bogato iskustvo s najrazličitijim vrstama ovjerenih prijevoda.",
    ],
    items=["Svjedodžbe i diplome", "Rodni i vjenčani listovi", "Radne dozvole", "Izvadci iz sudskog registra", "Stručna i vještačka mišljenja", "Medicinski nalazi"],
    faq=[Q_CERT, Q_ORIGINAL, Q_PRICE, Q_SEND, Q_LANG]),
  dict(slug="pisani-prijevodi", name="Pisani prijevodi",
    title="Pisani prijevodi općih i stručnih tekstova | Orbita prijevodi",
    desc="Prijevodi općih i stručnih tekstova, korisničkih uputa, internetskih stranica, programske opreme, titlova i rukopisa na više od 30 jezika. Rijeka, Kastav i Zagreb.",
    h1=("Pisani ", "prijevodi"),
    lead="Opći i stručni tekstovi iz svih područja, prevedeni uz zadržavanje izvornog smisla, ali u duhu ciljnog jezika.",
    body=[
      "Unaprijedite svoje poslovanje vrhunskim prijevodom! Povjerite nam opće i stručne tekstove, rukopise, titlove i digitalne sadržaje, uključujući internetske stranice i programsku opremu.",
      "Stručni prijevodi sadrže nazivlje koje zahtijeva poznavanje predmetnog područja i namijenjeni su čitateljima iz te struke. Surađujemo sa stručnjacima iz širokog polja tehničkih i društvenih znanosti, a pri narudžbi vrlo stručnih prijevoda poželjno je da naručitelj osigura pomoćnu literaturu ili odredi svog stručnjaka za savjete u vezi s nazivljem.",
      "Za engleski, njemački, talijanski, slovenski i srpski jezik nudimo i prevođenje u CAT alatima, koji osiguravaju dosljedno nazivlje u većim i ponavljajućim projektima.",
    ],
    items=["Stručni i tehnički tekstovi", "Korisničke upute i jamstveni listovi", "Medicinska dokumentacija", "Internetske stranice", "Programska oprema", "Titlovi", "Rukopisi"],
    faq=[Q_PRICE, Q_SEND, Q_LANG, Q_WHEN]),
  dict(slug="usmeni-prijevodi", name="Usmeno prevođenje",
    title="Usmeno prevođenje: simultano, konsekutivno, šaptano | Orbita",
    desc="Simultano, konsekutivno i šaptano prevođenje na sastancima, konferencijama i sajmovima te sudski tumač kod javnog bilježnika ili na sudu. Rijeka i Zagreb.",
    h1=("Usmeno ", "prevođenje"),
    lead="Simultano, konsekutivno i šaptano: najzahtjevnije oblike prevođenja prepustite našim iskusnim stručnjacima.",
    body=[
      "Od poslovnih sastanaka do međunarodnih konferencija, usmenim prevođenjem osiguravamo jasno i učinkovito sporazumijevanje. Treba Vam i oprema i stručni tim koji će je postaviti u Vašem prostoru? Nema problema!",
      "Tražite li prevoditelje za simultano ili konsekutivno prevođenje, možda i za više jezika u istom danu? Trebate li sudskog tumača za tumačenje kod javnog bilježnika ili na sudu, ili nešto posebno, poput prevođenja uz pratnju?",
      "Usmeno prevođenje iznimno je zahtjevno i mogu ga obavljati samo specijalizirane osobe s velikim iskustvom i iznimnim poznavanjem jezika.",
      "Prijevod izgovorene riječi na Vašim poslovnim sastancima, seminarima, simpozijima, međunarodnim i tiskovnim konferencijama, prezentacijama, sajmovima, sjednicama nadzornih odbora, pregovorima, državnim protokolima ili godišnjim skupštinama prepustite našim usmenim prevoditeljima.",
    ],
    price="Cijena se obračunava po svakom započetom satu prevođenja, a konačnu ponudu, kojoj možemo dodati i osiguravanje cjelokupne potrebne tehničke opreme, pripremamo nakon što se upoznamo s Vašim potrebama i zahtjevima.", photo=False, cta_head="Pošaljite nam detalje Vašeg projekta i zatražite ponudu.",
    items=["Konferencije i seminari", "Poslovni sastanci i pregovori", "Sajmovi i prezentacije", "Sjednice i godišnje skupštine", "Javni bilježnik i sud", "Prevođenje uz pratnju"],
    faq=[("Koja je razlika između simultanog i konsekutivnog prevođenja?", "Kod *simultanog prevođenja* prevoditelj prenosi poruku na drugi jezik gotovo istodobno s govornikom, najčešće iz prevoditeljske kabine uz pomoć posebne opreme. Ova vrsta prevođenja idealna je za konferencije, kongrese i veća međunarodna događanja.\n\nKod *konsekutivnog prevođenja* govornik izlaže dio po dio, a prevoditelj prenosi njegove riječi tijekom stanki. Takav način prevođenja osobito je prikladan za poslovne sastanke, pregovore i postupke pred javnim bilježnikom.\n\n*Šaptano prevođenje* posebna je vrsta simultanog prevođenja pri kojoj prevoditelj tihim glasom prevodi izravno jednoj ili dvjema osobama, bez potrebe za posebnom opremom."), ("Kako rezervirati prevoditelja?", f"Javite nam datum, mjesto, trajanje, jezike i vrstu događaja, a mi ćemo Vam poslati ponudu. {AVAILABLE}"), Q_LANG]),
  dict(slug="lektoriranje", name="Lektura i korektura",
    title="Lektura i korektura tekstova | Orbita prijevodi",
    desc="Lektura i korektura tekstova i prijevoda: stilska i jezična dorada, pravopis, interpunkcija i tipografija prije objave. Rijeka, Kastav i Zagreb.",
    h1=("Lektura i ", "korektura"),
    lead="Vašim tekstovima dajemo završni sjaj kako bi tekst koji izlazi u javnost bio jezično besprijekoran i stilski dotjeran.",
    body=[
      "Orbita nudi i uslugu pregledavanja odnosno lektoriranja tekstova iz raznih područja i na raznim jezicima.",
      "Lektura i korektura podrazumijevaju stilsku i jezičnu obradu teksta te provjeru i ispravljanje tipografskih, interpunkcijskih i pravopisnih pogrešaka, redoslijeda riječi i drugih manjih propusta nastalih pri oblikovanju teksta ili prijevoda.",
      "Preporučujemo da svaki tekst koji izlazi u javnost prije objave pregleda iskusan lektor.",
      "Također vršimo hitne lekture završnih, diplomskih i doktorskih radova uz priloženu službenu potvrdu o obavljenoj lekturi stručne osobe koju zahtijevaju visoka učilišta u Republici Hrvatskoj.",
    ],
    items=["Lektura izvornih tekstova", "Pregled prijevoda", "Korektura prije tiska"],
    faq=[("Koja je razlika između lekture i korekture?", "Lektura obuhvaća jezično i stilsko dotjerivanje teksta kako bi bio jasan, tečan i izražajno ujednačen. Pritom se posebna pozornost posvećuje izboru riječi, oblikovanju rečenica te gramatičkoj i pravopisnoj ispravnosti.\n\nKorektura je završna provjera teksta kojom se uklanjaju preostale pravopisne, interpunkcijske i tipografske pogreške, najčešće neposredno prije tiska ili objave."),
      ("Kako se obračunava cijena?", "Cijena lekture obračunava se po kartici teksta, a točan iznos dobit ćete u neobvezujućoj ponudi čim pregledamo dokument."),
      ("Kako Vam mogu poslati dokument(e)?", EDITABLE)],
    cta_paras=[f"{PRICE} {EDITABLE}", AVAILABLE], aside_note="Dokument(e) molimo pošaljite u editabilnom elektroničkom obliku."),
  # Diana's text (email 20 Nov 2026, Orbita_pribavljanje_i_priprema_dokumenata.docx), kept word for word; "## " = subheading, "-> " = button
  dict(slug="ishodenje-dokumenata", name="Ishođenje dokumenata",
    title="Ishođenje dokumenata, Apostille i dostava | Orbita prijevodi",
    desc="Pomažemo pri predaji zahtjeva i preuzimanju dokumenata iz Hrvatske te organiziramo ovjereni prijevod, nadovjeru (Apostille) i dostavu u Hrvatskoj i inozemstvu.",
    h1=("Ishođenje ", "dokumenata"),
    lead="Trebate dokument iz Hrvatske ili ga pripremate za uporabu u inozemstvu? Pomažemo prilikom predaje zahtjeva i preuzimanja dokumenata te po potrebi organiziramo ovjereni prijevod, nadovjeru i dostavu.",
    body=[
      "Trebate dokument iz Hrvatske, a živite u drugom gradu ili u inozemstvu? Možda Vam treba rodni list za sklapanje braka ili potvrda s fakulteta za novog poslodavca. Javite se našem sjedištu u Kastvu ili uredu u Zagrebu. Provjerit ćemo gdje možete dobiti dokument, morate li doći osobno i što možemo obaviti za Vas.",
      "## Ako tek trebate pribaviti dokument",
      "Za početak je dovoljno opisati za što Vam dokument treba. Ako ne znate njegov točan naziv, slobodno nam proslijedite poruku ili popis koji ste dobili. Provjerit ćemo kome se šalje zahtjev, što treba priložiti i može li se sve riješiti na daljinu.",
      "Možemo Vam pomoći ispuniti zahtjev, a ako ustanova to dopušta, predati ga i preuzeti dokument u Vaše ime. Ponekad nam za to trebate dati punomoć. To je pisano dopuštenje kojim nam povjeravate određeni zadatak, primjerice preuzimanje potvrde. Reći ćemo Vam što u punomoći treba pisati, treba li ovjeriti Vaš potpis i trebate li neki korak obaviti osobno.",
      "## Ako dokument već imate",
      "Za neke dokumente koji se predaju u inozemstvu traži se i potvrda Apostille. Njome nadležno tijelo potvrđuje vjerodostojnost službenog potpisa i pečata na dokumentu. Provjerit ćemo je li za Vaš dokument potrebna ta ili druga vrsta nadovjere te možemo li je pribaviti za Vas. Zatim možemo dogovoriti dostavu dokumenata na Vašu adresu u Hrvatskoj ili inozemstvu. Po potrebi svakako osiguravamo i ovjereni prijevod na traženi jezik.",
      "## Što poslati za ponudu?",
      "Napišite nam koji dokument trebate ili već imate, gdje ga predajete i do kada Vam treba. Prije nego što odlučite, dobit ćete ponudu s opisom onoga što za Vas možemo obaviti, okvirnim rokom i cijenom. Pristojbe i dostavu navest ćemo zasebno.",
      "-> Pošaljite upit",
    ],
    price=None, photo=False,
    items=["Ishođenje hrvatskih dokumenata za klijente u inozemstvu, primjerice potvrda o nekažnjavanju, rodnih i vjenčanih listova", "Pomoć pri pribavljanju školskih i fakultetskih potvrda za posao ili studij", "Pomoć poslovnim subjektima pri pribavljanju izvadaka iz sudskog registra za poslovanje u inozemstvu", "Pomoć pri ispunjavanju zahtjeva i upute za sastavljanje punomoći", "Predaja zahtjeva i preuzimanje dokumenata u Vaše ime kada to ustanova dopušta", "Apostille i druge nadovjere za klijente koji žive u drugom gradu ili državi", "Ovjereni prijevod dokumenta i, po potrebi, priloženih ovjera", "Dostava izvornika i ovjerenih prijevoda u Hrvatskoj i inozemstvu"], items_long=True,
    # Diana's FAQ (email 25 Nov 2026, Orbita_Ishodenje_dokumenata_rubrike.docx), word for word; "• " lines = list, *x* = bold
    faq=[
      ("Živim u inozemstvu. Moram li doći u Hrvatsku po dokument?", "Za mnoge dokumente zahtjev možete podnijeti na daljinu i ovlastiti drugu osobu da ih preuzme. Napišite nam što od dokumentacije uređujete, odnosno gdje biste trebali dokument predati i u kakvom obliku. Reći ćemo Vam što možete obaviti sami na daljinu, što možemo preuzeti za Vas i traži li ustanova Vaš osobni dolazak."),
      ("Ne znam kako se dokument zove na hrvatskom. Što da Vam pošaljem?", "Proslijedite nam poruku ustanove koja traži dokument, čak i ako je na stranom jeziku. Napišite za što Vam dokument treba, u kojoj ga državi predajete i imate li rok. Ako dokument već imate, za početnu procjenu dovoljna je čitljiva fotografija ili sken."),
      ("Trebam li Vam dati punomoć?", "Ako zahtjev predajemo ili dokument preuzimamo u Vaše ime, ustanova može zatražiti pisanu punomoć. Prije potpisivanja punomoći dobit ćete upute što u njoj treba navesti, je li potrebno ovjeriti potpis i trebate li nam poslati izvornik."),
      ("Koji dokument mi je potreban ako u inozemstvu traže „potvrdu o nekažnjavanju”?", "U praksi se pod pojmom „potvrda o nekažnjavanju” u Hrvatskoj najčešće misli na dvije različite isprave:\n\n1. Uvjerenje da se ne vodi kazneni postupak\n• Tko izdaje: općinski sudovi (ili putem sustava e-Građani).\n• Što dokazuje: da se protiv Vas trenutačno ne vodi kazneni postupak za kaznena djela koja se progone po službenoj dužnosti (nema pravomoćnog rješenja o istrazi, potvrđene optužnice, kaznenog naloga ni nepravomoćne presude).\n• Kada se traži: najčešće pri zapošljavanju, natječajima i sličnim postupcima.\n\n2. Potvrda / uvjerenje iz kaznene evidencije\n• Tko izdaje: Ministarstvo pravosuđa, uprave i digitalne transformacije.\n• Što dokazuje: da niste pravomoćno osuđivani za kaznena djela.\n• Kada se traži: često za potrebe u inozemstvu (uz propisane obrasce i ovjere) te u postupcima gdje se provjerava ranija pravomoćna osuđivanost.\n\n~(Napomena: sudovi izdaju i uvjerenje da se ne vodi prekršajni postupak. Ono se razlikuje i od uvjerenja da se ne vodi kazneni postupak i od potvrde iz kaznene evidencije.)~"),
      ("Mogu li potvrdu iz kaznene evidencije pribaviti putem sustava e-Građani?", "Da. Ako imate pristup sustavu e-Građani, potvrdu u elektroničkom obliku možete zatražiti i sami, a izdavanje je potpuno besplatno. Ako Vam za ovu potvrdu treba Apostille, u sjedištu Ministarstva zatražite papirnati primjerak s potpisom ovlaštenog službenika i službenim pečatom. Treba također imati na umu da za određene javne isprave koje se koriste unutar Europske unije, kao i u državama s kojima Hrvatska ima odgovarajuće međunarodne ugovore, Apostille nije potreban."),
      ("Ako nisam hrvatski državljanin, mogu li koristiti portal e-Građani?", "Svi strani državljani mogu koristiti portal e-Građani *ako posjeduju [osobni identifikacijski broj (OIB)](https://porezna-uprava.gov.hr/hr/dodjeljivanje-oib-a/4338)*, temeljem kojeg mogu pribaviti jednu od vjerodajnica u Republici Hrvatskoj s [liste prihvaćenih vjerodajnica](https://gov.hr/hr/lista-prihvacenih-vjerodajnica/1792). Također državljani država članica EU-a i ostalih država EGP-a mogu koristiti usluge ukoliko posjeduju neku od vjerodajnica iz država članica EU-a i ostalih država EGP-a koje su priznate za prekogranično korištenje elektroničkih usluga."),
      ("Treba li mi Apostille ili prijevod za predaju dokumenta u inozemstvu?", "Ovisi o dokumentu, državi i ustanovi kojoj ga predajete. Primjerice, ako ste hrvatski državljanin i španjolskom javnom tijelu predajete hrvatsku potvrdu da niste osuđivani, Apostille nije potreban. Potreba za nadovjerom potvrdom Apostille i/ili prijevodom dokumenta ovisi o državi u kojoj će se dokument koristiti te o zahtjevima nadležnog inozemnog tijela kojem se dokument predaje.\n\n- Države članice Europske unije: za javne isprave obuhvaćene Uredbom (EU) 2016/1191 nadovjera potvrdom Apostille nije potrebna. Za određene javne isprave prijevod nije potreban ako je ispravi priložen višejezični standardni obrazac i tijelo kojem se isprava podnosi smatra da su podaci u obrascu dostatni.\n- Države potpisnice Haške konvencije: može biti potrebna nadovjera potvrdom Apostille, osim ako je međunarodnim ugovorom propisano drukčije.\n- Ostale države: može biti potreban postupak pune legalizacije isprave.\n- Prijevod dokumenta: ako inozemno tijelo zahtijeva ovjereni prijevod, potrebno ga je pribaviti kod ovlaštenog sudskog tumača.\n\nNapomena: prije podnošenja zahtjeva za izdavanje dokumenta preporučuje se provjeriti kod inozemnog tijela kojem se dokument predaje je li potrebna nadovjera potvrdom Apostille, ovjereni prijevod ili oboje.\n\nViše informacija dostupno je na mrežnim stranicama Ministarstva vanjskih i europskih poslova."),
      ("Dokument već imam. Možete li za mene pribaviti samo Apostille u drugom gradu?", "Naravno, možemo organizirati i samo taj dio postupka. Pošaljite nam presliku dokumenta iz koje se vidi tko ga je izdao te navedite državu u kojoj ćete ga upotrijebiti. Provjerit ćemo koje je tijelo nadležno i s Vama dogovoriti dostavu izvornika ako je potreban."),
      ("Možete li mi poslati izvornik i prijevod na kućnu adresu?", "Izvornik i ovjereni prijevod možemo zajedno poslati poštom ili kurirskom službom na bilo koju adresu u Hrvatskoj ili inozemstvu. Način slanja i trošak dostave dogovorit ćemo s Vama unaprijed."),
      ("Koliko košta Vaša usluga i koliko ti postupci traju?", "Prije odluke dobit ćete ponudu s cijenom dogovorenih usluga i okvirnim rokom. Pristojbe i dostavu iskazujemo zasebno. Ako imate krajnji rok, navedite ga odmah kako bismo uračunali vrijeme za izdavanje dokumenta, eventualnu nadovjeru, prijevod i dostavu. S radom započinjemo kad prihvatite ponudu."),
    ]),
  dict(slug="asistiranje-u-pisanju-teksta", name="Životopisi i motivacijska pisma",
    title="Profesionalno sastavljanje životopisa i motivacijskih pisama | Orbita",
    desc="Pomoć u sastavljanju životopisa (CV) i motivacijskih pisama za posao i stipendije, uz prijevod na strani jezik. Rijeka, Kastav i Zagreb.",
    h1=("Životopisi i ", "motivacijska pisma"),
    lead="Životopis kojim ćete se izdvojiti među prijavama, za posao ili stipendiju, u Hrvatskoj i u inozemstvu.",
    body=[
      "Kao jednu od usluga nudimo i profesionalno sastavljanje životopisa (CV) i popratnih motivacijskih pisama, koja se danas uz životopis gotovo neizostavno prilažu prijavama za posao u svim strukama i područjima.",
      "Dobar životopis jedna je od važnih stepenica na putu do željenog posla ili stipendije, osobito u inozemstvu.",
      "Pomoći ćemo Vam odabrati i izraditi životopis savršeno prilagođen Vašem radnom iskustvu, obrazovanju, interesima i ciljevima, a uz to Vam osiguravamo i prijevod na željeni strani jezik.",
      "U čitavom procesu izrade životopisa i motivacijskih pisama te njihova prevođenja sudjeluju stručnjaci lingvisti specijalizirani u području akademskog i profesionalnog pisanja, pri čemu se prijevodi također izrađuju, lektoriraju i usklađuju terminološki u području akademskog pisanja, kako biste na kraju dobili kvalitetnu uslugu.",
      "Potrebno je poslati kopije potvrda o školovanju, popis poslova i radnih mjesta te osobne podatke (podatke za kontakt, hobije, vještine, interese i sl.) na naš e-mail: info@orbitaprijevodi.com.",
      "Navedite trebate li životopis na hrvatskom, na drugom jeziku ili na više jezika. Ako ga trebate na drugom jeziku, navedite jezik i želite li izradu ili prijevod životopisa.",
    ],
    price=None, photo=False,
    items=["Životopis (CV)", "Motivacijsko pismo", "Prijevod na strani jezik"],
    faq=[("Možete li životopis i prevesti?", "Da. Uz sastavljanje životopisa i motivacijskog pisma osiguravamo i prijevod na željeni strani jezik."), Q_SEND, Q_WHEN]),
  dict(slug="pisanje-dokumentacije-za-studij-i-zaposlenje-u-inozemstvu", name="Studij i posao u inozemstvu",
    title="Dokumentacija za studij i posao u inozemstvu | Orbita prijevodi",
    desc="Pomoć u pripremi eseja i prijavne dokumentacije za inozemna sveučilišta i poslodavce, uz individualne konzultacije i prijevod. Rijeka, Kastav i Zagreb.",
    h1=("Studij i posao ", "u inozemstvu"),
    lead="Eseji i prijavna dokumentacija za inozemna sveučilišta i poslodavce, uz stručno vodstvo.",
    body=[
      "Visokoobrazovne institucije u Europi i svijetu od budućih studenata traže visoku pismenost. Naši su se stručnjaci i sami školovali u inozemstvu, pa će Vam priprema pisane dokumentacije, poput eseja za upis, uz njihovo vodstvo i individualne konzultacije biti jedan od važnih koraka na putu prema studiju u inozemstvu.",
      "Radna mjesta danas od zaposlenika traže sposobnost obavljanja brojnih i različitih poslova, a profesionalno pisanje jedan je od njihovih neizostavnih dijelova. Naši stručnjaci bit će Vaši osobni mentori u pisanju i u argumentiranom predstavljanju ideja, stavova i zaključaka.",
    ],
    items=["Eseji za upis na sveučilište", "Prijave za stipendije", "Poslovna korespondencija", "Individualne konzultacije"],
    faq=[("Pomažete li i s prijevodom dokumentacije?", "Da. Uz pripremu eseja i prijave možemo prevesti i ovjeriti prateće dokumente, poput svjedodžbi i diploma, koje sveučilišta i poslodavci traže."), Q_SEND, Q_WHEN]),
  dict(slug="pisanje-u-raznim-profesionalnim-podrucjima", name="Stručni tekstovi",
    title="Pisanje stručnih tekstova u raznim područjima | Orbita prijevodi",
    desc="Pisanje stručnih tekstova prilagođenih struci strukturom, nazivljem i stilom, od opisa metodologije do predstavljanja rezultata. Rijeka, Kastav i Zagreb.",
    h1=("Stručni ", "tekstovi"),
    lead="Pisanje prilagođeno struci strukturom, nazivljem i stilom.",
    body=[
      "Okupljamo stručnjake za pisanje svih vrsta tekstova u raznim područjima i strukama, s raznim profesionalnim svrhama, od molbi i prijava do stručnih radova.",
      "Svako područje zahtijeva poseban pristup pisanju. Zato posebnu pozornost posvećujemo strukturi, jasnoći argumentacije, preciznosti nazivlja i jezičnoj izvrsnosti. Visoka pismenost traži se i u tehničkim i prirodoslovnim disciplinama, od opisa metodologije istraživanja do predstavljanja rezultata.",
      "Naši stručnjaci bit će Vaši osobni mentori i u području profesionalnog pisanja.",
    ],
    price="Cjenovna ponuda priprema se nakon izvršenog detaljnog uvida u Vaše specifične potrebe.", photo=False,
    items=["Znanstveni i stručni radovi", "Opis metodologije i rezultata", "Molbe i prijave", "Mentorstvo u pisanju"],
    faq=[Q_SEND, ("Kako se obračunava cijena?", "Ova usluga obračunava se personalizirano, ovisno o specifičnim potrebama svakog klijenta."), Q_WHEN]),
  dict(slug="marketinski-tekstovi", name="Marketinški tekstovi",
    title="Marketinški i reklamni tekstovi | Orbita prijevodi",
    desc="Pisanje i prijevod marketinških tekstova za tisak, radio, televiziju i internet: reklame, brošure, katalozi, pozivnice i cjenici. Rijeka, Kastav i Zagreb.",
    h1=("Marketinški ", "tekstovi"),
    lead="Riječi koje privlače. Poruke koje se pamte. Tekstovi za sve medije, osmišljeni po Vašoj mjeri.",
    body=[
      "Specijalizirani smo za izradu marketinških tekstova u multimedijalnom okruženju. Tekstove stvaramo s osobitom pažnjom prema stilskom identitetu poslovnog subjekta i mediju u kojem će biti objavljeni, bilo da je riječ o radiju, televiziji, internetu ili tisku.",
      "Pomoći ćemo Vam da u reklamama, brošurama, katalozima, pozivnicama, cjenicima i drugim promotivnim tekstovima zablistate i predstavite se na nadahnut i jedinstven način.",
      "Poslovnim subjektima pomažemo i u daljnjem predstavljanju na tržištu, od pisanja projekata do reklamnih tekstova.",
    ],
    price="Cjenovna ponuda je personalizirana i prilagođena Vašim specifičnim potrebama.", photo=False,
    items=["Reklame", "Brošure i katalozi", "Pozivnice i cjenici", "Tekstovi za mrežne stranice"],
    faq=[("Prevodite li i marketinške tekstove?", "Da. Marketinške tekstove prevodimo i prilagođavamo tako da na stranom jeziku zvuče prirodno i zadrže ton Vašeg poslovnog subjekta."), Q_SEND, Q_WHEN]),
]

# Anja's own generated photos (13 Nov 2026), one per service; on computers they sit on the right and fade into the dark side behind the text
SERVICE_PHOTOS = {
  "ovjereni-prijevodi": ("local:usluge/ovjereni-prijevodi.webp", "45% 60%"),
  "pisani-prijevodi": ("local:usluge/pisani-prijevodi.webp", "70% 40%"),
  "usmeni-prijevodi": ("local:usluge/usmeni-prijevodi.webp", "55% 70%"),
  "lektoriranje": ("local:usluge/lektoriranje.webp", "45% 55%"),
  "asistiranje-u-pisanju-teksta": ("local:usluge/asistiranje-u-pisanju-teksta.webp", "50% 18%"),
  "pisanje-dokumentacije-za-studij-i-zaposlenje-u-inozemstvu": ("local:usluge/pisanje-dokumentacije-za-studij-i-zaposlenje-u-inozemstvu.webp", "50% 0%"),
  "pisanje-u-raznim-profesionalnim-podrucjima": ("local:usluge/pisanje-u-raznim-profesionalnim-podrucjima.webp", "40% 50%"),
  "marketinski-tekstovi": ("local:usluge/marketinski-tekstovi.webp", "5% 55%"),
  "ishodenje-dokumenata": ("local:usluge/ishodenje-dokumenata.webp", "70% 50%"),
}

def photo_url(pid):
    if pid.startswith("p:"):
        n = pid[2:]
        return f"https://images.pexels.com/photos/{n}/pexels-photo-{n}.jpeg?auto=compress&cs=tinysrgb&w=2000"
    if pid.startswith("local:"):
        return f"../assets/{pid[6:]}?v={V}"
    return f"https://images.unsplash.com/photo-{pid}?auto=format&fit=crop&w=2000&q=70"

OFFICES = {
  "rijeka": dict(label="Ured u Rijeci", street="Ćikovići 109", city="51215 Kastav", note="",
    phones=[("+385 98 163 19 30", "+385981631930"), ("+385 51 223 932", "+38551223932")], email="info@orbitaprijevodi.com",
    map="https://www.google.com/maps/search/?api=1&query=%C4%86ikovi%C4%87i+109+Kastav"),
  "zagreb": dict(label="Ured u Zagrebu", street="Martićeva ulica 67", city="10000 Zagreb",
    note="Poslovna zgrada smještena na tržnici Kvatrić, 2. kat (na kojem se nalazi i kafić), staklena vrata preko puta lifta na kojima piše Orbita.",
    phones=[("+385 91 612 6784", "+385916126784"), ("+385 1 2018 053", "+38512018053")], email="zagreb@orbitaprijevodi.com",
    map="https://www.google.com/maps/search/?api=1&query=Marti%C4%87eva+ulica+67+Zagreb"),
}

CITIES = [
  dict(slug="prijevodi-rijeka", office="rijeka", name="Rijeka i Kastav", za="za Rijeku i Kastav", u="u Rijeci i Kastvu", biz="Orbita prijevodi, ured u Rijeci",
    title="Prijevodi i sudski tumači u Rijeci i Kastvu | Orbita prijevodi",
    desc="Ovjereni prijevodi sudskih tumača, pisani i usmeni prijevodi te lektura za Rijeku, Kastav i okolicu. Ured na adresi Ćikovići 109, Kastav. Dokument pošaljite i Viberom ili WhatsAppom.",
    h1=("Prijevodi i sudski tumači ", "u Rijeci i Kastvu"),
    lead="Naš ured za Rijeku i okolicu nalazi se u Kastvu, a dokumente nam možete poslati i bez dolaska, e-poštom, Viberom ili WhatsAppom.",
    body=[
      "Nudimo ovjerene prijevode sudskih tumača, obične pisane prijevode, sve vrste usmenog prevođenja te lekturu, s/na više od 30 jezika.",
      "Najčešće prevodimo službene dokumente, poput svjedodžbi, diploma, rodnih i vjenčanih listova, radnih dozvola, izvadaka iz sudskog registra i medicinskih nalaza, ali i ugovore, upute i stručne tekstove za poslovne subjekte.",
      "Cijena se obračunava po kartici teksta, a točan iznos dobit ćete u neobvezujućoj ponudi nakon što pregledamo dokument(e). U vezi s prijevodom možete u bilo koje doba stupiti s nama u kontakt telefonski ili nam poslati poruku (SMS, Viber, WhatsApp) ili e-poštu.",
      SEND_PHOTO,
      "Ako se ne nalazite u Rijeci ili bližoj okolici, odnosno ne planirate dolazak u Rijeku, sve možemo obaviti putem pošte. Ako je prijevod potrebno uvezati s izvornikom ili javnobilježnički ovjerenom preslikom, pošaljite nam odgovarajući primjerak običnom poštom. U protivnom prijevod možemo uvezati i s elektroničkom verzijom dokumenta, odnosno s kopijom te uvezani ovjereni prijevod poslati na Vašu adresu.",
    ]),
  dict(slug="prijevodi-zagreb", office="zagreb", name="Zagreb", za="za Zagreb", u="u Zagrebu", biz="Orbita prijevodi, ured u Zagrebu",
    title="Prijevodi i sudski tumači u Zagrebu | Orbita prijevodi",
    desc="Ovjereni prijevodi sudskih tumača, pisani i usmeni prijevodi te lektura u Zagrebu. Ured u Martićevoj ulici 67, na tržnici Kvatrić. Dokument pošaljite i Viberom ili WhatsAppom.",
    h1=("Prijevodi i sudski tumači ", "u Zagrebu"),
    lead="Naš zagrebački ured nalazi se u Martićevoj ulici 67, na tržnici Kvatrić, a dokumente nam možete poslati i bez dolaska, e-poštom, Viberom ili WhatsAppom.",
    body=[
      "Nudimo ovjerene prijevode sudskih tumača, obične pisane prijevode, sve vrste usmenog prevođenja te lekturu, s/na više od 30 jezika.",
      "Najčešće prevodimo službene dokumente, poput svjedodžbi, diploma, rodnih i vjenčanih listova, radnih dozvola, izvadaka iz sudskog registra i medicinskih nalaza, ali i ugovore, upute i stručne tekstove za poslovne subjekte.",
      "Cijena se obračunava po kartici teksta, a točan iznos dobit ćete u neobvezujućoj ponudi nakon što pregledamo dokument(e). U vezi s prijevodom možete u bilo koje doba stupiti s nama u kontakt telefonski ili nam poslati poruku (SMS, Viber, WhatsApp) ili e-poštu.",
      SEND_PHOTO,
      "Ako se ne nalazite u Zagrebu ili bližoj okolici, odnosno ne planirate dolazak u Zagreb, sve možemo obaviti putem pošte. Ako je prijevod potrebno uvezati s izvornikom ili javnobilježnički ovjerenom preslikom, pošaljite nam odgovarajući primjerak običnom poštom. U protivnom prijevod možemo uvezati i s elektroničkom verzijom dokumenta, odnosno s kopijom te uvezani ovjereni prijevod poslati na Vašu adresu.",
    ]),
]

ALL_FAQ = [Q_CERT, Q_SEND, Q_PRICE, Q_LANG, Q_WHEN,
  Q_ORIGINAL,
  ("Koliko vremena Vam treba za pripremu prijevoda?", "U mogućnosti smo dostaviti veće količine prijevoda u vrlo kratkom roku. Molimo da za konkretan projekt pošaljete upit na koji hitno odgovaramo."),
  ("Mogu li dokument predati osobno?", "Naravno, u našem uredu u Kastvu (Ćikovići 109) ili u Zagrebu (Martićeva ulica 67, na tržnici Kvatrić). Za ponudu i pripremu (ovjerenog) prijevoda nije potrebno dolaziti osobno, dovoljno je poslati čitljivu fotografiju ili sken svih stranica dokumenta."),
  SERVICES[2]["faq"][0], SERVICES[3]["faq"][0]]

e = html.escape

# Body text: Viber, WhatsApp, phone numbers and e-mail addresses become links; *word* is bold, ~words~ italic,
# [text](https://...) a link to another site
MAIN_NO = PHONES[0][2]
LINKS = re.compile(r"\*([^*]+)\*|~([^~]+)~|\[([^\]]+)\]\((https?://[^)\s]+)\)|([\w.]+@orbitaprijevodi\.com)|(098 163 19 30|091 612 6784)|\b(Viber(?:om|a)?)\b|\b(WhatsApp(?:om|a)?)\b")
def rich(t):
    def rep(m):
        star, ital, ltext, lurl, mail, tel, viber, wa = m.groups()
        if star: return f"<strong>{rich(star)}</strong>"
        if ital: return f"<em>{rich(ital)}</em>"
        if ltext: return f'<a href="{e(lurl)}" target="_blank" rel="noopener">{e(ltext)}</a>'
        if mail: return f'<a href="mailto:{mail}">{mail}</a>'
        if tel: return f'<a href="tel:+385{tel.replace(" ", "")[1:]}">{tel}</a>'
        if viber: return f'<a href="viber://chat?number=%2B{MAIN_NO}">{viber}</a>'
        return f'<a href="https://wa.me/{MAIN_NO}" target="_blank" rel="noopener">{wa}</a>'
    out, last = [], 0
    for m in LINKS.finditer(t):
        out.append(e(t[last:m.start()])); out.append(rep(m)); last = m.end()
    return "".join(out) + e(t[last:])
def plain(t):
    t = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r"\1", t)
    return t.replace("*", "").replace("~", "")
def paras(t):
    out = []
    for block in t.split("\n\n"):
        buf, mark = [], None
        for ln in block.split("\n") + [None]:
            m = ln[:2] if ln is not None and ln[:2] in ("• ", "- ") else None
            if buf and m != mark:
                cls = "faq-list dash" if mark == "- " else "faq-list"
                out.append(f'<ul class="{cls}">{"".join(buf)}</ul>'); buf = []
            if m:
                mark = m; buf.append(f"<li>{rich(ln[2:])}</li>"); continue
            if ln: out.append(f"<p>{rich(ln)}</p>")
    return "".join(out)

def head(title, desc, path, ld):
    return f'''<!doctype html>
<html lang="hr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE}/{path}">
<link rel="icon" sizes="32x32" href="../assets/favicon-32x32.jpg">
<link rel="icon" sizes="192x192" href="../assets/favicon-192x192.jpg">
<link rel="apple-touch-icon" href="../assets/favicon-180x180.jpg">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE}/{path}">
<meta property="og:image" content="{SITE}/assets/hero-desk.jpg">
<meta property="og:locale" content="hr_HR">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,300;0,9..144,400;1,9..144,300;1,9..144,400&family=DM+Sans:wght@400;500&family=DM+Mono:wght@400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../styles.css?v={V}">
</head>
<body class="subpage">
'''

NAV = f'''<header class="nav" id="nav">
  <a class="brand" href="../" aria-label="Orbita prijevodi, početna">
    <img src="../assets/orbita-logo.webp" alt="Orbita" width="473" height="108">
  </a>
  <nav class="nav-links" id="navLinks">
    <a href="../usluge/">Usluge</a>
    <a href="../#jezici">Jezici</a>
    <a href="../cesta-pitanja/">Česta pitanja</a>{BLOG_NAV}
    <a href="../#o-nama">O nama</a>
    <a href="../kontakt/">Kontakt</a>
    <a class="nav-sister" href="https://abroadclubusa.com/lista.html?lang=hr" target="_blank" rel="noopener">Školovanje u SAD-⁠u<span>Abroad Club USA</span></a>
  </nav>
  <!--LANG--><!--/LANG-->
  <a class="pill pill-ink nav-cta" href="../#ponuda">Zatražite ponudu</a>
  <button class="burger" id="burger" aria-label="Izbornik" aria-expanded="false"><span></span><span></span></button>
</header>
'''

def offices_strip():
    # Diana: both offices, both mobiles and both e-mails visible at the top of every page
    cells = ""
    for key, (city, mob, no) in zip(("rijeka", "zagreb"), PHONES):
        o = OFFICES[key]
        cells += f'''<div><strong>{city}</strong><span>{o["street"]}, {o["city"]}</span><a href="tel:+{no}">{mob}</a><a href="mailto:{o["email"]}">{o["email"]}</a></div>'''
    return f'<div class="lp-offices" aria-label="Naši uredi">{cells}</div>'

def page_hero(crumbs, h1, lead, extra="", photo=None, svc=None):
    svc_attr = f' data-svc="{e(svc)}"' if svc else ""
    trail = ' <span>/</span> '.join(f'<a href="{href}">{e(t)}</a>' if href else f'<span aria-current="page">{e(t)}</span>' for t, href in crumbs)
    bg = (f' class="hero-bg lp-photo" style="background-image:url({photo_url(photo[0])});background-position:{photo[1]}"'
          if photo else ' class="hero-bg"')
    return f'''<section class="hero page-hero">
    <div{bg} aria-hidden="true"></div>
    <div class="hero-text">
      {offices_strip()}
      <nav class="crumbs" aria-label="Putanja">{trail}</nav>
      <h1>{e(h1[0])}<em>{e(h1[1])}</em></h1>
      {"".join(f'<p class="lead">{e(t)}</p>' for t in (lead if isinstance(lead, list) else [lead]))}
      <div class="hero-cta">
        <a class="pill pill-ink" href="../#ponuda"{svc_attr}>Zatražite ponudu</a>
        <a class="pill pill-line" href="https://wa.me/{PHONES[0][2]}?text={WA_TEXT}" target="_blank" rel="noopener">Pošaljite dokument na WhatsApp</a>
      </div>{extra}
    </div>
  </section>
'''

def contact_rows():
    rows = ''.join(f'''
          <div class="contact-row">
            <p><span>{c}</span>{d}</p>
            <div>
              <a class="pill pill-msg" href="https://wa.me/{n}?text={WA_TEXT}" target="_blank" rel="noopener">WhatsApp</a>
              <a class="pill pill-msg" href="viber://chat?number=%2B{n}">Viber</a>
              <a class="pill pill-cream" href="tel:+{n}">Nazovite</a>
            </div>
          </div>''' for c, d, n in PHONES)
    return f'<div class="quick">{rows}\n        </div>'

CTA_HEAD = "Pošaljite upit i zatražite ponudu."  # Diana, 29 Nov 2026
def cta_band(price=PRICE, photo=True, head=CTA_HEAD, texts=None, svc=None):
    if texts is None:
        texts = [" ".join(t for t in (price, SEND_PHOTO if photo else "") if t), AVAILABLE]
    subs = "".join(f'\n        <p class="sub">{rich(t)}</p>' for t in texts if t)
    svc_attr = f' data-svc="{e(svc)}"' if svc else ""
    return f'''<section class="section dark">
    <div class="offer">
      <div class="offer-intro">
        <p class="label">Ponuda</p>
        <h2>{e(head)}</h2>{subs}
      </div>
      <div>
        {contact_rows()}
        <p class="cta-more"><a class="pill pill-accent" href="../#ponuda"{svc_attr}>Ispunite upit za ponudu</a></p>
      </div>
    </div>
  </section>
'''

def faq_block(items, title="Česta pitanja"):
    qs = ''.join(f'''
      <details class="faq-item"><summary>{e(q)}</summary>{paras(a)}</details>''' for q, a in items)
    return f'''<section class="section">
    <div class="section-head"><p class="label">Pitanja</p><h2>{e(title)}</h2></div>
    <div class="faq">{qs}
    </div>
  </section>
'''

# Quote form that sends the message and the documents straight to both offices (send.php on the host)
def form_html(service, action):
    return f'''<form class="form send-form" action="{action}" method="post" enctype="multipart/form-data" novalidate>
        <input type="hidden" name="service" value="{e(service)}">
        <div class="row">
          <label>Ime i prezime<input name="name" required autocomplete="name"></label>
          <label>Telefon<input name="phone" type="tel" autocomplete="tel" placeholder="Npr. 091 234 5678"></label>
        </div>
        <label>E-pošta<input name="email" type="email" autocomplete="email" placeholder="ime@primjer.hr"></label>
        <div class="row">
          <label>S jezika<input name="from" placeholder="Hrvatski"></label>
          <label>Na jezik<input name="to" placeholder="Engleski"></label>
        </div>
        <div class="ask-interp" hidden>
          <div class="row">
            <label>Datum događanja<input name="event_date" placeholder="Npr. 15. prosinca"></label>
            <label>Trajanje<input name="event_duration" placeholder="Npr. 3 sata"></label>
          </div>
          <label>Mjesto održavanja<input name="event_place" placeholder="Npr. Rijeka"></label>
        </div>
        <p class="ask-note ask-lektura" hidden>Za lekturu pošaljite tekst u Wordu ili drugom formatu koji se može uređivati.</p>
        <label>Poruka<textarea name="msg" rows="3" placeholder="Vrsta dokumenta, rok i sve što nam može pomoći."></textarea></label>
        <label>Kako ste saznali za nas?<select name="source">
          <option value="">Odaberite</option>
          <option>Google oglas</option>
          <option>Google pretraživanje</option>
          <option>Google karte</option>
          <option>Preporuka</option>
          <option>Facebook</option>
          <option>Već sam bio/la klijent</option>
          <option>Umjetna inteligencija (AI)</option>
          <option>Drugo</option>
        </select></label>
        <label class="file-drop">Dokumenti za ponudu<input type="file" name="files[]" multiple accept=".pdf,.jpg,.jpeg,.png,.heic,.webp,.doc,.docx,.odt,.rtf,.txt,.xls,.xlsx,.ppt,.pptx"><span class="file-hint">Fotografije ili skenovi, do 10 datoteka i ukupno 20 MB</span></label>
        <fieldset>
          <legend>Koji Vam je ured bliži?</legend>
          <div class="chips">
            <label class="chip"><input type="radio" name="office" value="Rijeka" checked><span>Rijeka</span></label>
            <label class="chip"><input type="radio" name="office" value="Zagreb"><span>Zagreb</span></label>
          </div>
        </fieldset>
        <label class="hp" aria-hidden="true">Internetska stranica<input name="website" tabindex="-1" autocomplete="off"></label>
        <button class="pill pill-accent" type="submit">Pošaljite upit</button>
        <p class="form-small">Slanjem upita prihvaćate da Vaše podatke i dokumente koristimo samo za izradu ponude, kako je opisano u <a href="../zastita-privatnosti/">zaštiti privatnosti</a>.</p>
        <p class="form-note" role="status"></p>
      </form>'''

def aside_contacts():
    rows = ""
    for key in ("rijeka", "zagreb"):
        o = OFFICES[key]; mob, tel = o["phones"][0]; no = tel.lstrip("+")
        rows += f'''<div class="ac-office">
          <strong>{o["label"]}</strong>
          <span>{o["street"]}, {o["city"]}</span>
          <a href="tel:{tel}">{mob}</a>
          <span class="ac-msg"><a href="https://wa.me/{no}?text={WA_TEXT}" target="_blank" rel="noopener">WhatsApp</a><a href="viber://chat?number=%2B{no}">Viber</a></span>
          <a href="mailto:{o["email"]}">{o["email"]}</a>
        </div>'''
    return f'<div class="aside-contacts"><p class="label">Kontakt</p>{rows}</div>'

def office_card(key):
    o = OFFICES[key]
    note = f'\n        <p class="office-note">{e(o["note"])}</p>' if o["note"] else ""
    phones = ''.join(f'<li><a href="tel:{t}">{d}</a></li>' for d, t in o["phones"])
    return f'''<article class="office">
        <p class="label">{o["label"]}</p>
        <h3>{o["street"]}<br>{o["city"]}</h3>{note}
        <ul>{phones}<li><a href="mailto:{o["email"]}">{o["email"]}</a></li></ul>
        <a class="pill pill-line" target="_blank" rel="noopener" href="{o["map"]}"><svg class="pin" viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M12 22s7-6.2 7-12a7 7 0 1 0-14 0c0 5.800 7 12 7 12Z" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/><circle cx="12" cy="10" r="2.6" fill="currentColor"/></svg>Otvorite kartu</a>
      </article>'''

def related(exclude=None, title="Ostale usluge"):
    links = ''.join(f'<li><a href="../{s["slug"]}/">{e(s["name"])}</a></li>' for s in SERVICES if s["slug"] != exclude)
    return f'''<section class="section">
    <div class="section-head"><p class="label">Usluge</p><h2>{title}</h2></div>
    <ul class="related">{links}</ul>
  </section>
'''

# Diana's list of languages (7 Nov 2026), shown at the bottom of every page; languages with their own page link there
LANG_LIST = ["njemački", "engleski", "slovenski", "talijanski", "francuski", "nizozemski", "češki", "poljski", "rumunjski", "slovački", "ruski",
  "ukrajinski", "turski", "portugalski", "arapski", "makedonski", "španjolski", "srpski", "švedski", "bugarski", "mađarski", "albanski",
  "kineski", "japanski", "bosanski", "grčki", "hebrejski", "danski", "finski", "norveški", "litavski"]
LANG_PAGES = {"njemački": "sudski-tumac-za-njemacki-jezik", "engleski": "sudski-tumac-za-engleski-jezik", "slovenski": "sudski-tumac-za-slovenski-jezik",
  "talijanski": "sudski-tumac-za-talijanski-jezik", "srpski": "sudski-tumac-za-srpski-jezik"}
def footer_langs(base="../"):
    items = "".join(f'<li><a href="{base}{LANG_PAGES.get(l, "sudski-tumaci-za-sve-jezike")}/"><span>Sudski tumač za </span>{l}</a></li>' for l in LANG_LIST)
    return f'<div class="footer-langs"><p class="label">Sudski tumači i prevoditelji za više od 30 jezika</p><ul>{items}</ul></div>'

def footer():
    svc = ''.join(f'<li><a href="../{s["slug"]}/">{e(s["name"])}</a></li>' for s in SERVICES)
    return f'''<footer class="footer">
  <div class="footer-top">
    <a class="brand" href="../"><img src="../assets/orbita-logo.webp" alt="Orbita" width="473" height="108"></a>
    <p>Riječima povezujemo svjetove.</p>
  </div>
  <div class="footer-links">
    <div><p class="label">Usluge</p><ul>{svc}</ul><p class="footer-sister">Razmjena i programi u SAD-⁠u <a href="https://abroadclubusa.com/lista.html?lang=hr" target="_blank" rel="noopener">Abroad Club USA</a></p></div>
    <div><p class="label">Gradovi</p><ul><li><a href="../prijevodi-rijeka/">Prijevodi Rijeka i Kastav</a></li><li><a href="../prijevodi-zagreb/">Prijevodi Zagreb</a></li></ul></div>
    <div><p class="label">Orbita</p><ul><li><a href="../cesta-pitanja/">Česta pitanja</a></li>{BLOG_LI}<li><a href="../kontakt/">Kontakt</a></li><li><a href="../#o-nama">O nama</a></li><li><a href="../#ponuda">Zatražite ponudu</a></li></ul></div>
  </div>
  {footer_langs()}
  <div class="footer-bottom">
    <span>© <span id="year"></span> Orbita prijevodi · OMNIA d.o.o., OIB 42140363484</span>
    <nav><a href="../kontakt/">Kontakt</a><a href="../pravne-informacije/">Pravne informacije</a><a href="../zastita-privatnosti/">Zaštita privatnosti</a><a href="#" data-cookie-settings>Postavke kolačića</a></nav>
  </div>
</footer>
<script src="../page.js?v={V}"></script>
<script src="../consent.js?v={V}"></script>
<script src="../form.js?v={V}"></script>
</body>
</html>
'''

def crumbs_ld(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": f"{SITE}/{p}"} for i, (n, p) in enumerate(items)]}

def faq_ld(items):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": " ".join(plain(a).split())}} for q, a in items]}

def write(path, content):
    os.makedirs(path, exist_ok=True)
    with open(os.path.join(path, "index.html"), "w") as f:
        f.write(content)

pages = []

for s in SERVICES:
    path = f'{s["slug"]}/'
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Service", "name": s["name"], "serviceType": s["name"], "description": s["desc"], "areaServed": ["Rijeka", "Kastav", "Zagreb", "Hrvatska"],
         "provider": {"@type": "ProfessionalService", "name": "Orbita prijevodi", "url": SITE + "/", "telephone": "+385981631930"}},
        crumbs_ld([("Početna", ""), ("Usluge", "usluge/"), (s["name"], path)]), faq_ld(s["faq"])]}
    def body_part(p):
        if p.startswith("## "): return f'<h3>{e(p[3:])}</h3>'
        if p.startswith("-> "): return f'<p class="prose-cta"><a class="pill pill-ink" href="../#ponuda" data-svc="{e(s["name"])}">{e(p[3:])}</a></p>'
        return f'<p>{rich(p)}</p>'
    body_paras = ''.join(body_part(p) for p in s["body"])
    price = s.get("price", PRICE)
    price_p = f'<p>{rich(price)}</p>' if price else ''
    aside = s.get("aside_note", SEND_PHOTO if s.get("photo", True) else "")
    note = f'<p class="aside-note">{rich(aside)}</p>' if aside else ''
    items = ''.join(f'<li>{e(i)}</li>' for i in s["items"])
    body = f'''<section class="section">
    <div class="page-body">
      <div class="prose">
        <p class="label">O usluzi</p>
        <h2>{e(s["name"])}</h2>
        {body_paras}
        {price_p}
      </div>
      <aside class="page-aside">
        <p class="label">Što obuhvaća</p>
        <ul class="chips-list{' long' if s.get('items_long') else ''}">{items}</ul>
        {note}
        <a class="pill pill-ink" href="../#ponuda" data-svc="{e(s["name"])}">Zatražite ponudu</a>
        {aside_contacts()}
      </aside>
    </div>
  </section>
'''
    html_out = head(s["title"], s["desc"], path, ld) + NAV + '<main>\n  ' + page_hero([("Početna", "../"), ("Usluge", "../usluge/"), (s["name"], None)], s["h1"], s["lead"], photo=SERVICE_PHOTOS.get(s["slug"]), svc=s["name"]) + '  ' + body + '  ' + faq_block(s["faq"]) + '  ' + cta_band(price, s.get("photo", True), s.get("cta_head", CTA_HEAD), s.get("cta_paras"), s["name"]) + '  ' + related(s["slug"]) + '</main>\n' + footer()
    write(s["slug"], html_out); pages.append(path)

for c in CITIES:
    path = f'{c["slug"]}/'
    o = OFFICES[c["office"]]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "ProfessionalService", "name": c["biz"], "url": SITE + "/" + path,
         "telephone": o["phones"][0][1], "email": o["email"],
         "address": {"@type": "PostalAddress", "streetAddress": o["street"], "addressLocality": o["city"].split(" ", 1)[1], "postalCode": o["city"].split(" ", 1)[0], "addressCountry": "HR"},
         "contactPoint": {"@type": "ContactPoint", "telephone": o["phones"][0][1], "contactType": "customer service", "hoursAvailable": {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"], "opens": "00:00", "closes": "23:59"}}},
        crumbs_ld([("Početna", ""), (c["name"], path)]), faq_ld(ALL_FAQ[:5])]}
    city_paras = ''.join(f'<p>{rich(p)}</p>' for p in c["body"])
    svc_links = ''.join(f'<li><a href="../{s["slug"]}/">{e(s["name"])}</a></li>' for s in SERVICES)
    body = f'''<section class="section">
    <div class="page-body">
      <div class="prose">
        <p class="label">{e(c["name"])}</p>
        <h2>Prevoditeljska agencija {e(c["za"])}</h2>
        {city_paras}
      </div>
      <aside class="page-aside page-aside-office">
        {office_card(c["office"])}
      </aside>
    </div>
  </section>
  <section class="section">
    <div class="section-head"><p class="label">Usluge</p><h2>Naše usluge {e(c["u"])}</h2></div>
    <ul class="related">{svc_links}</ul>
  </section>
'''
    html_out = head(c["title"], c["desc"], path, ld) + NAV + '<main>\n  ' + page_hero([("Početna", "../"), (c["name"], None)], c["h1"], c["lead"]) + '  ' + body + '  ' + faq_block(ALL_FAQ[:5]) + '  ' + cta_band() + '</main>\n' + footer()
    write(c["slug"], html_out); pages.append(path)

# FAQ page
path = "cesta-pitanja/"
ld = {"@context": "https://schema.org", "@graph": [crumbs_ld([("Početna", ""), ("Česta pitanja", path)]), faq_ld(ALL_FAQ)]}
html_out = head("Česta pitanja o prijevodima i ovjerenim prijevodima | Orbita prijevodi", "Odgovori na najčešća pitanja: što je ovjereni prijevod, kako poslati dokument, kako se obračunava cijena, koliko traje prijevod i na koje jezike prevodimo.", path, ld) + NAV + '<main>\n  ' + page_hero([("Početna", "../"), ("Česta pitanja", None)], ("Česta ", "pitanja"), "Sve što Vas najčešće zanima o prijevodima, ovjerenim prijevodima, cijeni i slanju dokumenata.", photo=("local:usluge/cesta-pitanja.webp", "60% 55%")) + '  ' + faq_block(ALL_FAQ, "Odgovori na Vaša pitanja") + '  ' + cta_band() + '  ' + related(None, "Naše usluge") + '</main>\n' + footer()
write("cesta-pitanja", html_out); pages.append(path)

# Services overview
path = "usluge/"
cards = ''.join(f'''<a class="svc-card" href="../{s["slug"]}/"><h3>{e(s["name"])}</h3><p>{e(s["lead"][0] if isinstance(s["lead"], list) else s["lead"])}</p><span>Saznajte više</span></a>''' for s in SERVICES)
ld = {"@context": "https://schema.org", "@graph": [crumbs_ld([("Početna", ""), ("Usluge", path)])]}
html_out = head("Usluge: ovjereni, pisani i usmeni prijevodi, lektura | Orbita prijevodi", "Ovjereni prijevodi sudskih tumača, pisani i usmeni prijevodi, lektura, životopisi, dokumentacija za studij u inozemstvu, stručni i marketinški tekstovi. Rijeka, Kastav i Zagreb.", path, ld) + NAV + '<main>\n  ' + page_hero([("Početna", "../"), ("Usluge", None)], ("Naše ", "usluge"), "Sve što Vašem tekstu treba, od prijevoda do objave.") + f'''  <section class="section">
    <div class="svc-cards">{cards}</div>
  </section>
  ''' + cta_band() + '</main>\n' + footer()
write("usluge", html_out); pages.append(path)

# Contact
path = "kontakt/"
ld = {"@context": "https://schema.org", "@graph": [crumbs_ld([("Početna", ""), ("Kontakt", path)])]}
html_out = head("Kontakt | Orbita prijevodi, Kastav i Zagreb", "Uredi Orbita prijevoda u Kastvu (Ćikovići 109) i Zagrebu (Martićeva ulica 67). Telefon, e-pošta, Viber i WhatsApp. Dostupni smo stalno.", path, ld) + NAV + '<main>\n  ' + page_hero([("Početna", "../"), ("Kontakt", None)], ("Dva ureda, ", "jedan tim"), AVAILABLE, photo=("local:usluge/kontakt.webp", "55% 50%")) + f'''  <section class="section">
    <div class="offices">
      {office_card("rijeka")}
      {office_card("zagreb")}
    </div>
  </section>
  ''' + cta_band() + '</main>\n' + footer()
write("kontakt", html_out); pages.append(path)


# Legal pages: company details (Zakon o trgovačkim društvima, Zakon o elektroničkoj trgovini) and privacy (GDPR)
COMPANY_ROWS = [
  ("Tvrtka", "OMNIA d.o.o."),
  ("Robna marka", "Orbita prijevodi"),
  ("Sjedište", "Ćikovići 109, 51215 Kastav"),
  ("Sudski registar", "Trgovački sud u Rijeci, MBS 040366010"),
  ("Matični broj", "04630327"),
  ("OIB", "42140363484"),
  ("Uprava", "Diana Jenul zastupa društvo samostalno i pojedinačno"),
  ("Temeljni kapital", "2.654,46 € (20.000 kn), uplaćen u cijelosti"),
  ("Banka", "Erste&amp;Steiermärkische Bank d.d., Jadranski trg 3A, 51000 Rijeka"),
  ("IBAN", "HR47 2402 0061 1008 0465 2"),
  ("SWIFT/BIC", "ESBCHR22"),
  ("E-pošta", '<a href="mailto:info@orbitaprijevodi.com">info@orbitaprijevodi.com</a>'),
  ("Telefon", '<a href="tel:+385981631930">+385 98 163 19 30</a>'),
]
rows = ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in COMPANY_ROWS)
path = "pravne-informacije/"
ld = {"@context": "https://schema.org", "@graph": [crumbs_ld([("Početna", ""), ("Pravne informacije", path)])]}
html_out = head("Pravne informacije | Orbita prijevodi, OMNIA d.o.o.", "Podaci o poslovnom subjektu OMNIA d.o.o., koji pruža usluge pod nazivom Orbita prijevodi: sjedište, sudski registar, OIB i kontakt.", path, ld) + NAV + '<main>\n  ' + page_hero([("Početna", "../"), ("Pravne informacije", None)], ("Pravne ", "informacije"), "Orbita prijevodi usluga je poslovnog subjekta OMNIA d.o.o. iz Kastva.", photo=("local:usluge/rijeka-korzo.webp", "right 30%")) + f'''  <section class="section">
    <dl class="legal-list">{rows}</dl>
  </section>
''' + '</main>\n' + footer()
write("pravne-informacije", html_out); pages.append(path)

PRIVACY = [
  ("Tko je voditelj obrade", ["Voditelj obrade Vaših osobnih podataka je OMNIA d.o.o., Ćikovići 109, 51215 Kastav, OIB 42140363484, koja pruža usluge pod nazivom Orbita prijevodi. Za sva pitanja o zaštiti podataka možete nam se obratiti na info@orbitaprijevodi.com."]),
  ("Koje podatke prikupljamo", ["Kada nam se obratite putem obrasca na stranici, e-poštom, telefonom, Viberom ili WhatsAppom, obrađujemo podatke koje nam sami pošaljete: ime i prezime, adresu e-pošte, broj telefona, sadržaj poruke te dokumente koje nam dostavite na prijevod ili lekturu. Dokumenti mogu sadržavati i osobne podatke drugih osoba ili osjetljive podatke, primjerice medicinsku dokumentaciju.", "Kako bismo stranicu zaštitili od automatiziranog slanja neželjenih poruka, pri slanju obrasca kratko bilježimo šifrirani zapis Vaše IP adrese i vrijeme slanja. Taj zapis služi samo za ograničavanje broja upita, a nakon 10 minuta više se ne uzima u obzir. Pravna osnova je naš legitimni interes za zaštitu od zlouporabe."]),
  ("Zašto ih obrađujemo", ["Podatke koristimo samo kako bismo Vam izradili ponudu, obavili naručenu uslugu, dostavili Vam gotov prijevod i izdali račun. Pravne su osnove izvršavanje ugovora, poduzimanje radnji na Vaš zahtjev prije sklapanja ugovora te ispunjavanje zakonskih obveza, primjerice računovodstvenih."]),
  ("Tko ih vidi", ["Vašim podacima i dokumentima pristupaju samo naši djelatnici i suradnici, prevoditelji, sudski tumači i lektori koji rade na Vašem zahtjevu i obvezani su na povjerljivost. Podatke ne prodajemo i ne ustupamo trećima u marketinške svrhe. Stranica se poslužuje putem pružatelja usluge smještaja (hostinga), a e-pošta putem našeg pružatelja usluge e-pošte. Dokumente poslane putem obrasca na stranici primamo izravno na adrese info@orbitaprijevodi.com i zagreb@orbitaprijevodi.com."]),
  ("Koliko ih čuvamo", ["Podatke čuvamo onoliko dugo koliko je potrebno za obavljanje usluge, a nakon toga samo onoliko koliko nam to nalažu propisi, primjerice za račune i računovodstvene isprave. Dokumente dostavljene na prijevod ne čuvamo dulje nego što je potrebno."]),
  ("Vaša prava", ["Imate pravo zatražiti pristup svojim podacima, njihov ispravak ili brisanje, ograničenje obrade i prijenos podataka te uložiti prigovor na obradu. Zahtjev nam možete poslati na info@orbitaprijevodi.com. Za pitanja o zaštiti osobnih podataka možete se obratiti nama, a imate i pravo na pritužbu Agenciji za zaštitu osobnih podataka (azop.hr)."]),
  ("Kolačići", ["Kako bismo znali kako posjetitelji pronalaze stranicu i koriste je te koliko su uspješni naši oglasi, koristimo Google Analytics i Google Ads poslovnog subjekta Google Ireland Limited. Oni postavljaju kolačiće i bilježe, primjerice, koje ste stranice posjetili, s kojeg ste oglasa došli te jeste li nam poslali upit ili nas nazvali.", "Te kolačiće koristimo samo ako ih prihvatite u obavijesti o kolačićima pri prvom posjetu. Ako odaberete samo nužne, analitika i oglasni kolačići ostaju isključeni, a stranica radi jednako. Svoj izbor u svakom trenutku možete promijeniti putem poveznice Postavke kolačića na dnu svake stranice.", "Google podatke može obrađivati i na poslužiteljima izvan Europske unije, uključujući one u Sjedinjenim Američkim Državama. Takav prijenos dopušten je jer je Google uključen u Okvir za privatnost podataka između EU-a i SAD-a (EU-U.S. Data Privacy Framework), za koji je Europska komisija utvrdila da osigurava odgovarajuću razinu zaštite."]),
]
secs = ''.join(f'<h2>{e(h)}</h2>' + ''.join(f'<p>{e(p)}</p>' for p in ps) for h, ps in PRIVACY)
path = "zastita-privatnosti/"
ld = {"@context": "https://schema.org", "@graph": [crumbs_ld([("Početna", ""), ("Zaštita privatnosti", path)])]}
html_out = head("Zaštita privatnosti | Orbita prijevodi", "Kako Orbita prijevodi (OMNIA d.o.o.) obrađuje i štiti Vaše osobne podatke i dokumente.", path, ld) + NAV + '<main>\n  ' + page_hero([("Početna", "../"), ("Zaštita privatnosti", None)], ("Zaštita ", "privatnosti"), "Vaši podaci i dokumenti u sigurnim su rukama. Otkrijte kako brinemo o njihovoj povjerljivosti i zaštiti.", photo=("local:usluge/zastita-privatnosti.webp", "60% 50%")) + f'''  <section class="section">
    <div class="prose legal-prose">{secs}<p class="legal-date">Zadnja izmjena: studeni 2026.</p></div>
  </section>
''' + '</main>\n' + footer()
write("zastita-privatnosti", html_out); pages.append(path)

exec(open("blog_pages.py").read())

# Home page is hand-written: put the offices strip at the top of its first screen
home = open("index.html").read()
home = re.sub(r"<!--OFFICES-->.*?<!--/OFFICES-->", lambda m: "<!--OFFICES-->" + offices_strip() + "<!--/OFFICES-->", home, flags=re.S)
home = re.sub(r"<!--LANGS-->.*?<!--/LANGS-->", lambda m: "<!--LANGS-->" + footer_langs("") + "<!--/LANGS-->", home, flags=re.S)
exec(open("clients.py", encoding="utf-8").read())
client_html = '<div class="marquees" translate="no">' + "".join('<div class="marquee"><div class="marquee-track">' + "".join(f"<span>{e(n)}</span>" for n in row) + "</div></div>" for row in client_rows()) + "</div>"
home = re.sub(r"<!--CLIENTS-->.*?<!--/CLIENTS-->", lambda m: "<!--CLIENTS-->" + client_html + "<!--/CLIENTS-->", home, flags=re.S)
open("index.html", "w").write(home)

# Old addresses that now live elsewhere: send people (and Google) to the right place
REDIRECTS = {"o-nama": "../#o-nama", "novosti": "../blog/", "individualne-poduke-stranih-jezika-hrvatskog-jezika-za-strance": "../usluge/"}
for slug, target in REDIRECTS.items():
    final = SITE + "/" + (target.replace("../", "") or "")
    write(slug, f'''<!doctype html><html lang="hr"><head><meta charset="utf-8"><title>Orbita prijevodi</title>
<link rel="canonical" href="{final}"><meta http-equiv="refresh" content="0; url={target}"><meta name="robots" content="noindex"></head>
<body><p><a href="{target}">Orbita prijevodi</a></p></body></html>
''')

exec(open("landing_pages.py").read())

# Sitemap for Google
urls = [""] + pages
with open("sitemap.xml", "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for u in urls:
        f.write(f"  <url><loc>{SITE}/{u}</loc></url>\n")
    f.write("</urlset>\n")
with open("robots.txt", "w") as f:
    f.write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")

# llms.txt: a plain summary so AI assistants (ChatGPT, Claude, Perplexity) can describe Orbita correctly
def office_txt(o):
    return f"- {o['label']}: {o['street']}, {o['city']}; tel. {', '.join(d for d, _ in o['phones'])}; {o['email']}"
with open("llms.txt", "w") as f:
    f.write("# Orbita prijevodi\n\n> Prevoditeljska agencija OMNIA d.o.o. s uredima u Kastvu (Rijeka) i Zagrebu: ovjereni prijevodi sudskih tumača, "
            "pisani i usmeni prijevodi, lektura, pisanje tekstova i ishođenje dokumenata za više od 30 jezika.\n\n"
            "Ponuda u roku od sat vremena, uredi radnim danom od 8 do 16 sati, mobiteli dostupni 24 sata. Cijena prijevoda računa se po kartici (1800 znakova s razmacima).\n\n"
            "## Uredi i kontakt\n\n" + "\n".join(office_txt(o) for o in OFFICES.values()) + "\n\n## Usluge\n\n"
            + "\n".join(f"- [{s_['name']}]({SITE}/{s_['slug']}/): {s_['desc']}" for s_ in SERVICES)
            + f"\n\n## Korisne stranice\n\n- [Sve usluge]({SITE}/usluge/)\n- [Česta pitanja]({SITE}/cesta-pitanja/)\n- [Kontakt i upit za ponudu]({SITE}/kontakt/)"
            f"\n- [Sudski tumači za sve jezike]({SITE}/sudski-tumaci-za-sve-jezike/)\n- [Blog]({SITE}/blog/)"
            f"\n- English: {SITE}/en/ · Deutsch: {SITE}/de/ · Slovenščina: {SITE}/sl/ · Italiano: {SITE}/it/\n")

# 404 page: served by the host at any depth, so every link is absolute from the site root
NF_LINKS = '<section class="section"><p class="blog-more"><a class="pill" href="../">Početna stranica</a> <a class="pill pill-line" href="../usluge/">Usluge</a> <a class="pill pill-line" href="../kontakt/">Kontakt</a></p></section>\n'
nf = (head("Stranica nije pronađena | Orbita prijevodi", "Stranica koju tražite ne postoji ili je premještena.", "404.html", {"@context": "https://schema.org"})
      + NAV + "<main>\n  " + page_hero([("Početna", "../"), ("Stranica nije pronađena", None)], ("Ova stranica ", "ne postoji"),
      "Možda je premještena ili je adresa pogrešno upisana. Sve naše usluge pronaći ćete na početnoj stranici, a rado ćemo Vam pomoći i telefonom.")
      + "  " + NF_LINKS + "</main>\n" + footer())
nf = nf.replace("<head>", '<head>\n<meta name="robots" content="noindex">', 1).replace('"../', '"/')
nf = re.sub(r'<link rel="canonical"[^>]*>', "", nf)
open("404.html", "w").write(nf)

exec(open("i18n.py").read())

print("built", len(pages), "pages")
