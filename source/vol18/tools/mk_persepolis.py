import json
OUT="/tmp/claude-0/-home-claude/fa284f55-6839-573e-8ba4-d29a7355a349/scratchpad/vol18/ch-persepolis-1621.json"

BOOTH="https://gutenberg.org/cache/epub/71905/pg71905-images.html"
LEUBE="https://epub.uni-bayreuth.de/5467/1/10.1515_islam-2018-0031%281%29.pdf"
IR_PERS="https://iranicaonline.org/articles/persepolis"
IR_GRAF="https://iranicaonline.org/articles/persepolis-graffiti"
IR_FIG="https://www.iranicaonline.org/articles/figueroa"
IR_DV="https://iranicaonline.org/articles/della-valle"
IR_HER="https://www.iranicaonline.org/?p=3428"
IR_CHA="https://www.iranicaonline.org/?p=7561"
IR_KAE="https://www.iranicaonline.org/?p=4361"
FONTES66="https://archiv.ub.uni-heidelberg.de/artdok/1868/1/Davis_Fontes66.pdf"
FONTES67="https://archiv.ub.uni-heidelberg.de/artdok/1869/1/Davis_Fontes67.pdf"
BRANC="https://livros.fcsh.unl.pt/cham/catalog/download/115/985/2822?inline=1"
EEBO_HER="https://quod.lib.umich.edu/e/eebo/A03065.0001.001?view=toc"
RS_FLOWER="https://pictures.royalsociety.org/image-rs-14686"
RS_ASTON="https://makingscience.royalsociety.org/items/el_a_44/letter-from-mr-a-francis-aston-to-his-publisher-richard-waller"
PT_FLOWER="https://jimclifford.ca/philosophical-transactions-ocr-1665-1869/articles/jstor-101978/"
GAC_1694="https://artsandculture.google.com/asset/ruins-of-persepolis-illustration-for-the-philosophical-transactions-vol-18-no-210-unknown/gwE9itGzrswH-g"
LIV_BR="https://www.livius.org/articles/person/bruijn/bruijn-10/"
LIV_BRC="https://www.livius.org/articles/person/bruijn/chrono/"
VAM_BR="https://collections.vam.ac.uk/item/O1389038/travels-into-muscovy-persia-and-book-bruyn-cornelis-de"
WELL_BR="https://wellcomecollection.org/works/kncavnhq"
HARV_BR="https://eurasia.omeka.fas.harvard.edu/items/show/1009"
LOC="https://blogs.loc.gov/international-collections/2024/05/etched-in-stone-the-gates-unlocked/"
DNB_GRO="https://mediengeschichte.dnb.de/DBSMZBN/Content/EN/SoundsSymbolsScript/01-grotefend-georg-friedrich-en.html"
CHA_UW="https://depts.washington.edu/silkroad/texts/chardin/chardin.htm"
LH_KAE="https://www.lindahall.org/about/news/scientist-of-the-day/engelbert-kaempfer/"

PERS={"lat":29.935,"lon":52.891}
def P(label): return {"lat":29.935,"lon":52.891,"label":label}
SHIRAZ=lambda l="Shiraz": {"lat":29.61,"lon":52.54,"label":l}
ISF=lambda l="Isfahan": {"lat":32.65,"lon":51.67,"label":l}

