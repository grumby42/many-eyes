import json
OUT="/tmp/claude-0/-home-claude/fa284f55-6839-573e-8ba4-d29a7355a349/scratchpad/vol18/ch-machu-picchu-1911.json"
INCA="https://gutenberg.org/files/10772/10772-h/10772-h.htm"
INCAB="https://gutenberg.org/ebooks/10772"
NG13="https://www.nationalgeographic.com/magazine/article/machu-picchu-peru-inca-hiram-bingham-discovery"
BAST="https://www.machupicchu.gob.pe/wp-content/uploads/2022/02/01-Art.-Los-trabajos-de-las-Expediciones-Peruanas-de-Yale-en-la-llaqta-de-Machupicchu.pdf"
MACQ="https://www.kimmacquarrie.com/?p=170"
MACQB="https://kimmacquarrie.com/?p=139"
GADE="https://www.penn.museum/sites/expedition/albert-a-giesecke-1883-1968/"
UNIGE="https://plone.unige.ch/art-adr/cases-affaires/machu-picchu-collection-2013-peru-and-yale-university"
YRIS="https://yris.yira.org/essays/third-place-repatriating-machu-picchu-on-the-yale-peruvian-expedition-and-the-imperialism-of-archaeology/"
YALEMS="https://ead-pdfs.library.yale.edu/4062.pdf"
SMITH="https://www.smithsonianmag.com/history/who-discovered-machu-picchu-52654657/"
PERUANO="https://www.elperuano.pe/noticia/218824-que-ocurrio-el-24-de-julio-de-1911-en-machu-picchu-aqui-te-lo-contamos"
WIKIDISP="https://en.wikipedia.org/wiki/Peru%E2%80%93Yale_University_dispute"
LIZW="https://wikiwand.com/en/articles/Agust%C3%ADn_Liz%C3%A1rraga"
KCUR="https://www.kcur.org/2012-01-01/finders-not-keepers-yale-returns-artifacts-to-peru"
ELCOM="https://elcomercio.pe/bicentenario/1915-l-la-expedicion-del-profesor-hiram-bingham-l-bicentenario-noticia/"

MP=(-13.1631,-72.5450)
MANDOR=(-13.150,-72.532)
CUSCO=(-13.5320,-71.9675)
NH=(41.3083,-72.9279)
LIMA=(-12.0464,-77.0428)
OLLA=(-13.258,-72.263)

def wp(p,label): return dict(lat=p[0],lon=p[1],label=label)

