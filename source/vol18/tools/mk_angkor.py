import json
OUT="/tmp/claude-0/-home-claude/fa284f55-6839-573e-8ba4-d29a7355a349/scratchpad/vol18/ch-angkor-1586.json"
KIM="https://courtauld.ac.uk/wp-content/uploads/2022/06/JinahKimAngkorWat.pdf"
HELLO="https://helloangkor.com/attractions/angkor-wat-inscriptions/"
ISH="https://cdn.angkordatabase.asia/libs/docs/publications/the-worlds-oldest-plan-of-angkor/03_Yoshiaki-Ishizawa.pdf"
ISHP="https://angkordatabase.asia/publications/the-worlds-oldest-plan-of-angkor"
UKON="https://www.wikiwand.com/en/articles/Ukondayu_Kazufusa"
COUTO="https://cdn.angkordatabase.asia/libs/docs/publications/diogo-do-couto-adb-reference-document/ADB-RefDoc1-DoCouto-Camboxa.pdf"
MAD="https://en.wikipedia.org/wiki/Ant%C3%B3nio_da_Madalena"
NATGEO="https://www.nationalgeographic.com/history/history-magazine/article/discoveries-angkor-wat-temples-cambodia"
QUIR="https://angkordatabase.asia/authors/gabriel-quiroga-de-san-antonio"
CORN="https://ecommons.cornell.edu/server/api/core/bitstreams/0b31843c-1ee3-49c5-90a9-863dce363515/content"
MOU1="https://gutenberg.org/cache/epub/46559/pg46559-images.html"
MOU1T="https://www-test.gutenberg.org/files/46559/old/46559-0.txt"
MOU2="https://gutenberg.org/cache/epub/46560/pg46560-images.html"
MOU2T="https://gutenberg.org/files/46560/old/46560.txt"
BOU1="https://www.cambodgemag.com/en/post/history-the-abbé-bouillevaux-the-man-who-saw-angkor-before-mouhot"
BOU2="https://angkordatabase.asia/publications/ma-visite-aux-ruines-cambodgiennes-en-1850-my-visit-to-the-ruins-of-cambodia-in-1850"
BOU3="https://angkordatabase.asia/books/voyages-dans-lindo-chine-1848-1856"
GSELL="https://cdn.angkordatabase.asia/libs/docs/Emile_Gsell_1838_79_and_Early_Photograph.pdf"
MET1="https://www.metmuseum.org/zh/art/collection/search/286880"
MET2="https://www.metmuseum.org/art/collection/search/283168"
THOM="https://angkordatabase.asia/books/the-straits-of-malacca"
THOMA="https://angkordatabase.asia/books/the-antiquities-of-cambodia"
WEL1="https://wellcomecollection.org/works/s9q53cyj"
WEL2="https://wellcomecollection.org/works/vbgryynm"
DELA="https://angkordatabase.asia/authors/louis-delaporte"
EURO="https://www.euronews.com/2018/05/07/angkor-s-modern-history-with-france-reveals-the-politics-of-art"
BRIGGS="https://cdn.angkordatabase.asia/libs/docs/Briggs-TreatyMarch23-1946.pdf"
TREATY="https://en.wikipedia.org/wiki/Franco-Siamese_Treaty_of_1907"
COMM="https://cambodianess.com/article/whos-who-jean-commaille-the-first-conservator-of-angkor"
WALKER="https://www.yosothor.org/uploads/images/Udaya/Udaya_pdf/Udaya-Yosothor/No-15-2020/ARTICLES/02-03_Trent_Walker_Udaya15_2021.pdf"
GRANDE="https://en.wikipedia.org/wiki/Grande_Inscription_d%27Angkor"
ZHOU="https://en.wikipedia.org/wiki/Zhou_Daguan"
CUST="https://en.wikipedia.org/wiki/The_Customs_of_Cambodia"

AW=(13.4125,103.867)
def W(lat,lon,label): return {"lat":lat,"lon":lon,"label":label}
AWp=lambda l="Angkor Wat": W(13.4125,103.867,l)