eyes=[
 {"id":"davani","short":"Davani","name":"Jalal al-Din Muhammad Davani","life":"1426/7–1502",
  "role":"Philosopher and judge of Fars at the Aq Qoyunlu court; author of the 'Arznama (Account of the Parade)",
  "side":"Aq Qoyunlu Turkmen court, Shiraz","where":"With Sultan Khalil's court at the Band-e Amir and among the ruins, autumn 1476",
  "lat":30.03,"lon":52.70,"waypoints":[{"lat":29.61,"lon":52.54,"label":"Shiraz"},{"lat":30.03,"lon":52.70,"label":"Band-e Amir review, 1476"},P("Takht-e Jamshid, court session among the ruins")],
  "vantage":0,"vantage_label":"Persian scholar at a royal session in the ruins (prelude)",
  "form":"court account (risala) of a dated event","language":"Persian",
  "authenticity":"The 'Arznama survives in manuscripts (one dated 898 AH/1493); printed by Kilisli Rıfat (Istanbul, 1913) and Iraj Afshar (1956); English translation by V. Minorsky (1939). It is a literary account of the parade written for the prince, not a private diary. The verses cut in the Tachara that it discusses still survive on the stone.",
  "bio":"Davani was the leading philosopher of Shiraz when the Aq Qoyunlu prince Khalil held a great review of his army near the ruins in 1476. His account of the day is the fullest Persian record of how a learned court of the time understood the place: the throne of Jamshid, whom some historians took to be Solomon. He is the prelude to the chapter, the Persian frame the later Europeans walked into.",
  "sources":[{"title":"G. Leube, 'Aqquyunlu Turkmen Rulers Facing the Ruins of Takht-i Jamshid', Der Islam 95 (2018)","url":LEUBE}]},
 {"id":"qadi-ahmad","short":"Qadi Ahmad","name":"Qadi Ahmad ibn Sharaf al-Din al-Husain al-Husaini Qumi","life":"1546–after 1606",
  "role":"Safavid official, chronicler and biographer of calligraphers and painters",
  "side":"Safavid Persia","where":"Qom and the Safavid court",
  "lat":34.64,"lon":50.88,"vantage":3,"vantage_label":"Safavid writer on calligraphy, at a distance",
  "form":"biographical treatise (Gulistan-i Hunar)","language":"Persian",
  "authenticity":"Gulistan-i Hunar ('Rose-garden of Art') exists in two redactions, the first about 1005 AH (1596–97) and a revised one about 1015 AH (1606); Persian edition by Ahmad Suhayli Khwansari, English translation by V. Minorsky (1959). The passage cited here is known through Leube (2018).",
  "bio":"Qadi Ahmad wrote the lives of the calligraphers of Iran. He copied out a version of the Persian verses that the Aq Qoyunlu prince had carved in the Tachara in 1476 and judged the hand fitting to the place, which shows that a Safavid man of letters knew the ruins as a gallery of Persian writing, not only as a heap of stones.",
  "sources":[{"title":"Leube 2018, citing Gulistan-i Hunar","url":LEUBE}]},
 {"id":"villagers","short":"Marvdasht folk","name":"The villagers and guides of the Marvdasht plain","life":"",
  "role":"Farmers, herdsmen and guides living around the terrace and Naqsh-e Rustam; the people who showed every visitor the way",
  "side":"Persian villagers of Fars","where":"The Marvdasht plain below the terrace",
  "lat":29.93,"lon":52.85,"vantage":1,"vantage_label":"living beside the ruins (words survive only through visitors)",
  "form":"reported speech in travellers' journals and letters","language":"Persian (as reported in Portuguese, Spanish, Italian, English, German and Dutch)",
  "authenticity":"No villager left a written account. Everything said here comes from European visitors who reported what 'the country people' told them, often through interpreters; each entry names the traveller who recorded it.",
  "bio":"The people of the plain gave the ruins their names and their stories, and these changed with the teller: the Old Town that had been the first Shiraz, Istakhr, the throne of Jamshid, a work of Solomon, a city destroyed by Iskandar. They also guided the travellers, and bore the cost of entertaining them, which is the reason one governor gave for trying to deface the figures.",
  "sources":[{"title":"A. J. Booth, The Discovery and Decipherment of the Trilingual Cuneiform Inscriptions (1902), Project Gutenberg","url":BOOTH}]},
 {"id":"gouveia","short":"Gouveia","name":"António de Gouveia","life":"c. 1575–1628",
  "role":"Portuguese Augustinian friar, envoy between Goa, Spain and Shah Abbas I",
  "side":"Portuguese Augustinians / Iberian crown","where":"Hormuz to the Safavid court via Fars, 1602",
  "lat":29.935,"lon":52.891,"waypoints":[{"lat":27.06,"lon":56.46,"label":"Hormuz, early 1602"},P("Chelminira (Chehel Minar)"),ISF(),{"lat":38.72,"lon":-9.14,"label":"Lisbon, book printed 1611"}],
  "vantage":1,"vantage_label":"passing envoy",
  "form":"printed relation (written later)","language":"Portuguese",
  "authenticity":"Relaçam em que se tratam as guerras e grandes victorias que alcançou o grande Rey da Persia, written about 1609 and printed at Lisbon in 1611. A narrative of his missions written after the event, not a journal.",
  "bio":"Gouveia went up from Hormuz in 1602 as an envoy to Shah Abbas and passed the ruins on the way. He saw that the carved marks were writing and wrote that nobody could read them, the first European statement of that kind in print.",
  "sources":[{"title":"Booth 1902, chapter on Gouvea","url":BOOTH}]},
 {"id":"figueroa","short":"Figueroa","name":"Don García de Silva y Figueroa","life":"1550–1624",
  "role":"Spanish ambassador of Philip III to Shah Abbas I, aged about sixty-eight at Persepolis",
  "side":"Spanish crown (Iberian Union)","where":"Goa, Hormuz, Shiraz, Persepolis, Isfahan, Qazvin",
  "lat":29.935,"lon":52.891,"waypoints":[{"lat":15.5,"lon":73.83,"label":"Goa, held until March 1617"},{"lat":27.06,"lon":56.46,"label":"Hormuz, autumn 1617"},SHIRAZ("Shiraz, winter 1617–18"),P("Chilminara, April 1618"),{"lat":36.27,"lon":50.0,"label":"Qazvin, June 1618"},ISF("Isfahan, letter of 1619")],
  "vantage":0,"vantage_label":"ambassador who first named it Persepolis",
  "form":"letter (1619) and embassy commentaries","language":"Spanish (letter printed in Latin)",
  "authenticity":"His letter from Isfahan, dated 1619, was printed in Latin at Antwerp in 1620 and in English in Purchas His Pilgrimes (1625). The fuller Comentarios, compiled by a secretary from the ambassador's notes, survive in manuscript in the Biblioteca Nacional, Madrid, and were printed in 1903–05; a French version by Wicquefort appeared in 1667. His copy of the inscription is lost.",
  "bio":"An elderly soldier-diplomat with a classical education, Figueroa wintered at Shiraz and rode out to the ruins the Persians called Chilminara. Reading Diodorus against what he saw, he decided this was Persepolis, the identification that has stood since. He also had a full line of the inscription copied and called the signs three-cornered pyramids.",
  "sources":[{"title":"Encyclopaedia Iranica, 'Figueroa'","url":IR_FIG},{"title":"Booth 1902","url":BOOTH},{"title":"E. Brancaforte, 'The Encounter between Pietro Della Valle and García de Silva y Figueroa'","url":BRANC}]},
 {"id":"della-valle","short":"Della Valle","name":"Pietro della Valle","life":"1586–1652",
  "role":"Roman nobleman travelling for pleasure and learning, aged thirty-five, with his Georgian-Syrian wife Sitti Maani",
  "side":"Roman traveller","where":"Isfahan to Shiraz, October 1621",
  "lat":29.935,"lon":52.891,"waypoints":[ISF("Isfahan, left 1 October 1621"),P("Cehil minar, 13 October 1621"),{"lat":29.989,"lon":52.874,"label":"Naqsh-e Rustam, 14 October"},SHIRAZ("Shiraz, letter of 21 October 1621"),{"lat":41.9,"lon":12.5,"label":"Rome, 1626"}],
  "vantage":1,"vantage_label":"learned visitor who copied the signs",
  "form":"dated letters","language":"Italian",
  "authenticity":"His letters to the Neapolitan physician Mario Schipano were published as the Viaggi (Rome, 1650–63); the Persian letters appeared in 1658, after his death. The English translation of 1665 by G. Havers covers only India and the return, so the Persepolis letter has no early English version and is given here in digest only.",
  "bio":"Della Valle was the most curious traveller of his age, and at Persepolis he did the one thing nobody had done: he copied five of the signs into a letter, and argued from their shapes that the script ran left to right. He stayed two days and was told the local name for the place.",
  "sources":[{"title":"M. Daly Davis, Pietro Della Valle's Viaggi, FONTES 66 (Heidelberg, 2012)","url":FONTES66},{"title":"Encyclopaedia Iranica, 'Della Valle, Pietro'","url":IR_DV},{"title":"Booth 1902","url":BOOTH}]},
 {"id":"herbert","short":"Herbert","name":"Thomas Herbert","life":"1606–1682",
  "role":"Young Englishman, aged about twenty-one, in the suite of Sir Dodmore Cotton's embassy to Shah Abbas",
  "side":"English embassy of Charles I","where":"Gombroon, Lar, Shiraz, Persepolis, Isfahan, 1628",
  "lat":29.935,"lon":52.891,"waypoints":[{"lat":27.18,"lon":56.27,"label":"Gombroon (Bandar Abbas), early 1628"},SHIRAZ(),P("Chilminar, 1628"),ISF(),{"lat":51.51,"lon":-0.13,"label":"London, book 1634"}],
  "vantage":1,"vantage_label":"embassy attaché and travel writer",
  "form":"travel book (written later)","language":"English",
  "authenticity":"A Relation of Some Yeares Travaile, begunne anno 1626 (London, 1634), much enlarged in 1638 and later editions; the 1638 edition adds the passage on the inscriptions. A narrative composed after his return, not a daily journal; his dates are Old Style.",
  "bio":"Herbert went out as a youth in Cotton's embassy and wrote the first full English description of Persia. He repeated the attributions he heard from the country people, offered his own learned guess at the builder, and later wrote of the characters that no one could make out.",
  "sources":[{"title":"Herbert 1634, EEBO-TCP (University of Michigan)","url":EEBO_HER},{"title":"Encyclopaedia Iranica, 'Herbert, Thomas'","url":IR_HER},{"title":"Booth 1902","url":BOOTH}]},
 {"id":"mandelslo","short":"Mandelslo","name":"Johann Albrecht von Mandelslo","life":"1616–1644",
  "role":"Young gentleman of the Holstein embassy to Persia, travelling on alone to India",
  "side":"Duchy of Holstein-Gottorp","where":"Isfahan to Hormuz via Persepolis, 1638",
  "lat":29.935,"lon":52.891,"waypoints":[ISF(),P("Persepolis, 1638"),{"lat":27.18,"lon":56.27,"label":"Gombroon, for India"}],
  "vantage":1,"vantage_label":"passing traveller who left his name",
  "form":"travel account edited by Olearius; graffito","language":"German",
  "authenticity":"His travels were edited by Adam Olearius and printed at Schleswig in 1647 (revised 1656, 1658); English by John Davies, 1662. His own name, dated 1638, is the earliest dated European graffito recorded on the monuments.",
  "bio":"Mandelslo was twenty-two when he crossed Fars on his way to India. He counted the standing columns and asked who had ruined the place; the answer he got was Iskandar, Alexander.",
  "sources":[{"title":"Encyclopaedia Iranica, 'Persepolis graffiti'","url":IR_GRAF},{"title":"Booth 1902","url":BOOTH}]},
 {"id":"flower","short":"Flower","name":"Stephen Flower","life":"d. before 1693",
  "role":"Agent of the English East India Company in Persia, formerly a merchant at Aleppo",
  "side":"English East India Company","where":"Persepolis, November 1667",
  "lat":29.935,"lon":52.891,"waypoints":[{"lat":36.2,"lon":37.16,"label":"Aleppo, earlier as a merchant"},P("Chilmenar, November 1667")],
  "vantage":1,"vantage_label":"company agent who copied the script",
  "form":"copied drawings with notes; letters","language":"English",
  "authenticity":"His copy, 'as they were taken in November 1667', reached the Royal Society through Benjamin Lannoy at Aleppo (letter of 6 July 1668) and again through Francis Aston, who printed it in Philosophical Transactions vol. 17, no. 201 (1693). The Royal Society's catalogue gives his first name as Stephen; the printed paper has only 'S. Flower'.",
  "bio":"Flower resolved, while still at Aleppo, to get a true copy of the Persepolis characters, and did so in 1667. He died suddenly with his papers scattered; Aston gathered them and published them as the first printed specimen of cuneiform from Persepolis.",
  "sources":[{"title":"Royal Society Picture Library, 'Inscriptions from Persepolis'","url":RS_FLOWER},{"title":"Philosophical Transactions 17 (1693), OCR text","url":PT_FLOWER},{"title":"Royal Society, Aston to Waller, 1693","url":RS_ASTON}]},
 {"id":"chardin","short":"Chardin","name":"Jean (Sir John) Chardin","life":"1643–1713",
  "role":"Huguenot jeweller of Paris, supplier to the Safavid court, later settled in London",
  "side":"French merchant traveller","where":"Persia 1665–70 and 1673–77; Persepolis three times",
  "lat":29.935,"lon":52.891,"waypoints":[ISF(),P("Persepolis, 1666, 1667, 1674"),{"lat":51.51,"lon":-0.13,"label":"London, from 1681"},{"lat":52.37,"lon":4.9,"label":"Amsterdam, Voyages 1711"}],
  "vantage":1,"vantage_label":"long-resident merchant and observer",
  "form":"travel book with drawings (written later)","language":"French",
  "authenticity":"Journal du voyage (London, 1686; English the same year) covers only the journey to Isfahan; the full Voyages, with the Persepolis plates drawn by Guillaume-Joseph Grelot, appeared at Amsterdam in 1711. English 1720 (two volumes only). A composed account, not a dated diary.",
  "bio":"Chardin knew Persia better than any European of his century and went to the ruins three times. His book records both the state of the sculptures and something no one else saw: an order from Shiraz to deface them.",
  "sources":[{"title":"Encyclopaedia Iranica, 'Chardin, Sir John'","url":IR_CHA},{"title":"Chardin, Travels in Persia (1720 English), extracts","url":CHA_UW},{"title":"Booth 1902","url":BOOTH}]},
 {"id":"kaempfer","short":"Kaempfer","name":"Engelbert Kaempfer","life":"1651–1716",
  "role":"German physician and secretary to the Swedish embassy of Ludvig Fabritius, then in Dutch East India Company service",
  "side":"Swedish embassy / Dutch East India Company","where":"Isfahan, Persepolis, Bandar Abbas, 1684–88",
  "lat":29.935,"lon":52.891,"waypoints":[ISF("Isfahan, March 1684–November 1685"),P("Persepolis, 2–4 December 1685"),{"lat":27.18,"lon":56.27,"label":"Bandar Abbas, 29 December 1685"},{"lat":52.03,"lon":8.9,"label":"Lemgo, Amoenitates 1712"}],
  "vantage":1,"vantage_label":"scientist with a measuring rod",
  "form":"field notes and drawings; Latin book","language":"Latin and German",
  "authenticity":"His notes and drawings are mostly in the British Library, the British Museum and the Natural History Museum (Sloane collections). The Persepolis section was printed in Amoenitatum exoticarum fasciculi V (Lemgo, 1712).",
  "bio":"Kaempfer gave the ruins three days on his way to the Gulf and made the first scaled plan, with numbered buildings. In print he called the signs characters shaped like little wedges, the description from which 'cuneiform' comes.",
  "sources":[{"title":"Encyclopaedia Iranica, 'Kaempfer, Engelbert'","url":IR_KAE},{"title":"Linda Hall Library, Scientist of the Day: Kaempfer","url":LH_KAE}]},
 {"id":"debruijn","short":"De Bruijn","name":"Cornelis de Bruijn","life":"1652–1726/7",
  "role":"Dutch painter and traveller, aged fifty-two, staying with VOC help",
  "side":"Dutch (VOC network)","where":"A village by the ruins, 8 November 1704–23 January 1705",
  "lat":29.935,"lon":52.891,"waypoints":[{"lat":55.75,"lon":37.62,"label":"Moscow, 1702–03"},ISF("Isfahan, 1703–04"),P("Persepolis, Nov 1704–Jan 1705"),SHIRAZ("Shiraz, February 1705"),{"lat":52.37,"lon":4.9,"label":"Amsterdam, book 1711"}],
  "vantage":0,"vantage_label":"painter living at the ruins for eleven weeks",
  "form":"travel book with drawings (written later)","language":"Dutch",
  "authenticity":"Reizen over Moskovie, door Persie en Indie (Amsterdam, 1711); French 1718; English 'by a Gentleman of Oxford', Travels into Muscovy, Persia, and part of the East-Indies (London, 1737). His name and that of his companion Adriaan de Backer, dated 1704, survive on the monuments.",
  "bio":"De Bruijn was the first European to live among the ruins, for two and a half months, and draw them as a painter. His plates were the best views of Persepolis for a century. He also broke off a piece of inscribed stone and sent it home.",
  "sources":[{"title":"Livius.org, 'Cornelis de Bruijn', part 10 (Persepolis)","url":LIV_BR},{"title":"V&A, Travels into Muscovy, Persia (1737)","url":VAM_BR},{"title":"Encyclopaedia Iranica, 'Persepolis graffiti'","url":IR_GRAF}]},
 {"id":"niebuhr","short":"Niebuhr","name":"Carsten Niebuhr","life":"1733–1815",
  "role":"German-born surveyor, sole survivor of the Danish Arabia expedition, aged thirty-one",
  "side":"Danish royal expedition","where":"Persepolis, 13 March–3 April 1765",
  "lat":29.935,"lon":52.891,"waypoints":[{"lat":19.0,"lon":72.8,"label":"Bombay, 1764"},{"lat":29.0,"lon":50.83,"label":"Bushire"},P("Persepolis, March 1765"),{"lat":55.68,"lon":12.57,"label":"Copenhagen, 1767"}],
  "vantage":1,"vantage_label":"surveyor who made the usable copies",
  "form":"travel account with plates (written later)","language":"German",
  "authenticity":"Reisebeschreibung nach Arabien und andern umliegenden Ländern, vol. 2 (Copenhagen, 1778), with the Persepolis plates; French 1780. English abridgement, Travels through Arabia, 1792. His name, dated 1765, is on the monuments.",
  "bio":"Niebuhr spent three weeks copying with a surveyor's care. He saw that the inscriptions always came in three different scripts together, and his clean copies were what Grotefend worked from in 1802.",
  "sources":[{"title":"Booth 1902","url":BOOTH},{"title":"Library of Congress, 'Etched in Stone' (2024)","url":LOC}]},
 {"id":"grotefend","short":"Grotefend","name":"Georg Friedrich Grotefend","life":"1775–1853",
  "role":"Schoolteacher at the Göttingen gymnasium, aged twenty-seven",
  "side":"German scholarship","where":"Göttingen, 1802",
  "lat":51.54,"lon":9.93,"vantage":4,"vantage_label":"reader in Göttingen who never saw the ruins",
  "form":"academic paper; letters about it","language":"Latin and German",
  "authenticity":"His first paper on the Persepolis inscriptions was presented to the Göttingen Society of Sciences in 1802 (the date usually given is 4 September) and summarised in the Göttingische gelehrte Anzeigen; the full text was printed only in 1893. A letter of O. G. Tychsen to Niebuhr of 13 October 1802 reports it.",
  "bio":"Grotefend had never been east. Working from Niebuhr's copies, he guessed that two short Old Persian inscriptions followed the formula of later Persian royal titles and found in them the names of Darius, Xerxes and Hystaspes. It was the first sound step in reading cuneiform.",
  "sources":[{"title":"Deutsche Nationalbibliothek, Grotefend","url":DNB_GRO},{"title":"Encyclopaedia Iranica, 'Persepolis'","url":IR_PERS}]},
]