eyes=[
 dict(id="bingham",short="Bingham",name="Hiram Bingham III",life="1875–1956",
  role="Lecturer (later professor) of Latin American history at Yale, aged 35 in July 1911; director of the Yale Peruvian Expeditions of 1911, 1912 and 1914–15",
  side="Yale University; National Geographic Society (from 1912)",where="Mandor Pampa camp and the ridge of Machu Picchu, 24 July 1911; Machu Picchu again in 1912; Ollantaytambo and Cusco in 1915",
  lat=MP[0],lon=MP[1],
  waypoints=[wp(NH,"New Haven: Yale"),wp(CUSCO,"Cusco, July 1911"),wp(MANDOR,"Mandor Pampa camp, 23–24 July 1911"),wp(MP,"Machu Picchu, 24 July 1911 and 1912"),wp(OLLA,"Ollantaytambo, 1915")],
  vantage=0,vantage_label="expedition leader who made the site famous",
  form="journal (unpublished, Yale MS 664); magazine articles (1913); books written later (1922, 1930, 1948)",
  language="English",
  authenticity="His 1911 field journal (June–December 1911) is in the Yale Peruvian Expedition Papers, MS 664; it is cited by later scholars but has not been published as a whole, so entries drawn from it are digests. His published accounts are the April 1913 articles in Harper's Monthly and National Geographic ('In the Wonderland of Peru') and the book Inca Land (1922); these were written up a year or more after the events and polish them. Later books (Machu Picchu, a Citadel of the Incas, 1930; Lost City of the Incas, 1948) are not used for quotation.",
  bio="Bingham came to the Urubamba in 1911 looking for Vitcos and Vilcabamba, the last refuges of the Inca state after the Spanish conquest. He reached Machu Picchu because a farmer at the foot of the mountain agreed to take him up for a sol, and he found people already living and farming there. His photographs and the 1913 National Geographic issue made the site known worldwide; his removal of thousands of objects to Yale started a dispute that lasted a century.",
  sources=[dict(title="Hiram Bingham, Inca Land (1922), ch. XVII 'Machu Picchu' (Project Gutenberg)",url=INCA),
   dict(title="Hiram Bingham, 'In the Wonderland of Peru', National Geographic, April 1913",url=NG13),
   dict(title="Yale Peruvian Expedition Papers (MS 664), finding aid",url=YALEMS)]),
 dict(id="arteaga",short="Arteaga",name="Melchor Arteaga",life="dates unknown",
  role="Quechua-speaking farmer at Mandor Pampa on the Urubamba, who sold pasturage to travellers and sublet land on the mountain above",
  side="local farmer, Urubamba canyon",where="his hut at Mandor Pampa, below the ridge, and the trail up",
  lat=MANDOR[0],lon=MANDOR[1],waypoints=[wp(MANDOR,"Mandor Pampa"),wp(MP,"guides Bingham up, 24 July 1911")],
  vantage=1,vantage_label="local guide who led the visitors up",
  form="words and actions recorded by others",language="Quechua and Spanish (recorded in English)",
  authenticity="Arteaga left no writings. He is known from Bingham's 1913 articles and Inca Land (1922), from Albert Giesecke's papers as used by Daniel Gade (2006), and from Peruvian studies of the expedition records. Every entry under his name is labelled with who recorded it.",
  bio="Arteaga had already told Albert Giesecke about the ruins in January 1911, and he told Bingham the same in July. He was reluctant to climb in the rain, agreed for a sol, led the party across a log bridge over the Urubamba and up the slope, and then stayed with the farmers' huts while a boy took Bingham on. Without him the 24 July climb would not have happened.",
  sources=[dict(title="Bingham, Inca Land (1922), ch. XVII",url=INCA),dict(title="Daniel W. Gade, 'Albert A. Giesecke (1883–1968)', Expedition 48.3 (2006)",url=GADE)]),
 dict(id="carrasco",short="Sgt Carrasco",name="Sergeant Fabián Carrasco",life="dates unknown",
  role="Sergeant of the Peruvian police (Guardia Civil), assigned by the government as escort to the 1911 expedition",
  side="Peruvian state",where="with Bingham from Cusco to Mandor Pampa and up the mountain",
  lat=MP[0],lon=MP[1],waypoints=[wp(CUSCO,"Cusco"),wp(MANDOR,"Mandor Pampa"),wp(MP,"Machu Picchu, 24 July 1911")],
  vantage=1,vantage_label="government escort on the climb",
  form="actions recorded by others",language="Spanish (recorded in English)",
  authenticity="No writing by Carrasco is known. His presence is recorded by Bingham (1913, 1922) and his full name, Fabián Carrasco, is given in Peruvian studies of the expedition (Bastante 2016–17).",
  bio="Carrasco was the only representative of the Peruvian state on the 24 July climb. He crossed the river barefoot with Arteaga, went up with Bingham, and appears in Bingham's photographs, but none of his own words were recorded.",
  sources=[dict(title="Bingham, Inca Land (1922), ch. XVII",url=INCA),dict(title="J. M. Bastante, 'Los trabajos de las Expediciones Peruanas de Yale en la llaqta de Machupicchu'",url=BAST)]),
 dict(id="richarte",short="Richarte",name="Toribio Richarte (Recharte) and his son Pablo",life="dates unknown",
  role="Quechua-speaking farmer who had settled with his family on the old terraces of Machu Picchu; his young son Pablo is named in Peruvian accounts as the boy who led Bingham into the ruins",
  side="farming families living in the ruins",where="a thatched house near a spring on the ridge (later recorded as house VII)",
  lat=MP[0],lon=MP[1],vantage=0,vantage_label="family living and farming in the ruins",
  form="words and actions recorded by others; expedition payrolls",language="Quechua (recorded in English and Spanish)",
  authenticity="The family left no writings. Bingham records 'Richarte and Alvarez' and an unnamed small boy (1913, 1922). Peruvian accounts give the boy's name as Pablo Richarte (or Recharte). Erdis's 1912 diary and payrolls, used by Bastante (2016–17), record Toribio Richarte as a paid excavator. Later family memories have been published in Peru but are not used here.",
  bio="The Richartes were growing maize and potatoes on Inca terraces when Bingham arrived, and drawing water from the old springs. In 1911 they fed and guided the visitors; in 1912 Toribio Richarte led one of the paid crews that dug the burial caves. Their house in the ruins is one of the clearest signs that the place had never been lost to those who lived around it.",
  sources=[dict(title="Bingham, Inca Land (1922), ch. XVII",url=INCA),dict(title="Bastante, Expediciones Peruanas de Yale",url=BAST),dict(title="El Peruano, '¿Qué ocurrió el 24 de julio de 1911 en Machu Picchu?'",url=PERUANO)]),
 dict(id="alvarez",short="Álvarez",name="Anacleto Álvarez",life="dates unknown",
  role="Quechua-speaking farmer from the Mollepata area settled on the Machu Picchu terraces with his family",
  side="farming families living in the ruins",where="a house in the ruins (later recorded as house VI)",
  lat=MP[0],lon=MP[1],vantage=0,vantage_label="family living and farming in the ruins",
  form="words recorded by others; expedition payrolls",language="Quechua (recorded in English and Spanish)",
  authenticity="Álvarez left no writings. He is named by Bingham (1922), by José Gabriel Cosio (1912, who spells him 'Anacieto Alvares'), and in Erdis's 1912 payrolls as used by Bastante. The visitors disagree on how long he had lived there: four years by Bingham's account, eight by Cosio's.",
  bio="Álvarez and Richarte were the two householders Bingham found on the ridge. To Cosio in 1912 Álvarez said he had been there eight years, which would put his arrival around 1904. In 1912 he too was hired to lead a digging crew.",
  sources=[dict(title="Bingham, Inca Land (1922), ch. XVII",url=INCA),dict(title="Kim MacQuarrie, 'Machu Picchu: Earliest Maps and 19th Century Visitors' (on Cosio 1912)",url=MACQ),dict(title="Bastante, Expediciones Peruanas de Yale",url=BAST)]),
 dict(id="lizarraga",short="Lizárraga",name="Agustín Lizárraga",life="1865–1912",
  role="Farmer from Mollepata who rented land below the San Miguel bridge on the Urubamba",
  side="local tenant farmer and explorer",where="his farm near the San Miguel bridge, below the ridge",
  lat=-13.160,lon=-72.533,vantage=1,vantage_label="earlier local visitor who signed the wall",
  form="charcoal inscription on a wall; words recorded by others",language="Spanish",
  authenticity="His one surviving 'writing' is the charcoal name and date on the Temple of the Three Windows, recorded by Bingham in 1911 and by Cosio in January 1912 (it has since disappeared). His visits are known from Bingham, from Cosio's 1912 article and from a 1961 Peruvian essay; the sources differ on whether his ascent was in 1901 or 1902.",
  bio="Lizárraga climbed to the ruins with neighbours years before Bingham and left his name on one of the finest walls. Arteaga told Bingham that Lizárraga was the one who knew the ruins, and Bingham named him in his 1911 journal. He guided José Gabriel Cosio up in January 1912 and drowned in the Urubamba (Vilcanota) three weeks later.",
  sources=[dict(title="Bastante, Expediciones Peruanas de Yale",url=BAST),dict(title="Agustín Lizárraga (Wikiwand)",url=LIZW),dict(title="Bingham, Inca Land (1922), ch. XVII",url=INCA)]),
 dict(id="giesecke",short="Giesecke",name="Albert A. Giesecke",life="1883–1968",
  role="American-born economist, rector of the Universidad San Antonio Abad del Cusco from about 1910, aged 27–28 in 1911",
  side="Cusco university; Peruvian education service",where="Cusco; rode down the Urubamba to Mandor Pampa in January 1911",
  lat=CUSCO[0],lon=CUSCO[1],waypoints=[wp(CUSCO,"Cusco"),wp(MANDOR,"Mandor Pampa, January 1911"),wp(MP,"visit with students, 23 July 1912")],
  vantage=2,vantage_label="Cusco scholar who heard first and passed it on",
  form="papers and letters (as used by a later biographer)",language="English and Spanish",
  authenticity="Giesecke's papers were used by the geographer Daniel Gade for a 2006 article; his own account of the January 1911 ride is known through that article. He revised the standard discovery story in public only after Bingham's death in 1956. His letters to Bingham, 1913–15, are in Yale MS 664.",
  bio="Giesecke met Arteaga in the rain in January 1911, heard about stone ruins on the far side of the river, and put off the climb to the dry season. In July he told Bingham instead, which is how the Yale party came to stop at Mandor Pampa. In 1912 he brought his students up to see the excavations.",
  sources=[dict(title="Gade, 'Albert A. Giesecke (1883–1968)', Expedition 48.3 (2006)",url=GADE)]),
 dict(id="cosio",short="Cosio",name="José Gabriel Cosio",life="fl. 1912",
  role="Professor at the University of Cusco; named the Peruvian government's delegate to the 1912 Yale excavations",
  side="Peruvian scholarship and state supervision",where="Cusco; Machu Picchu in January 1912 and during the 1912 excavations",
  lat=CUSCO[0],lon=CUSCO[1],waypoints=[wp(CUSCO,"Cusco"),wp(MP,"visit of 19 January 1912; later 1912 inspection")],
  vantage=1,vantage_label="Peruvian scholar and official delegate",
  form="published article (1912)",language="Spanish",
  authenticity="His account 'Machupiccho' appeared in the Boletín de la Sociedad Geográfica de Lima, vol. 28 (1912). It is used here only in digest, through the summaries of Kim MacQuarrie and José M. Bastante; no translation is quoted.",
  bio="Cosio went up in January 1912 with Agustín Lizárraga as his guide, before the Yale diggers came back. He confirmed Lizárraga's charcoal name, found farmers and signs of earlier digging, and wrote that Bingham was not the discoverer. As the government's delegate later that year he watched the excavations and asked for fuller records of what was found.",
  sources=[dict(title="MacQuarrie, 'Earliest Maps and 19th Century Visitors' (summarising Cosio 1912)",url=MACQ),dict(title="Bastante, Expediciones Peruanas de Yale",url=BAST)]),
 dict(id="heald",short="Heald",name="Kenneth C. Heald",life="fl. 1912",
  role="Assistant topographer of the 1912 Yale Peruvian Expedition, aged about 24",
  side="Yale / National Geographic expedition",where="the Urubamba bridge site, the Machu Picchu clearing and the summit of Huayna Picchu",
  lat=MP[0],lon=MP[1],waypoints=[wp(CUSCO,"Cusco, early July 1912"),wp(MANDOR,"bridge site"),wp(MP,"clearing and Huayna Picchu, 1912")],
  vantage=1,vantage_label="engineer who cut the way in",
  form="journal (unpublished, Yale MS 664), as reported by Bingham",language="English",
  authenticity="Heald kept a journal from May to December 1912 (Yale MS 664). The episodes used here are from Bingham's April 1913 National Geographic account, which drew on Heald's reports.",
  bio="Heald went ahead of the 1912 party to rebuild the bridge and cut a trail up the ridge, with a crew of local men pressed into work by the governor. He nearly died in a brush fire his crew started and failed twice before reaching the top of Huayna Picchu.",
  sources=[dict(title="Bingham, 'In the Wonderland of Peru', National Geographic, April 1913",url=NG13),dict(title="Yale MS 664 finding aid (Heald journal, b. 19, f. 23)",url=YALEMS)]),
 dict(id="eaton",short="Eaton",name="George F. Eaton",life="fl. 1912",
  role="Osteologist and curator at Yale's Peabody Museum, aged about 40 in 1912",
  side="Yale Peabody Museum",where="the burial caves on the slopes of Machu Picchu, July–August 1912",
  lat=MP[0],lon=MP[1],waypoints=[wp(MP,"burial caves, 1912"),wp(NH,"Peabody Museum, New Haven")],
  vantage=1,vantage_label="bone specialist in the burial caves",
  form="journal (Yale MS 664); scientific memoir (1916)",language="English",
  authenticity="Eaton's 1912 field journal survives in a handwritten original and a typed copy at Yale (MS 664 and accession 2014-M-038). His results were published as a memoir on the osteological material from Machu Picchu (Connecticut Academy of Arts and Sciences, 1916). Entries here rely on Bingham's 1913 account and Bastante's study of the field records.",
  bio="Eaton trained the local crews to find and open the burial caves and excavated the first fifty-odd graves himself before leaving at the end of August. The skeletons he packed for New Haven became the core of the later dispute over human remains.",
  sources=[dict(title="Bingham, 'In the Wonderland of Peru' (1913)",url=NG13),dict(title="Bastante, Expediciones Peruanas de Yale",url=BAST)]),
 dict(id="erdis",short="Erdis",name="Ellwood C. Erdis",life="dates unknown",
  role="Archaeological engineer of the 1912 and 1914–15 Yale expeditions; in charge of the Machu Picchu excavations from late August 1912",
  side="Yale / National Geographic expedition",where="Machu Picchu, July–November 1912; the Cusco region, 1914–16",
  lat=MP[0],lon=MP[1],waypoints=[wp(CUSCO,"Sacsayhuamán, early July 1912"),wp(MP,"Machu Picchu, 20 July–November 1912"),wp(OLLA,"1914–15 expedition")],
  vantage=1,vantage_label="diarist of the dig",
  form="diary (field journals, unpublished)",language="English",
  authenticity="His 1912 diary (12 July–17 November 1912) and five journals of 1914–16 are in Yale MS 664, with typed copies. They are unpublished; entries here follow José M. Bastante's study of them (2016–17) and are digests.",
  bio="Erdis kept the day-to-day record of the excavation: who dug where, what each crew found, what the workers were paid. His payrolls are the main reason the names of the Peruvian diggers, including Richarte and Álvarez, are known.",
  sources=[dict(title="Bastante, Expediciones Peruanas de Yale",url=BAST),dict(title="Yale MS 664 finding aid (Erdis journals)",url=YALEMS)]),
 dict(id="press",short="Peru press",name="El Sol (Cusco) and El Comercio (Lima)",life="1915",
  role="Cusco and Lima daily newspapers that reported, attacked and defended the Yale expeditions in 1915",
  side="Peruvian public opinion",where="Cusco and Lima",
  lat=CUSCO[0],lon=CUSCO[1],waypoints=[wp(CUSCO,"El Sol, Cusco"),wp(LIMA,"El Comercio, Lima")],
  vantage=2,vantage_label="local press",
  form="newspaper",language="Spanish",
  authenticity="Clippings of the 1915 articles are in Yale MS 664 (box 34, folder 51) and are cited by date in a Yale student essay (Yale Review of International Studies); El Comercio has republished items from its 1915 issues. Spanish originals: digests only.",
  bio="In May and June 1915 El Sol of Cusco ran a series on 'grave rumours' that the expedition was smuggling antiquities out of Peru. El Comercio in Lima called the charges unfounded. The exchange forced Bingham into print in Spanish and shaped the terms of the last export permit.",
  sources=[dict(title="'Repatriating Machu Picchu', Yale Review of International Studies",url=YRIS),dict(title="El Comercio, '1915: la expedición del profesor Hiram Bingham'",url=ELCOM)]),
 dict(id="peru-state",short="Peru govt",name="Government of Peru (presidents, ministries and decrees)",life="1911–2012 in this chapter",
  role="The Peruvian state that licensed, limited and later reclaimed the Yale excavations",
  side="Peruvian state",where="Lima",
  lat=LIMA[0],lon=LIMA[1],vantage=3,vantage_label="the state granting and reclaiming",
  form="decrees, permits, formal claims, court filing, agreements",language="Spanish (and English for the 2008–11 legal documents)",
  authenticity="Decree dates are taken from legal case summaries (University of Geneva ArThemis database) and the Wikipedia account of the dispute; where those disagree on the day, the entry is marked approx. Copies of the 1915–16 export permits are in Yale MS 664 (box 2, folder 27).",
  bio="Peru had banned the export of antiquities before Bingham arrived, then made exceptions for him in 1912 and 1916 on condition that Peru could reclaim what left. It asked for the return of the objects from 1918 onward and finally sued Yale in 2008; the collection came back to Cusco in 2011–12.",
  sources=[dict(title="ArThemis case note: Machu Picchu Collection – Peru and Yale University",url=UNIGE),dict(title="Peru–Yale University dispute (Wikipedia)",url=WIKIDISP)]),
 dict(id="wiener",short="Wiener",name="Charles Wiener",life="1851–1913",
  role="Austrian-born French traveller sent on a scientific mission to Peru and Bolivia, aged about 24 in 1875",
  side="French government mission",where="the Urubamba and Santa Ana valleys, 1875; Paris, 1877–80",
  lat=-12.86,lon=-72.69,waypoints=[wp(OLLA,"Ollantaytambo, 1875"),wp((-12.86,-72.69),"Santa Ana valley, 1875"),wp((48.857,2.352),"Paris, 1880")],
  vantage=4,vantage_label="earlier traveller who heard and passed by",
  form="travel book (1880) and map (1877)",language="French",
  authenticity="Pérou et Bolivie (Paris, 1880) and his Santa Ana valley map (Paris, 1877) are published works. The book is a travel narrative written after the journey, not a diary. Bingham cites Wiener's report in Inca Land (1922).",
  bio="Wiener was told in 1875 of ruins on the mountains called Huaina-Picchu and Matcho-Picchu, wrote the names down, and went on without reaching them. His book shows that the names and the rumour of ruins were already circulating among travellers a generation before 1911.",
  sources=[dict(title="MacQuarrie, 'Earliest Maps and 19th Century Visitors'",url=MACQ),dict(title="Bingham, Inca Land (1922), ch. XVII",url=INCA)]),
]
# fix uncertain founding date text for press
eyes[11]["life"]="El Sol of Cusco and El Comercio of Lima (founded 1839), as of 1915"

