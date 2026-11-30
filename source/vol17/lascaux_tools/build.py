import json, sys

OUT = sys.argv[1]

CG = "https://archeologie.culture.gouv.fr/lascaux/en/"
DISC = CG + "discovery"
FOUR = CG + "four-discoverers"
INIT = CG + "initial-studies"
LAVALP = CG + "leon-laval-1885-1949"
BREUILP = CG + "father-henri-breuil-1877-1961"
COENP = CG + "simon-coencas-1927-2020"
SARRP = CG + "max-sarradet-1915-2006"
GLORYP = CG + "father-andre-glory-1906-1966"
THAONP = CG + "maurice-thaon-1910-after-1965"
WINDP = CG + "fernand-windels-1893-1954"
CAVEP = CG + "lascaux-cave"
DATEP = CG + "dating-figures-lascaux"
HOM_LB = "https://www.hominides.com/?p=13916"
HOM_INV = "https://www.hominides.com/?p=13881"
HOM_VIS = "https://www.hominides.com/?p=13981"
JUB = "https://docs.shap.fr/BSHAP/BSHAP_1990-lascaux.pdf"
DP = "https://www.culture.gouv.fr/en/content/download/251405/pdf_file/20161209_MCC-DP-Lascaux.pdf?version=1"
DRAC = "https://www.culture.gouv.fr/regions/drac-nouvelle-aquitaine/actualites/la-grotte-de-lascaux-nous-emerveille-depuis-80-ans"
HER = "https://www.herodote.net/La_Sixtine_de_la_Prehistoire_-article-1541.php"
RIDD = "https://cambridge.org/core/services/aop-cambridge-core/content/view/S0003598X00016185"
TIME63 = "https://time.com/archive/6812767/art-the-green-invader"
TIMEMORSE = "https://time.com/3879943"
MAL66 = "https://malraux.org/wp-content/uploads/2018/04/2BF_lascaux_13sep1966.pdf"
GROSS = "https://egqsj.copernicus.org/articles/2/68/1952/egqsj-2-68-1952.pdf"
FELIX = "https://collections.ushmm.org/search/catalog/bib239721"
EHRI = "https://portal.ehri-project.eu/units/us-005578-irn504457-irn86143"
ESPECT = "https://www.elespectador.com/el-magazin-cultural/murio-el-ultimo-de-los-descubridores-de-la-capilla-sixtina-de-la-prehistoria-article-902785/"
INA81 = "https://mediaclip.ina.fr/en/i19158045-shooting-in-the-lascaux-cave.html"
INA83 = "https://mediaclip.ina.fr/en/i19162077-a-camera-in-the-sistine-chapel-of-prehistory.html"
BRIDG = "https://bridgemanimages.com/fr/unknown-photographer/the-disouvreurs-de-la-grotte-marcel-ravidat-down-sitting-jacques-marsal-georges-agniel-and-simon/photograph/asset/4950615"
GAC = "https://artsandculture.google.com/asset/lascaux-montignac-caves/8wFTHcQrAzb9YA"
LII = "https://www.cambridge.org/core/journals/antiquity/article/lascaux-ii-a-faithful-copy/66F885F58AB6A87634D414C150F71D4E"

MONT = (45.0645, 1.1620)
CAVE = (45.0537, 1.1689)

ch = {
 "id": "lascaux-1940",
 "title": "The Painted Cave at Lascaux",
 "short_title": "Lascaux 1940",
 "subtitle": "Four boys, a schoolteacher, a priest and the painted cave above Montignac, Dordogne, 1940–1983",
 "span": "September 1940 – July 1983",
 "intro": [
  "In September 1940, three months after the armistice, Montignac on the Vézère lay in the unoccupied zone governed from Vichy. The town was full of refugees from the north. On the wooded hill of Lascaux above it, a hole beside a fallen tree was said locally to lead to an underground passage to the old manor. On Thursday 12 September an eighteen-year-old apprentice mechanic, Marcel Ravidat, came back to it with three younger boys: Jacques Marsal of Montignac, Georges Agniel, a Parisian visiting his grandmother, and Simon Coencas, a Jewish boy whose family had fled Montreuil in June. They widened the opening, slid down a cone of fallen earth and found, by lamplight, walls covered with painted animals.",
  "This chapter is not built from diaries. None of the four boys kept one, and the record of the first weeks is a set of dated letters, reports, lecture notices and newspaper items, most of them gathered by the Société historique et archéologique du Périgord for its 1990 jubilee volume and by later historians. The boys' own words survive as a short report Ravidat wrote at the schoolteacher Léon Laval's request a few weeks after the find, a letter Agniel wrote to Laval from Paris in October 1940, a report Marsal wrote in 1965, and radio, press and television interviews given decades later. Those later tellings are placed at the dates they were given, beside the 1940 record, so the reader can see how the story grew.",
  "The best-known retelling is the dog. In the version told for decades, a dog called Robot fell down the hole and the boys went in after it. The 1940 sequence was different. Ravidat's later accounts place a first visit to the hole on Sunday 8 September with other friends, when the dog scratched at the ground, and the descent on 12 September without the dog. In a 1983 radio interview he rejected the dog-in-the-hole story outright. Both dates appear below, and the dog story is labelled as legend.",
  "The adults arrived within days. Laval, a retired teacher and amateur archaeologist, entered the cave on 17 or 18 September. Maurice Thaon sketched it on the 19th and cycled to Brive to show the drawings to the Abbé Henri Breuil, France's leading authority on cave art, who came on 21 September with the Bouyssonie brothers, Dr André Cheynier and Denis Peyrony of Les Eyzies. Breuil's report was read to the Académie des inscriptions et belles-lettres in Paris on 11 October. The cave was listed as a historic monument in December 1940, and Breuil left France for Portugal and South Africa the same month. In 1942 Coencas's family was arrested in Paris. His parents were deported and murdered at Auschwitz. He and his sister were released from Drancy because of their age.",
  "After the war the cave was fitted with steps and doors and opened to the public on 14 July 1948. Ravidat and Marsal became its guides. Radiocarbon arrived in 1951, when Arnold and Libby's Chicago laboratory dated charcoal from the Shaft to about 15,500 years before present, the first of a long series of revisions. Up to 1,800 visitors a day breathed into a cave of about 1,500 cubic metres. Green algae appeared on the walls, and André Malraux, Minister of Cultural Affairs, closed the cave on 20 April 1963. It has stayed closed. The public now sees copies: Lascaux II, opened in July 1983, and later Lascaux IV."
 ],
 "calendar_note": "All dates are Gregorian. Two dates are given for the discovery. Sunday 8 September 1940 is the day Ravidat and other friends first found and probed the hole, according to his later accounts. Thursday 12 September 1940 is the day he and the three other boys went in and saw the paintings, the date the French state and most histories use. Later tellings (1965, 1983, 1986, 2016) are placed at the date they were given, not at the date of the events they describe. Where sources disagree on a day (the opening in July 1948, the closure decision in April 1963), both are noted.",
 "eyes": [],
 "entries": [],
 "convergences": [],
 "ties": [],
 "threads_out": [],
 "images": [],
 "claims": [],
 "further": [],
 "vantage_key": "0 = the four boys who found the cave; 1 = the first adults to enter and study it (Laval, Thaon, Breuil, Glory); 2 = the state and its conservators (the Monuments historiques service, Sarradet, Malraux); 3 = the press in France and abroad; 4 = distant scholars who knew the cave only through reports and samples (Riddell in Britain, Libby in Chicago)."
}

def eye(**k): ch["eyes"].append(k)