eyes=[
 {"id":"zhou","short":"Zhou Daguan","name":"Zhou Daguan","life":"c. 1270–after 1346",
  "role":"Member of the Yuan embassy sent by Temür Khan (Emperor Chengzong) to Cambodia; about 26 years old",
  "side":"Yuan China","where":"In the Khmer capital Yasodharapura (Angkor Thom) for about eleven months, 1296–97",
  "lat":13.4412,"lon":103.859,
  "waypoints":[W(29.87,121.54,"Mingzhou (Ningbo), departure 20 Feb 1296"),W(13.4412,103.859,"Yasodharapura, Aug 1296 – Jul 1297"),W(29.87,121.54,"Return to China, 1297")],
  "vantage":1,"vantage_label":"foreign envoy living in the still-living capital (prologue)",
  "form":"descriptive record written after his return","language":"Classical Chinese",
  "authenticity":"Zhenla fengtu ji (A Record of Cambodia: the Land and its People) survives only in Ming and later anthologies, probably abridged. French translations by Abel-Rémusat (1819) and Paul Pelliot (1902, revised 1951); English by J. Gilman d'Arcy Paul from Pelliot's French (Bangkok, 1967) and by Peter Harris directly from the Chinese (2007). All are later than 1928 or not in English, so the chapter gives digests only. It is a written-up account, not a day-by-day diary.",
  "bio":"Zhou is the only eyewitness who described Angkor while it was the working capital of a great kingdom. He is the chapter's background: the city every later visitor walked into had been lived in, governed and worshipped in, and his record shows what had changed and what had not.",
  "sources":[{"title":"Zhou Daguan (Wikipedia, with dates of the embassy)","url":ZHOU},{"title":"The Customs of Cambodia (Wikipedia, on the text and translations)","url":CUST}]},
 {"id":"court","short":"Khmer court","name":"The Khmer royal court at Angkor Wat: King Ang Chan I, King Satha (Sotha) and the queen mother Mahakalyanavati","life":"Ang Chan r. c. 1516–1566; Satha r. 1576–c. 1594",
  "role":"Kings of Cambodia ruling from Lovek, and their artisans and family, who returned to Angkor Wat to finish, restore and rededicate it",
  "side":"Khmer kingdom (post-Angkorian, Lovek period)","where":"Angkor Wat: the north and east galleries and the upper (Bakan) level",
  "lat":AW[0],"lon":AW[1],"waypoints":[W(12.0,104.75,"Lovek, the royal capital"),AWp("Angkor Wat galleries and Bakan")],
  "vantage":0,"vantage_label":"the kings who restored the temple",
  "form":"dated stone inscriptions","language":"Middle Khmer",
  "authenticity":"The 1546 and 1564 inscriptions beside the late bas-reliefs were published by George Coedès (Journal Asiatique, 1962); IMA 2 and IMA 3 (1577, 1579) by Saveros Lewitz (Pou), BEFEO 57 (1970). Dates and readings here follow Jinah Kim's 2010 study, which quotes those editions.",
  "bio":"Two generations of Khmer kings treated Angkor Wat as theirs to finish and renew. Ang Chan had sculptors carve the two panels that the temple's builder left blank; his grandson Satha rebuilt walls, regilded the summit and consecrated relics, and his mother recorded it in stone. Their inscriptions are the plainest answer to the idea of a temple lost in the forest.",
  "sources":[{"title":"Jinah Kim, 'Unfinished Business: Buddhist Reuse of Angkor Wat', Artibus Asiae 70 (2010), via the Courtauld","url":KIM},{"title":"Angkor Wat inscriptions (overview of K and IMA numbers)","url":HELLO}]},
 {"id":"couto","short":"Couto/Madalena","name":"Diogo do Couto, reporting Fr António da Madalena","life":"Couto 1542–1616; Madalena d. 1589",
  "role":"Couto: royal chronicler and keeper of the archive in Portuguese Goa. Madalena: Capuchin friar who had worked in Cambodia and reached Angkor about 1586",
  "side":"Portuguese Estado da Índia; Franciscan (Capuchin) mission","where":"Couto in Goa; Madalena at Angkor",
  "lat":15.50,"lon":73.83,"waypoints":[W(12.0,104.75,"Cambodia, Madalena's mission (from 1583)"),W(13.4412,103.859,"Angkor, c. 1586"),W(15.50,73.83,"Goa, where Couto wrote")],
  "vantage":3,"vantage_label":"chronicler in Goa writing down a friar's eyewitness report",
  "form":"chronicle chapter (unpublished draft) based on an eyewitness's oral report","language":"Portuguese",
  "authenticity":"Couto meant the chapter for his Décadas da Ásia but it was left out; it survives in a secretary's transcription, Torre do Tombo Cod. 537, found by C. R. Boxer in 1947 and first printed with B.-P. Groslier's French translation in Angkor et le Cambodge au XVIe siècle (1958); English by Michael Smithies (2006). Couto never went to Angkor. The friar's own words survive only through Couto.",
  "bio":"Madalena is the first European known to have stood in Angkor, and Couto turned his account into the first European description of the city and of the temple he called Angar. Their text carries a Khmer story too: that a king, hunting elephants about 1550, found the overgrown city and moved his court there. The story sits uneasily beside the kings' own inscriptions, which show Angkor Wat being worked on in the 1540s.",
  "sources":[{"title":"'Of the great and marvellous city discovered in the forests of Camboja', Couto text (Angkor Database reference document)","url":COUTO},{"title":"António da Madalena (Wikipedia)","url":MAD}]},
 {"id":"quiroga","short":"Quiroga","name":"Fray Gabriel Quiroga de San Antonio","life":"c. 1565–1608",
  "role":"Dominican friar sent to Manila in 1594; stopped in Cambodia on his way home in 1598 and lobbied in Spain for further expeditions",
  "side":"Spanish Philippines; Dominican order","where":"Cambodia (1598); Valladolid, where his book was printed",
  "lat":41.65,"lon":-4.72,"waypoints":[W(14.59,120.98,"Manila, from 1594"),W(12.0,104.75,"Cambodia, 1598"),W(41.65,-4.72,"Valladolid, 1604")],
  "vantage":3,"vantage_label":"friar in Cambodia, writing from reports",
  "form":"printed relation (account of events)","language":"Spanish",
  "authenticity":"Breve y verdadera relación de los successos del Reyno de Camboxa (Valladolid, 1604); modern edition 1998. He did not claim to have seen Angkor himself; what he says of it came from the Iberian adventurers and missionaries in Cambodia. Content here is known through secondary summaries.",
  "bio":"Quiroga wrote to win support in Spain for intervention in Cambodia, where Castilian and Portuguese adventurers had served the Khmer court in the 1590s. His relation, with Marcelo de Ribadeneyra's history of 1601, carried word of a great ruined city into print in Europe, along with guesses that foreigners, from Alexander's Greeks to the Jews, had built it.",
  "sources":[{"title":"Gabriel Quiroga de San Antonio (Angkor Database)","url":QUIR},{"title":"National Geographic History, 'Discoveries of Angkor Wat'","url":NATGEO}]},
 {"id":"morimoto","short":"Morimoto","name":"Morimoto Ukondayū Kazufusa","life":"?–1674",
  "role":"Japanese samurai-trader in Cambodia; son of Morimoto Kazuhisa (Gidayū), a senior vassal of Katō Kiyomasa",
  "side":"Japanese community in Cambodia (Ponhea Lu), early Edo period","where":"The cruciform cloister (Preah Pean) of Angkor Wat",
  "lat":AW[0],"lon":AW[1],"waypoints":[W(11.80,104.80,"Ponhea Lu, Japanese quarter on the Tonle Sap"),AWp("Angkor Wat, cruciform cloister, 1632"),W(35.01,135.77,"Kyoto, where he died in 1674")],
  "vantage":0,"vantage_label":"foreign Buddhist pilgrim who wrote on the temple's pillar",
  "form":"ink inscription on a pillar (dated votive text)","language":"Japanese",
  "authenticity":"The ink inscription, three or four lines on a pillar of the cruciform cloister, survives, though partly effaced. Reading and date follow Yoshiaki Ishizawa. The Jetavana plan, kept in the Shōkōkan Museum, Mito, is a later copy (probably 1715) of a plan the colophon attributes to the Nagasaki interpreter Shimano Kenryō; Ishizawa suggests the name may be an alias and Morimoto the likely mapmaker, which remains a hypothesis.",
  "bio":"Morimoto came to Angkor Wat believing, like other Japanese of his day, that it was Jetavana, the garden monastery where the Buddha taught in India. He brought four Buddha images and wrote his prayer for his father and his dead mother on a pillar, among the Khmer inscriptions of the same decade. He is the clearest witness that Angkor Wat drew pilgrims from far beyond Cambodia.",
  "sources":[{"title":"Y. Ishizawa, 'The World's Oldest Plan of Angkor' (PDF)","url":ISH},{"title":"The World's Oldest Plan of Angkor (Angkor Database publication page)","url":ISHP},{"title":"Ukondayu Kazufusa (Wikiwand)","url":UKON}]},
 {"id":"donors","short":"Khmer donors","name":"Monks and lay donors of Angkor Wat (the Middle Khmer inscriptions, IMA)","life":"inscriptions dated 1566–1747",
  "role":"Senior monks, officials, laymen and laywomen, among them cau Odaiysmat and nāṅ Māh (1628), the senior monk Braḥ Paravidū (1684) and the laywoman nāṅ Paen (1687)",
  "side":"Khmer Theravada Buddhists","where":"The cruciform cloister (Preah Pean), the Bakan and the galleries of Angkor Wat",
  "lat":AW[0],"lon":AW[1],"vantage":0,"vantage_label":"worshippers who kept the temple in use",
  "form":"dated stone inscriptions recording merit-making","language":"Middle Khmer, with Pali",
  "authenticity":"About forty post-Angkorian inscriptions are counted at Angkor Wat (Aymonier 1899–1904; Lewitz/Pou in BEFEO 1970s; Pou, Nouvelles inscriptions du Cambodge). Dates and contents here follow Trent Walker's 2021 study and Jinah Kim's 2010 study. Each is the donor's own record in stone.",
  "bio":"These are the people who never lost Angkor Wat. For two centuries they came to sponsor Buddha images, free slaves, copy palm-leaf manuscripts, invite monks to preach and record their merit on the walls. Their inscriptions are the backbone of the chapter's timeline between the Portuguese friar and the French naturalist.",
  "sources":[{"title":"Trent Walker, Middle Khmer inscriptions and liturgy, Udaya 15 (2021)","url":WALKER},{"title":"Jinah Kim 2010 (Courtauld PDF)","url":KIM}]},
 {"id":"jayanand","short":"Jayanand","name":"Oknha Jaiya Nan (Jayanand) of Chey Non","life":"fl. c. 1700",
  "role":"High-ranking Khmer court dignitary who had lost both sons in battle and then his wife",
  "side":"Khmer court","where":"The east side of Angkor Wat, facing the laterite stupa he built",
  "lat":AW[0],"lon":AW[1],"vantage":0,"vantage_label":"bereaved courtier making merit at the temple",
  "form":"dated verse inscription (IMA 38, K. 301)","language":"Middle Khmer verse",
  "authenticity":"The 'Grande Inscription d'Angkor', 53 lines and 152 verses with a colophon, carved on the east wall between the bas-relief galleries. First translated in print by Adolf Bastian (1867), by Étienne Aymonier in French (1900), into modern Khmer by Chhim Krasem (1938). Sources date it 1701 or 1702; whether the dignitary composed it or had a court poet do so is not known.",
  "bio":"Jayanand returned to Angkor Wat after his family's deaths, restored broken Buddha images and raised a stupa for his wife and sons, and set his life and prayers on the wall in three verse metres. His poem is the longest voice of a Khmer visitor between the 16th century and the French period, and it was the first Middle Khmer text that a European scholar translated.",
  "sources":[{"title":"Grande Inscription d'Angkor (Wikipedia)","url":GRANDE},{"title":"Walker 2021","url":WALKER}]},
 {"id":"chevreul","short":"Chevreul","name":"Chevreul (Louis Chevreuil), missionary of the Missions Étrangères de Paris","life":"1627–1693",
  "role":"French Catholic missionary working in Cambodia in the 1660s",
  "side":"French Catholic mission (MEP)","where":"Cambodia, near the royal capital",
  "lat":11.56,"lon":104.92,"vantage":2,"vantage_label":"missionary in Cambodia hearing of pilgrims",
  "form":"dated letter","language":"French",
  "authenticity":"His letter of 11 June 1668 is cited by Groslier (1958) and Jinah Kim (2010); the full text was not seen. The identification with Louis Chevreuil of the MEP follows the usual reading of the name in the literature and is given as approximate.",
  "bio":"A missionary writing against Buddhism, Chevreul nonetheless recorded the fact that mattered: that Angkor Wat was the most famous temple of the region and that pilgrims came from Siam, Pegu, Laos and other kingdoms even in wartime. His letter is hostile testimony that the temple was alive.",
  "sources":[{"title":"Jinah Kim 2010, citing Groslier","url":KIM}]},
 {"id":"bouillevaux","short":"Bouillevaux","name":"Charles-Émile Bouillevaux","life":"1823–1913",
  "role":"French Catholic missionary (MEP) in Cochinchina and Cambodia from 1849; about 27 at Angkor",
  "side":"French Catholic mission","where":"Angkor Wat and Angkor Thom, December 1850",
  "lat":AW[0],"lon":AW[1],"waypoints":[W(10.78,106.70,"Cochinchina mission, 1849"),W(12.9,104.0,"Tonle Sap, by boat"),AWp("Angkor, December 1850"),W(48.30,4.90,"France, where he published (1858, 1874, 1877–78)")],
  "vantage":1,"vantage_label":"missionary visitor ten years before Mouhot",
  "form":"travel book and later memoir essay","language":"French",
  "authenticity":"Voyage dans l'Indo-Chine, 1848–1856 (Paris, 1858); L'Annam et le Cambodge (1874); 'Ma visite aux ruines cambodgiennes en 1850', Mémoires de la Société académique indo-chinoise I (1877, sometimes dated 1878), written partly to rebut the fame of Mouhot. No English translation before 1929 is known, so digests only.",
  "bio":"Bouillevaux saw Angkor Wat in December 1850, wrote it up soberly in 1858 and then watched another Frenchman get the credit. His later essay is the first sustained argument that Angkor was never lost: missionaries, Portuguese and Chinese writers had all known it.",
  "sources":[{"title":"CambodgeMag, 'The Abbé Bouillevaux, the man who saw Angkor before Mouhot'","url":BOU1},{"title":"'Ma visite aux ruines cambodgiennes en 1850' (Angkor Database)","url":BOU2},{"title":"Voyage dans l'Indo-Chine, 1848–1856 (Angkor Database)","url":BOU3}]},
 {"id":"mouhot","short":"Mouhot","name":"Henri Mouhot","life":"1826–1861",
  "role":"French naturalist collecting specimens in Siam, Cambodia and Laos, funded partly by British learned societies; 33 at Angkor",
  "side":"French traveller working with British backing","where":"Angkor, January 1860; died near Luang Prabang, November 1861",
  "lat":AW[0],"lon":AW[1],"waypoints":[W(13.75,100.50,"Bangkok, 1858"),W(11.90,104.80,"Pinhalú near Udong, Dec 1859"),W(13.10,103.20,"Battambang"),AWp("Ongcor, January 1860"),W(19.89,102.13,"Luang Prabang, died 10 Nov 1861")],
  "vantage":1,"vantage_label":"naturalist on the site, later hailed as discoverer",
  "form":"journal, edited and published after his death","language":"French (published in English translation, 1864)",
  "authenticity":"Travels in the Central Parts of Indo-China (Siam), Cambodia and Laos (London: John Murray, 1864, 2 vols) was edited from his journals and letters after his death; the closing pages and account of his death come from his brother Charles and his servants. The English edition, published 1864, is quotable.",
  "bio":"Mouhot spent a few weeks at Angkor and wrote the most vivid description yet printed in English, then died of fever in Laos. Published posthumously, his book made him in European eyes the man who found Angkor. He himself recorded the Khmer answers to the question of who built it, and he travelled with missionaries who already knew the way.",
  "sources":[{"title":"Mouhot, Travels, vol. 1 (Project Gutenberg, illustrated)","url":MOU1},{"title":"Mouhot, Travels, vol. 2 (Project Gutenberg)","url":MOU2},{"title":"Vol. 1 plain text","url":MOU1T},{"title":"Vol. 2 plain text","url":MOU2T}]},
 {"id":"thomson","short":"John Thomson","name":"John Thomson","life":"1837–1921",
  "role":"Scottish photographer based in Singapore and Bangkok; 28 in 1866",
  "side":"British","where":"Siem Reap and Nakhon Wat (Angkor Wat), early 1866",
  "lat":AW[0],"lon":AW[1],"waypoints":[W(13.75,100.50,"Bangkok, left 27 Jan 1866"),W(13.96,101.71,"Paknam Kabin, 31 Jan"),W(13.36,103.86,"Siem Reap"),AWp("Nakhon Wat, by 26 March 1866")],
  "vantage":1,"vantage_label":"first photographer at Angkor Wat",
  "form":"photographs and published travel narrative","language":"English",
  "authenticity":"Photographs dated 1866 (negatives at the Wellcome Collection); The Antiquities of Cambodia (Edinburgh, 1867); narrative in The Straits of Malacca, Indo-China and China (London, 1875). English, published before 1929, so quotable.",
  "bio":"Thomson went to Angkor with H. G. Kennedy of the British consulate, who spoke Siamese, to photograph the temple Mouhot had made famous. His camera recorded Angkor Wat as a working Buddhist site, and his narrative recorded the Siamese governor who received him and a Lao chief on pilgrimage.",
  "sources":[{"title":"Gsell and early photography at Angkor (PDF, with Thomson's dates)","url":GSELL},{"title":"The Straits of Malacca (Angkor Database)","url":THOM},{"title":"The Antiquities of Cambodia (Angkor Database)","url":THOMA}]},
 {"id":"delaporte","short":"Delaporte","name":"Louis Delaporte","life":"1842–1925",
  "role":"French naval officer and artist: draughtsman of the Mekong Exploration Commission under Ernest Doudart de Lagrée (1866–68), then leader of the 1873 mission to the Khmer monuments",
  "side":"French navy / colonial Cochinchina","where":"Angkor, June 1866; Angkor and Beng Mealea, July–October 1873; Paris and Compiègne thereafter",
  "lat":AW[0],"lon":AW[1],"waypoints":[W(10.78,106.70,"Saigon, departure June 1866"),AWp("Angkor, 24 June – 1 July 1866"),W(13.476,104.238,"Beng Mealea, 1873"),W(11.56,104.92,"Phnom Penh, Oct 1873"),W(49.42,2.83,"Compiègne, Khmer museum 1875")],
  "vantage":1,"vantage_label":"expedition artist who became a collector",
  "form":"mission reports and published book","language":"French",
  "authenticity":"Voyage au Cambodge: l'architecture khmère (Paris, 1880); mission dates from the Angkor Database author record. Doudart de Lagrée's and Garnier's reports of the 1866 commission are summarised here only through dated secondary sources.",
  "bio":"Delaporte first saw Angkor as the young artist of Doudart de Lagrée's Mekong commission, with Émile Gsell photographing beside him. Seven years later he came back to take pieces away, and his crates became the core of the Khmer collections in France. He is the chapter's witness to removal.",
  "sources":[{"title":"Louis Delaporte (Angkor Database)","url":DELA},{"title":"Gsell and early photography (PDF)","url":GSELL},{"title":"Euronews 2018 on the Guimet collections","url":EURO}]},
 {"id":"siam","short":"Siamese rule","name":"Siamese authorities over Angkor: the governors of Battambang and Siem Reap and the Foreign Minister Prince Devawongse","life":"Siamese rule 1795–1907",
  "role":"The Siamese-appointed governors (a Cambodian family under Siam) and the local chau muang of Siem Reap; Prince Devawongse, who signed the 1907 treaty",
  "side":"Kingdom of Siam","where":"Battambang, Siem Reap and Bangkok",
  "lat":13.36,"lon":103.86,"waypoints":[W(13.10,103.20,"Battambang, seat of the governors"),W(13.36,103.86,"Siem Reap (Nakhon Siamrap)"),W(13.75,100.50,"Bangkok, treaty signed 23 March 1907")],
  "vantage":2,"vantage_label":"the officials who ruled the province and granted access (words mostly through visitors)",
  "form":"treaty text and officials' reported words","language":"Thai; reported in English and French",
  "authenticity":"No diary of a Siamese governor of Siem Reap is used here. The 1866 governor's reception survives only in Thomson's narrative (1875); the 1795 settlement and the 1907 treaty are taken from L. P. Briggs, Far Eastern Quarterly (1946), and the treaty text.",
  "bio":"For more than a century every European visitor reached Angkor through Siamese territory, with a governor's leave and lodging. These officials are the gatekeepers of the chapter, and the 1907 treaty that handed the province to French-protected Cambodia closes it.",
  "sources":[{"title":"L. P. Briggs, 'The Treaty of March 23, 1907 between France and Siam and the Return of Battambang and Angkor to Cambodia' (PDF)","url":BRIGGS},{"title":"Franco-Siamese Treaty of 1907 (Wikipedia)","url":TREATY}]},
 {"id":"commaille","short":"Commaille","name":"Jean Commaille","life":"1868–1916",
  "role":"French painter and former legionnaire, first conservator of Angkor for the École française d'Extrême-Orient",
  "side":"French protectorate of Cambodia / EFEO","where":"Angkor, living beside Angkor Wat from 1908",
  "lat":AW[0],"lon":AW[1],"vantage":1,"vantage_label":"the first official keeper of the site",
  "form":"official reports and a published guide","language":"French",
  "authenticity":"His reports to the EFEO survive in its archives and were partly published in the Bulletin; Guide aux ruines d'Angkor (Paris, 1912). Dates from the Cambodianess profile; the reports themselves were not consulted.",
  "bio":"Commaille took up the post of conservator in July 1908, a year after Angkor passed from Siam to Cambodia, and began clearing vegetation and debris from Angkor Wat, the Bayon and the Baphuon. He was killed in 1916 while carrying the workers' wages. He marks the point at which a living pilgrimage site also became a managed monument.",
  "sources":[{"title":"Cambodianess, 'Who's who: Jean Commaille, the first conservator of Angkor'","url":COMM}]},
]