E=[]
def e(date,disp,prec,eye,place,head,dig,quote="",conf="verified",src=""):
    E.append(dict(date_iso=date,date_display=disp,precision=prec,eye=eye,place=place,headline=head,digest=dig,quote=quote,confidence=conf,source_note=src))

e("1875","1875","year","wiener","Urubamba / Santa Ana valley","Told of ruins on 'Huaina-Picchu' and 'Matcho-Picchu'",
 "Travelling down the Urubamba, Wiener heard from local people of ruins on two mountains he wrote down as Huainan-Picchu and Matcho-Picchu. He did not try to reach them and went on toward the Santa Ana valley. The names went into his notes and later his map.",
 "","verified","MacQuarrie (Earliest Maps) summarising Wiener, Pérou et Bolivie (1880); Bingham, Inca Land ch. XVII, notes Wiener heard of the ruins in 1875.")
e("1880","1880","year","wiener","Paris","Pérou et Bolivie published with the two names",
 "Wiener's travel book came out in Paris, five years after the journey, repeating what he had been told about ruins on the two peaks. Bingham later cited it.",
 "","verified","MacQuarrie (Earliest Maps); Bingham, Inca Land ch. XVII.")
e("1902-07-14","14 July 1902","day","lizarraga","Machu Picchu ridge","Lizárraga climbs with neighbours and signs a window",
 "Agustín Lizárraga went up to the ruins with Gabino Sánchez and Enrique Palma (some accounts add Toribio Richarte) and wrote 'Lizárraga 1902' in charcoal in the central window of the Temple of the Three Windows. José Gabriel Cosio gave this date in 1912; a 1961 Peruvian essay dates the same climb to 14 July 1901.",
 "","approx","Bastante (2016–17); MacQuarrie (Earliest Maps) on Cosio 1912 and the 1961 essay; Wikiwand, Agustín Lizárraga.")