eye(id="ravidat", name="Marcel Ravidat", short="Ravidat", life="1922–1995",
    role="Apprentice mechanic of Montignac, aged 18 (some sources say 17) in September 1940; leader of the boys",
    side="Montignac townspeople, unoccupied (Vichy) zone", where="Montignac and the hill of Lascaux",
    lat=MONT[0], lon=MONT[1], vantage=0, vantage_label="discoverer, first down the shaft",
    form="report (1940, at Laval's request) and later interviews", language="French",
    authenticity="His two-page handwritten report, written a few weeks after the discovery at Laval's request, was never published in its original form; Laval had him reword it and a corrected second version survives in Laval's papers (published in part in 'Lascaux inconnu', 1979, and reproduced in the 1990 jubilee volume). His later accounts include a radio interview of August 1983. Later tellings differ in detail from the 1940 record.",
    bio="Ravidat led the party that went into the cave on 12 September 1940 and the next day lowered himself down the Shaft. He camped at the entrance to guard it until 1942, went to the Chantiers de la Jeunesse, joined the maquis in 1943, and from 1948 to 1963 guided visitors through the cave. He was the most consistent critic of the dog legend.",
    sources=[{"title": "Ministère de la Culture, 'The four discoverers'", "url": FOUR},
             {"title": "Hominidés, 'Les inventeurs de la grotte de Lascaux'", "url": HOM_INV},
             {"title": "Bulletin SHAP, Livre du jubilé de Lascaux 1940–1990 (1990)", "url": JUB}])

eye(id="marsal", name="Jacques Marsal", short="Marsal", life="1926–1989",
    role="Montignac boy, almost 15 in September 1940; later guide and guardian of the cave",
    side="Montignac townspeople", where="Montignac and the cave",
    lat=MONT[0], lon=MONT[1], vantage=0, vantage_label="discoverer, later the cave's keeper",
    form="later report (1965) and recollections", language="French",
    authenticity="His manuscript 'Rapport sur la découverte', dated 14 June 1965 (4 pages and a sketch), is in the Delluc archives. Historians credit his youthful retelling with spreading the dog story. No 1940 text by him has been found in the sources consulted.",
    bio="Marsal was the boy who told the schoolteacher Laval of the find. He guarded the cave with Ravidat until 1942, was arrested at the end of 1942 and sent to Germany for compulsory labour (STO), and from 1948 guided visitors. After the closure he stayed on as guardian and technical agent of the Monuments historiques until his death in 1989.",
    sources=[{"title": "Ministère de la Culture, 'The four discoverers'", "url": FOUR},
             {"title": "Hominidés, 'Les inventeurs de la grotte de Lascaux'", "url": HOM_INV},
             {"title": "Bulletin SHAP, Livre du jubilé de Lascaux (1990)", "url": JUB}])

eye(id="agniel", name="Georges Agniel (also spelled Agnel)", short="Agniel", life="1924–2012",
    role="Parisian schoolboy, about 15 or 16, spending the summer with his grandmother in Montignac",
    side="Visitor from the occupied zone", where="Montignac, then Paris (Nogent-sur-Seine family)",
    lat=MONT[0], lon=MONT[1],
    waypoints=[{"lat": MONT[0], "lon": MONT[1], "label": "Montignac, September 1940"},
               {"lat": 48.8566, "lon": 2.3522, "label": "Back at school in Paris, October 1940"}],
    vantage=0, vantage_label="discoverer, gone within a fortnight",
    form="dated letter (1940) and later recollections", language="French",
    authenticity="A letter from Agniel to Laval written in Paris on 8 October 1940 is cited by historians; its text was not seen for this chapter.",
    bio="Agniel was in the cave on 12 September and stayed about two weeks before going back to school in Paris in early October. He worked for Citroën and Thomson-Houston. He did not see his three companions again until November 1986.",
    sources=[{"title": "Hominidés, 'Les inventeurs de la grotte de Lascaux'", "url": HOM_INV},
             {"title": "Ministère de la Culture, 'The four discoverers'", "url": FOUR}])

eye(id="coencas", name="Simon Coencas", short="Coencas", life="1927–2020",
    role="Jewish boy from Montreuil, 13 in September 1940, a refugee in Montignac since June",
    side="Jewish refugee family from the Paris region",
    where="Montignac, then Paris; interned at Drancy in 1942",
    lat=MONT[0], lon=MONT[1],
    waypoints=[{"lat": 48.8638, "lon": 2.4485, "label": "Montreuil, home before June 1940"},
               {"lat": MONT[0], "lon": MONT[1], "label": "Refugee in Montignac, June–autumn 1940"},
               {"lat": 48.8566, "lon": 2.3522, "label": "Back in Paris, autumn 1940"},
               {"lat": 48.9234, "lon": 2.4552, "label": "Interned at Drancy, 1942"}],
    vantage=0, vantage_label="discoverer; later a survivor of Drancy",
    form="later testimony (interviews)", language="French",
    authenticity="Known from later interviews and testimony, including an oral history held by the United States Holocaust Memorial Museum (catalogued by EHRI) and press interviews such as one given to AFP at the end of 2016. No 1940 text by him is known.",
    bio="Coencas was the youngest of the four. A German ordinance of 27 September 1940 required Jews in the occupied zone to register, and the family went back to Paris. In 1942 they were arrested. His parents were deported to Auschwitz and murdered; he and his sister Éliette were released from Drancy through the Red Cross because they were under 16. He later ran a metal-salvage business in Montreuil and was the last of the four to die, on 2 February 2020.",
    sources=[{"title": "Ministère de la Culture, 'Simon Coencas (1927–2020)'", "url": COENP},
             {"title": "Oral history interview with Simon Coencas (USHMM, via EHRI portal)", "url": EHRI},
             {"title": "El Espectador, obituary, 3 February 2020", "url": ESPECT}])

eye(id="laval", name="Léon Laval", short="Laval", life="1885–1949",
    role="Retired schoolteacher (retired 1934) and amateur archaeologist in Montignac; later the cave's official representative",
    side="Montignac; Société historique et archéologique du Périgord (SHAP)",
    where="Montignac", lat=MONT[0], lon=MONT[1], vantage=1,
    vantage_label="first adult in the cave; its keeper of the key",
    form="dated letters and papers", language="French",
    authenticity="Laval's papers were published in part in 'Lascaux inconnu' (1979). His letter of 24 September 1940 to the president of SHAP is cited by historians. A biography by François Laval, 'Mon père, l'homme de Lascaux', appeared in 2006.",
    bio="Laval had taught several of the boys. Told of the find on 16 September, he went into the cave within two days, asked Ravidat for a written report, and alerted the specialists. He kept the only key, guided wartime visitors until early 1944, and represented the Monuments historiques at Lascaux until the 1948 opening.",
    sources=[{"title": "Ministère de la Culture, 'Léon Laval (1885–1949)'", "url": LAVALP},
             {"title": "Hominidés, 'Léon Laval et Henri Breuil à Lascaux'", "url": HOM_LB}])

eye(id="thaon", name="Maurice Thaon", short="Thaon", life="1910–after 1965",
    role="Recently demobilised artist living in Périgord; Breuil's draughtsman at Lascaux until 1946",
    side="Breuil's circle", where="Lascaux and Brive",
    lat=CAVE[0], lon=CAVE[1],
    waypoints=[{"lat": CAVE[0], "lon": CAVE[1], "label": "Lascaux, 19 September 1940"},
               {"lat": 45.1589, "lon": 1.5321, "label": "Brive, 20 September 1940"}],
    vantage=1, vantage_label="the first to draw the paintings",
    form="drawings and undated manuscripts", language="French",
    authenticity="His sketches and later manuscripts (undated, about 1941) are cited in the 1990 jubilee volume. His large colour copies were set aside by Breuil in 1948.",
    bio="Thaon had known Breuil since childhood. He sketched the cave on 19 September 1940 and the next day cycled to Brive to show Breuil, which brought Breuil to Montignac. Over the next six years he made tracings, colour drawings and photographs that Breuil later disowned.",
    sources=[{"title": "Ministère de la Culture, 'Maurice Thaon (1910–after 1965)'", "url": THAONP},
             {"title": "Bulletin SHAP, Livre du jubilé de Lascaux (1990)", "url": JUB}])