def E(date_iso,date_display,precision,eye,place,headline,digest,quote,confidence,source_note):
    return dict(date_iso=date_iso,date_display=date_display,precision=precision,eye=eye,place=place,headline=headline,digest=digest,quote=quote,confidence=confidence,source_note=source_note)

entries=[
 E("1296-02-20","20 February 1296 (Yuanzhen 2; Julian)","day","zhou","Mingzhou (Ningbo)","A Yuan embassy sails south for Cambodia",
   "Zhou sailed from Mingzhou with the envoy carrying Temür Khan's edict to the king of Zhenla (Cambodia). The voyage ran down the China coast, past Champa, and up the Mekong and the Tonle Sap to the capital. He was one of the embassy's junior members, and his later book is the only part of its record to survive.",
   "","verified","Wikipedia, Zhou Daguan (departure date, 20 Feb 1296)."),
 E("1296-08","August 1296 (Julian)","month","zhou","Yasodharapura (Angkor Thom)","Background: a living capital, ringed by a moat",
   "The embassy reached the capital, which Zhou describes as a walled city with a moat, great gates with stone heads, and a golden tower at its centre; north of it stood the royal palace. He watched the king ride out in procession with palace women carrying candles and an elephant with gold-sheathed tusks. This is the city as a working capital, about a century and a half after Angkor Wat was built.",
   "","verified","Wikipedia, Zhou Daguan and The Customs of Cambodia (arrival August 1296; procession of Indravarman III)."),
 E("1296-09","1296–97 (during his stay)","range","zhou","Outside the south gate of the capital","A great stone monument credited to a master builder",
   "Among the monuments, Zhou noted a great stone structure about a li outside the south gate, which people said had been raised by Lu Ban, the legendary master craftsman of China, in a single night; scholars usually identify it with Angkor Wat. He recorded the temple through a story told to him, not through its builders' names. Mouhot, five and a half centuries later, would record Khmer stories of the same kind.",
   "","approx","Lu Ban attribution as given in the Pelliot and Harris translations (not quoted); identification with Angkor Wat is the scholarly consensus. Not checked against the Chinese text."),
 E("1297-07","July 1297 (Julian)","month","zhou","Yasodharapura","The envoy's party leaves after eleven months",
   "The embassy left Cambodia after about eleven months; Zhou returned to China later in 1297 and wrote his record within some fifteen years. The city he left was still the seat of kings. When the court later moved south to the region of Phnom Penh and Lovek, the temple of Angkor Wat remained in use.",
   "","verified","Wikipedia, Zhou Daguan (departure July 1297)."),
 E("1546-09-08","8 September 1546 (Julian, as converted by Coedès)","day","court","Angkor Wat, north gallery","The king orders the blank panels finished",
   "An inscription beside the north gallery records that work began on carving two great panels left uncut by the temple's builder, whom it calls the ancient king Mahāviṣṇuloka (Suryavarman II). The project was carried out under the royal artisan Braḥ Mahādhara in the reign of Ang Chan. Four centuries after the temple was begun, a Khmer king treated it as unfinished business of his own dynasty.",
   "","verified","Kim 2010, p. 86, citing Coedès, Journal Asiatique 250 (1962)."),
 E("1564-02","Year of the Pig, a Sunday in the month Phalguna (February–March 1564, Julian)","month","court","Angkor Wat, north and east galleries","Sixteenth-century reliefs completed on the old walls",
   "A second inscription records that the two galleries and their balustrades were finished. The new reliefs, Vishnu's victory over the asuras and Krishna's fight with Bana, run on along the walls in a later style. Visitors still walk past them today without always noticing that they are three centuries younger than the rest.",
   "","approx","Kim 2010, p. 87, citing Coedès 1962; month converted approximately from Phalguna."),
 E("1577-07","July 1577 (Julian)","month","court","Angkor Wat (IMA 2)","The queen mother records her son restoring the temple",
   "In IMA 2 the queen mother Mahākalyāṇavatī recorded that her son King Satha, Ang Chan's grandson, was restoring Braḥ Bisnuloka, the Khmer name for Angkor Wat, completely. The inscription is a family act of merit as much as a building record. It was carved some nine years before the first European known to have reached the temple saw it.",
   "","verified","Kim 2010, p. 88, citing Lewitz, 'IMA 2 et 3', BEFEO 57 (1970)."),
 E("1579","1579 (Julian)","year","court","Angkor Wat, Bakan level (IMA 3)","Walls rebuilt, the nine-pointed summit regilded",
   "IMA 3 states that Satha restored the enclosure walls, regilded a roof with nine soaring points and consecrated relics, transferring the merit to his ancestors. It also notes that the king stayed at Angkor Thom. The central towers that the Portuguese would describe as gilded had been regilded by the king a few years before.",
   "","verified","Kim 2010, pp. 88–89; helloangkor.com on IMA 3A."),
 E("1579-08","August 1579 (Julian)","month","court","Angkor Wat","A royal son presented at the temple",
   "Twelve days after the birth of his first son, Braḥ Paramarājādhirāj, Satha brought the child to Angkor Wat for his naming, with a tarpaṇa rite of twelve rice-ball offerings to the ancestors. The temple served the dynasty's family rites as well as its Buddhism.",
   "","verified","Kim 2010, p. 89, citing Lewitz 1970, pp. 114–15."),
 E("1586","c. 1586","year","couto","Angkor","A Capuchin friar walks the city and the temple",
   "Fr António da Madalena, who had travelled overland to Cambodia in 1583, reached Angkor and later described it to Diogo do Couto in Goa. He told Couto that he had handled the arms of the stone giants on the bridges many times to see whether they were carved in the round. He is the first European known to have been there.",
   "","approx","Wikipedia, António da Madalena (overland 1583, Angkor 1586); Couto text, ADB reference document. Exact date of the visit not recorded."),
 E("1589","1589","year","couto","Off the coast of Natal, south-east Africa","The friar drowns on the way home",
   "Madalena died in the wreck of the São Tomé off Natal, probably on his way back to Portugal. His knowledge of Angkor survived only because he had already told it to Couto. He left no writing of his own about the city.",
   "","approx","Wikipedia, António da Madalena."),
 E("1599","c. 1599–1614 (written)","range","couto","Goa","A hunting king finds a city in the forest",
   "Couto wrote that about 1550 or 1551 a Cambodian king hunting elephants came on great buildings choked by forest, had five or six thousand men clear them, and moved his court there. He then describes a square walled city a league a side, a moat, five bridges whose parapets carried stone giants, and a stone over a gate with writing that said twenty kings had built it over seven hundred years. Couto never saw the place, and the king's own inscriptions of the 1540s at Angkor Wat sit awkwardly beside his tale of chance discovery.",
   "","approx","Couto text (Torre do Tombo Cod. 537), ADB reference document. Date of writing approximate."),
 E("1599","c. 1599–1614 (written)","range","couto","Goa","The temple Couto calls 'Angar'",
   "Half a league from the city, Couto reports, stood a temple on open ground, 160 paces long, with a moat seven spans deep, stone tigers at the bridge, and a high central spire with gilded tops visible from more than four leagues away. This is the first European description of Angkor Wat. The gilding fits the king's regilding of 1579.",
   "","approx","Couto text, ADB reference document; Kim 2010, p. 80."),
 E("1598","1598","year","quiroga","Cambodia","A Dominican stops in Cambodia on his way home",
   "On his way back from Manila to Spain in 1598, Quiroga stopped in Cambodia, where Spanish and Portuguese adventurers had been entangled in the Khmer court's wars. The visit turned him into a lobbyist for further expeditions. What he learned of Angkor he gathered there from others.",
   "","verified","Angkor Database author record."),
 E("1604","1604","year","quiroga","Valladolid","A printed book names the temple 'Angor'",
   "Quiroga's Breve y verdadera relación was printed at Valladolid. Following Marcelo de Ribadeneyra's 1601 history, which had reported a great city in Cambodia with curiously carved walls, it described a temple with five towers called Angor. Iberian writers of these years offered builders for the ruins from outside Cambodia, including Alexander the Great and Jews who had passed through on the way to China; these were their guesses, not Khmer tradition, and the inscriptions answer them.",
   "","approx","National Geographic History, 'Discoveries of Angkor Wat'; Angkor Database. Wording of the Spanish not checked."),
 E("1612-08","Keichō 17, 7th month, 14th day (August 1612)","month","morimoto","Angkor Wat, cruciform cloister","Before him: the earliest dated Japanese ink on the pillars",
   "Twenty years before Morimoto, an unnamed Japanese visitor dated an ink inscription in the cruciform cloister to the 14th day of the 7th month of Keichō 17. At least fourteen Japanese inscriptions survive at Angkor Wat, thirteen in that cloister and one on the north library. Morimoto came into a place where his countrymen had already written their names.",
   "","approx","Ishizawa (PDF), list of Japanese inscriptions; Gregorian month approximate."),
 E("1632-02-28","Kan'ei 9, 1st month, 20th day (about 28 February 1632)","day","morimoto","Angkor Wat, cruciform cloister (Preah Pean)","A samurai offers four Buddhas for his parents",
   "Morimoto wrote three or four lines in ink on a pillar some two metres above the floor. He had come a long way, he says, to offer four Buddha images at the shrine, for the welfare of his father, Morimoto Gidayū, and for his late mother's rebirth. Japanese of his time took the temple for Jetavana, the Buddha's own monastery in India.",
   "","approx","Ishizawa (PDF): date and conversion; Wikiwand, Ukondayu Kazufusa (gives January 1632). Gregorian conversion approximate."),
 E("1632-11","Kan'ei 9, 10th month, 15th day (late 1632)","month","morimoto","Angkor Wat","A second Japanese visit in the same year",
   "Another dated Japanese ink inscription in the cloister falls on the 15th day of the 10th month of the same year. Morimoto's visit was part of a stream of Japanese visitors from the trading community at Ponhea Lu. The Tokugawa edicts of the following years, which forbade Japanese to go abroad and return, ended that stream.",
   "","approx","Ishizawa (PDF), list of inscriptions; month converted approximately."),
 E("1633","c. 1632–36 (original); copy probably 1715","range","morimoto","Angkor Wat; copy in Mito","A Japanese plan of 'Jetavana'",
   "A plan titled Gion Shōja (Jetavana) shows a walled, moated temple with galleries and towers that closely match Angkor Wat. The surviving copy, probably made by Fujiwara Tadayoshi in 1715 and kept at the Shōkōkan in Mito, says the original was drawn by Shimano Kenryō, a Nagasaki interpreter sent by the third shogun. The architect Itō Chūta argued in 1912 that it showed Angkor Wat; Ishizawa suggests the mapmaker may have been Morimoto himself.",
   "","approx","Ishizawa (PDF and Angkor Database page); Kim 2010, pp. 82–84."),
 E("1566","1566 (1488 Śaka)","year","donors","Angkor Wat (IMA 4)","Palm-leaf texts copied for the temple",
   "The oldest dated Middle Khmer inscription at Angkor Wat records the copying of palm-leaf manuscripts and a Pali prayer for omniscience. Two years after Ang Chan's reliefs were finished, the temple already held Buddhist texts being copied and given.",
   "","verified","Walker 2021 (IMA 4)."),
 E("1620","1620","year","donors","Angkor Wat","A Khmer poem gives the temple a divine architect",
   "A Khmer poem on Angkor Wat, Lpoek Nagarvatt, dated 1620, credits the god Visvakarman as the temple's architect. Khmer tradition already had its own account of the building, in its own sacred terms, centuries before Europeans began arguing about who built it.",
   "","approx","Kim 2010, n. 69, citing Pou (1987–88)."),
 E("1628","1628 (1550 Śaka)","year","donors","Angkor Wat (IMA 11)","Three Buddha images, two slaves freed",
   "The donors cau Odaiysmat and nāṅ Māh sponsored three Buddha images, of gold, silver and lead, and freed two slaves, with senior monks as witnesses. A companion inscription of the same year (IMA 12) records monks invited to chant and preach, including the Vessantara Jātaka. Angkor Wat here is an ordinary working monastery, not a ruin.",
   "","verified","Walker 2021 (IMA 11, IMA 12)."),
 E("1633","1633","year","donors","Angkor Wat (IMA 19, IMA 30)","Chanting and copying, the year after Morimoto",
   "Two inscriptions of 1633 record further manuscript copying and chanting. They were cut in the same years and the same parts of the temple where Japanese visitors were writing in ink.",
   "","approx","Walker 2021 (IMA 19 and IMA 30, briefly noted)."),
 E("1668-06-11","11 June 1668","day","chevreul","Cambodia","A missionary notes pilgrims coming even in wartime",
   "In a letter dated 11 June 1668, Chevreul wrote that Angkor Wat was a famous temple to which pilgrims came from Siam, Pegu, Laos and other kingdoms, even during wars. He wrote as an opponent of the cult, which makes his report of its reach the more telling.",
   "","approx","Kim 2010, p. 83, citing Groslier 1958; letter not seen."),
 E("1684","1684","year","donors","Angkor Wat (IMA 31)","A senior monk's deeds, in verse",
   "IMA 31 records the deeds of the senior monk samtec Braḥ Paravidū and quotes six stanzas of Lpök padum, a Khmer liturgical poem on offering lotus flowers. Another inscription of the same year (K. 1021) records a monk's merit and donations in 22 lines.",
   "","verified","Walker 2021 (IMA 31); helloangkor.com (K. 1021)."),
 E("1687","1609 Śaka (1687–88)","year","donors","Angkor Wat (IMA 32)","A laywoman lists her merit from sixteen to forty-four",
   "The laywoman nāṅ Paen freed a slave and set down the good works of her life from age sixteen to forty-four: Buddha images, sand stupas, the ordination of her children, five manuscripts, even a fireworks scaffold for a festival. Her record closes with a prayer in Pali and Khmer. It is one of the most personal voices on the temple's walls.",
   "","verified","Walker 2021 (IMA 32; Walker gives 1688 CE for 1609 Śaka)."),
 E("1701","1701 or 1702","year","jayanand","Angkor Wat, east wall (IMA 38)","A bereaved courtier raises a stupa and writes his life",
   "Having lost both sons in battle and then his wife, Jayanand came back to Angkor Wat, restored broken Buddha images and built a laterite stupa near the eastern entrance in their memory. His 53-line poem tells his career, wards off harm, and hopes to meet the future Buddha Maitreya. It is the longest Khmer voice on the temple between the 16th century and the French period.",
   "","approx","Wikipedia, Grande Inscription d'Angkor (1701); Walker 2021 (1702)."),
 E("1747","1747","year","donors","Angkor Wat (IMA 39)","The latest dated inscription: a patriarch invites a sermon",
   "The latest dated Middle Khmer inscription at Angkor Wat records invitations to chant and preach, including a mahāsaṅgharāja, a head of the monastic order, inviting a sermon on the Vessantara Jātaka. After this the dated record in stone stops, but the monasteries beside the temple did not.",
   "","verified","Walker 2021 (IMA 39)."),
 E("1795","1795","year","siam","Bangkok and Battambang","Battambang and Angkor pass under Siamese rule",
   "When Siam restored the Khmer king Ang Eng to his throne in 1795, the price was the government of Battambang and the Angkor region for the Cambodian minister Baen, under Siam. The province stayed Siamese for 112 years, and Angkor's later visitors all needed the leave of its governors.",
   "","approx","Briggs (Far Eastern Quarterly, 1946)."),
 E("1850-12","December 1850","month","bouillevaux","Angkor Wat and Angkor Thom","A missionary crosses the lake to the pagoda of Angkor",
   "Bouillevaux crossed the Tonle Sap and spent some hours at Angkor Wat, which he called the pagoda of Angkor, describing the causeway with its lions, a pond where buffaloes bathed, the towers and the bas-reliefs. He also saw the ruins of Angkor Thom. He described the place in a few restrained pages and moved on.",
   "","verified","CambodgeMag; Angkor Database (visit December 1850)."),
 E("1858","1858","year","bouillevaux","Paris","Voyage dans l'Indo-Chine is published",
   "Bouillevaux's Voyage dans l'Indo-Chine, 1848–1856 appeared in Paris, with his short account of the ruins. It made little stir. By his own later account, Mouhot carried a copy of it on his travels.",
   "","verified","Angkor Database (book record); Ma visite (1877) for the claim about Mouhot."),
 E("1859-12-21","21 December 1859","day","mouhot","Pinhalú, near Udong","Mouhot reaches the Cambodian mission",
   "After months collecting among the Stieng with Father Guilloux, Mouhot reached Pinhalú, the Catholic mission near the Khmer capital Udong, on 21 December. From there, with missionaries' help, he made for Battambang and Angkor. The Abbé Silvestre of Battambang went with him everywhere at the ruins.",
   "","verified","Mouhot, Travels vol. 1, ch. XI–XII (Gutenberg text)."),
 E("1860-01","January 1860","month","mouhot","Ongcor (Angkor Wat)","A temple to rival Solomon's",
   "Mouhot found the temple of Ongcor in an arid sandy plain fifteen miles from the great lake and wrote that it surpassed anything Greece or Rome had left. He compared one temple to Solomon's and imagined an ancient Michelangelo as its builder. His wonder is real; his frame, of a vanished civilisation, ignored the monks living in its shadow.",
   "rival to that of Solomon, and erected by some ancient Michael Angelo","verified","Mouhot, Travels vol. 1, ch. XII (Gutenberg); month from National Geographic History."),
 E("1860-01","January 1860","month","mouhot","Ongcor","Four Khmer answers to 'who built it?'",
   "Mouhot asked the Cambodians who had built Ongcor Wat and recorded four answers: the work of Pra-Eun, king of the angels; the work of giants; built by the leprous king; or that it made itself. He thought the work of giants a fair figure of speech, and set down the origin as unknown. The answers show a temple woven into local belief, not a forgotten pile.",
   "It made itself.","verified","Mouhot, Travels vol. 1, ch. XII (Gutenberg text)."),
 E("1861-10-29","29 October 1861","day","mouhot","Near Luang Prabang, Laos","The last line in the journal",
   "After setting off for Luang Prabang on 15 October and falling ill with fever on the 19th, Mouhot wrote his last journal line on the 29th. He died on 10 November at seven in the evening, after three days unconscious, attended by his servants Phrai and Deng, who carried his papers back.",
   "Have pity on me, oh my God","verified","Mouhot, Travels vol. 2 (Gutenberg text)."),
 E("1864","1864","year","mouhot","London (John Murray)","The posthumous book that made him 'the discoverer'",
   "Mouhot's journals and letters were published in English in two volumes, with engravings of Ongcor Wat. The book declared the temple grander than any relic of Greece or Rome, and in Europe the dead naturalist came to be hailed as Angkor's discoverer. Later historians have read the book's framing of a lost city as a case made for French intervention in the region; that is a dated reading of the text, not of Angkor.",
   "grander than anything left to us by Greece or Rome","verified","Mouhot, Travels vol. 1 (Gutenberg); Cornell dissertation chapter 'Early Explorers' on the framing."),
 E("1866-01-27","27 January 1866","day","thomson","Bangkok","A photographer sets out for the ruins",
   "Thomson left Bangkok with H. G. Kennedy of the British consulate, intending to photograph the ruined temples; he reached Paknam Kabin on 31 January. The overland route ran through Siamese territory the whole way.",
   "","verified","Gsell/early photography PDF; Angkor Database (Bangkok Recorder notice)."),
 E("1866-03","March 1866","month","thomson","Nakhon Siamrap (Siem Reap) and Nakhon Wat","Received by the governor; photographing a living temple",
   "At Siem Reap the chau muang, the Siamese provincial governor, gave Thomson and Kennedy a house for some days. At Nakhon Wat he made the first photographs of the temple; he was told that Buddhists there counted the killing of an ox a sin, and he noted a Lao chief who had come on pilgrimage. Fever struck him, and Kennedy nursed him through it; he had left by 26 March.",
   "received us with great courtesy","approx","Thomson, Straits of Malacca (1875), via Angkor Database; dates from the Gsell PDF (stay not precisely dated)."),
 E("1866-03","March 1866","month","siam","Siem Reap","The governor of Siem Reap lodges the British visitors",
   "The chau muang of Nakhon Siamrap received Thomson's party courteously and gave them a house. His words survive only through Thomson. As the visitors' host and permit-giver, he is the Siamese face of Angkor in the European record.",
   "","approx","Thomson, Straits of Malacca (1875), via Angkor Database."),
 E("1866-06-05","5–6 June 1866","day","delaporte","Saigon","The Mekong commission leaves Saigon",
   "Delaporte left Saigon as draughtsman of the Mekong Exploration Commission under Ernest Doudart de Lagrée, who had first explored the ruins in 1863. The commission's goal was a river route to China; its first task was a survey of Angkor.",
   "","approx","Angkor Database (6 June 1866); Met Museum (Lagrée at Angkor 1863). Other sources give 5 June."),
 E("1866-06-24","24 June – 1 July 1866","range","delaporte","Angkor","A week of surveying and photographing",
   "The French party reached Angkor on 24 June and stayed until 1 July. Émile Gsell photographed Angkor Wat for the commission, including the courts of the 'grande pagode', and one of his views shows the dwellings of the monks. Delaporte drew. Gsell's album was presented to Empress Eugénie in 1867.",
   "","verified","Gsell/early photography PDF; Met Museum records."),
 E("1873-07-23","23 July – 13 October 1873","range","delaporte","Angkor region","A mission to the Khmer monuments",
   "Delaporte returned with his own mission to the Khmer monuments, with Gsell photographing again. He surveyed temples and made moulds and drawings, and he selected sculpture and architectural pieces to send to France.",
   "","verified","Angkor Database author record; Gsell PDF."),
 E("1873-10-10","10 October 1873","day","delaporte","Angkor to Phnom Penh, aboard the Javeline","Crates of sculpture leave for France",
   "Delaporte sailed for Phnom Penh aboard the Javeline with sculptures and statues, including pieces from Beng Mealea. In mid-January 1874, 102 crates reached Paris; the Louvre refused them, and in 1875 he opened a Khmer museum at the château of Compiègne. More crates followed in 1892, and after his death in 1925 the collection went to the Musée Guimet, where most of it remains.",
   "","verified","Angkor Database author record; Euronews 2018 (Guimet)."),
 E("1907-03-23","23 March 1907","day","siam","Bangkok","Siam cedes Battambang, Sisophon and Siem Reap",
   "Prince Devawongse for Siam and Victor Collin de Plancy for France signed a treaty by which Siam ceded the provinces of Battambang, Sisophon and Siem Reap to French-protected Cambodia, receiving Trat (Kratt) and the Dan Sai territory in return. Angkor passed back into Cambodia after 112 years. Cambodia's King Sisowath was in France during the negotiations; French officials afterwards argued among themselves over who deserved the credit.",
   "","verified","Briggs (Far Eastern Quarterly, 1946); treaty text."),
 E("1908-07","July 1908","month","commaille","Angkor","The first conservator of Angkor takes up his post",
   "Jean Commaille became the first conservator of Angkor for the EFEO, heading the new Conservation d'Angkor. His teams began clearing vegetation and debris from Angkor Wat, the Bayon, the Baphuon and the royal terraces. The monks of Angkor Wat were still there; the temple they had kept in use was now also a state monument under French management.",
   "","approx","Cambodianess profile (July 1908). Founding year of the Conservation as usually given (1908)."),
 E("1912","1912","year","commaille","Angkor / Paris","A guide to the ruins for a new public",
   "Commaille published his Guide aux ruines d'Angkor, which introduced the site to a wider, touring public. He was killed in April 1916 near Siem Reap while carrying money for the workers' wages.",
   "","approx","Cambodianess profile."),
]