e("1904","c. 1903–1904","range","alvarez","Machu Picchu terraces","Farming families settle in the ruins",
 "Families from the Mollepata area, among them the Richartes and Anacleto Álvarez, moved onto the old terraces and began growing crops there. Álvarez told Cosio in 1912 that he had lived on the ridge for eight years; Bingham's figure, from what the farmers told him in 1911, was four.",
 "","approx","Cosio (1912) via MacQuarrie; Bingham, Inca Land ch. XVII; Wikiwand, Agustín Lizárraga (on settlement from 1903).")
e("1911-01","January 1911","month","giesecke","Mandor Pampa, Urubamba canyon","A rainy ride and a farmer's story of ruins",
 "Giesecke rode four days down the Urubamba in the rainy season with the hacendado Braulio Polo. At Mandor Pampa they met Melchor Arteaga, who said there were stone buildings high on the mountain across the river, where he sublet land to other farmers. In the downpour they agreed to come back in the dry season.",
 "","verified","Gade, Expedition 48.3 (2006), from Giesecke's papers.")
e("1911-01","January 1911","month","arteaga","Mandor Pampa","Arteaga points across the river",
 "As recorded through Giesecke's papers, Arteaga told the two riders that remains of stone buildings stood above the canyon on the far bank, on land where he let other families farm. It is the first known telling of the story that would bring Bingham six months later.",
 "","verified","Gade (2006).")
e("1911-07","July 1911","month","giesecke","Cusco","Giesecke passes the tip to Bingham",
 "When Bingham reached Cusco to start his search for the last Inca refuges, Giesecke told him about Arteaga and the ruins above Mandor Pampa. Bingham's party later stopped at Arteaga's farm on its way down the valley.",
 "","verified","Gade (2006).")
e("1911-07-23","about 23 July 1911","day","bingham","Mandor Pampa","Camp at Mandor Pampa; Arteaga tells of ruins",
 "On the sixth day out of Cusco the expedition camped at Mandor Pampa, where the owner sold pasturage. Arteaga told them of ruins on the ridge called Machu Picchu. Bingham noted the man's offer to guide them for a sol.",
 "","approx","National Geographic, April 1913; Inca Land ch. XVII; Bastante (six days from Cusco). The day of arrival is inferred.")
e("1911-07-24","Monday 24 July 1911","day","bingham","Mandor Pampa to Machu Picchu","A cold drizzle and a crawl across the river",
 "The morning was wet and Arteaga did not want to go. Once he agreed, the party crossed the Urubamba on a few slim logs lashed together; Bingham went over on his knees. Then came a steep climb, partly on all fours, through grass and scrub in the heat after the rain.",
 "The morning of July 24th dawned in a cold drizzle.","verified","Bingham, Inca Land (1922) ch. XVII.")
e("1911-07-24","Monday 24 July 1911","day","arteaga","Mandor Pampa and the trail","Arteaga agrees for a sol",
 "As Bingham tells it, Arteaga shivered in his hut and said the climb was too hard on such a wet day. Offered a sol, several times the usual day's pay, he agreed, crossed the log bridge barefoot and led the way up to the farmers' huts, where he stayed behind while Bingham went on.",
 "three or four times the ordinary daily wage","verified","Bingham, Inca Land (1922) ch. XVII.")
e("1911-07-24","Monday 24 July 1911","day","carrasco","Machu Picchu","The sergeant goes up barefoot",
 "Bingham records that Carrasco and Arteaga took off their shoes and crept across the bridge, then climbed with him. Carrasco went on with Bingham to the ruins; no words of his own were written down.",
 "","verified","Bingham, Inca Land (1922) ch. XVII; Bastante gives his full name, Fabián Carrasco.")
e("1911-07-24","Monday 24 July 1911","day","richarte","Machu Picchu ridge","Farmers at home on the terraces",
 "As recorded by Bingham, two Quechua-speaking farmers, Richarte and Álvarez, had made their home on the ridge and had been farming the old terraces for some four years. They grew maize, potatoes, sugar cane, beans, peppers and fruit, and lived near the springs because water was scarce among the ruins.",
 "had chosen this eagle's nest for their home","verified","Bingham, Inca Land (1922) ch. XVII.")
e("1911-07-24","Monday 24 July 1911","day","richarte","Machu Picchu ridge","A small boy leads the way in",
 "The farmers sent a child to show Bingham the ruins while Arteaga stayed behind. Peruvian accounts name him as Pablo Richarte, Toribio's son. He led the visitors along the terraces into the overgrown buildings.",
 "They sent a small boy with me as a guide.","verified","Bingham, Inca Land (1922) ch. XVII; El Peruano on Pablo Recharte.")
e("1911-07-24","Monday 24 July 1911","day","alvarez","Machu Picchu ridge","Two households, no Spanish",
 "As Bingham recorded, neither farmer spoke Spanish. Their thatched huts stood near the old water sources rather than in the ruins themselves, and their crops filled the terraces the Incas had built.",
 "","verified","Bingham, Inca Land (1922) ch. XVII.")
e("1911-07-24","Monday 24 July 1911","day","bingham","Machu Picchu","Walls under the jungle; the first photographs",
 "Following the boy, Bingham came on terraces and then fine white granite walls half buried in trees and moss: two temples, a building with three great windows, and many houses. He stayed about three hours and took the first photographs. He wrote that it was hard to believe such a place had gone undescribed.",
 "a jungle-covered maze of small and large walls","verified","Bingham, Harper's Monthly, April 1913 (as quoted by Smithsonian); Bastante (three hours, first photographs).")