eye(id="breuil", name="Abbé Henri Breuil", short="Breuil", life="1877–1961",
    role="Catholic priest and prehistorian, professor at the Collège de France, aged 63; the leading authority on cave art",
    side="French prehistoric science", where="Brive, Montignac, then Portugal and South Africa",
    lat=CAVE[0], lon=CAVE[1],
    waypoints=[{"lat": 45.1846, "lon": 0.7214, "label": "Périgueux, August 1940"},
               {"lat": 45.1440, "lon": 1.3040, "label": "Bossuet school, with the Bouyssonie brothers, September 1940"},
               {"lat": CAVE[0], "lon": CAVE[1], "label": "Lascaux, 21 September – 13 December 1940"},
               {"lat": 38.7223, "lon": -9.1393, "label": "Lisbon, 1941"}],
    vantage=1, vantage_label="the expert who authenticated the cave",
    form="reports, lectures and dated letters; later book (1952)", language="French",
    authenticity="His report to the Académie des inscriptions et belles-lettres (read 11 October 1940) and his 1952 book 'Quatre cents siècles d'art pariétal' are published. His 1940 letters are quoted in the 1990 jubilee volume. A later claim that he left Paris under threat of arrest by the Germans may be a reconstruction.",
    bio="Breuil had settled the debate over Palaeolithic cave art at the start of the century. He reached Lascaux on 21 September 1940, worked there on and off until 13 December, directed the first drawings and photographs, and then left France for six years. His phrase comparing Lascaux to Versailles, with Altamira as the capital, travelled abroad quickly.",
    sources=[{"title": "Ministère de la Culture, 'Father Henri Breuil (1877–1961)'", "url": BREUILP},
             {"title": "Hominidés, 'Léon Laval et Henri Breuil à Lascaux'", "url": HOM_LB}])

eye(id="glory", name="Abbé André Glory", short="Glory", life="1906–1966",
    role="Priest and prehistorian; CNRS researcher in charge of recording Lascaux's engravings, 1952–1963",
    side="French prehistoric science (CNRS)", where="Lascaux", lat=CAVE[0], lon=CAVE[1],
    vantage=1, vantage_label="the cave's recorder through the tourist years",
    form="tracings, reports and press interviews", language="French",
    authenticity="His tracings are largely unpublished. Press interviews in Sud-Ouest (27 July 1956; 27 September 1963) are cited in the 1990 jubilee volume.",
    bio="Glory visited the cave on 24 September 1940, but his real work began in 1952, when Breuil handed him the study of the engravings. Working around the tourist hours, he identified nearly 1,500 images and found a decorated sandstone lamp at the bottom of the Shaft. He died in a car accident in 1966.",
    sources=[{"title": "Ministère de la Culture, 'Father André Glory (1906–1966)'", "url": GLORYP},
             {"title": "Bulletin SHAP, Livre du jubilé de Lascaux (1990)", "url": JUB}])

eye(id="state", name="The French state: Monuments historiques service and Ministry", short="The state",
    life="", role="The administration that listed, fitted out, opened and closed the cave",
    side="Vichy administration (1940); Fourth and Fifth Republics", where="Paris and Périgueux",
    lat=48.8566, lon=2.3522, vantage=2, vantage_label="official records",
    form="official records (listing, opening, closure)", language="French",
    authenticity="Dates are taken from the Ministry of Culture's own published chronology (2016 press kit; Lascaux website). The day of the December 1940 listing is commonly given as 27 December; the ministry's chronology gives only the month.",
    bio="The cave was listed as a historic monument within four months of its discovery, under the Vichy regime. The same service ran the 1947–48 works, the opening, the air-regeneration plant of 1958, and the closure of 1963. The state acquired the cave from its private owners in 1972.",
    sources=[{"title": "Ministère de la Culture, Lascaux IV press kit (December 2016), chronology", "url": DP},
             {"title": "DRAC Nouvelle-Aquitaine, 'La grotte de Lascaux nous émerveille depuis 80 ans' (2020)", "url": DRAC}])

eye(id="sarradet", name="Max Sarradet", short="Sarradet", life="1915–2006",
    role="Curator of the cave (1955–1981) and of historic monuments in Aquitaine",
    side="Monuments historiques", where="Périgueux and Lascaux", lat=45.1846, lon=0.7214,
    vantage=2, vantage_label="the conservator who raised the alarm",
    form="official reports (summarised)", language="French",
    authenticity="Known from the Ministry of Culture's biography and the history of the 1963 committee; his reports are summarised, not seen.",
    bio="Sarradet watched the effect of mass tourism on the walls. In 1960 he warned Malraux that visitor numbers threatened the paintings, and after a scientific committee reported in early 1963 he persuaded the minister to close the cave. He was secretary-general of that committee until 1976.",
    sources=[{"title": "Ministère de la Culture, 'Max Sarradet (1915–2006)'", "url": SARRP}])

eye(id="malraux", name="André Malraux", short="Malraux", life="1901–1976",
    role="Writer; Minister of State for Cultural Affairs, 1959–1969",
    side="French government (Fifth Republic)", where="Paris", lat=48.8566, lon=2.3522,
    vantage=2, vantage_label="the minister who closed the cave",
    form="ministerial decisions and a written parliamentary answer", language="French",
    authenticity="His written answer to a deputy's question, printed in Le Monde on 13 September 1966, is reproduced by malraux.org. A story that he hid weapons in the cave in 1944 is regarded by historians as imagined.",
    bio="Malraux ordered the closure of April 1963 that made Lascaux a founding case of preventive conservation. Three years later he told Parliament the cave could not reopen on the old terms.",
    sources=[{"title": "Le Monde, 13 September 1966, 'Fermeture de la grotte de Lascaux' (malraux.org)", "url": MAL66}])

eye(id="press", name="The press (Courrier du Centre, L'Illustration, LIFE, TIME)", short="The press",
    life="", role="Newspapers and magazines in France and the United States",
    side="French regional and national press; American magazines", where="Limoges, Paris, New York",
    lat=45.8336, lon=1.2611,
    waypoints=[{"lat": 45.8336, "lon": 1.2611, "label": "Limoges: Le Courrier du Centre, 28 September 1940"},
               {"lat": 48.8566, "lon": 2.3522, "label": "Paris: L'Illustration, 4 January 1941"},
               {"lat": 40.7128, "lon": -74.0060, "label": "New York: LIFE (1947) and TIME (1963)"}],
    vantage=3, vantage_label="reporters, near and far",
    form="newspaper and magazine reports", language="French and English",
    authenticity="The 1940–41 French articles are known from the 1990 jubilee volume, which reproduces them; their text was not seen for this chapter. LIFE (24 February 1947) and TIME (5 July 1963) are summarised from TIME's own archive pages. All are post-1928 and are digested, not quoted.",
    bio="The cave reached print within a fortnight, in a regional paper under wartime censorship, and in the national weekly L'Illustration by January 1941. After the war Ralph Morse's colour photographs in LIFE introduced the paintings to American readers, and in 1963 TIME followed the green algae that closed the cave.",
    sources=[{"title": "TIME, 'Never-before published photos of Lascaux' (Ralph Morse for LIFE)", "url": TIMEMORSE},
             {"title": "TIME, 5 July 1963, 'Art: The Green Invader'", "url": TIME63}])

eye(id="riddell", name="W. H. Riddell", short="Riddell", life="",
    role="British contributor to the archaeological journal Antiquity",
    side="British archaeology", where="Britain (exact place not established)",
    lat=51.5074, lon=-0.1278, vantage=4, vantage_label="abroad, by report in wartime",
    form="journal note", language="English",
    authenticity="'Cave-Paintings, Lescaux', Antiquity 16, no. 64 (December 1942), pp. 359–360. Published after 1928, so digested, not quoted.",
    bio="Riddell's two-page note is one of the first English-language scholarly notices of the cave, written while France was occupied and relying on Breuil's report. It spells the name 'Lescaux' and repeats Breuil's dating of the paintings to the late Aurignacian.",
    sources=[{"title": "W. H. Riddell, 'Cave-Paintings, Lescaux', Antiquity 16 (1942)", "url": RIDD}])