claims=[
 dict(date_iso="1296-08",date_display="August 1296",eye="zhou",claim="Yuan envoy reaches and describes the living capital Yasodharapura",form="chronicle",evidence="Zhenla fengtu ji; Wikipedia, Zhou Daguan",confidence="verified"),
 dict(date_iso="1546-09-08",date_display="8 September 1546",eye="court",claim="Khmer king orders the uncarved panels of Angkor Wat finished",form="other",evidence="Inscription published by Coedès 1962; Kim 2010",confidence="verified"),
 dict(date_iso="1577-07",date_display="July 1577",eye="court",claim="Queen mother records King Satha's full restoration of Angkor Wat (IMA 2)",form="other",evidence="Lewitz, BEFEO 57 (1970); Kim 2010",confidence="verified"),
 dict(date_iso="1586",date_display="c. 1586",eye="couto",claim="Capuchin friar Madalena reaches Angkor; first known European there",form="chronicle",evidence="Couto, Torre do Tombo Cod. 537 (printed 1958)",confidence="approx"),
 dict(date_iso="1604",date_display="1604",eye="quiroga",claim="Printed Spanish relation names a five-towered temple 'Angor'",form="chronicle",evidence="Breve y verdadera relación (Valladolid 1604); National Geographic History",confidence="approx"),
 dict(date_iso="1628",date_display="1550 Śaka (1628)",eye="donors",claim="Khmer donors give three Buddha images and free two slaves (IMA 11)",form="other",evidence="Walker 2021",confidence="verified"),
 dict(date_iso="1632-02-28",date_display="Kan'ei 9, 1st month, 20th day",eye="morimoto",claim="Japanese pilgrim offers four Buddha images and inscribes a pillar",form="other",evidence="Ink inscription, cruciform cloister; Ishizawa",confidence="approx"),
 dict(date_iso="1633",date_display="c. 1632–36 (copy 1715)",eye="morimoto",claim="Japanese plan of 'Jetavana' records Angkor Wat's layout",form="drawing",evidence="Shōkōkan Museum, Mito; Ishizawa",confidence="approx"),
 dict(date_iso="1668-06-11",date_display="11 June 1668",eye="chevreul",claim="Pilgrims from Siam, Pegu and Laos reported coming even in wartime",form="letter",evidence="Letter cited by Groslier 1958 and Kim 2010",confidence="approx"),
 dict(date_iso="1701",date_display="1701 or 1702",eye="jayanand",claim="Courtier builds a stupa and carves a 152-verse poem (IMA 38)",form="other",evidence="K. 301 on the east wall; Bastian 1867, Aymonier 1900",confidence="approx"),
 dict(date_iso="1850-12",date_display="December 1850",eye="bouillevaux",claim="French missionary sees Angkor Wat and Angkor Thom",form="journal",evidence="Voyage dans l'Indo-Chine (1858); 'Ma visite' (1877)",confidence="verified"),
 dict(date_iso="1860-01",date_display="January 1860",eye="mouhot",claim="Naturalist describes Ongcor Wat and records Khmer origin stories",form="journal",evidence="Travels (London, 1864), vol. 1, ch. XII",confidence="verified"),
 dict(date_iso="1866-03",date_display="March 1866",eye="thomson",claim="First photographs of Angkor Wat, with Siamese governor's hospitality",form="other",evidence="Negatives at Wellcome Collection; Straits of Malacca (1875)",confidence="approx"),
 dict(date_iso="1873-10-10",date_display="10 October 1873",eye="delaporte",claim="Sculptures shipped from Angkor region; 102 crates reach Paris Jan 1874, now Musée Guimet",form="report",evidence="Angkor Database author record; Euronews 2018",confidence="verified"),
 dict(date_iso="1907-03-23",date_display="23 March 1907",eye="siam",claim="Siam cedes Battambang, Sisophon and Siem Reap (with Angkor) to Cambodia",form="other",evidence="Franco-Siamese treaty; Briggs 1946",confidence="verified"),
 dict(date_iso="1908-07",date_display="July 1908",eye="commaille",claim="First conservator of Angkor appointed; clearing of monuments begins",form="report",evidence="EFEO reports; Cambodianess profile",confidence="approx"),
]