E=[]
def e(d,disp,prec,eye,place,head,dig,quote="",conf="verified",src=""):
    E.append({"date_iso":d,"date_display":disp,"precision":prec,"eye":eye,"place":place,"headline":head,"digest":dig,"quote":quote,"confidence":conf,"source_note":src})

e("1476-10","Autumn 881 AH (autumn 1476)","month","davani","Band-e Amir and the ruins, Fars",
  "A prince reviews his army beside Jamshid's throne",
  "Sultan Khalil, son of Uzun Hasan and governor of Fars, held a great review of his troops at the Band-e Amir near the ruins, and Davani wrote it up as the 'Arznama. The court held a session among the columns, and Davani set the place in Persian memory: this was where Jamshid held his Nowruz court and refused to be worshipped as a second sun. He notes that some historians held Jamshid and Solomon to be one person, and gives the name Thousand Columns.",
  conf="approx",src="Leube 2018, on Davani's 'Arznama (eds. 1913, 1956; tr. Minorsky 1939). Season from Leube; exact day not given.")
e("1476-10","881 AH (1476–77)","month","davani","Tachara (Palace of Darius)",
  "A nine-year-old prince carves verses on transience",
  "During the same visit Khalil's son Ali, who signed himself as nine years old, had Arabic verses attributed to the caliph Ali cut in the Tachara, on vanished kings and ruined towns, and Persian lines from Nizami that bring in Solomon. Davani's account names the court official credited with the last verse. The inscriptions are still on the stone, dated 881.",
  conf="approx",src="Leube 2018, inscriptions A and B, both dated 881 AH")