eye(id="libby", name="Willard F. Libby (with James R. Arnold)", short="Libby", life="1908–1980",
    role="Chemist at the University of Chicago's Institute for Nuclear Studies; inventor of radiocarbon dating",
    side="American science", where="Chicago", lat=41.7897, lon=-87.5997,
    vantage=4, vantage_label="a laboratory an ocean away",
    form="published list of dates", language="English",
    authenticity="The Lascaux result (sample 406, charcoal) appears in Arnold and Libby's 1951 lists of radiocarbon dates and was reprinted in reviews the same year (e.g. Hugo Gross, Eiszeit und Gegenwart, received September 1951). Not a US-government publication, so digested.",
    bio="Libby's method turned a lump of charcoal from the foot of the Shaft into a number. The Lascaux date was among the first Palaeolithic results the method produced, and it began a sequence of revisions that continued into the 2020s.",
    sources=[{"title": "Ministère de la Culture, 'Dating the figures of Lascaux'", "url": DATEP},
             {"title": "H. Gross, 'Die Radiokarbon-Methode…', Eiszeit und Gegenwart 2 (1952)", "url": GROSS}])

# ---------------- entries
E = ch["entries"]
def en(date_iso, date_display, precision, eye, place, headline, digest, confidence, source_note, quote=""):
    E.append(dict(date_iso=date_iso, date_display=date_display, precision=precision, eye=eye, place=place,
                  headline=headline, digest=digest, quote=quote, confidence=confidence, source_note=source_note))

en("1940-06", "June 1940", "month", "coencas", "Montreuil to Montignac",
   "A Jewish family from Montreuil takes refuge in the south",
   "As the German army reached Paris, the Coencas family left Montreuil and settled in Montignac, in what became the unoccupied zone. Simon was thirteen. In Montignac he fell in with a group of local boys, among them Marcel Ravidat and Jacques Marsal.",
   "verified", "Ministère de la Culture, Coencas biography; Hominidés, 'Les inventeurs'.")

en("1940-08-19", "19 August 1940", "day", "breuil", "Périgueux",
   "Breuil, injured in one eye, is treated in Périgueux",
   "Breuil had come south ahead of the German advance. An injury to one eye, received at the Liveyre cave, sent him to a clinic in Périgueux, where he stayed with relatives. On 7 September he went back to Les Eyzies to show the district to Maurice Thaon and then lodged with the Bouyssonie brothers at the Bossuet school. He was within a day's travel of Montignac when the cave was found.",
   "verified", "Hominidés, 'Léon Laval et Henri Breuil à Lascaux', chronology.")

en("1940-09-08", "Sunday 8 September 1940", "day", "ravidat", "Lascaux hill",
   "First visit to the hole, with other friends and a dog",
   "In Ravidat's later accounts, he was on the Lascaux hill on Sunday 8 September with three other friends (Jean Clauzel, Louis Périer and Maurice Queyroi) when his dog scratched at a hollow where a tree had fallen. Dropping stones, he judged that a second opening led a long way down. Without tools, he put off going in. This first visit is known only from his later tellings, including a 1983 radio interview.",
   "approx", "Hominidés, 'Les inventeurs'; Ravidat's 1983 interview as summarised in the 1990 jubilee volume; Ministère de la Culture, 'The discovery' (return 'four days later').")

en("1940-09-12", "Thursday 12 September 1940", "day", "ravidat", "Inside the cave",
   "Ravidat slides down into the dark and finds the paintings",
   "Ravidat came back, without the dog, with Marsal, Agniel and Coencas. They widened the hole with a knife and tools, and he slid down a narrow vertical opening onto a slope of fallen earth. The boys followed a passage of about 30 metres and, by the light of a makeshift lamp, saw the first painted animals in what is now called the Axial Gallery. His report of a few weeks later describes the find plainly, in the words of an eighteen-year-old.",
   "verified", "Ministère de la Culture, 'The discovery'; Ravidat's 1940 report as described in the 1990 jubilee volume.")

en("1940-09-12", "Thursday 12 September 1940", "day", "marsal", "Inside the cave",
   "Marsal, almost fifteen, follows Ravidat down the slope",
   "Marsal was one of the three younger boys who followed Ravidat in. In later life he was the discoverer most often asked to tell the story, and historians trace the version in which the dog fell into the hole and was rescued to his youthful retellings. His own written report on the discovery dates only from 1965.",
   "verified", "Hominidés, 'Les inventeurs'; 1990 jubilee volume (Marsal's 1965 report).")

en("1940-09-12", "Thursday 12 September 1940", "day", "agniel", "Inside the cave",
   "A Parisian on holiday goes underground",
   "Agniel, from a family of Nogent-sur-Seine and spending the summer with his grandmother in Montignac, was the third boy down. He would be the first of the four to leave: within a fortnight he went back to school in occupied Paris.",
   "verified", "Hominidés, 'Les inventeurs'; Ministère de la Culture, 'The four discoverers'.")

en("1940-09-12", "Thursday 12 September 1940", "day", "coencas", "Inside the cave",
   "The youngest boy sees the walls covered with animals",
   "Coencas, aged thirteen, was the fourth. In interviews late in life he said the boys had been looking for the underground passage that local talk said ran to the old manor, and that what they found was so large and so striking that they panicked. He said he could still picture the shape of the cave and almost draw it from memory.",
   "verified", "Ministère de la Culture, Coencas biography; AFP interview of late 2016 as reported by El Espectador, 3 February 2020. These are later recollections placed at the event.")

en("1940-09-13", "Friday 13 September 1940", "day", "ravidat", "The Shaft",
   "With a rope, Ravidat goes down the Shaft",
   "The boys came back the next day with a rope and lamps. Ravidat lowered himself into the Shaft, the deepest part of the cave, and found the scene of a man facing a wounded bison. Over the next two days the four, joined by Simon's younger brother Maurice, explored further with carbide lamps and picks. Accounts disagree on the depth he climbed down: the ministry gives about 8 metres, other histories about 5.",
   "verified", "Ministère de la Culture, 'The discovery'; Hominidés, 'Les inventeurs'.")

en("1940-09-16", "Monday 16 September 1940", "day", "marsal", "Montignac",
   "On a gendarme's advice, Marsal tells the old schoolteacher",
   "After four days of keeping the cave to themselves and a few friends, the boys decided they needed an adult. On the advice of a gendarme, Marsal went to Léon Laval's house at lunchtime and told him what they had found.",
   "verified", "Hominidés, 'Les inventeurs'; Hominidés, 'Léon Laval et Henri Breuil'.")

en("1940-09-16", "Monday 16 September 1940", "day", "laval", "Montignac",
   "Laval hears the boys' story and asks for drawings",
   "Laval had been away on the 15th. Told of the find by Marsal, he was cautious: a local man, Georges Estréguil, made drawings of the paintings, which reached Laval the next day. He asked Ravidat to write a report of what had happened.",
   "verified", "Hominidés, 'Léon Laval et Henri Breuil', chronology and notes.")

en("1940-09-17", "17 or 18 September 1940", "range", "laval", "Inside the cave",
   "The first adult expert goes in",
   "Laval entered the cave on the afternoon of the 17th or the morning of the 18th; the Ministry of Culture gives the 18th. He recognised at once that the paintings were prehistoric and of the first importance, and he collected flints and bone tools from the floor. He became the cave's protector, keeping its only key in his pocket or on a nail at home.",
   "verified", "Hominidés, 'Léon Laval et Henri Breuil'; Ministère de la Culture, 'The discovery'; Hominidés, 'Parmi les premiers visiteurs'.")

en("1940-09-19", "19 September 1940", "day", "thaon", "Inside the cave",
   "Thaon sketches the paintings",
   "Maurice Thaon, an artist recently released from the army, went into the cave and made sketches of the painted animals. He knew Breuil was staying near Brive, and decided that the abbé must see them.",
   "verified", "Ministère de la Culture, Thaon biography; 1990 jubilee volume.")

en("1940-09-20", "20 September 1940", "day", "thaon", "Brive",
   "A bicycle ride to Brive brings Breuil",
   "Thaon cycled to Brive with his sketches and showed them to Breuil, whom he had known since childhood. Breuil arranged to come to Montignac the next day.",
   "verified", "1990 jubilee volume; Ministère de la Culture, Thaon biography.")