e("1911-07-24","Monday 24 July 1911","day","lizarraga","Temple of the Three Windows","His name already on the wall",
 "On one of the finest buildings Bingham found a scrawled name and date: Lizárraga, 1902. Bingham later described him as the tenant of the land below the San Miguel bridge, and recorded that the ruins had been visited by him nine years earlier.",
 "lessee of the lands immediately below the bridge of San Miguel","verified","Bingham, Inca Land (1922) ch. XVII; Bastante on the charcoal inscription.")
e("1911-07-25","24–25 July 1911","range","bingham","Mandor Pampa","Journal names Lizárraga as discoverer",
 "In his field journal Bingham noted that, according to what he was told, Agustín Lizárraga was the discoverer of Machu Picchu and lived at the San Miguel bridge, which the party had just passed. The note was not repeated in his 1913 articles.",
 "","approx","Bingham journal, June–Dec. 1911, Yale MS 664 b. 18; as cited in the Wikiwand article on Lizárraga (dated there 25 July 1911). Unpublished; digest only.")
e("1911-08","August 1911","month","bingham","Vilcabamba region","The search goes on to Vitcos and Espíritu Pampa",
 "Bingham did not stay. He went on down the valley in search of Vitcos and Vilcabamba, the places named in the Spanish chronicles, and in August found and photographed ruins at Rosaspata and Espíritu Pampa. Machu Picchu was left for others in the team to map.",
 "","approx","Bingham, Inca Land (1922); Commons photograph 'Hiram Bingham at Espiritu Pampa ruins 1911'. Exact days not checked.")
e("1911-09-09","9 September 1911","day","bingham","Machu Picchu","Tucker and Lanius clear and map the ruins",
 "Two young members of the expedition, Herman Tucker and Paul Lanius, came to map the site, found Arteaga's bridge gone and took another route. Clearing began on 9 September and lasted about two weeks, with local workers hired through Ángel Lizárraga, Agustín's younger brother, who alone could speak with the Quechua-speaking men and set the pay.",
 "","verified","Bastante (2016–17), from the expedition records.")
e("1912-01-19","19 January 1912","day","cosio","Machu Picchu","Cosio climbs with Lizárraga as guide",
 "Professor Cosio went up with the Palma and Ochoa brothers and others, guided by Agustín Lizárraga. He saw the charcoal name of 1902, found people living and farming on the site, and noted signs of digging by treasure hunters.",
 "","verified","Bastante (2016–17); Cosio, 'Machupiccho', Boletín de la Sociedad Geográfica de Lima 28 (1912).")
e("1912-01-19","19 January 1912","day","lizarraga","Machu Picchu","Showing a Cusco professor his old route",
 "As Cosio recorded, Lizárraga led the visitors up from the river and showed them the ruins he had first climbed to a decade earlier, with his name still on the window.",
 "","verified","Bastante; MacQuarrie on Cosio 1912.")
e("1912-01","January 1912","month","alvarez","Machu Picchu","Álvarez tells Cosio: eight years here",
 "As recorded by Cosio, the farmer he calls Anacieto Alvares said he had been living in the ruins for eight years, twice the span Bingham had written down.",
 "","verified","MacQuarrie (Earliest Maps), summarising Cosio 1912.")
e("1912-02-11","11 February 1912","day","lizarraga","Vilcanota (Urubamba) river","Lizárraga drowns crossing to his maize",
 "Lizárraga drowned in the Vilcanota while trying to reach a river island where he grew maize. His body was not recovered. He was 46.",
 "","verified","Bastante (2016–17); Wikiwand, Agustín Lizárraga.")
e("1912","1912","year","cosio","Lima (Boletín de la Sociedad Geográfica)","'Machupiccho' in print: Bingham was not the discoverer",
 "Cosio's article set out the earlier visits, Lizárraga's inscription and the farmers living on the site, and stated that Bingham had not discovered the ruins: people had long known and lived there. It was the first Peruvian published challenge to the word 'discovery'.",
 "","verified","Cosio, Boletín de la Sociedad Geográfica de Lima 28 (1912), as summarised by MacQuarrie. Month of publication not fixed.")
e("1912-07","early July 1912","month","heald","Cusco to the Urubamba","Heald goes ahead to bridge the river",
 "Heald left Cusco ahead of the main party to build a bridge and cut a trail. His crew of about ten local men had been forced to work by the governor of the nearest town and were unwilling. The first bridges failed, and a brush fire set by the crew nearly trapped him on the slope.",
 "","verified","Bingham, National Geographic, April 1913.")
e("1912-07-12","12 July 1912","day","erdis","Sacsayhuamán, Cusco","Erdis's diary opens at Sacsayhuamán",
 "Erdis began his field diary while the expedition was digging at Sacsayhuamán above Cusco, before moving down to Machu Picchu.",
 "","verified","Bastante (2016–17); Yale MS 664, Erdis journal July–Nov. 1912.")
e("1912-07-20","20 July 1912","day","erdis","Machu Picchu","Excavation begins on the ridge",
 "Digging at Machu Picchu started. Trenches inside the main temple turned up nothing, but the terrace below the Temple of the Three Windows gave many painted potsherds.",
 "","verified","Bastante (start date); Bingham, National Geographic, April 1913 (first results).")
e("1912-07-23","23 July 1912","day","giesecke","Machu Picchu","The rector brings thirteen students",
 "Giesecke came up with Dr Rafael Aguilar and thirteen students of the University of Cusco to see the work, a year after he had sent Bingham there. Erdis noted the visit in his diary.",
 "","verified","Bastante (2016–17), from Erdis's diary.")
e("1912-08","July–August 1912","range","heald","Huayna Picchu","Third try to the top of Huayna Picchu",
 "Sent to climb the peak above the ruins, Heald failed twice and hurt his arm; on the third attempt he reached the summit and found boulders, three small caves and what might have been a signal post.",
 "","approx","Bingham, National Geographic, April 1913. Exact days not given.")
e("1912-08","August 1912","month","bingham","Machu Picchu","A sol for every cave with a skull",
 "After a week with no burials found, Bingham offered a sol for each burial cave pointed out with its skull left in place. The next day local men reported eight caves; more followed. The finds rested on local knowledge of the slopes.",
 "","approx","Bingham, National Geographic, April 1913. Day not given.")
e("1912-08","August–November 1912","range","richarte","Machu Picchu","Toribio Richarte leads a digging crew",
 "Toribio Richarte and Anacleto Álvarez, the two farmers living in the ruins, were hired to lead cave-digging crews trained by Eaton, and stand first on Erdis's payrolls. Workers were paid per find, for example 80 centavos for a complete skeleton. Cosio was present when Richarte handed Erdis bones and pottery from cave 92.",
 "","verified","Bastante (2016–17), from Erdis's diary and payrolls.")
e("1912-08-26","26 August 1912","day","eaton","Machu Picchu","Eaton leaves after fifty-two graves",
 "Eaton left the site having excavated the first fifty-two graves. He found the dead mostly buried seated with knees drawn up, some in bottle-shaped pits, and noted skulls deliberately shaped in life.",
 "","verified","Bastante (date); Bingham, National Geographic, April 1913 (finds).")
e("1912-08-26","26 August 1912","day","erdis","Machu Picchu","Erdis takes over the burial caves",
 "With Eaton gone, Erdis took charge of the cave excavations, recording tombs 53 to 107 in his diary along with the work of each crew.",
 "","verified","Bastante (2016–17).")