e("1606","c. 1005–1015 AH (c. 1596–1606)","year","qadi-ahmad","Qom / Safavid court",
  "A Safavid biographer copies the verses from the ruins",
  "In his lives of the calligraphers, Qadi Ahmad gave a version of the Persian verses carved in the Tachara in 1476 and said the writing had been done in a fitting manner. For him the ruins were a place where Persian princes and scribes left their hand, a century and a half before any European copied a sign there.",
  conf="approx",src="Qadi Ahmad, Gulistan-i Hunar, as cited by Leube 2018; redaction dates conventional")
e("1602-06","1602 (after leaving Hormuz in May)","month","gouveia","Chelminira, Fars",
  "The friar sees writing nobody can read",
  "Travelling up from Hormuz as envoy to Shah Abbas, Gouveia passed Chelminira, the Forty Columns. He thought the tomb there might be Cyrus's or perhaps an Artaxerxes'. He looked at the carved signs and found them neither Persian, Arabic, Armenian nor Hebrew, and noted that no one could read them; he copied none.",
  conf="approx",src="Booth 1902 (from the Relaçam, 1611); month of the visit not stated")
e("1602-06","1602","month","villagers","Marvdasht plain",
  "Locals call the ruins the Old Town, the first Shiraz",
  "What Gouveia was told on the spot: the people round about called the ruins the Old Town and believed that Shiraz had first stood there before moving to its present place. It is the earliest European record of what the villagers themselves said.",
  conf="approx",src="Gouveia, Relaçam (1611), via Booth 1902")
e("1611","1611","year","gouveia","Lisbon",
  "The Relaçam is printed in Lisbon",
  "Gouveia's account of his missions to Shah Abbas was printed at Lisbon, with its brief passage on the ruins and the unreadable characters. It was the first European book to say outright that the marks were an unknown script.",
  conf="approx",src="Booth 1902 gives Lisbon 1611; the book was written about 1609")
e("1617-10-12","12 October 1617","day","figueroa","Southern Persia",
  "The ambassador finally enters Persia",
  "After three years held at Goa by Portuguese officials, Figueroa reached Persian territory. He wintered at Shiraz, which he took for the Cyropolis of the ancients, and waited for the season to travel north to the shah.",
  src="Encyclopaedia Iranica, 'Figueroa'; wintering from Booth 1902")
e("1618-04-04","4 April 1618","day","figueroa","Shiraz",
  "Leaving Shiraz, Chilminara is next on the list",
  "Figueroa left Shiraz on 4 April with the ruins of Chilminara the first stop on the road to the court. He was a reader of the ancients and keen on antiquities, and came to the site with Diodorus's description in mind.",
  src="Brancaforte, 'The Encounter between Pietro Della Valle and García de Silva y Figueroa'")
e("1618-04-05","Early April 1618","range","figueroa","Chilminara (Persepolis)",
  "The ambassador decides this is Persepolis",
  "At the terrace Figueroa compared what he saw with the classical accounts and concluded that the ruins the Persians called Chilminara were Persepolis. He had a whole line of a staircase inscription copied from a polished panel, had four of the figures drawn, and described the signs as narrow triangles. The copy and drawings are now lost.",
  quote="all three-cornered, but somewhat long, of the form of a Pyramide",
  conf="approx",src="Booth 1902, quoting the 1625 English of the 1619 letter in Purchas; Iranica 'Figueroa'. Days between 4 April and the arrival at court are not fixed.")
e("1618-06-15","15 June 1618","day","figueroa","Qazvin",
  "The Spaniard and the Roman meet at the shah's court",
  "At Qazvin, Figueroa met Pietro della Valle, who had been in Persia since early 1617. The two Catholic travellers, one an ambassador and one a private gentleman, compared notes on Persia; three years later della Valle would make his own visit to the ruins Figueroa had just identified.",
  src="Brancaforte, as above")
e("1619","1619 (dated in Latin 'v. Kal.' of a month)","year","figueroa","Isfahan",
  "A letter home describes the forty columns",
  "From Isfahan Figueroa wrote to the Marqués de Bedmar, Spanish ambassador at Venice, describing Chilminara, its stairs, figures and inscriptions, and naming it Persepolis. The letter was soon printed in Latin at Antwerp (1620) and in English by Purchas (1625), so it was through this letter that Europe first read the identification.",
  quote="",conf="approx",src="Encyclopaedia Iranica, 'Figueroa'; Booth 1902. The day and month of the dating are not recovered here.")
e("1624-07-22","22 July 1624","day","figueroa","At sea",
  "Figueroa dies on the voyage home",
  "The ambassador died at sea on the return from Persia, leaving his notes to be shaped into the Comentarios by his secretary. They stayed in manuscript until 1903, so for nearly three centuries his letter, not his full account, carried his Persepolis.",
  src="Encyclopaedia Iranica, 'Figueroa'")
e("1621-10-01","1 October 1621","day","della-valle","Isfahan",
  "Della Valle leaves Isfahan for the south",
  "After nearly three years in Isfahan, della Valle set out for Shiraz and the Gulf with his wife Sitti Maani and their household, meaning to return home by sea. The road took him past the ruins he had long wanted to see.",
  src="Booth 1902; Encyclopaedia Iranica, 'Della Valle'")
e("1621-10-13","13 October 1621","day","della-valle","Cehil minar (Persepolis)",
  "Two days among the Forty Columns",
  "Della Valle reached Cehil minar, the Forty Columns, and spent the day measuring and sketching. He thought it a temple rather than a palace. He noted that the Persians called the place Astchar, a name he could not explain, while the Jews of the region called it Elymaide.",
  src="Davis, FONTES 66 (2012), from the Viaggi, Persian letters")