en("1940-09-21", "Saturday 21 September 1940", "day", "breuil", "Lascaux",
   "Breuil arrives and authenticates the cave",
   "Breuil arrived with the abbés Jean and Amédée Bouyssonie and Dr André Cheynier; the ministry also names Denis Peyrony, curator of the prehistory museum at Les Eyzies. He spent three days examining the cave, starting tracings in the Chamber of the Felines on the 22nd, and judged the paintings authentic and of the highest quality. He stayed in the district, working at the cave on and off, until mid-December.",
   "verified", "Ministère de la Culture, 'Initial studies' and Breuil biography; Hominidés, 'Léon Laval et Henri Breuil'.")

en("1940-09-21", "Saturday 21 September 1940", "day", "ravidat", "Lascaux",
   "The boys become guides to the experts",
   "Ravidat and Marsal led the visiting scholars through the cave. In the following weeks they camped at the entrance to keep the curious out, and later helped Breuil's team with the drawing and photography. According to André Glory, about 1,500 people came in a single week that autumn.",
   "verified", "Ministère de la Culture, 'The four discoverers'; Hominidés, 'Les inventeurs' (citing Glory).")

en("1940-09-23", "23–28 September 1940", "range", "breuil", "Bossuet school, near Brive",
   "Breuil writes his report for the Académie",
   "Back at the Bossuet school with the Bouyssonie brothers, Breuil wrote up his examination for the Académie des inscriptions et belles-lettres in Paris. The Bouyssonies published their own account in the bulletin of the Corrèze scientific and archaeological society the same year.",
   "verified", "Hominidés, 'Léon Laval et Henri Breuil'; 1990 jubilee volume bibliography.")

en("1940-09-24", "24 September 1940", "day", "laval", "Montignac",
   "Laval writes to the Périgord historical society",
   "Laval announced the discovery by letter to the president of the Société historique et archéologique du Périgord, saying that Dr Cheynier would follow with a formal communication. The letter conveys his great enthusiasm.",
   "verified", "Hominidés, 'Léon Laval et Henri Breuil', citing Laval's letter.")

en("1940-09-24", "24 September 1940", "day", "glory", "Lascaux",
   "A young priest-archaeologist makes his first visit",
   "André Glory visited the cave twelve days after the discovery, though he was not part of Breuil's team. Twelve years later the study of its engravings would become his life's work.",
   "verified", "1990 jubilee volume.")

en("1940-09-27", "27 September 1940", "day", "coencas", "Montignac, then Paris",
   "A German ordinance sends the family back to Paris",
   "A German ordinance dated 27 September 1940 required Jews in the occupied zone to register. Soon after the discovery, the Coencas family went back to the Paris region. The ministry's biography links their return to this order. Simon took no further part in the work at Lascaux.",
   "approx", "Ministère de la Culture, Coencas biography; Hominidés, 'Les inventeurs'. The day of departure is not recorded.")

en("1940-09-28", "28 September 1940", "day", "press", "Limoges",
   "The first newspaper report",
   "Le Courrier du Centre, a regional daily, carried one of the first press reports of the discovery, sixteen days after the boys went in. It appeared under wartime censorship, in a paper read across the Limousin and Périgord.",
   "verified", "1990 jubilee volume, which reproduces the article (fig. 12). The text was not seen.")

en("1940-10", "Autumn 1940 (a few weeks after the discovery)", "month", "ravidat", "Montignac",
   "Ravidat writes his report, and Laval corrects it",
   "At Laval's request, Ravidat wrote a two-page account of the discovery. Laval advised him to rework it, and a second version with Laval's corrections survives. A historian later called the first version a little naïve but truthful. The original was never published as written.",
   "approx", "1990 jubilee volume (figs. 6–9); Hominidés, 'Les inventeurs'. The exact date is not recorded.")

en("1940-10-08", "8 October 1940", "day", "agniel", "Paris",
   "Agniel writes to Laval from occupied Paris",
   "Back at school in Paris, across the demarcation line, Agniel wrote to Laval. The letter is the only dated 1940 text by one of the boys other than Ravidat's report.",
   "verified", "Hominidés, 'Les inventeurs', citing the letter. Its contents were not seen.")

en("1940-10-11", "11 October 1940", "day", "breuil", "Paris (Académie des inscriptions et belles-lettres)",
   "Breuil's report is read in Paris",
   "Breuil's report on Lascaux was read to the Académie des inscriptions et belles-lettres in occupied Paris while he stayed in the south. It placed the cave among the great painted caves of Europe and was the source for the first notices abroad.",
   "verified", "Hominidés, 'Léon Laval et Henri Breuil'; 1990 jubilee volume bibliography.")

en("1940-10-22", "22–31 October and 7–12 November 1940", "range", "thaon", "Inside the cave",
   "Drawing and photography begin under Breuil",
   "From the château of Puy-Robert, where he had moved on 14 October, Breuil directed Thaon's drawings and the first photographs, taken by Fernand Windels, a refugee from Paris who had settled in Montignac. Ravidat and Marsal assisted. Thaon's work continued until 1946.",
   "verified", "Hominidés, 'Léon Laval et Henri Breuil'; Ministère de la Culture, 'Initial studies' and Windels biography.")

en("1940-12-12", "12 December 1940", "day", "laval", "Montignac town hall",
   "Laval presents Breuil's lecture to the town",
   "In the municipal hall at Montignac, Laval introduced a lecture by Breuil on the cave, given in aid of the Secours national, Vichy's relief charity.",
   "verified", "Hominidés, 'Léon Laval et Henri Breuil'.")

en("1940-12-13", "13 December 1940", "day", "breuil", "Montignac to Brive and Toulouse",
   "Breuil leaves Lascaux, and France",
   "Breuil left Montignac by way of Brive, where he lectured on 15 December, and Toulouse, on a journey that took him to Lisbon by April 1941 and on to South Africa. He did not see the cave again until 1945. The same day, at Vichy, Pierre Laval was dismissed from the government.",
   "verified", "Hominidés, 'Léon Laval et Henri Breuil'; 1990 jubilee volume.")

en("1940-12-27", "December 1940 (commonly given as 27 December)", "day", "state", "Paris / Vichy",
   "The cave is listed as a historic monument",
   "Less than four months after the discovery, the cave was listed (classée) as a historic monument, giving the state control over access and works. The ministry's chronology gives the month; the day is given by other histories.",
   "approx", "Ministry of Culture press kit (2016), chronology (December 1940); Hérodote.net (27 December).")

en("1941-01-04", "4 January 1941", "day", "press", "Paris",
   "L'Illustration brings the cave to a national readership",
   "The Paris weekly L'Illustration published an article on the cave by Marcel Ichac, one of the first illustrated reports for a national audience.",
   "verified", "1990 jubilee volume (two citations).")

en("1941-05", "May 1941", "month", "laval", "Montignac",
   "Laval becomes the state's delegate at the cave",
   "With Denis Peyrony's support, Laval was appointed official delegate for the cave, and in April 1943 a correspondent of the CNRS historic monuments commission. He went on guiding visitors through the war until early 1944.",
   "verified", "Hominidés, 'Léon Laval et Henri Breuil'.")

en("1942", "1942", "year", "coencas", "Paris; Drancy",
   "Arrest, Drancy, and his parents' deportation",
   "In 1942 the Coencas family was arrested in Paris and interned at Drancy. Simon, then about fifteen, and his sister Éliette were released through the Red Cross because they were under sixteen. Their parents were deported to Auschwitz and murdered. He spoke of this in later testimony, including an oral history for the United States Holocaust Memorial Museum.",
   "verified", "Ministère de la Culture, Coencas biography; USHMM catalogue record for Thierry Félix's 2008 book based on the discoverers' testimony; EHRI catalogue entry for the oral history.")

en("1942-12", "End of 1942", "month", "marsal", "Montignac to Germany",
   "Marsal is taken for forced labour in Germany",
   "Marsal, who had camped at the cave with Ravidat until 1942, was arrested at the end of the year and sent to Germany under the compulsory labour scheme (STO). Ravidat avoided it and in June 1943 joined the maquis.",
   "approx", "Hominidés, 'Les inventeurs'; USHMM catalogue record (Félix, 2008).")