convergences=[
 {"date":"1586","label":"A friar sees a temple freshly restored","eyes":["court","couto"],"note":"The queen mother's inscription of 1577 and Satha's of 1579 record restoration and regilding; within a decade Madalena saw gilded towers and Couto wrote them down. The Portuguese tale of a city found by chance in the forest sits beside the Khmer record of a temple under royal care."},
 {"date":"1604","label":"The story reaches print in Spain","eyes":["quiroga","couto"],"note":"Couto's chapter stayed in manuscript until 1958, so the European public first read of Angkor through Ribadeneyra (1601) and Quiroga (1604), with guesses about foreign builders. The fuller, first-hand Portuguese account lay unread in Lisbon."},
 {"date":"1632","label":"Japanese ink and Khmer stone in the same cloister","eyes":["morimoto","donors"],"note":"Morimoto's prayer of 1632 and the Khmer inscriptions of 1628 and 1633 were made in the same galleries within five years. Pilgrims of two nations were writing on the same pillars, each in their own script."},
 {"date":"1668-06-11","label":"Pilgrims seen from outside and from inside","eyes":["chevreul","donors","jayanand"],"note":"Chevreul's hostile letter reports pilgrims from several kingdoms; the donors' and Jayanand's inscriptions of 1684–1701 are those pilgrims' own records. The same fact, told by an opponent and by the devout."},
 {"date":"1860-01","label":"Who built it? Stories recorded by outsiders","eyes":["mouhot","zhou","quiroga"],"note":"Zhou in 1296 heard that Lu Ban had built a great monument in a night; Quiroga's sources guessed Alexander or wandering Jews; Mouhot in 1860 heard Khmer answers: angels, giants, a leper king, or that it made itself. Only the Khmer answers came from the people who used the temple."},
 {"date":"1860-01","label":"First or tenth? The 'discovery' dispute","eyes":["mouhot","bouillevaux"],"note":"Bouillevaux saw the ruins in 1850 and published in 1858; Mouhot saw them in 1860 and was celebrated after his book of 1864. Bouillevaux's later essay protested that Angkor had never been lost and that Mouhot had carried his book."},
 {"date":"1866-03","label":"The year of the cameras","eyes":["thomson","siam","delaporte"],"note":"Thomson photographed Angkor Wat in March 1866 with the Siamese governor's hospitality; three months later Gsell photographed it for Doudart de Lagrée's French commission, with Delaporte drawing. British and French lenses both recorded monks' dwellings at the temple."},
 {"date":"1907-03-23","label":"Treaty and conservator","eyes":["siam","commaille","delaporte"],"note":"The 1907 treaty returned Angkor to Cambodia under French protection, and within sixteen months a French conservator was clearing it. The objects Delaporte had already shipped stayed in France."},
]