e("1621-10-13","13 October 1621","day","villagers","Marvdasht plain",
  "The people still call it Istakhr",
  "To della Valle the local Persians gave the name Astchar, that is Istakhr, the Sasanian and early Islamic city whose ruins lie a few kilometres away. The ancient name of the district had survived in local speech for a thousand years after the city faded.",
  src="Della Valle as summarised by Davis, FONTES 66; identification of Astchar with Istakhr is the usual reading")
e("1621-10-14","14 October 1621","day","della-valle","Naqsh-e Rustam",
  "The cliff tombs called the Pictures of Rustam",
  "The next day he rode to the royal tombs cut in the cliff nearby, which local people called the Pictures of Rustam after the hero of the Persian epic. He did not accept that they were tombs. He judged that he had seen everything in two days.",
  src="Davis, FONTES 66")
e("1621-10-21","21 October 1621","day","della-valle","Shiraz",
  "Five signs copied into a letter",
  "Writing from Shiraz to his friend Schipano in Naples, della Valle described the ruins and copied five of the characters that recurred most often in a wall inscription. From the way the wedges pointed he guessed, and said it was only a guess, that the writing ran from left to right, which proved correct.",
  src="Booth 1902 (letter dated Shiraz, 21 October 1621); Davis, FONTES 66")
e("1658","1658","year","della-valle","Rome",
  "The Persian letters are printed after his death",
  "Della Valle's sons published the Persian letters in 1658, six years after he died. The five signs became the first printed specimen of the Persepolis script; Havers's English translation of 1665 left the Persian letters out.",
  src="Encyclopaedia Iranica, 'Della Valle'")
e("1628-03","Spring 1628 (O.S.)","month","herbert","Chilminar",
  "A young Englishman hears four builders named",
  "Herbert came to the ruins with Cotton's embassy on the way north to the shah. He was told by the country people that the great figure in the reliefs was Jamshid, or Aaron, or Samson, or Solomon, though never Rustam. He preferred his own learned guess, a king Sosarinus of the Median line, and marvelled that the platform had been cut from the living rock.",
  quote="by incredible toyle out of the solid marble rock",
  conf="approx",src="Herbert, Relation (1634), as quoted in Booth 1902. Month of the visit inferred from the embassy's route; not stated in the sources seen.")
e("1628-03","Spring 1628 (O.S.)","month","villagers","Marvdasht plain",
  "Jamshid, Aaron, Samson or Solomon",
  "Herbert's informants gave him a choice of builders and heroes from the Persian, Jewish and Muslim past, and ruled out only Rustam. The names fit the learned tradition Davani set down in 1476, in which Jamshid and Solomon could be one person.",
  conf="approx",src="Herbert 1634 via Booth 1902")
e("1634","1634","year","herbert","London",
  "The first English book on Persia appears",
  "Herbert's Relation was printed in London by Stansby and Bloome. Its pages on Chilminar gave English readers their first long description of the ruins; Herbert used them, as Iranica puts it, to read the signs of fate in fallen greatness.",
  src="EEBO-TCP record; Encyclopaedia Iranica, 'Herbert'")
e("1638","1638","year","herbert","London",
  "The second edition adds the mysterious characters",
  "The enlarged edition of 1638 added a passage on a polished slab near the palace of Darius carrying over a dozen lines of strange characters. Herbert wrote that they were clear to the eye but impossible to make sense of.",
  quote="so mysticall, so odly framed as no Hieroglyphick",
  conf="approx",src="Herbert 1638 edition, as quoted in Booth 1902")
e("1638","1638","year","mandelslo","Persepolis",
  "Nineteen columns, and a name cut in stone",
  "Passing through on his way to India, Mandelslo counted nineteen columns still standing and eleven partly fallen. His name with the year 1638 is the earliest dated European name recorded on the monuments, the start of the visitors' graffiti that later covered the Gate of All Nations.",
  conf="approx",src="Booth 1902; Encyclopaedia Iranica, 'Persepolis graffiti'. Day and month not known.")
e("1638","1638","year","villagers","Marvdasht plain",
  "Iskandar destroyed it",
  "Mandelslo's informants were sure who had ruined the place: Iskandar, as they called Alexander. They also offered Jamshid (in his spelling, Tzemschied Padschach) and Solomon as its builder. Nineteen centuries after the fire of 330 BC, Alexander's burning of the palace was still the local explanation.",
  conf="approx",src="Mandelslo, ed. Olearius, via Booth 1902")
e("1666","1666","year","chardin","Persepolis",
  "The jeweller's first visit",
  "Chardin made the first of three visits to the ruins during his first stay in Persia. He was struck by how fresh the carving still looked, as if the sculptors had only just finished.",
  conf="approx",src="Booth 1902 (visits 1666, 1667, 1674)")
e("1667-04","Spring 1667","month","chardin","Road from Hormuz to Isfahan",
  "Second visit on the road north",
  "Chardin was travelling up from Hormuz to Isfahan in April 1667, the route that passes the terrace, and Booth dates his second visit to that year. The same year an English company agent would spend days copying the inscriptions there.",
  conf="approx",src="Booth 1902 (visit years); Encyclopaedia Iranica, 'Chardin' (on the road from Hormuz in April 1667). Month of the visit inferred.")
e("1667-11","November 1667 (O.S.)","month","flower","Chilmenar",
  "A company agent copies the characters",
  "Flower, who had resolved while a merchant at Aleppo to get a true copy of the Persepolis signs, made careful drawings of several inscriptions. His notes record that one great figure was said to be Alexander's and the other Rustam's, and that another script on the stones was of equal age.",
  quote="as they were taken in November 1667",
  src="Philosophical Transactions 17 (1693), no. 201; Royal Society catalogue")
e("1668-07-16","6 July 1668 (O.S.)","day","flower","Aleppo to London",
  "The copy reaches the Royal Society by way of Aleppo",
  "Benjamin Lannoy, the Levant Company consul at Aleppo, forwarded Flower's copy of the characters to Henry Oldenburg, secretary of the Royal Society. It was put in the Society's repository and nothing was printed for a quarter of a century.",
  conf="approx",src="Royal Society Picture Library, 'Inscriptions from Persepolis' (letter of 6 July 1668; calendar style assumed English Old Style)")
e("1674","1674","year","chardin","Persepolis",
  "Grelot draws, and Chardin hears of a defacing order",
  "On his third visit Chardin brought the draughtsman Guillaume-Joseph Grelot, whose drawings fill the Persepolis plates of the Voyages. Chardin also recorded that a governor at Shiraz had sent men to hack the human figures, more from religious zeal than from any harm done by time, and that the order had not been carried right through.",
  conf="approx",src="Booth 1902; Encyclopaedia Iranica, 'Chardin'. The governor's name and year of the order are not given in the sources seen.")
e("1685-11-20","20 November 1685","day","kaempfer","Isfahan",
  "Kaempfer leaves Isfahan for the Gulf",
  "After twenty months in Isfahan with the Swedish embassy, Kaempfer left to join the Dutch East India Company at Bandar Abbas. He planned to see the ruins of Fars on the way.",
  src="Encyclopaedia Iranica, 'Kaempfer'")
e("1685-12-02","2–4 December 1685","range","kaempfer","Persepolis",
  "Three days with a measuring rod",
  "Kaempfer spent three days at the terrace. He made the first plan of the ruins drawn to scale, with the buildings numbered, drew the monuments and copied a twenty-four-line inscription from the south side. He treated the signs as a script to be studied, not as ornament.",
  src="Encyclopaedia Iranica, 'Kaempfer'; Booth 1902")
e("1685-12-29","29 December 1685","day","kaempfer","Bandar Abbas",
  "Down to the Gulf",
  "Kaempfer reached Bandar Abbas, where he stayed more than two years before sailing for Batavia in June 1688, and later Japan. His Persepolis notes travelled with him and waited a quarter-century for print.",
  src="Encyclopaedia Iranica, 'Kaempfer'")