en("1942-12", "December 1942", "month", "riddell", "Britain",
   "A British journal notes a new painted cave in occupied France",
   "In a short note in Antiquity, Riddell reported a previously unknown painted cave found in the Dordogne in September 1940, which he spelled Lescaux. Relying on Breuil, he repeated the comparison of Altamira to a capital and Lascaux to a Versailles, and Breuil's view that the paintings were late Aurignacian. He listed horses, many cattle, bison and a saiga antelope head, and no mammoth or reindeer.",
   "verified", "W. H. Riddell, Antiquity 16 (December 1942), pp. 359–360 (Cambridge Core extract).")

en("1947-02-24", "24 February 1947", "day", "press", "New York",
   "LIFE prints the first colour photographs",
   "LIFE published a handful of photographs taken in the cave by Ralph Morse of its Paris bureau, the first professional photographs of the paintings. They introduced Lascaux to American readers before the cave was open to the public, and they repeated the story of the boys and their dog.",
   "verified", "TIME, Ralph Morse photo feature (2010).")

en("1948-07-14", "14 July 1948", "day", "state", "Lascaux",
   "The cave opens to the public",
   "After works in 1947–48 that cut steps, lowered floors and fitted doors at the entrance, the cave opened to visitors on 14 July 1948. Three ministers came for the official inauguration on 26 September. One local historian gives the opening as 13 July.",
   "verified", "Ministry of Culture press kit (2016); Hominidés, 'Parmi les premiers visiteurs'; 1990 jubilee volume (Roussot, 13 July).")

en("1948-07-14", "July 1948", "month", "marsal", "Lascaux",
   "The two discoverers become the cave's guides",
   "Ravidat and Marsal began work as guides, leading groups through the cave they had found eight years earlier. They would do it for fifteen years, until the closure.",
   "verified", "Hominidés, 'Les inventeurs'; Ministère de la Culture, 'The four discoverers'.")

en("1948-08", "August 1948", "month", "laval", "Montignac",
   "Laval publishes the first visitors' brochure",
   "With the cave open, Laval published the first brochure for visitors. It was his last contribution: he died the following year. His book 'La caverne peinte de Lascaux' appeared posthumously in 1954.",
   "verified", "Hominidés, 'Léon Laval et Henri Breuil'; 1990 jubilee volume.")

en("1948", "1948", "year", "breuil", "Dundo, Angola (preface)",
   "From Angola, Breuil prefaces the first photographic book",
   "Fernand Windels and Annette Laming published 'Lascaux, chapelle Sixtine de la préhistoire', with Windels's photographs. Breuil sent the preface from Dundo in Angola. In it he set aside Thaon's years of drawings, a decision Thaon never accepted.",
   "verified", "1990 jubilee volume; Ministère de la Culture, Windels and Thaon biographies.")

en("1949-09-02", "2–7 September 1949", "range", "breuil", "The Shaft",
   "Breuil digs at the foot of the Shaft, looking for a grave",
   "With Séverin Blanc, Breuil excavated briefly at the bottom of the Shaft, in the hope of finding a burial beneath the scene of the man and the bison. No grave was found, but charcoal from the excavation was sent for dating.",
   "verified", "Hominidés, 'Léon Laval et Henri Breuil'; Ministère de la Culture, 'Initial studies' and 'Dating the figures'.")

en("1951-02", "1951", "month", "libby", "Chicago",
   "A number from charcoal: about 15,500 years",
   "In their published list of radiocarbon dates, Arnold and Libby gave the charcoal from the Lascaux Shaft (sample 406) an age of 15,516 years before present, plus or minus 900. It was one of the first Palaeolithic dates the new method produced. Later work pushed the age back several thousand years.",
   "approx", "Ministère de la Culture, 'Dating the figures'; H. Gross, Eiszeit und Gegenwart 2 (1952), listing sample 406 as 13,566 ± 900 BC. The month is approximate.")

en("1952", "1952", "year", "breuil", "Paris",
   "Breuil publishes 'Four Hundred Centuries of Cave Art'",
   "Breuil's survey of cave art gave Lascaux a central place. The same year he handed the study of the cave's engravings to André Glory.",
   "verified", "Ministère de la Culture, Breuil biography.")

en("1956-08-14", "14 August 1956", "day", "breuil", "Lascaux",
   "Breuil nearly faints in the cave's air",
   "On a visit at the height of the tourist season, Breuil wrote that the cave's atmosphere was so bad he nearly fainted. Measurements from 1950 had already found carbon dioxide at 5.5 grams per cubic metre.",
   "verified", "Hominidés, 'Léon Laval et Henri Breuil'; 1990 jubilee volume (Chevé measurement).")

en("1960-07-08", "8 July 1960", "day", "glory", "Bottom of the Shaft",
   "A carved sandstone lamp at the foot of the Shaft",
   "Excavating where Breuil had dug, Glory found a pink sandstone lamp with incised decoration at the bottom of the Shaft. By 1963 he had identified nearly 1,500 images and made about 120 square metres of tracings, working around the visitors.",
   "verified", "1990 jubilee volume; Ministère de la Culture, Glory biography.")

en("1960", "1960", "year", "sarradet", "Lascaux",
   "Green spots, and a warning to the minister",
   "Green spots were first recorded on the walls in 1960; the discoverer-guides are said to have pointed out algae even earlier, in 1958–59. That year Sarradet warned Malraux that the flow of visitors, by then around 100,000 a year, threatened the paintings.",
   "verified", "Ministère de la Culture, Sarradet biography and 'The four discoverers'; press kit (2016).")

en("1963-03", "March 1963", "month", "sarradet", "Paris",
   "A scientific committee is set up",
   "A committee to study and preserve the cave was formed. Its first report recommended keeping visitors out while the causes of the damage were studied. Sarradet became its secretary-general.",
   "verified", "Ministère de la Culture, Sarradet biography.")

en("1963-04-20", "20 April 1963", "day", "malraux", "Paris",
   "Malraux closes the cave to the public",
   "On the committee's advice and Sarradet's urging, Malraux ordered the cave closed to visitors. One account dates his decision to 17 April and the closure to the 20th. It was presented as a temporary measure.",
   "verified", "Ministry of Culture press kit (2016); Sarradet biography; 1990 jubilee volume (17 April).")

en("1963-04-20", "April 1963", "month", "marsal", "Lascaux",
   "The guide becomes the guardian",
   "With the public shut out, Marsal stayed on as the cave's guardian. From 1964 until his death in 1989 he was a technical agent of the Monuments historiques at the cave.",
   "verified", "Ministère de la Culture, 'The four discoverers'; Hominidés, 'Les inventeurs'.")

en("1963-07-05", "5 July 1963", "day", "press", "New York",
   "TIME counts the green colonies",
   "TIME reported that the guards had first noticed green spots in 1960, that there were 15 colonies by 1962 and 93 by mid-1963, and that the controls meant to protect the cave had let in unfiltered air. The biologist Pierre Grassé warned that drying the cave would kill the algae but also flake away the paintings, and that the cave was being photographed in detail so it could be rebuilt.",
   "verified", "TIME, 5 July 1963, 'Art: The Green Invader'.")

en("1963-09-27", "27 September 1963", "day", "glory", "Dordogne (Sud-Ouest newspaper)",
   "Glory talks to the press after the closure",
   "Five months after the closure, Glory gave an interview to Léo Magne of Sud-Ouest about the cave and his work there. He continued to record its engravings until his death in a road accident in July 1966.",
   "verified", "1990 jubilee volume (press list). The interview's content was not seen.")

en("1965-06-14", "14 June 1965", "day", "marsal", "Montignac",
   "Marsal writes his report on the discovery",
   "Twenty-five years on, Marsal wrote a four-page 'Rapport sur la découverte' with a sketch. It is his fullest written account, and it postdates the dog story he had helped to spread.",
   "verified", "1990 jubilee volume (Delluc archives).")