ties=[
 {"a":"court","b":"couto","kind":"mentioned","note":"Couto's story of a king who found the city while hunting c. 1550 falls in Ang Chan's reign, the same years Ang Chan's artisans were carving new reliefs in Angkor Wat."},
 {"a":"court","b":"donors","kind":"influenced","note":"The royal restorations of 1546–79 were followed by two centuries of dated lay and monastic inscriptions in the same temple."},
 {"a":"morimoto","b":"donors","kind":"same street","note":"Morimoto's ink inscription of 1632 is in the cruciform cloister (Preah Pean), where most of the Khmer inscriptions of 1628–1747 were also carved."},
 {"a":"jayanand","b":"donors","kind":"read each other","note":"Jayanand's poem (IMA 38) adapts stanzas of the liturgical poem Lpök padum, which IMA 31 of 1684 also quotes."},
 {"a":"chevreul","b":"donors","kind":"mentioned","note":"The pilgrims Chevreul described in 1668 are the class of visitor whose own inscriptions survive at Angkor Wat."},
 {"a":"bouillevaux","b":"mouhot","kind":"opposite sides","note":"Bouillevaux said Mouhot carried a copy of his 1858 book; his 1877 essay attacked the 'discovery' claims made for Mouhot after his death."},
 {"a":"bouillevaux","b":"couto","kind":"mentioned","note":"Bouillevaux argued that sixteenth-century Portuguese had visited the ruins, decades before Couto's text was found and printed."},
 {"a":"zhou","b":"mouhot","kind":"influenced","note":"Both recorded local stories about who built the great temple: Lu Ban in a night (1296), angels, giants or a leper king (1860)."},
 {"a":"thomson","b":"siam","kind":"met","note":"The chau muang of Siem Reap received Thomson and Kennedy and lodged them in 1866."},
 {"a":"thomson","b":"delaporte","kind":"same street","note":"Thomson in March and the Lagrée commission with Gsell in June 1866 made the first two photographic records of Angkor Wat within three months."},
 {"a":"quiroga","b":"court","kind":"mentioned","note":"Quiroga's relation concerns the Iberian adventurers who served Satha's court in the 1590s and the wars that followed his fall."},
 {"a":"siam","b":"commaille","kind":"influenced","note":"The cession of 1907 put Angkor under the French protectorate, and the Conservation d'Angkor that Commaille headed followed in 1908."},
]