e("1693-01-11","1 January 1692/3 (O.S.)","day","flower","London",
  "Aston rescues a dead man's papers",
  "Francis Aston sent Flower's copies to Richard Waller for publication, explaining that Flower had died suddenly and his papers had been scattered. The letter was read to the Royal Society on 19 July. The copy appeared in Philosophical Transactions no. 201 as the exact draughts of several unknown characters.",
  quote="dying suddenly after, left his Draughts and Papers dispersed",
  src="Royal Society, Aston to Waller; Philosophical Transactions 17 (1693)")
e("1694-05","May 1694","month","kaempfer","London",
  "A drawing of the palaces in Philosophical Transactions",
  "The Royal Society printed a drawing of the Persepolis palaces sent by Nicolaes Witsen of Amsterdam. Encyclopaedia Iranica says Witsen had it from Fabritius, head of the Swedish embassy Kaempfer served; the Royal Society's catalogue credits Cornelis de Bruijn, who had not yet been to Persia. The two attributions conflict.",
  conf="approx",src="Encyclopaedia Iranica, 'Kaempfer'; Royal Society/Google Arts & Culture record of Phil. Trans. 18, no. 210")
e("1704-11-08","8 November 1704","day","debruijn","Persepolis",
  "The painter moves in among the ruins",
  "De Bruijn arrived with the Dutch company official Adriaan de Backer and lodged nearby for the winter. No earlier visitor had stayed more than a few days; he set out to draw every building and relief from life. Their two names, dated 1704, are still on the stones.",
  src="Livius.org, De Bruijn part 10; Iranica, 'Persepolis graffiti'")
e("1704-11-08","November 1704–January 1705","range","villagers","Marvdasht plain",
  "A guide names Rustam",
  "A local guide told de Bruijn that the great figure in the reliefs was Rustam, the hero of the Shahnameh. Herbert's informants in 1628 had ruled Rustam out; the stories the villagers told changed from visitor to visitor and generation to generation.",
  conf="approx",src="Livius.org, De Bruijn part 10 (unnamed guide)")
e("1705-01-23","23 January 1705","day","debruijn","Persepolis",
  "After eleven weeks, the painter leaves",
  "De Bruijn finished his drawings and left for Shiraz, where he stayed with a VOC official. He had spent two and a half months among the ruins, far longer than any European before him.",
  src="Livius.org, De Bruijn part 10")
e("1705","1704–05","year","debruijn","Persepolis to Amsterdam",
  "A piece of inscribed window sent home",
  "De Bruijn broke away a piece of a stone window frame carrying cuneiform and had it sent through a Dutch company agent to a burgomaster of Amsterdam; the stone was so hard that he got the piece out with difficulty. Encyclopaedia Iranica also credits him with chiselling two inscriptions from Tachara doorways, now in the Bibliothèque nationale, Paris, though it gives the date as 1718, after he had left Persia.",
  conf="approx",src="Booth 1902; Encyclopaedia Iranica, 'Persepolis'")
e("1711","1711","year","debruijn","Amsterdam",
  "Reizen published with the Persepolis plates",
  "De Bruijn's travels came out at Amsterdam with large engraved views of the ruins, the best yet made. The English edition of 1737 advertised the antiquities of the palace the Persians called Chelminar.",
  src="V&A record of the 1737 edition; Harvard Eurasia record")
e("1711","1711","year","chardin","Amsterdam",
  "The full Voyages print Grelot's Persepolis",
  "The complete Voyages appeared at Amsterdam with Grelot's plates; more than a quarter of them showed Isfahan and Persepolis. Chardin died in London in January 1713.",
  src="Encyclopaedia Iranica, 'Chardin'")
e("1712","1712","year","kaempfer","Lemgo",
  "Characters shaped like little wedges",
  "Kaempfer's Amoenitates exoticae printed his Persepolis plan and inscription copy. He described the signs as foreign characters with the form of small wedges, and was the first to treat them as a language to be read; the name 'cuneiform' grows from his phrase.",
  src="Encyclopaedia Iranica, 'Kaempfer' (Amoenitates p. 331, 333)")
e("1765-03-13","13 March 1765","day","niebuhr","Persepolis",
  "The surveyor arrives with his instruments",
  "Niebuhr, last survivor of the Danish expedition, reached Persepolis and began three weeks of measuring and copying. On the stones he found de Bruijn's name in red crayon from sixty years before; his own, dated 1765, joined it.",
  src="Booth 1902; Encyclopaedia Iranica, 'Persepolis graffiti'")
e("1765-03","March 1765","month","niebuhr","Persepolis",
  "Three scripts, always together",
  "Copying the long terrace inscription and the great texts on the south wall, Niebuhr saw that the inscriptions were written in three different alphabets that always recurred side by side. He set out the signs of the simplest script, which made it possible to compare them.",
  src="Booth 1902")
e("1765-04-03","3 April 1765","day","niebuhr","Persepolis",
  "Copies checked, the surveyor leaves",
  "Niebuhr left on 3 April after going back to check his sketches against the stones. His copies were cleaner and fuller than any before.",
  src="Booth 1902")
e("1778","1778","year","niebuhr","Copenhagen",
  "The Persepolis plates are published",
  "The second volume of Niebuhr's Reisebeschreibung printed his plans and copies of the Persepolis inscriptions. A French translation followed in 1780.",
  src="Booth 1902; Library of Congress blog")
e("1802-09-04","4 September 1802","day","grotefend","Göttingen",
  "A schoolteacher reads the names of kings",
  "Working from Niebuhr's copies, Grotefend presented to the Göttingen Society of Sciences a reading of two short inscriptions in the simplest of the three scripts. Assuming they followed the formula of later Persian royal titles, he found Darius, his son Xerxes and Darius's father Hystaspes, and fixed the values of about a dozen signs.",
  conf="approx",src="Date as usually cited; DNB Grotefend page (13 signs); Iranica, 'Persepolis'")
e("1802-10-13","13 October 1802","day","grotefend","Göttingen",
  "News reaches the man who made the copies",
  "Oluf Gerhard Tychsen wrote to Niebuhr that Grotefend had laid before the Göttingen society a first sample of his decipherment. Niebuhr, then living in Holstein, learned that the inscriptions he had copied thirty-seven years earlier had begun to speak.",
  src="Deutsche Nationalbibliothek, Grotefend page")