en("1966-09-13", "13 September 1966", "day", "malraux", "Paris (Le Monde)",
   "Malraux tells Parliament the cave cannot reopen as before",
   "Answering a deputy's written question, Malraux said the green algae had been eliminated but a second, irreversible 'white disease' of calcite growth had followed. After eighteen months of study and nearly 2 million francs, the cave was saved as a historic monument but could not reopen on the old terms: it was too small for the crowds.",
   "verified", "Le Monde, 13 September 1966, as reproduced by malraux.org.")

en("1983-07-18", "18 July 1983", "day", "state", "Montignac",
   "Lascaux II, a copy, opens",
   "Lascaux II, a facsimile of the Hall of the Bulls and the Axial Gallery begun in 1972 and finished by the Dordogne department, opened a few hundred metres from the original. Two months earlier, on 3 May, TF1 news had shown the first television pictures inside the real cave in over ten years.",
   "verified", "1990 jubilee volume (completion 18 July 1983); Hérodote.net; INA clip of 3 May 1983; press kit (2016).")

en("1983-08", "August 1983", "month", "ravidat", "Radio France Périgord",
   "Ravidat rejects the dog legend on the radio",
   "In a radio interview Ravidat told the story again: the hole found on Sunday 8 September, the descent on Thursday the 12th. He rejected the version in which the dog fell in and the boys went to rescue it, saying it came from someone who had not been there.",
   "verified", "1990 jubilee volume (transcript of the August 1983 interview).")

en("1986-11-11", "11–12 November 1986", "range", "agniel", "Montignac",
   "The four meet again, 46 years later",
   "For the launch of Mario Ruspoli's book 'Lascaux, un nouveau regard', the four discoverers were brought together for the first time since September 1940. Agniel had not seen the others since he left for Paris; Coencas had not been back since his family's arrest.",
   "verified", "Hominidés, 'Les inventeurs' and 'Parmi les premiers visiteurs'; Ministère de la Culture, Coencas biography.")

en("2016-12", "December 2016", "month", "coencas", "Montignac",
   "The last discoverer at the opening of Lascaux IV",
   "Coencas, aged 89, attended the inauguration of Lascaux IV by President Hollande. He told an AFP reporter about the boys' search for the manor's tunnel and their panic at what they found. He died in Paris on 2 February 2020.",
   "approx", "Ministère de la Culture, Coencas biography; El Espectador, 3 February 2020 (citing AFP, late 2016).")

# ---------------- convergences
ch["convergences"] = [
 {"date": "1940-09-12", "label": "Four boys go into the cave", "eyes": ["ravidat", "marsal", "agniel", "coencas"],
  "note": "The same afternoon lived by four boys whose lives then split: a mechanic who would join the maquis, a local boy sent to forced labour, a Parisian back at school within a fortnight, and a Jewish refugee whose parents would be murdered two years later. Each told it differently, at different points in their lives."},
 {"date": "1940-09-16", "label": "The schoolteacher is told", "eyes": ["marsal", "laval", "ravidat"],
  "note": "The moment the cave passed from boys to adults. Marsal goes to Laval, Laval asks for drawings and for Ravidat's written report, and the report itself is reworded under the teacher's eye."},
 {"date": "1940-09-21", "label": "Breuil arrives", "eyes": ["thaon", "breuil", "ravidat", "laval"],
  "note": "Thaon's bicycle ride brings the expert within two days. The boys turn guides to the professors, and Laval watches the cave pass into the hands of national science."},
 {"date": "1940-09-24", "label": "The news spreads", "eyes": ["laval", "glory", "breuil", "press", "coencas"],
  "note": "In the same five days Laval writes to the historical society, Glory pays his first visit, Breuil writes his report and the first newspaper story appears, while the German registration order of 27 September sends the Coencas family back north."},
 {"date": "1940-10-11", "label": "Paris hears of the cave", "eyes": ["breuil", "agniel", "thaon", "ravidat"],
  "note": "Breuil's report is read in occupied Paris three days after Agniel writes to Laval from the same city; in the cave, Thaon draws and Ravidat holds the lamps."},
 {"date": "1940-12-13", "label": "Breuil leaves; the state takes charge", "eyes": ["breuil", "laval", "state"],
  "note": "Within a fortnight Breuil lectures in Montignac, leaves the country, and the cave is listed as a historic monument under Vichy, leaving Laval holding the key."},
 {"date": "1948-07-14", "label": "Opening day", "eyes": ["state", "marsal", "ravidat", "laval"],
  "note": "The discoverers, now men in their twenties, become the cave's paid guides on the day it opens; Laval writes the first brochure and dies the next year."},
 {"date": "1963-04-20", "label": "The closure", "eyes": ["malraux", "sarradet", "marsal", "press"],
  "note": "The minister signs, the conservator has argued for it, the guide becomes a guardian, and an American magazine counts the algae colonies."},
 {"date": "1986-11-11", "label": "The four together again", "eyes": ["ravidat", "marsal", "agniel", "coencas"],
  "note": "The only reunion of all four, 46 years after the discovery and three years before Marsal's death."}
]

ch["ties"] = [
 {"a": "ravidat", "b": "marsal", "kind": "met", "note": "Fellow discoverers who camped at the entrance together in 1940–42 and guided visitors side by side from 1948 to 1963; they told the dog story differently."},
 {"a": "ravidat", "b": "laval", "kind": "met", "note": "Laval asked Ravidat for the written report of the discovery and corrected its second version."},
 {"a": "marsal", "b": "laval", "kind": "met", "note": "Marsal was the boy who told Laval of the find on 16 September 1940."},
 {"a": "agniel", "b": "laval", "kind": "mentioned", "note": "Agniel wrote to Laval from Paris on 8 October 1940."},
 {"a": "coencas", "b": "ravidat", "kind": "met", "note": "Companions on 12 September 1940; separated within weeks by the occupation and reunited only in 1986."},
 {"a": "thaon", "b": "breuil", "kind": "met", "note": "Thaon, who had known Breuil since childhood, brought him to Lascaux with his sketches; Breuil later disowned Thaon's copies."},
 {"a": "laval", "b": "breuil", "kind": "met", "note": "Laval presented Breuil's lecture at Montignac on 12 December 1940; the two were the cave's first scientific guardians."},
 {"a": "breuil", "b": "glory", "kind": "influenced", "note": "In 1952 Breuil handed Glory the study of the cave's engravings."},
 {"a": "breuil", "b": "riddell", "kind": "read each other", "note": "Riddell's 1942 note in Antiquity relied on Breuil's report for its dating and its Versailles comparison."},
 {"a": "breuil", "b": "libby", "kind": "influenced", "note": "Charcoal from Breuil's 1949 dig at the foot of the Shaft gave Libby's laboratory the first radiocarbon date for the cave."},
 {"a": "sarradet", "b": "malraux", "kind": "met", "note": "Sarradet warned Malraux in 1960 and persuaded him to close the cave in April 1963."},
 {"a": "marsal", "b": "malraux", "kind": "opposite sides", "note": "The closure ended Marsal's work as a guide and made him the guardian of a cave the public could no longer enter."},
 {"a": "press", "b": "ravidat", "kind": "mentioned", "note": "LIFE in 1947 and many later stories repeated the dog-in-the-hole version that Ravidat rejected in 1983."}
]

ch["threads_out"] = [
 {"to": "v1:ww2-europe", "note": "Lascaux was found in the unoccupied zone three months after the armistice. Within two years Coencas's parents had been deported from Drancy to Auschwitz, Marsal had been sent to Germany for forced labour and Ravidat had joined the maquis."},
 {"to": "mammoth-cave-1838", "note": "Both caves were turned into tourist sites guided by local men who knew them first: Stephen Bishop, an enslaved guide, at Mammoth Cave, and the discoverers Ravidat and Marsal at Lascaux from 1948 to 1963. At Lascaux the visitors themselves became the danger, and the cave was closed."},
 {"to": "v4:fission", "note": "Willard Libby, whose laboratory dated the Lascaux charcoal in 1951, had worked on uranium separation for the wartime atomic project that followed the discovery of fission; radiocarbon dating grew out of the same nuclear physics."}
]