e("1912-09","September 1912","month","bingham","Machu Picchu","Charcoal names in thirty-three places",
 "The government had required that the ruins not be defaced, and Bingham noted the irony that Peruvian visitors had already written their names in charcoal in thirty-three places. Lieutenant Sotomayor, lent by the government to oversee the work crew, was relieved in September.",
 "the crude charcoal autographs of visiting Peruvians","verified","Bingham, National Geographic, April 1913.")
e("1912-10-31","31 October 1912","day","peru-state","Lima","Decree lets Yale export its finds, with a reserve",
 "A decree under President Guillermo Billinghurst allowed the Yale expedition, as an exception to the antiquities law, to take its 1912 finds out of Peru, while reserving the government's right to reclaim unique objects and duplicates.",
 "","verified","ArThemis case note (University of Geneva).")
e("1912-11-17","17 November 1912","day","erdis","Machu Picchu","Last sherds chosen; the diary closes",
 "After a final selection of sherds with the topographer Stephenson in late October and early November, Erdis closed his 1912 diary. Bingham's count of the four months' work was about 200 small bronzes, a smaller number of pots and some 50 cases of sherds, all bound for New Haven.",
 "","verified","Bastante (dates); Bingham, National Geographic, April 1913 (totals).")
e("1913-04","April 1913","month","bingham","New Haven / Washington","'In the Wonderland of Peru' fills a magazine issue",
 "National Geographic gave its whole April issue to Bingham's account and photographs, and Harper's Monthly ran his narrative the same month. He argued that the site was the legendary Tampu Tocco from which the Incas came, and a last refuge.",
 "essentially a city of refuge","verified","Bingham, National Geographic, April 1913; Smithsonian on Harper's, April 1913.")
e("1915-05","May–June 1915","range","press","Cusco","El Sol: 'grave rumours' of smuggling",
 "From May 1915 the Cusco paper ran a series accusing the expedition of evading Peruvian customs and shipping out hundreds of boxes of antiquities, putting the number at more than 500.",
 "","verified","Yale Review of International Studies essay, citing El Sol clipping of 2 June 1915, Yale MS 664 b. 34 f. 51.")
e("1915-06-22","June 1915","month","bingham","Cusco","Bingham answers in El Sol: 74 boxes, not 500",
 "Bingham's reply, printed in El Sol, denied any breach of Peruvian law and said the expedition was shipping 74 boxes, not more than 500, and that he would never act against the laws or feelings of Peru.",
 "","verified","Yale Review of International Studies essay, citing El Sol clipping dated 22 June 1915. Spanish publication; digest only.")
e("1915-07-03","3 July 1915","day","press","Lima","El Comercio calls the charges unfounded",
 "The Lima daily defended the expedition, dismissing El Sol's accusations and reporting that nothing archaeologically important was being taken.",
 "","approx","Yale Review of International Studies essay, citing an El Comercio clipping of 3 July 1915.")
e("1915","1914–1916","range","erdis","Cusco region","Five more diaries for the last expedition",
 "Erdis came back for the 1914–15 expedition and kept five field journals running from April 1914 to February 1916, covering excavations across the region while the accusations played out in the press.",
 "","verified","Yale MS 664 finding aid, b. 21, f. 40–44.")
e("1916-01","January 1916","month","peru-state","Lima","Last finds leave Peru as a loan",
 "A government resolution allowed the 1914–15 finds to leave Peru after inspection in Lima, on condition that they be returned when requested; Yale and the National Geographic Society undertook to return them within eighteen months.",
 "","approx","ArThemis case note (17 January 1916); Yale essay gives 27 January 1916. Permits in Yale MS 664 b. 2 f. 27.")
e("1916","1916","year","eaton","New Haven","The bones described in print",
 "Eaton published his study of the human and animal remains from the Machu Picchu caves, the scientific report on the skeletons he and the local crews had dug.",
 "","approx","Eaton, The Collection of Osteological Material from Machu Picchu, Memoirs of the Connecticut Academy of Arts and Sciences (1916). Not checked against the volume.")
e("1920-10-26","26 October 1920","day","peru-state","Lima","Peru asks for its objects back",
 "Following an earlier claim of November 1918, Peru formally asked for the return of the exported material. Yale obtained an extension to January 1922 and later returned part of the loaned 1914–15 material, which Peru judged of little value.",
 "","verified","ArThemis case note (claims of 22 Nov 1918 and 26 Oct 1920; return 1921); Wikipedia, Peru–Yale dispute (return 1922).")
e("2008-12-05","5 December 2008","day","peru-state","Washington, D.C.","Peru sues Yale",
 "After years of failed talks and a 2007 memorandum that was never finalised, Peru filed suit against Yale in the federal district court in Washington for the return of the Machu Picchu objects.",
 "","verified","ArThemis case note.")
e("2010-11","November 2010","month","peru-state","Lima and New Haven","Agreement to return everything",
 "After President Alan García led a march in Lima on 5 November, Peru and Yale agreed later that month that all the excavated material would go back to Peru, with a joint research centre to be set up with the University of Cusco.",
 "","approx","ArThemis (memorandum 23 Nov 2010); Wikipedia, Peru–Yale dispute (agreement 19 Nov 2010).")
e("2011-03","March 2011","month","peru-state","Lima and Cusco","First boxes come home",
 "The first shipment from Yale reached Peru in March 2011; a second followed in December 2011, and the Museo Machupicchu opened in the Casa Concha in Cusco in November 2011, run with the Universidad San Antonio Abad.",
 "","verified","Wikipedia, Peru–Yale dispute; Bastante (Casa Concha).")
e("2012-11","November 2012","month","peru-state","Cusco","The last shipment arrives",
 "The final shipment of the collection arrived in November 2012, closing the return agreed two years earlier. The objects are held by the Universidad Nacional de San Antonio Abad in Cusco.",
 "","verified","Wikipedia, Peru–Yale dispute; KCUR/NPR (return due by end of 2012).")