claims=[
 {"date_iso":"1476-10","date_display":"881 AH (1476)","eye":"davani","claim":"Aq Qoyunlu court holds session in the ruins; prince Ali has verses carved in the Tachara","form":"chronicle","evidence":"Davani's 'Arznama; dated inscriptions A and B (Leube 2018)","confidence":"approx"},
 {"date_iso":"1606","date_display":"c. 1596–1606","eye":"qadi-ahmad","claim":"Safavid biographer records the Persian verses of the Tachara","form":"other","evidence":"Gulistan-i Hunar, via Leube 2018","confidence":"approx"},
 {"date_iso":"1602-06","date_display":"1602","eye":"gouveia","claim":"Carved signs at Chelminira recognised as writing nobody can read; none copied","form":"memoir","evidence":"Relaçam (Lisbon, 1611), via Booth 1902","confidence":"approx"},
 {"date_iso":"1618-04-05","date_display":"Early April 1618","eye":"figueroa","claim":"Chilminara identified as Persepolis; a full line of inscription copied (now lost)","form":"letter","evidence":"Letter from Isfahan, 1619 (Latin 1620, English in Purchas 1625)","confidence":"approx"},
 {"date_iso":"1621-10-13","date_display":"13 October 1621","eye":"villagers","claim":"Local Persians give della Valle the name Astchar (Istakhr)","form":"letter","evidence":"Della Valle's Persian letters (1658), via Davis 2012","confidence":"verified"},
 {"date_iso":"1621-10-21","date_display":"21 October 1621","eye":"della-valle","claim":"Five cuneiform signs copied; left-to-right direction inferred","form":"letter","evidence":"Letter from Shiraz, 21 October 1621, printed 1658","confidence":"verified"},
 {"date_iso":"1638","date_display":"1638","eye":"mandelslo","claim":"Earliest dated European name cut on the monuments","form":"other","evidence":"Graffito recorded in Iranica 'Persepolis graffiti'","confidence":"verified"},
 {"date_iso":"1638","date_display":"1638","eye":"villagers","claim":"Local informants say Iskandar (Alexander) destroyed the city","form":"journal","evidence":"Mandelslo, ed. Olearius (1647), via Booth 1902","confidence":"approx"},
 {"date_iso":"1667-11","date_display":"November 1667","eye":"flower","claim":"Several inscriptions copied; first Persepolis cuneiform later printed (1693)","form":"drawing","evidence":"Philosophical Transactions 17, no. 201 (1693)","confidence":"verified"},
 {"date_iso":"1674","date_display":"1674 (reported)","eye":"chardin","claim":"A Shiraz governor's order to deface the human figures, only partly carried out","form":"memoir","evidence":"Chardin, Voyages (1711), via Booth 1902","confidence":"approx"},
 {"date_iso":"1685-12-02","date_display":"2–4 December 1685","eye":"kaempfer","claim":"First scaled plan of the ruins; 24-line inscription copied","form":"drawing","evidence":"Amoenitates exoticae (1712); Iranica 'Kaempfer'","confidence":"verified"},
 {"date_iso":"1704-11-08","date_display":"8 November 1704","eye":"debruijn","claim":"Painter lodges by the ruins for eleven weeks and draws them","form":"drawing","evidence":"Reizen (1711); Livius.org","confidence":"verified"},
 {"date_iso":"1705","date_display":"1704–05","eye":"debruijn","claim":"Inscribed window fragment broken off and sent to a burgomaster of Amsterdam, no permit recorded","form":"memoir","evidence":"Booth 1902; Iranica 'Persepolis' (Tachara inscriptions now in the BnF)","confidence":"approx"},
 {"date_iso":"1765-03-13","date_display":"13 March–3 April 1765","eye":"niebuhr","claim":"Inscriptions copied in full; three scripts always recur together","form":"report","evidence":"Reisebeschreibung vol. 2 (1778)","confidence":"verified"},
 {"date_iso":"1802-09-04","date_display":"4 September 1802","eye":"grotefend","claim":"Names of Darius, Xerxes and Hystaspes read in Old Persian cuneiform","form":"report","evidence":"Paper to the Göttingen Society; Tychsen to Niebuhr, 13 Oct 1802","confidence":"approx"},
]

conv=[
 {"date":"1476-10","label":"881 AH: the throne of Jamshid","eyes":["davani","qadi-ahmad","villagers"],"note":"Before any European copied a sign, Persian princes wrote on the walls and Persian scholars explained the place: Jamshid's throne, perhaps Solomon's. A Safavid biographer copied their verses; the villagers' names for the place echo the same tradition through the next three centuries."},
 {"date":"1618-06-15","label":"Qazvin: the two Catholic travellers meet","eyes":["figueroa","della-valle"],"note":"Two months after naming Persepolis, Figueroa met della Valle at the shah's court. One came with Diodorus and a mission; the other with time and curiosity, and three years later he copied what Figueroa had only described."},
 {"date":"1621-10-13","label":"Cehil minar, Astchar, Elymaide","eyes":["della-valle","villagers","figueroa"],"note":"Three names for one place in a single letter: the Persian Forty Columns, the villagers' Istakhr, the Jews' Elymaide. Figueroa's Persepolis was the fourth, and only the European one stuck in Europe."},
 {"date":"1638","label":"Who built it, who destroyed it","eyes":["herbert","mandelslo","villagers"],"note":"Within ten years English and German visitors were offered Jamshid, Solomon, Aaron and Samson as builders, and Iskandar as destroyer. Herbert rejected them for a learned guess; Mandelslo simply wrote them down."},
 {"date":"1667-11","label":"The script copied, three ways","eyes":["flower","chardin"],"note":"In the same year that Flower drew whole inscriptions, Chardin paid his second visit and looked at the sculpture rather than the script. Della Valle's five signs had been in print for nine years; Flower's copies would wait twenty-six."},
 {"date":"1704-11-08","label":"A winter among the ruins","eyes":["debruijn","villagers","mandelslo"],"note":"De Bruijn and de Backer added their names beside the earliest European graffito, Mandelslo's of 1638, and lived beside the villagers whose guide gave the reliefs to Rustam."},
 {"date":"1765-03-13","label":"Niebuhr finds de Bruijn's name","eyes":["niebuhr","debruijn"],"note":"Sixty years on, the surveyor found the painter's red-crayon name on the stones. Niebuhr wanted exact copies, de Bruijn faithful pictures; it was the surveyor's copies that could be read."},
 {"date":"1802-10-13","label":"Göttingen writes to the copyist","eyes":["grotefend","niebuhr"],"note":"A schoolteacher who never left Germany read names in copies made by a surveyor who had stood at the stones. The letter telling Niebuhr closes the circle that Figueroa's line of copied signs began."},
]

ties=[
 {"a":"figueroa","b":"della-valle","kind":"met","note":"They met at Qazvin on 15 June 1618 at the court of Shah Abbas."},
 {"a":"davani","b":"qadi-ahmad","kind":"read each other","note":"Qadi Ahmad copied the verses whose carving Davani's account describes."},
 {"a":"herbert","b":"villagers","kind":"mentioned","note":"Herbert recorded the country people's candidates for the builder, Jamshid, Aaron, Samson and Solomon."},
 {"a":"della-valle","b":"villagers","kind":"mentioned","note":"Della Valle recorded that local Persians called the place Astchar."},
 {"a":"mandelslo","b":"villagers","kind":"mentioned","note":"His informants told him Iskandar had destroyed the city."},
 {"a":"chardin","b":"herbert","kind":"read each other","note":"Chardin cited Herbert's earlier description of Persepolis (Iranica)."},
 {"a":"flower","b":"chardin","kind":"same street","note":"Both were in Persia in 1667, the year Flower copied the inscriptions and Chardin paid one of his visits."},
 {"a":"kaempfer","b":"debruijn","kind":"mentioned","note":"The 1694 Philosophical Transactions drawing is credited by Iranica to Fabritius's embassy, Kaempfer's employer, and by the Royal Society to de Bruijn."},
 {"a":"debruijn","b":"niebuhr","kind":"mentioned","note":"Niebuhr found de Bruijn's name in red crayon on the monuments in 1765."},
 {"a":"niebuhr","b":"grotefend","kind":"influenced","note":"Grotefend's 1802 decipherment was made from Niebuhr's copies."},
 {"a":"debruijn","b":"villagers","kind":"met","note":"An unnamed local guide gave de Bruijn the Rustam identification."},
 {"a":"chardin","b":"villagers","kind":"opposite sides","note":"Chardin reported a governor's order to deface the figures, which fell on the villages around the site to carry out and was left unfinished."},
]

threads=[
 {"to":"v2:babylon-331","note":"Alexander burned the palace at Persepolis in the spring of 330 BC. Nineteen centuries later Mandelslo's informants in Fars still said that Iskandar had destroyed the city."},
 {"to":"palmyra-1691","note":"The same Aleppo network served both ruins: Benjamin Lannoy, the Levant Company consul there, forwarded Flower's Persepolis copies to the Royal Society in 1668, and Cornelis de Bruijn, who drew Palmyra from others' images, lived among the ruins of Persepolis in 1704–05."},
 {"to":"nineveh-1845","note":"Grotefend's reading of Old Persian from Niebuhr's Persepolis copies was carried forward by Rawlinson at Bisotun; the trilingual royal inscriptions then gave the key to Babylonian and Assyrian cuneiform, the script of the tablets dug from Nineveh."},
 {"to":"rosetta-1822","note":"Grotefend's first reading of Persian kings' names in 1802 came in the same year that Silvestre de Sacy and Åkerblad began reading royal names in the demotic of the Rosetta Stone. Both decipherments started from the names of kings."},
]

