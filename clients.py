# Client names for the home page, from Diana's Klijenti.docx and Odvjetnici_2020-2026.xlsx (29 Nov 2026).
# Names only. Order and spelling as in her files; exact repeats (EXTEND, ELIGO PARTNER, Sentenca) appear once.
CLIENT_GROUPS = [
  ("Tvrtke i organizacije", """Maritech Adriatic|GPS|HRVATSKI OPERATOR PRIJENOSNOG SUSTAVA|ALARM AUTOMATIKA|CS Computer Systems|NATURAL ELEMENTS|CASSIOPEIA|EXTEND|SIMMOR|ANTIKOROZIVNA ZAŠTITA|TRUMM|Poliklinika Sinteza|TEATAR RUGANTINO|PROFIT CONSULT|ELIGO PARTNER|Makita|Transporti RedWings|Naš dom|ECE, energetska družba|SL Mont|Burger point|Newera Service|Newera Yachting|SINDIKAT PREPOROD|AleDo TECH|Almes|ADRIA-MONT|ITEM INŽENJERING|TEKOL-TERI AKZ|A.Z. Servis|Studio ARS|HRVATSKI KULTURNI DOM NA SUŠAKU|INTERADRIA|P.S.F. oprema|Gefyra|COOL ŠILO APARTMENTS|TIS GRUPA|WESAIL|LUNOMEDIC|BLUE NILE MEDIA|PIVAC HOLDING|Trios trade|Depolink|ORSUS grupa|Ri-nautika|PROJEKT POVILE|INOVIA EUROPE|DYNOMAX AERO|DAIRA|PEWAG SCHNEEKETTEN|WJ|Poliklinika Bagatin|CONSULTOR ASTRA|ARKO SHIPPING|KARL STORZ Croatia|NOVUS MEDIA|LAST MINUTE|Petra T.T.|Meras računovodstvo|Columbia pio|PALUBA|BP O2 SPORT|POLLEO ADRIA|Sami Knauf Uređenje|Lesarnica|STRABAG|BRODOGRADNJA PIČULJAN|Mariva transport|Qubo dynamic solutions|DOMI SHOP|OŠTRC|DJD Zagreb|ČISTA VODA PROJEKT|FAIRYLAND HEALTH|GREEN PLANET|TRAVEL BY BUS|REWILDING VELEBIT ZAKLADA|G.P. BOROS|SeneCura Dom za starije i nemoćne Trešnjevka/Sesvete|METIS|Anić holding plus|Valovi mora|LOŠINSKA PLOVIDBA – BRODOGRADILIŠTE|SOMETHING DIFFERENT CONSULTING|Haluba|T.D. GRADNJA|ELCON GERAETEBAU|AVEMED|QUARNERO PLUS|MIKADO|MP ELEKTRO|Frizerski Studio Evelin|LAMIVU LOGISTIKA|METAL OPATIJA|VEPEL"""),
  ("Prevoditeljske i jezične agencije", """Interlingo|Prevekso|Prevajalska agencija GORR|Prevajalska akademija|Alkemist|Prevajalska agencija Julija|Grens-tim|AD ACTA PRIJEVODI|Integra|Sinonim|Global link|Moj prijevod|ABC PRIJEVODI|Sentenca|Šarena pernica|Zavod Yugotranslate|Dialogo|Eurolingua|Ri translatio|Interpreta|Didacta-point|Treger team|Dominatus digital|Translatora|Stentor|Akademija za jezik, govor i tekst|LingoStar|Interpretum|Prevoditeljski obrt Marotti|ACTI-LABORES|ZAUM|IDI VIDI|Gnosis|ET CETERA prijevodi|IMPERATA"""),
  ("Odvjetnici i odvjetnička društva", """Ivana Luetić Mihoci, odvjetnica|ODVJETNICA ANDREJA KRSTINIĆ|Odvjetnica Maja Vukelić Brčić|Odvjetnica Mia Holjar|Odvjetnica Tatjana Salopek|ODVJETNICA ZORANA ŽIVKOVIĆ|Odvjetnik Darijan Hört|Odvjetnik Dražen Lančić|Odvjetnik Loren Korlaet|Odvjetnik Milan Rimay|Odvjetnik Renato Car|Odvjetnički ured Maja Buhin|DUJMOVIĆ I PARTNERI j.t.d.|Mišetić i partneri odvjetničko društvo j.t.d.|Odvjetničko društvo Vukić i partneri d.o.o.|Odvjetničko društvo Vuksanović i partneri d.o.o.|Odvjetničko društvo ŽUPAN, BABIĆ & ANTUNOVIĆ d.o.o.|Vukmir i suradnici Odvjetničko društvo d.o.o."""),
  ("Sudovi i državne institucije", """Općinski sud u Rijeci|Općinski sud u Zadru|Trgovački sud u Rijeci|Županijski sud u Rijeci|Općinsko državno odvjetništvo u Rijeci|Ministarstvo državne imovine|Hrvatska matica iseljenika"""),
]
CLIENT_GROUPS = [(t, n.split("|")) for t, n in CLIENT_GROUPS]

# The three moving rows at the top of the home page: all groups mixed evenly, so companies, agencies, lawyers and courts
# appear regularly in every row. The eight names that were there before stand among the first companies.
EARLIER = ["Petrol", "Bureau Veritas", "Trea Trade", "Euroton", "AKTA", "Inspirion", "IAPC", "Edit"]
def client_rows(rows=3):
  companies = []
  for i, n in enumerate(CLIENT_GROUPS[0][1]):
    if i % 2 == 0 and i // 2 < len(EARLIER): companies.append(EARLIER[i // 2])
    companies.append(n)
  groups = [companies] + [n for _, n in CLIENT_GROUPS[1:]]
  mixed = [n for _, _, n in sorted(((i + 0.5) / len(g), k, n) for k, g in enumerate(groups) for i, n in enumerate(g))]
  return [mixed[r::rows] for r in range(rows)]