claims=[
 dict(date_iso="1875",date_display="1875",eye="wiener",claim="Told of ruins on Huaina-Picchu and Matcho-Picchu; did not reach them",form="memoir",evidence="Wiener, Pérou et Bolivie (1880); cited by Bingham, Inca Land (1922)",confidence="verified"),
 dict(date_iso="1902-07-14",date_display="14 July 1902 (or 1901)",eye="lizarraga",claim="Reached the ruins and wrote 'Lizárraga 1902' in charcoal in the Temple of the Three Windows",form="other",evidence="Inscription recorded by Bingham (1911) and Cosio (1912); Bastante (2016–17)",confidence="approx"),
 dict(date_iso="1911-01",date_display="January 1911",eye="giesecke",claim="Told by Melchor Arteaga of stone ruins above the canyon; climb postponed",form="letter",evidence="Giesecke papers as used by Gade (2006)",confidence="verified"),
 dict(date_iso="1911-07-24",date_display="24 July 1911",eye="arteaga",claim="Guided Bingham and Sgt Carrasco across the Urubamba and up to the farmers' huts for a sol",form="memoir",evidence="Bingham, Inca Land (1922) ch. XVII",confidence="verified"),
 dict(date_iso="1911-07-24",date_display="24 July 1911",eye="richarte",claim="The Richarte boy led Bingham from the huts into the overgrown ruins",form="memoir",evidence="Bingham, Inca Land (1922); Peruvian accounts naming Pablo Richarte",confidence="verified"),
 dict(date_iso="1911-07-24",date_display="24 July 1911",eye="bingham",claim="Saw and photographed the temples and the Temple of the Three Windows; noted Lizárraga's name on the wall",form="journal",evidence="Yale MS 664 journal; Harper's and National Geographic, April 1913; Inca Land (1922)",confidence="verified"),
 dict(date_iso="1912-01-19",date_display="19 January 1912",eye="cosio",claim="Confirmed the 1902 inscription, farmers in residence and earlier clandestine digging",form="report",evidence="Cosio, Boletín de la Sociedad Geográfica de Lima 28 (1912); Bastante",confidence="verified"),
 dict(date_iso="1912-08",date_display="July–August 1912",eye="heald",claim="Reached the summit of Huayna Picchu on the third attempt",form="report",evidence="Bingham, National Geographic, April 1913",confidence="approx"),
 dict(date_iso="1912-08",date_display="August 1912",eye="richarte",claim="Local crews led by Richarte and Álvarez located and dug the burial caves, paid per skull and skeleton",form="diary",evidence="Erdis diary and payrolls (Yale MS 664) via Bastante",confidence="verified"),
 dict(date_iso="1912-08-26",date_display="by 26 August 1912",eye="eaton",claim="Excavated 52 graves; remains packed for the Peabody Museum",form="report",evidence="Bingham, National Geographic, April 1913; Bastante",confidence="verified"),
 dict(date_iso="1912-10-31",date_display="31 October 1912",eye="peru-state",claim="Export of 1912 finds permitted, Peru reserving the right to reclaim them",form="permit",evidence="Decree of 31 Oct 1912 (ArThemis case note)",confidence="verified"),
 dict(date_iso="1912-11-17",date_display="July–November 1912",eye="erdis",claim="About 200 small bronzes, some pots and about 50 cases of sherds taken to New Haven",form="diary",evidence="Erdis diary (Bastante); Bingham, National Geographic, April 1913",confidence="verified"),
 dict(date_iso="1915-06-02",date_display="May–June 1915",eye="press",claim="Expedition accused of shipping more than 500 boxes past customs; Bingham replied 74",form="newspaper",evidence="El Sol clippings, Yale MS 664 b. 34 f. 51, cited in Yale Review of International Studies",confidence="verified"),
 dict(date_iso="1916-01",date_display="January 1916",eye="peru-state",claim="1914–15 finds allowed out on loan, returnable on request within 18 months",form="permit",evidence="ArThemis case note; permits in Yale MS 664 b. 2 f. 27",confidence="approx"),
 dict(date_iso="2008-12-05",date_display="5 December 2008",eye="peru-state",claim="Lawsuit filed in Washington, D.C. for return of the collection",form="other",evidence="ArThemis case note",confidence="verified"),
 dict(date_iso="2012-11",date_display="March 2011–November 2012",eye="peru-state",claim="Collection returned from Yale to Cusco in three shipments; now at UNSAAC and the Casa Concha museum",form="other",evidence="Wikipedia, Peru–Yale dispute; Bastante",confidence="verified"),
]

conv=[
 dict(date="1911-01",label="Rain at Mandor Pampa: the first telling",eyes=["giesecke","arteaga"],note="Arteaga tells the Cusco rector about ruins across the river; the rector postpones the climb and six months later sends Bingham instead. The farmer's knowledge reaches the expedition through a university official."),
 dict(date="1911-07-24",label="The climb of 24 July 1911",eyes=["bingham","arteaga","carrasco","richarte","alvarez","lizarraga"],note="Six people on one ridge, one writer. Arteaga does not want to go; the sergeant crosses barefoot; two families are at home on the terraces; a boy leads the way; and a signature from 1902 is waiting on the wall. Every local voice here comes through Bingham's pen."),
 dict(date="1912-01-19",label="Cosio's climb with Lizárraga",eyes=["cosio","lizarraga","alvarez"],note="Between the two Yale seasons a Peruvian professor goes up with the man who signed the wall, and hears from Álvarez that he has lived there eight years. Cosio's article denies Bingham the word 'discoverer' the same year."),
 dict(date="1912-07-23",label="Students on the dig",eyes=["giesecke","erdis","heald"],note="The rector who passed on the tip brings thirteen Cusco students to watch the trenches Erdis is recording, while Heald's crew cuts trail and bridge."),
 dict(date="1912-08-26",label="Eaton leaves; the crews dig on",eyes=["eaton","erdis","richarte","alvarez"],note="The Yale bone specialist goes home; the diarist takes over; and the two farming householders lead the crews that find the caves. The record of who found what lies in Erdis's payrolls."),
 dict(date="1912-10-31",label="Permit and last selection",eyes=["peru-state","erdis","bingham"],note="Lima grants the export as an exception with a right of reclaim while Erdis and Stephenson pick which sherds go north. The 'reserve' clause is the root of the claims of 1918, 1920 and 2008."),
 dict(date="1915-06",label="'Grave rumours' in Cusco",eyes=["press","bingham","erdis"],note="El Sol counts more than 500 boxes; Bingham answers 74; El Comercio sides with the expedition; Erdis is still in the field. The quarrel turns the next permit into a loan."),
]

ties=[
 dict(a="giesecke",b="arteaga",kind="met",note="They met at Mandor Pampa in January 1911, when Arteaga told the rector of ruins above the canyon."),
 dict(a="giesecke",b="bingham",kind="met",note="Giesecke met Bingham in Cusco in 1909 and again in July 1911, when he told him about Arteaga's ruins."),
 dict(a="arteaga",b="bingham",kind="met",note="Arteaga guided Bingham across the river and up the slope on 24 July 1911 for a sol."),
 dict(a="carrasco",b="bingham",kind="met",note="The sergeant was the government escort assigned to Bingham and climbed with him on 24 July 1911."),
 dict(a="richarte",b="bingham",kind="met",note="The Richarte household received Bingham on the ridge and sent their boy to guide him."),
 dict(a="lizarraga",b="richarte",kind="met",note="Both came from the Mollepata area; later accounts place Richarte among Lizárraga's companions and say Lizárraga encouraged the families to settle on the ridge."),
 dict(a="lizarraga",b="cosio",kind="met",note="Lizárraga guided Cosio to the ruins on 19 January 1912, three weeks before he drowned."),
 dict(a="cosio",b="erdis",kind="met",note="As government delegate Cosio watched the 1912 excavation Erdis was recording and asked for fuller records of the finds."),
 dict(a="richarte",b="erdis",kind="met",note="Richarte led a paid digging crew in 1912 and stands first on Erdis's payrolls."),
 dict(a="eaton",b="erdis",kind="met",note="Eaton trained the crews and dug the first 52 graves; Erdis continued from tomb 53 after Eaton left on 26 August 1912."),
 dict(a="heald",b="bingham",kind="met",note="Heald built the 1912 bridge and trail and climbed Huayna Picchu on Bingham's orders; Bingham told the story in 1913."),
 dict(a="press",b="bingham",kind="opposite sides",note="El Sol accused the expedition of smuggling in 1915; Bingham answered in its own pages."),
 dict(a="peru-state",b="bingham",kind="opposite sides",note="The state licensed Bingham's exports in 1912 and 1916 with reserve clauses, and from 1918 asked for the objects back."),
 dict(a="wiener",b="bingham",kind="read each other",note="Bingham cites Wiener's 1875 report of ruins on Huayna Picchu and Machu Picchu in Inca Land (1922)."),
]