threads=[
 {"to":"dunhuang-1907","note":"Paul Pelliot, whose 1902 French translation of Zhou Daguan made the 1296 account usable to scholars, bought thousands of Dunhuang manuscripts in 1908, the year the Conservation d'Angkor was founded. Part of his Dunhuang haul and Delaporte's Khmer sculpture now sit in the same Paris museum, the Musée Guimet."},
 {"to":"v2:imjin-war","note":"Morimoto Kazufusa's father, whom his 1632 inscription names, was a senior vassal of Katō Kiyomasa, one of the leading Japanese commanders in the invasions of Korea in 1592–98."},
 {"to":"v15:hidden-christians-1865","note":"The Japanese community at Ponhea Lu that sent pilgrims to Angkor Wat probably also included Christians, who may have built a church there (Ishizawa), and the Tokugawa closure of the 1630s that ended Japanese travel abroad was driven by the same campaign against Christianity that produced Japan's hidden Christians."},
]

images=[
 {"url":WEL1,"title":"Nakhon Thom [Angkor Wat], Cambodia","caption":"One of John Thomson's 1866 views of Angkor Wat, among the first photographs ever made of the temple; negative number 464.","date":"1866","credit":"John Thomson / Wellcome Collection (public domain)"},
 {"url":WEL2,"title":"Bas-relief at Angkor Wat, 1866","caption":"Thomson's wet-collodion negative of a gallery relief with mounted warriors. The galleries also hold the reliefs carved for Ang Chan between 1546 and 1564.","date":"1866","credit":"John Thomson / Wellcome Collection"},
 {"url":MET1,"title":"Angle d'une cour intérieure de la grande pagode","caption":"Émile Gsell's photograph of a court inside Angkor Wat, made for Doudart de Lagrée's Mekong commission in June 1866 and later turned into a woodcut for Garnier's account.","date":"1866","credit":"Émile Gsell / The Metropolitan Museum of Art"},
 {"url":MET2,"title":"Cochinchine et Cambodge (album)","caption":"Gsell's album of 47 prints, 15 of them of Angkor, presented to Empress Eugénie in 1867.","date":"1866","credit":"Émile Gsell / The Metropolitan Museum of Art"},
 {"url":ISHP,"title":"The Japanese plan of 'Jetavana' (Gion Shōja)","caption":"Publication page on the plan in the Shōkōkan Museum, Mito: a probable 1715 copy of a 1630s plan of Angkor Wat, drawn by Japanese who took it for the Buddha's monastery in India.","date":"c. 1632–36 (copy probably 1715)","credit":"Shōkōkan Museum, Mito; Y. Ishizawa"},
 {"url":MOU1,"title":"Mouhot, Travels in the Central Parts of Indo-China, vol. 1","caption":"The 1864 edition with its engravings, including 'Principal Entrance of the Great Temple of Ongcor-Wat' and the statue of the leprous king, after Mouhot's sketches.","date":"1864","credit":"John Murray, London / Project Gutenberg"},
]