images=[
 {"url":RS_FLOWER,"title":"Stephen Flower's copy of inscriptions from Persepolis","caption":"Characters copied at the ruins in November 1667 by the East India Company agent, sent from Aleppo in 1668 and printed in Philosophical Transactions in 1693: the first published Persepolis cuneiform.","date":"1667 (printed 1693)","credit":"Royal Society, London"},
 {"url":GAC_1694,"title":"Ruins of Persepolis, Philosophical Transactions no. 210","caption":"Drawing of the palaces sent by Nicolaes Witsen to Martin Lister and printed in May 1694. The Royal Society credits it to Cornelis de Bruijn, who had not then been to Persia; Encyclopaedia Iranica traces it to the Swedish envoy Fabritius.","date":"1694","credit":"Royal Society, via Google Arts & Culture"},
 {"url":RS_ASTON,"title":"Francis Aston to Richard Waller, 1 January 1692/3","caption":"The covering letter with which Aston sent the dead agent's Persepolis copies for publication; read to the Royal Society on 19 July 1693.","date":"1693","credit":"Royal Society Archive"},
 {"url":VAM_BR,"title":"De Bruyn, Travels into Muscovy, Persia (1737)","caption":"The English edition of de Bruijn's travels, advertising the antiquities of the palace the Persians called Chelminar, with his engraved views drawn on site in 1704–05.","date":"1737","credit":"Victoria and Albert Museum, National Art Library"},
 {"url":WELL_BR,"title":"De Bruyn's Travels, 1759 reissue","caption":"A public-domain digitised copy whose plates come from the 1737 edition, including the Persepolis views.","date":"1759","credit":"Wellcome Collection"},
 {"url":LOC,"title":"Niebuhr's Travels (1792) and the decipherment","caption":"Library of Congress feature showing Niebuhr's book and the later Bisotun work that built on the Persepolis copies.","date":"1792 (feature 2024)","credit":"Library of Congress"},
]

further=[
 {"title":"A. J. Booth, The Discovery and Decipherment of the Trilingual Cuneiform Inscriptions (1902), Project Gutenberg","url":BOOTH},
 {"title":"G. Leube, 'Aqquyunlu Turkmen Rulers Facing the Ruins of Takht-i Jamshid', Der Islam 95 (2018)","url":LEUBE},
 {"title":"Encyclopaedia Iranica, 'Persepolis'","url":IR_PERS},
 {"title":"Encyclopaedia Iranica, 'Persepolis graffiti: foreign visitors'","url":IR_GRAF},
 {"title":"Encyclopaedia Iranica, 'Kaempfer, Engelbert'","url":IR_KAE},
 {"title":"Livius.org, Cornelis de Bruijn at Persepolis","url":LIV_BR},
 {"title":"M. Daly Davis, Pietro Della Valle's Viaggi, FONTES 66 (2012)","url":FONTES66},
 {"title":"E. Brancaforte, 'The Encounter between Pietro Della Valle and García de Silva y Figueroa at the Safavid Court'","url":BRANC},
]

intro=[
 "The Persians called it Takht-e Jamshid, the throne of Jamshid, or Chehel Minar, the Forty Columns, after the pillars still standing on the great terrace below the mountain north of Shiraz. To the learned it was the court where the legendary king Jamshid kept the first Nowruz, and some held that Jamshid and Solomon were the same man. To the villagers of the Marvdasht plain it was the Old Town, or Istakhr, or the place Iskandar burned. When Europeans began to come in the early seventeenth century, none of them knew what it was until a Spanish ambassador, Don García de Silva y Figueroa, read Diodorus beside the ruins in April 1618 and decided that this was Persepolis.",
 "The chapter follows the visitors from Antonio de Gouveia in 1602 to Carsten Niebuhr in 1765, and ends in Göttingen in 1802, where a schoolteacher who had never been east read the names of Darius and Xerxes in Niebuhr's copies. Its turning point is October 1621, when Pietro della Valle copied five of the wedge-shaped signs into a letter from Shiraz and guessed, correctly, that they ran from left to right. In between, an English company agent, a French jeweller, a German physician and a Dutch painter each measured, drew or copied a little more, and each left the site a little changed.",
 "The record is mostly not diaries. Figueroa, della Valle and the agent Stephen Flower are known through dated letters; Gouveia, Herbert, Chardin, de Bruijn and Niebuhr through travel books written after their return, with dates of uneven precision. The European visitors' own names, cut or chalked on the doorways from 1638 on, are dated records too.",
 "The Persian side is set in a prelude. In 1476 the court of the Aq Qoyunlu prince Khalil held a session among the ruins and a nine-year-old prince had verses on the passing of kings carved in the palace of Darius; the philosopher Davani wrote up the day. A Safavid biographer, Qadi Ahmad, later copied those verses. Beyond that, what the people of the plain believed survives only through the travellers who asked them, and is marked as such. No Safavid official's own account of the ruins has been found for this chapter; a governor's order to deface the figures is known only from Chardin.",
 "Objects left too. Cornelis de Bruijn broke away an inscribed window fragment and sent it to Amsterdam; inscriptions from the palace doorways later reached Paris. No permit is recorded for any of it. Those dated facts are set out in the find ledger with the copies, drawings and identifications that turned a Persian legend into a European archaeological site."
]

ch={"id":"persepolis-1621","title":"The Forty Columns: Persepolis Seen by Persians and European Travellers","short_title":"The Forty Columns",
 "subtitle":"Takht-e Jamshid from Figueroa's identification and della Valle's copied signs to Niebuhr and Grotefend, 1602–1802 (prelude 1476)",
 "span":"1602–1802","intro":intro,
 "calendar_note":"Hijri dates (the inscriptions of 881 AH, which ran from late April 1476 to mid-April 1477) are converted to the Julian calendar, as is usual before 1582. Spanish, Portuguese, Italian, French and Dutch visitors used the Gregorian calendar, which date_iso follows directly. English writers (Herbert, Flower, Aston) used the Julian calendar, ten days behind in the seventeenth century, with the year beginning on 25 March; their dates are shown as written and marked O.S., and date_iso is converted, so 1 January 1692/3 (O.S.) is 11 January 1693. Mandelslo's Holstein also kept the Julian calendar, but only his year is known. Many visits are known only to the month or year, and are marked so.",
 "eyes":eyes,"entries":E,"claims":claims,"convergences":conv,"ties":ties,"threads_out":threads,"images":images,"further":further,
 "vantage_key":"0 = principal actors at the ruins (the court session of 1476, the ambassador who named it, the painter who lived there); 1 = visitors and villagers at the site; 3 = Persian writers at a distance; 4 = scholars in Europe reading the copies."}

ch["entries"].sort(key=lambda x:x["date_iso"])
json.dump(ch,open(OUT,"w"),ensure_ascii=False,indent=1)
ids={x["id"] for x in eyes}
assert all(x["eye"] in ids for x in E+claims)
assert all(i in ids for c in conv for i in c["eyes"])
assert all(t["a"] in ids and t["b"] in ids for t in ties)
assert all(len(x["short"])<=16 for x in eyes)
for x in E:
    if x["quote"]: assert len(x["quote"].split())<=12, x["quote"]
print(len(eyes),len(E),len(claims),len(conv),len(ties),len(threads),len(images),len(further))