threads=[
 dict(to="v1:ww1",note="Bingham learned to fly in 1917 and organised US Army aviation training; in 1918 he commanded the American flying school at Issoudun in France."),
 dict(to="v14:potosi-1545",note="Bingham came to the Urubamba to look for Vilcabamba, the last Inca refuge, taken by Viceroy Francisco de Toledo's expedition in 1572; the same viceroy reorganised the forced labour draft (mita) for the Potosí mines in the early 1570s."),
 dict(to="tutankhamun-1922",note="In January 1916 Peru let Bingham's last finds leave only as a loan returnable on demand; a few years later Egypt kept the whole Tutankhamun tomb group in Cairo instead of dividing it with the excavators. Both mark source countries taking back control of what left their soil."),
]

images=[
 dict(url="https://download.osmand.net/wiki/File:The_three-windowed_temple_facing_the_plaza_in_Machu_Picchu_1911.jpg",title="The Temple of the Three Windows, 1911",caption="Photograph by Hiram Bingham, described on its file page as his first photograph of the three-windowed temple facing the plaza. Lizárraga's 1902 charcoal name was on this building.",date="1911",credit="Hiram Bingham III (Wikimedia Commons file, mirrored)"),
 dict(url="https://download.osmand.net/wiki/File:Partial_view_of_Machu_Picchu_in_1911.jpg",title="Machu Picchu before the 1912 clearing",caption="A partial view of the ruins under brush and trees in 1911, published in National Geographic in April 1913 to show how much the 1912 crews cleared. The file page credits H. L. Tucker, who mapped the site in September 1911.",date="1911",credit="H. L. Tucker / National Geographic, April 1913"),
 dict(url="https://en.wikipedia.com/wiki/File:Hiram_Bingham_III_at_his_tent_door_near_Machu_Picchu_in_1912.jpg",title="Bingham at his tent, 1912",caption="Hiram Bingham at the door of his tent near Machu Picchu during the 1912 Yale–National Geographic excavation season.",date="1912",credit="Yale Peruvian Expedition / National Geographic"),
 dict(url=NG13,title="'In the Wonderland of Peru' (April 1913)",caption="National Geographic's online reprint of Bingham's April 1913 article, which filled the whole issue and carried the 1911–12 photographs, the cave-reward story and the count of finds sent to New Haven.",date="April 1913",credit="National Geographic Society"),
 dict(url=MACQ,title="Göhring's map of December 1874",caption="Page reproducing Herman Göhring's map dated Cuzco, December 1874, which marks 'Macchu-Picchu' and 'Huainu-Picchu' as mountains but shows no ruins.",date="1874",credit="Herman Göhring; Biblioteca Nacional del Perú (as reproduced by Kim MacQuarrie)"),
]

further=[
 dict(title="Hiram Bingham, Inca Land: Explorations in the Highlands of Peru (1922), Project Gutenberg",url=INCAB),
 dict(title="Hiram Bingham, 'In the Wonderland of Peru', National Geographic, April 1913",url=NG13),
 dict(title="José M. Bastante, 'Los trabajos de las Expediciones Peruanas de Yale en la llaqta de Machupicchu' (Ministerio de Cultura del Perú)",url=BAST),
 dict(title="Daniel W. Gade, 'Albert A. Giesecke (1883–1968)', Expedition 48.3 (2006)",url=GADE),
 dict(title="Kim MacQuarrie, 'Machu Picchu: Earliest Maps and 19th Century (pre-Hiram Bingham) Visitors'",url=MACQ),
 dict(title="ArThemis (University of Geneva), case note: Machu Picchu Collection – Peru and Yale University",url=UNIGE),
 dict(title="Yale Peruvian Expedition Papers (MS 664), finding aid",url=YALEMS),
]

intro=[
 "On the morning of 24 July 1911 a Yale lecturer, a police sergeant and a farmer crossed the Urubamba on a few lashed logs and climbed a steep slope in the rain. At the top they found two families at home on stone terraces built some 450 years earlier, and a boy who knew the way into the ruins. Machu Picchu was already ancient, already named on maps, already visited, and already farmed. What changed that day was who would write about it.",
 "The written record is lopsided, and this chapter says so plainly. Hiram Bingham wrote a field journal, magazine articles and books; his engineer Ellwood Erdis kept a diary of the 1912 dig; Peruvian newspapers and decrees speak in their own words. Melchor Arteaga, the Richarte and Álvarez families and Agustín Lizárraga left no writings: their words survive almost entirely through visitors, chiefly Bingham, the Cusco professor José Gabriel Cosio and Erdis's payrolls. Each of their entries is labelled with who recorded it.",
 "The names reached print long before Bingham. Herman Göhring's map, dated Cuzco December 1874, marks Macchu-Picchu and Huainu-Picchu as mountains; the French traveller Charles Wiener was told of ruins there in 1875 and printed the names in 1880. Lizárraga signed a window in charcoal in 1902, and farming families had moved onto the terraces by 1904 or so. In 2008 the researcher Paolo Greer argued from documents of 1887 that the German entrepreneur Augusto Berns had formed a company to exploit 'huacas del Inca' near Torontoy and may have known the site; the link to Machu Picchu is his inference, and other historians doubt that Berns ever reached it.",
 "In 1912 Yale and the National Geographic Society returned to clear and dig. Kenneth Heald cut the trail; George Eaton trained local crews to find burial caves; Erdis recorded the work day by day. Richarte and Álvarez, the two householders in the ruins, led digging crews paid by the find. A decree of 31 October 1912 let the finds go to New Haven with Peru reserving a right to reclaim them; another in January 1916, after a newspaper campaign in Cusco about smuggling, let the last finds out only as a loan.",
 "The chapter closes with dated facts on the return: formal Peruvian claims in 1918 and 1920, a partial return in the early 1920s, a lawsuit in 2008, an agreement in November 2010, and three shipments from Yale to Cusco between March 2011 and November 2012. Whether Bingham 'discovered' Machu Picchu has been argued since Cosio's article of 1912; here it is set out as the positions of the people who held them.",
]

cal="All dates are Gregorian. Some sources disagree: Lizárraga's climb is dated 14 July 1902 by Cosio (1912) and by the charcoal inscription, but 14 July 1901 by a 1961 Peruvian essay; the 1916 export resolution is given as 17 January or 27 January 1916; and the 2010 agreement as 19 or 23 November 2010. In each case the entry shows the month only or is marked approx."

doc=dict(id="machu-picchu-1911",
 title="Machu Picchu: the Families Who Lived There and the Yale Expedition",
 short_title="Machu Picchu, 1911",
 subtitle="Machu Picchu and the Urubamba canyon, Peru, 1875–1916, with the return of 2011–12",
 span="1875–2012",intro=intro,calendar_note=cal,eyes=eyes,entries=E,claims=claims,convergences=conv,ties=ties,
 threads_out=threads,images=images,further=further,
 vantage_key="0 = living in the ruins or leading the expedition; 1 = on the ridge as guide, escort, worker or delegate; 2 = in Cusco; 3 = in Lima, the seat of government; 4 = abroad or passing by.")
E.sort(key=lambda x:x["date_iso"])
json.dump(doc,open(OUT,"w"),ensure_ascii=False,indent=1)
ids={x["id"] for x in eyes}
for x in E+claims: assert x["eye"] in ids, x
for c in conv:
    for i in c["eyes"]: assert i in ids,i
for t in ties: assert t["a"] in ids and t["b"] in ids
for x in E:
    if x["quote"]: assert len(x["quote"].split())<=12, x["quote"]
for y in eyes: assert len(y["short"])<=16
print(len(eyes),len(E),len(claims),len(conv),len(ties))