ch["images"] = [
 {"url": BRIDG, "title": "The discoverers with the Abbé Breuil at Lascaux", "caption": "Photograph by Jean Bernard showing Marcel Ravidat (seated), Jacques Marsal, Georges Agniel and Simon Coencas with Henri Breuil at the cave. The agency dates it to about 1940, which would place it in the autumn of the discovery, before Coencas returned to Paris.", "date": "c. 1940", "credit": "Jean Bernard / Bridgeman Images"},
 {"url": LAVALP, "title": "Léon Laval and the cave entrance in 1940", "caption": "The Ministry of Culture's biography of Laval, the retired teacher who kept the cave's only key; its media library includes a photograph of the entrance as it looked in 1940.", "date": "1940", "credit": "Ministère de la Culture, Lascaux website"},
 {"url": GAC, "title": "Lascaux cave drawing photographed by Ralph Morse", "caption": "One of Ralph Morse's 1947 colour transparencies for LIFE, among the first professional photographs of the paintings, taken before the cave opened to the public.", "date": "1947", "credit": "Ralph Morse, LIFE Photo Collection (Google Arts & Culture)"},
 {"url": TIMEMORSE, "title": "Ralph Morse's Lascaux photographs", "caption": "TIME's 2010 presentation of Morse's photographs, most of them unpublished when LIFE ran a handful on 24 February 1947.", "date": "1947", "credit": "Ralph Morse / LIFE"},
 {"url": INA81, "title": "Filming in the closed cave, 1981", "caption": "French television report on Mario Ruspoli's crew filming the paintings for the Ministry of Culture under strict limits on time and numbers, eighteen years after the closure.", "date": "1981", "credit": "TF1 / INA"},
 {"url": INA83, "title": "A camera in the 'Sistine Chapel of prehistory', 1983", "caption": "TF1 news of 3 May 1983, the first television pictures inside the original cave in more than ten years, shown two months before Lascaux II opened.", "date": "1983-05-03", "credit": "TF1 / INA"}
]

def cl(date_iso, date_display, eye, claim, form, evidence, confidence):
    ch["claims"].append(dict(date_iso=date_iso, date_display=date_display, eye=eye, claim=claim, form=form, evidence=evidence, confidence=confidence))

cl("1940-09-08", "8 September 1940", "ravidat", "Hole beside a fallen tree on the Lascaux hill, at about 185 m (607 ft) altitude, probed with stones; judged to lead far down", "memoir", "Ravidat's later accounts (1983); Ministry of Culture on the entrance altitude", "approx")
cl("1940-09-12", "12 September 1940", "ravidat", "Slide down a narrow opening onto a cone of scree; gallery of about 30 m (98 ft) to the first paintings in the Axial Gallery, whose floor lies about 13 m (43 ft) below the entrance", "memoir", "Ministry of Culture, 'The discovery' and 'Lascaux cave'", "verified")
cl("1940-09-13", "13 September 1940", "ravidat", "Rope descent into the Shaft: about 8 m (26 ft) per the Ministry of Culture, about 5 m (16 ft) per other histories; the foot of the Shaft lies 19 m (62 ft) below the entrance", "memoir", "Ministry of Culture, 'The discovery' and 'Lascaux cave'; Hominidés", "verified")
cl("1940-09-21", "21–23 September 1940", "breuil", "Three-day examination by Breuil; paintings authenticated as Palaeolithic", "report", "Report read to the Académie des inscriptions et belles-lettres, 11 October 1940", "verified")
cl("1940-09", "Autumn 1940", "glory", "About 1,500 visitors in a single week after the discovery", "other", "André Glory, cited by Hominidés", "approx")
cl("1940-12-27", "December 1940", "state", "Cave listed as a historic monument, under four months after discovery", "report", "Ministry of Culture chronology", "verified")
cl("1948-07-14", "14 July 1948", "state", "Cave opened to the public after the 1947–48 works on the entrance and floors", "report", "Ministry of Culture chronology", "verified")
cl("1950-09", "September 1950", "state", "Carbon dioxide measured at 5.5 g per cubic metre in a cave of about 1,500 m³ (53,000 cu ft)", "report", "Dr Chevé's measurement, cited in the 1990 jubilee volume", "verified")
cl("1951-02", "1951", "libby", "Charcoal from the Shaft (sample 406) dated to 15,516 ± 900 years before present (13,566 BC)", "report", "Arnold and Libby, 1951, as cited by the Ministry of Culture and by Gross (1952)", "verified")
cl("1955", "1955–1962", "state", "Visitors rose from about 30,000 a year (1955) to 100,000 (1962), with peaks of 1,800 a day", "report", "Ministry of Culture press kit (2016)", "verified")
cl("1960-07-08", "8 July 1960", "glory", "Decorated pink sandstone lamp found at the bottom of the Shaft", "report", "1990 jubilee volume; Ministry of Culture, Glory biography", "verified")
cl("1963-04-20", "20 April 1963", "malraux", "Cave closed to the public after 15 years of visits; algae colonies had grown from 15 (1962) to 93 (mid-1963)", "newspaper", "Ministry of Culture chronology; TIME, 5 July 1963", "verified")
cl("1963", "By 1963", "glory", "Nearly 1,500 images identified and about 120 m² (1,290 sq ft) of tracings made in a cave whose accessible passages total no more than 235 m (771 ft)", "report", "Ministry of Culture, Glory biography and 'Lascaux cave'", "verified")
cl("1966-09-13", "13 September 1966", "malraux", "Research on the cave's 'green' and 'white' diseases cost nearly 2 million francs; reopening on the old terms ruled out", "newspaper", "Le Monde, 13 September 1966 (malraux.org)", "verified")
cl("2021", "2018–2021", "libby", "Revised age of the cave's use from reindeer bone: about 21,500–21,000 years before present, some 6,000 years older than the 1951 figure", "report", "Ministry of Culture, 'Dating the figures' (LAsCO project)", "verified")

ch["further"] = [
 {"title": "Ministère de la Culture, Lascaux website (history, biographies, conservation)", "url": "https://archeologie.culture.gouv.fr/lascaux/en"},
 {"title": "Bulletin de la Société historique et archéologique du Périgord, Livre du jubilé de Lascaux 1940–1990", "url": JUB},
 {"title": "Hominidés, 'Léon Laval et Henri Breuil à Lascaux'", "url": HOM_LB},
 {"title": "Hominidés, 'Les inventeurs de la grotte de Lascaux'", "url": HOM_INV},
 {"title": "Ministry of Culture, Lascaux IV press kit (December 2016)", "url": DP},
 {"title": "W. H. Riddell, 'Cave-Paintings, Lescaux', Antiquity (1942)", "url": RIDD},
 {"title": "'Lascaux II: a faithful copy', Antiquity", "url": LII},
 {"title": "Le Monde, 13 September 1966: Malraux on the closure (malraux.org)", "url": MAL66}
]

drop={("1952","breuil"),("1963-09-27","glory"),("1941-01-04","press"),("1941-05","laval")}
ch["entries"]=[x for x in ch["entries"] if (x["date_iso"],x["eye"]) not in drop]
E=ch["entries"]
ch["entries"].sort(key=lambda x: x["date_iso"]); ch["claims"].sort(key=lambda x: x["date_iso"])
json.dump(ch, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
ids = {e["id"] for e in ch["eyes"]}
assert all(x["eye"] in ids for x in ch["entries"]), "bad eye in entries"
assert all(x["eye"] in ids for x in ch["claims"])
for c in ch["convergences"]:
    assert all(i in ids for i in c["eyes"]), c
for t in ch["ties"]:
    assert t["a"] in ids and t["b"] in ids, t
assert all(len(e["short"]) <= 16 for e in ch["eyes"])
print(len(ch["eyes"]), "eyes", len(E), "entries", len(ch["convergences"]), "conv", len(ch["ties"]), "ties", len(ch["claims"]), "claims")