further=[
 {"title":"Jinah Kim, Buddhist reuse of Angkor Wat (Courtauld PDF)","url":KIM},
 {"title":"Couto, 'Of the great and marvellous city discovered in the forests of Camboja' (Angkor Database)","url":COUTO},
 {"title":"Y. Ishizawa, The World's Oldest Plan of Angkor (PDF)","url":ISH},
 {"title":"Trent Walker on the Middle Khmer inscriptions, Udaya 15","url":WALKER},
 {"title":"Henri Mouhot, Travels (1864), vol. 1, Project Gutenberg","url":MOU1},
 {"title":"Émile Gsell and early photography at Angkor (PDF)","url":GSELL},
 {"title":"L. P. Briggs on the 1907 treaty (PDF)","url":BRIGGS},
 {"title":"Bouillevaux, 'Ma visite aux ruines cambodgiennes en 1850' (Angkor Database)","url":BOU2},
]

intro=[
 "Angkor Wat appears in European books as a temple 'discovered' in the jungle by Henri Mouhot in 1860. The dated record says otherwise. In 1296 a Chinese envoy, Zhou Daguan, lived for eleven months in the Khmer capital beside it, when it was still the seat of kings; his account is this chapter's background. After the court moved south in the fifteenth century, the city of Angkor Thom emptied, but Angkor Wat never stopped being a Buddhist temple.",
 "The kings themselves came back. In 1546 Ang Chan had his artisans carve two great panels that the temple's builder had left blank; in 1577 and 1579 the queen mother and her son King Satha recorded in stone that he was restoring the temple, regilding its summit and presenting his newborn son there. Around 1586 a Portuguese Capuchin, António da Madalena, walked the ruins and described them to the chronicler Diogo do Couto in Goa, who never saw them; his chapter stayed in manuscript until 1958. Spanish friars put a garbled version into print in 1601 and 1604, together with guesses that Alexander or wandering Jews had built the place.",
 "Between 1566 and 1747 Khmer monks, officials and laywomen cut some forty dated inscriptions into the galleries: Buddha images given, slaves freed, manuscripts copied, sermons sponsored, a courtier's lament for his sons. In the same cloister, in 1632, a Japanese samurai named Morimoto Kazufusa wrote in ink his prayer for his parents, one of at least fourteen Japanese inscriptions; Japanese of his day believed the temple was Jetavana, the Buddha's own monastery, and drew a plan of it under that name. In 1668 a French missionary complained that pilgrims came to it from Siam, Pegu and Laos even in wartime.",
 "From 1795 Angkor lay in a province governed for Siam, and nineteenth-century visitors came with a governor's leave: the missionary Charles-Émile Bouillevaux in 1850, Mouhot in 1860, the photographer John Thomson and the French Mekong commission in 1866. Mouhot's posthumous book of 1864 made him famous as the discoverer, and Bouillevaux spent years protesting that the place had never been lost. In 1873 Louis Delaporte shipped crates of sculpture to France, now in the Musée Guimet. The treaty of 23 March 1907 returned the province to Cambodia, then a French protectorate, and in July 1908 Angkor had its first conservator.",
 "The record is uneven, and the form tags say so. The Khmer voices are stone inscriptions, not diaries, known through the editions of Coedès, Lewitz (Pou) and later scholars; the friar's words survive only through Couto; the Siamese governors speak only through European visitors; Zhou's and Mouhot's books were written up from notes. The claims that Angkor was 'lost' and 'found' appear here as dated positions of the people who made them, set beside the dated inscriptions of those who never left.",
]

cal=("Dates before October 1582 are Julian, as historians cite them (Zhou's embassy of 1296–97, given in the Yuan reign years Yuanzhen 2 and Dade 1, and the Khmer royal inscriptions of 1546–79 as converted by Coedès and Lewitz). The Middle Khmer inscriptions are dated mostly in the Śaka era (add 78: 1550 Śaka is 1628) or the Buddhist era, with lunar months such as Phalguna (February–March); where an inscription's year straddles two Western years the earlier is used and the range is shown. Japanese inscriptions use era years and lunisolar months: Keichō 17 is 1612, Kan'ei 9 is 1632, and Ishizawa equates the 20th day of the 1st month of Kan'ei 9 with about 28 February 1632 (another source says January); those conversions are marked approximate. Portuguese and Spanish writing after 1582, and all French and British material, is in the Gregorian calendar, which date_iso follows directly. Writing dates for Couto (c. 1599–1614) and the Japanese plan (c. 1632–36) are ranges.")

ch={"id":"angkor-1586","title":"Angkor Never Lost: Khmer Pilgrims, Portuguese Friars, a Japanese Pilgrim and Henri Mouhot",
 "short_title":"Angkor Never Lost",
 "subtitle":"Angkor Wat, Cambodia: royal restoration, pilgrims' inscriptions and European 'discovery', 1296–1908",
 "span":"1296–1908","intro":intro,"calendar_note":cal,"eyes":eyes,
 "entries":sorted(entries,key=lambda e:e["date_iso"]),
 "claims":claims,"convergences":convergences,"ties":ties,"threads_out":threads,"images":images,"further":further,
 "vantage_key":"0 = Khmer kings, donors and pilgrims who acted in and wrote on the temple; 1 = visitors on the site; 2 = officials and missionaries elsewhere in Cambodia or Siam; 3 = chroniclers writing from reports at a distance; 4 = not used."}
json.dump(ch,open(OUT,"w",encoding="utf-8"),ensure_ascii=False,indent=1)
ids={e["id"] for e in eyes}
for e in entries+claims: assert e["eye"] in ids,e
for c in convergences: assert all(x in ids for x in c["eyes"])
for t in ties: assert t["a"] in ids and t["b"] in ids
for e in eyes: assert len(e["short"])<=16,e["short"]
for e in entries: assert len(e["quote"].split())<=12
print(len(eyes),len(entries),len(claims),len(convergences),len(ties),len(threads),len(images),len(further))
