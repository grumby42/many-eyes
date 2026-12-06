import json
OUT="/tmp/claude-0/-home-claude/fa284f55-6839-573e-8ba4-d29a7355a349/scratchpad/vol18/ch-troy-1871.json"
TIR="https://gutenberg.org/files/45190/45190-h/45190-h.htm"
TIR_T="Troy and Its Remains (London: John Murray, 1875; ed. Philip Smith, trans. L. Dora Schmitz), Project Gutenberg"
HES="https://www.ascsa.edu.gr/uploads/media/hesperia/148361.pdf"
BENNET="https://www.timeshighereducation.com/books/schliemann-and-after/158243.article"
ASLAN="https://dergipark.org.tr/en/download/article-file/663996"
USLU="https://dare.uva.nl/id/d46abf4f-b00e-47ec-abd0-3853be41bc40"
SMB="https://www.smb.museum/en/whats-new/detail/150-years-since-heinrich-schliemann-uncovered-the-treasure-of-priamos-in-troy/"
D1868="https://core-prod.cambridgecore.org/core/journals/annual-of-the-british-school-at-athens/article/schliemanns-diary-greece-and-the-troad-18681/ABD24C1F08C6B83E5C7BACFD3015000F"
GIESSEN="https://jlupub.ub.uni-giessen.de/bitstreams/db4c1f82-f384-4762-bc05-25642386cae7/download"
WIKI_S="https://ipfs.ssi.eecc.de/ipns/en.wikipedia-on-ipfs.org/wiki/Heinrich_Schliemann"
WIKI_T="https://en.wikipedia.org/wiki/Treasure_of_Priam"
BMCR="https://bmcr.brynmawr.edu/1996/1996.03.09/"
DYCK="https://grbs.library.duke.edu/index.php/grbs/article/download/4071/6083/16043"
CSM="https://csmonitor.com/1996/0417/17121.html"
FC1="https://collections.ascsa.edu.gr/item/schliemann/0cd79cde-213d-4947-9972-e7fd8d156098"
FC2="https://collections.ascsa.edu.gr/item/schliemann/ff1e669a-4fb3-4628-b03f-f218eaf94d91"
ROST="https://www.schliemann-museum.de/raum-3/schliemann-erhaelt-die-doktorwuerde/"
DOERP="https://en.wikipedia.org/wiki/Wilhelm_D%C3%B6rpfeld"
SOPH="https://en.wikipedia.org/wiki/Sophia_Schliemann"

HIS=(39.9575,26.2389)

eyes=[
 dict(id="schliemann",short="Schliemann",name="Heinrich Schliemann",life="1822–1890",
  role="Retired merchant, aged 46–51 during the first Troy campaigns; self-taught Homer enthusiast with a Rostock doctorate (1869)",
  side="Private excavator under an Ottoman permit; German-born, living in Athens",
  where="Hisarlık mound, a hut on the site, and Athens between seasons",lat=HIS[0],lon=HIS[1],
  waypoints=[dict(lat=39.93,lon=26.17,label="Bunarbashi (Pınarbaşı) heights, August 1868"),
             dict(lat=HIS[0],lon=HIS[1],label="Hisarlık, test trench April 1870; seasons 1871–73"),
             dict(lat=37.98,lon=23.73,label="Athens, home; treasure unpacked 26 June 1873"),
             dict(lat=40.85,lon=14.25,label="Naples, died 26 December 1890")],
  vantage=0,vantage_label="the excavator",form="dated published reports, private diaries and letters",language="German (reports and diaries; diaries also in several other languages); English translation 1875",
  authenticity="His dated field reports were sent to the Augsburger Allgemeine Zeitung and collected as Trojanische Alterthümer (1874); the English version, Troy and Its Remains (1875), keeps the dates. His diaries and letters are in the Gennadius Library archive of the American School of Classical Studies at Athens. Since W. M. Calder III (1972) and David Traill (1980s–1990s), comparisons of diary and print have shown that he altered or embellished several episodes, the treasure find among them; others (e.g. E. Bloedow, 1996) judge the charge of systematic deceit overstated.",
  bio="A former indigo and gold-dust trader who had grown rich in Russia and California, he turned to Homer in the late 1860s. He dug at Hisarlık with gangs of up to 160 local men and published fortnightly reports from the trench, which makes him both the chapter's busiest witness and its least neutral one.",
  sources=[dict(title=TIR_T,url=TIR),dict(title="Schliemann's diary: Greece and the Troad, 1868 (Annual of the British School at Athens)",url=D1868)]),
 dict(id="frank-calvert",short="Frank Calvert",name="Frank Calvert",life="1828–1908",
  role="Malta-born British consular official at the Dardanelles, amateur archaeologist and landowner, aged about 40 in 1868",
  side="Levantine British family resident in the Troad",
  where="Çanakkale (the Dardanelles) and the family's Thymbra farm near Hisarlık",lat=40.146,lon=26.406,
  waypoints=[dict(lat=HIS[0],lon=HIS[1],label="His own trenches on Hisarlık, 1863–65"),dict(lat=40.146,lon=26.406,label="Dardanelles (Çanakkale), home and consulate")],
  vantage=1,vantage_label="the landowner who pointed the way",form="published letters and articles; correspondence",language="English",
  authenticity="His 1859 article and letters to the press survive in print; his letter in the Levant Herald of 25 January 1873 is known in part through Schliemann's reply. Susan Heuck Allen's Finding the Walls of Troy (1999) reconstructs his role from family and archive papers.",
  bio="Calvert bought part of the Hisarlık mound in the 1850s, believing it was Homer's Troy, and dug test trenches there in 1863–65 before money ran out. He told Schliemann about the mound in August 1868, let him dig on his half in return for a share of finds, and then argued with him in print over how old the deepest layers were.",
  sources=[dict(title="John Bennet, review of S. H. Allen, Finding the Walls of Troy (Times Higher Education, 11 June 1999)",url=BENNET),dict(title=TIR_T,url=TIR)]),
 dict(id="frederick-calvert",short="F. Calvert",name="Frederick William Calvert",life="fl. 1840s–1870s",
  role="Frank Calvert's elder brother; former British consul, running the family's Thymbra farm at Akça Köy",
  side="Calvert family, Troad",where="Thymbra Farm, a few kilometres from Hisarlık",lat=39.93,lon=26.27,
  vantage=1,vantage_label="the neighbour whose farm hid the treasure",form="dated letters",language="English",
  authenticity="Letters from him to Schliemann written at Thymbra Farm (e.g. 10 April and 3 November 1873) are catalogued in the Heinrich Schliemann Papers, ASCSA (Box 68). Their contents are not summarised here beyond what published studies report.",
  bio="Frederick's career had collapsed in an insurance-fraud scandal in the 1860s, but by the 1870s he was back on the family farm. Schliemann called him 'my friend' in 1871 for draining the marsh, and in 1873 sent him the crates from the dig to hold.",
  sources=[dict(title="Letter, F. W. Calvert to H. Schliemann, 10 April 1873 (ASCSA, Schliemann Papers B68 no. 118)",url=FC1),dict(title="Letter, F. W. Calvert to H. Schliemann, 3 November 1873 (ASCSA, Schliemann Papers B68 no. 364)",url=FC2),dict(title="D. A. Traill, How Schliemann smuggled 'Priam's Treasure' from the Troad to Athens (Hesperia)",url=HES)]),
 dict(id="sophia",short="Sophia",name="Sophia Engastromenou Schliemann",life="1852–1932",
  role="Athenian, Schliemann's second wife from 1869; aged 19–21 during the campaigns",
  side="Greek; the excavator's household",where="Hisarlık in the 1871–73 seasons; Athens from May 1873",lat=37.98,lon=23.73,
  waypoints=[dict(lat=HIS[0],lon=HIS[1],label="At the dig, 1871, 1872 and early 1873"),dict(lat=37.98,lon=23.73,label="Athens, after her father's death, May 1873")],
  vantage=1,vantage_label="the wife written into the find",form="later accounts and edited memoir (labelled); her presence is known mostly through her husband's reports",language="Greek, German",
  authenticity="Schliemann's published report of 17 June 1873 puts her beside him at the find; his own diary and letters show she was in Athens, and he later admitted the story was invented. Her own later statements and the 1892 Selbstbiographie she co-edited are retrospective.",
  bio="Married at 17 to a man thirty years older, she did spend weeks on the mound, supervised workers and was photographed wearing the gold. Her placement at the moment of discovery became the most famous image of the dig and is now a standard example of how the published record was shaped.",
  sources=[dict(title="Sophia Schliemann (Wikipedia)",url=SOPH),dict(title=TIR_T,url=TIR)]),
 dict(id="sarkis",short="Sarkis",name="Georgios Sarkis",life="fl. 1871",
  role="Armenian official, second secretary of the chancellery of justice, assigned as Ottoman overseer in 1871",
  side="Ottoman government",where="Hisarlık, autumn 1871",lat=HIS[0],lon=HIS[1],
  vantage=1,vantage_label="the first government watcher",form="known only through Schliemann's reports",language="—",
  authenticity="No writing of his own is known; he appears in Schliemann's report of 18 October 1871.",
  bio="The Ottoman permit required a state official on site to watch the work and claim the government's share. Schliemann recorded his name and that he had to pay him 23 piasters a day, which shows how the watcher depended on the watched.",
  sources=[dict(title=TIR_T+", ch. I (18 Oct 1871)",url=TIR)]),
 dict(id="amin",short="Amin Effendi",name="Amin Effendi",life="fl. 1873",
  role="Ottoman overseer (government watcher) at the 1873 excavation",
  side="Ottoman government",where="Hisarlık, spring 1873",lat=HIS[0],lon=HIS[1],
  vantage=1,vantage_label="the watcher who missed the gold",form="known through Schliemann's accounts and Ottoman official records",language="Ottoman Turkish",
  authenticity="No diary of his survives. Secondary works report that he was afterwards sentenced to prison; this is given as approximate.",
  bio="Amin Effendi was the official meant to see every find and secure the state's half. Schliemann's published story of calling the workmen's rest break before the gold was cut out was written to explain how the find escaped both the diggers and him.",
  sources=[dict(title="Treasure of Priam (Wikipedia)",url=WIKI_T),dict(title="R. Aslan, 'Atina'da Ne Oldu? Priamos Hazineleri ve Osmanlı Devleti'nin Tutumu' (2019)",url=ASLAN)]),
 dict(id="safvet",short="Safvet Pasha",name="Mehmed Esad Safvet Pasha",life="1814–1883",
  role="Ottoman Minister of Public Instruction (Maarif), responsible for antiquities and the Imperial Museum",
  side="Ottoman government, Istanbul",where="Istanbul (the ministry)",lat=41.011,lon=28.983,
  vantage=3,vantage_label="the ministry that granted the permit and sued",form="official correspondence (Ottoman archives)",language="Ottoman Turkish",
  authenticity="His ministry's papers survive in the Ottoman state archives and have been studied by G. Uslu (2009) and R. Aslan (2019); they are summarised here from those studies.",
  bio="Under the 1869 antiquities regulation the ministry issued Schliemann's permit, which required finds to be shared. When the treasure surfaced in Athens the ministry had customs officers investigated, bought land at Hisarlık in the state's name, and pursued a case in the Greek courts before settling for cash.",
  sources=[dict(title="G. Uslu, 'Ottoman appreciation of Trojan heritage 1870–1875', TMA 41 (2009)",url=USLU),dict(title="R. Aslan (2019), Gastroia 3.1",url=ASLAN)]),
 dict(id="dethier",short="Dethier",name="Philipp Anton Dethier",life="1803–1881",
  role="German-born director of the Ottoman Imperial Museum (Müze-i Hümayun) in Istanbul",
  side="Ottoman government",where="Istanbul; Athens in spring 1874",lat=41.011,lon=28.981,
  waypoints=[dict(lat=41.011,lon=28.981,label="Imperial Museum, Istanbul"),dict(lat=37.98,lon=23.73,label="Athens, for the lawsuit, April 1874")],
  vantage=2,vantage_label="the museum man sent to Athens",form="official documents (Ottoman archives)",language="German, French, Ottoman Turkish",
  authenticity="His mission appears in Ottoman documents cited by R. Aslan (2019), including a note of 5 April 1874 that he would leave the next day.",
  bio="Dethier ran the small imperial collection that the permit meant to fill with the state's share of finds. In 1874 he was sent to Athens to press the claim in person, with less travel money than he had asked for.",
  sources=[dict(title="R. Aslan (2019)",url=ASLAN)]),
 dict(id="renkoi",short="Renkoï men",name="The workmen of Renkoï, Kalifatli and Yenişehir",life="fl. 1871–1873",
  role="Greek and Turkish villagers hired by the day as diggers, 80–160 at a time",
  side="Local villages of the Troad (Renkoï/Intepe, Kalifatli, Yenişehir, Çıplak)",where="Hisarlık trenches",lat=40.01,lon=26.32,
  vantage=1,vantage_label="the diggers",form="known only through Schliemann's reports",language="Greek, Turkish",
  authenticity="No writing by the workmen is known; their pay, strikes, accidents and names of foremen survive only in Schliemann's reports.",
  bio="Most of the earth at Hisarlık was moved by men from the nearby villages, paid about 9–10 piasters a day. They struck for better terms, were nearly buried when a cutting fell in, and carried off cut stone from the excavated walls for a church belfry and village houses — a reminder that the ruins were also a local quarry.",
  sources=[dict(title=TIR_T,url=TIR)]),
 dict(id="virchow",short="Virchow",name="Rudolf Virchow",life="1821–1902",
  role="Berlin pathologist, anthropologist and liberal politician, aged 57 in 1879",
  side="German science; Schliemann's ally",where="Hisarlık and the Troad, April–May 1879; spring 1890",lat=HIS[0],lon=HIS[1],
  waypoints=[dict(lat=52.52,lon=13.405,label="Berlin"),dict(lat=HIS[0],lon=HIS[1],label="Hisarlık, early April 1879"),dict(lat=39.70,lon=26.85,label="Mount Ida, May 1879")],
  vantage=1,vantage_label="the scientist in the trench",form="letters, scientific papers and a preface",language="German",
  authenticity="More than a hundred letters each way between Schliemann and Virchow survive; Schliemann's were edited by Ernst Meyer (1936). Virchow published his Troad observations in 1879–80 and wrote the preface to Ilios (1880).",
  bio="Virchow gave Schliemann scientific respectability in Germany. At Hisarlık he studied the plain's geology, plants and climate, examined food remains and building materials, and practised medicine among the villagers.",
  sources=[dict(title="E. Meyer, 'Virchows Anteil an Schliemanns Werk' (Gießen)",url=GIESSEN)]),
 dict(id="dorpfeld",short="Dörpfeld",name="Wilhelm Dörpfeld",life="1853–1940",
  role="German architect-archaeologist trained at Olympia; Schliemann's collaborator from 1882",
  side="German Archaeological Institute (Athens)",where="Hisarlık, 1882 and 1888–90; Athens",lat=HIS[0],lon=HIS[1],
  vantage=1,vantage_label="the architect who sorted the layers",form="reports and monographs",language="German",
  authenticity="His work at Troy is recorded in Schliemann's Troja (1884) and his own Troja und Ilion (1902).",
  bio="Dörpfeld brought the stratigraphic methods of Olympia to Hisarlık, sorting Schliemann's jumbled 'cities' into sequence. After Schliemann's death he showed that the sixth city, not the second, belonged to the Mycenaean age, and publicly credited Calvert in 1902.",
  sources=[dict(title="Wilhelm Dörpfeld (Wikipedia)",url=DOERP)]),
 dict(id="unverzagt",short="Unverzagt",name="Wilhelm Unverzagt",life="1892–1971",
  role="Director of the Berlin Museum für Vor- und Frühgeschichte in 1945",
  side="Berlin State Museums",where="Zoo flak tower, Berlin",lat=52.5103,lon=13.3445,
  vantage=0,vantage_label="the keeper who handed it over",form="later accounts and museum records",language="German",
  authenticity="His handover of the crates is recorded in later museum histories and in reporting after the Soviet holdings were made public in the 1990s.",
  bio="Unverzagt stayed with the crates of Trojan gold in the anti-aircraft bunker at the Berlin Zoo as the city fell, and passed them to Soviet officials. They vanished from view for nearly fifty years.",
  sources=[dict(title="Treasure of Priam (Wikipedia)",url=WIKI_T),dict(title="Staatliche Museen zu Berlin, '150 years since…' (31 May 2023)",url=SMB)]),
 dict(id="traill",short="Traill",name="David A. Traill",life="20th–21st c.",
  role="Classicist at the University of California, Davis; leading critic of Schliemann's reliability",
  side="Modern scholarship",where="Davis, California, and the Gennadius Library archive, Athens",lat=38.54,lon=-121.74,
  vantage=4,vantage_label="the later reader of the diaries",form="scholarly articles and a book (dated positions)",language="English",
  authenticity="His positions are given as dated publications: Journal of Hellenic Studies 104 (1984); Hesperia (late 1980s); Schliemann of Troy: Treasure and Deceit (1995).",
  bio="Following W. M. Calder III's 1972 challenge, Traill compared Schliemann's diaries and letters with his books and argued that the treasure story, Sophia's presence and other episodes were reshaped for publication. His conclusions are disputed in detail by other scholars.",
  sources=[dict(title="D. A. Traill, How Schliemann smuggled 'Priam's Treasure' (Hesperia, PDF)",url=HES),dict(title="E. Bloedow, review of Traill 1995, BMCR 1996.03.09",url=BMCR)]),
]

E=[]
def e(d,disp,prec,eye,place,head,dig,src,conf="verified",quote=""):
    E.append(dict(date_iso=d,date_display=disp,precision=prec,eye=eye,place=place,headline=head,digest=dig,quote=quote,confidence=conf,source_note=src))

e("1863-01-01","1863–1865","range","frank-calvert","Hisarlık","Calvert's test trenches on his own half of the mound",
 "Convinced since the 1850s that Hisarlık rather than the Bunarbashi heights was Homer's Troy, Calvert dug exploratory trenches on the part of the mound his family owned. He lacked the money to go further and looked for a richer backer.",
 "Bennet, review of Allen (1999); A. R. Dyck, GRBS (1990), says Calvert dug in 1865 and stopped for lack of funds.",conf="approx")
e("1868-08-11","c. 10–14 August 1868","range","schliemann","Bunarbashi (Pınarbaşı), Troad","Digging for Troy at the wrong hill",
 "On his first trip to the Troad Schliemann went first to the Bunarbashi heights, then the favoured candidate for Troy, and dug test pits there. His diary entries from these days survive and differ in places from the book he made of them.",
 "Schliemann's diary 1868 (ABSA study cites an entry of 11 August); Troy and Its Remains, ch. IV mentions 'my excavations of 1868 on the heights of Bunarbashi'.",conf="approx")
e("1868-08-15","c. 15 August 1868","day","frank-calvert","Çanakkale (Dardanelles)","Calvert tells the visitor about Hisarlık",
 "Calvert met Schliemann as the visitor was about to leave the Dardanelles and explained why he believed the mound at Hisarlık was Troy. Schliemann's later published account presented the identification as his own reasoning; his diary shows the Calvert name spelled correctly only from 16 August, after the meeting.",
 "ABSA study of the 1868 diary (notes 112, 137); EBSCO research starter; Bennet review of Allen.",conf="approx")
e("1869-04-27","27 April 1869","day","schliemann","Rostock (in absentia)","Doctorate for the Troy travel book",
 "The University of Rostock awarded Schliemann a doctorate in his absence, partly on the strength of Ithaka, der Peloponnes und Troja, published that year in German and French. The book argued that Hisarlık was Troy; Traill later showed parts of its topography drew on other authors.",
 "Schliemann-Museum Ankershagen, room 3; Wikipedia (Schliemann) on Traill.")
e("1869-09-24","24 September 1869","day","sophia","Athens","Married at seventeen",
 "Sophia Engastromenou, a 17-year-old Athenian, married Schliemann, then 47 and newly divorced. She would accompany him to the mound in 1871 and 1872 and into the first months of 1873.",
 "Sophia Schliemann (Wikipedia).")
e("1870-04-15","April 1870","month","schliemann","Hisarlık, north-west corner","A trench dug without a permit",
 "Without an Ottoman permit Schliemann cut a trench into the north-west corner of the mound and found walls. The unauthorised dig hardened Ottoman caution, and the state moved to acquire land on the hill in its own name.",
 "Troy and Its Remains, ch. I (18 Oct 1871): 'an excavation which I made on its north-western corner in April 1870'; Smithsonian (2022) on digging without a permit; Aslan (2019) on the state purchase.",conf="verified")
e("1871-09-27","27 September 1871","day","schliemann","Dardanelles","Arrival with the firman",
 "After a year of negotiation in Istanbul Schliemann reached the Dardanelles carrying his permit. Its terms obliged him to share finds with the Imperial Museum and to accept a government overseer.",
 "Troy and Its Remains, ch. I: 'on the 27th of September I arrived at the Dardanelles with my firman'.",quote="I arrived at the Dardanelles with my firman.")
e("1871-10-11","Wednesday 11 October 1871","day","schliemann","Hisarlık","Eight men, then thirty-five, then seventy-four",
 "Digging began with eight workmen; the next morning there were 35 and on the 13th, 74. He started on the northern slope, intending to drive a cutting straight through the mound to the native rock.",
 "Troy and Its Remains, ch. I (18 Oct 1871).",quote="I again commenced my excavations with 8 workmen.")
e("1871-10-18","18 October 1871","day","sarkis","Hisarlık","The overseer on the excavator's payroll",
 "Schliemann's first report names the government watcher as Georgios Sarkis, an Armenian clerk of the justice chancellery, and notes he must pay him 23 piasters a day. Nothing from Sarkis himself survives.",
 "Troy and Its Remains, ch. I (18 Oct 1871).")
e("1871-10-18","18 October 1871","day","schliemann","Hisarlık","Rain, quinine and a Homer-loving wife",
 "Rain stopped the work long enough for him to write. He took quinine every morning against the marsh fever and wrote that his wife, an Athenian, was helping on site.",
 "Troy and Its Remains, ch. I.",quote="because it is raining heavily")
e("1871-10-26","26 October 1871","day","renkoi","Hisarlık","Eighty Greeks from Renkoï move the mound",
 "Schliemann reported an average of 80 men a day, all Greeks from the village of Renkoï nearby. He also noted that Frederick Calvert was having the marsh channels opened to drain the plain.",
 "Troy and Its Remains, ch. I–II.",quote="All of my workmen are Greeks, from the neighbouring village of Renkoï")
e("1871-11-24","24 November 1871","day","schliemann","Hisarlık","Wet weather ends the first season",
 "After three working days in continual rain he closed the season, sure he had reached the ruins of Troy and planning to return on 1 April. A malignant fever was going round the plain.",
 "Troy and Its Remains, chs IV–V (18/21 and 24 Nov 1871); Dyck (1990) gives 11 Oct–25 Nov.")
e("1872-04-05","5 April 1872","day","renkoi","Hisarlık","A hundred men from three villages",
 "The second season opened with about 100 Greek workmen from Renkoï, Kalifatli and Yenişehir, with Sophia present. Schliemann now planned a great platform cut across the whole mound.",
 "Troy and Its Remains, ch. VI (5 Apr 1872); Dyck (1990): resumed 1 April 1872.")
e("1872-04-25","25 April 1872","day","renkoi","Hisarlık","The Renkoï men lay down their tools",
 "About 70 workmen from Renkoï announced they would not work on a particular day, and seven of twenty days were lost to rain and church festivals. In May he raised the daily wage to 10 piasters, about two francs.",
 "Troy and Its Remains, chs VII–VIII (25 Apr, 11 May 1872).")
e("1872-05-23","23 May 1872","day","renkoi","Hisarlık","A wall of earth falls on six diggers",
 "While six men were undercutting a high face, it collapsed with a crash. All got out unhurt, which Schliemann called a miracle; the episode shows how deep and steep the cuttings had become.",
 "Troy and Its Remains, ch. IX (23 May 1872).")
e("1872-06-18","18 June 1872","day","frank-calvert","Hisarlık, Calvert's field","Digging on Calvert's half for a share of finds",
 "Schliemann opened a third platform on the part of the hill owned by Frank Calvert, with Calvert's consent and on condition that finds be shared between them. The bargain left the Calverts with a stake in whatever came out of the ground.",
 "Troy and Its Remains, ch. X (18 June 1872); Dyck (1990).")
e("1872-08-04","4 August 1872","day","schliemann","Hisarlık","The 'Great Tower' and a Pergamus of Troy",
 "He announced a massive stone structure, which he named the Great Tower of Ilium, and began calling the citadel the 'Pergamus of Troy'. A Greek inscription of the people of Ilion also came to light.",
 "Troy and Its Remains, ch. XII (4 Aug 1872).")
e("1872-09-28","28 September 1872 (report from Athens)","day","renkoi","Yenişehir and Çıplak","The ruins become a quarry",
 "Returning briefly in September, Schliemann found that dressed stones from his trenches had been carried off — for a belfry in the Christian village of Yenişehir and for houses in the Turkish village of Çıplak. He hired 20 men and posted a watchman with a musket.",
 "Troy and Its Remains, ch. XIV (Athens, 28 Sept 1872).")
e("1873-01-25","25 January 1873","day","frank-calvert","Dardanelles","Calvert goes to the press",
 "In the Levant Herald of Constantinople Calvert questioned Schliemann's conclusions, arguing among other points that a city of stone implements could not be Homer's Troy, since Homer would have mentioned them. It was the start of a public disagreement over the date of the lowest layers.",
 "Troy and Its Remains, ch. XIX (29 Mar 1873) cites 'his article in the Levant Herald of the 25th of January, 1873'.")
e("1873-01-31","31 January 1873","day","sophia","Hisarlık","Back on the mound in winter",
 "Schliemann returned with Sophia to begin the third season in bitter weather; he reported an icy north wind and four degrees of frost in the hut.",
 "Troy and Its Remains, ch. XV (22 Feb 1873).")
e("1873-03-01","1 March 1873","day","renkoi","Hisarlık","158 workmen",
 "From Monday 24 February the force rose to 158 men, and through March and April it averaged 150–160. The mound was now cut by trenches on several sides at once.",
 "Troy and Its Remains, chs XVI, XVIII, XXI.")
e("1873-03-29","29 March 1873","day","schliemann","Hisarlık","A reply to Calvert",
 "In his report Schliemann rejected Calvert's argument point by point, insisting that stone tools did not prove a pre-Homeric age. The exchange broke their friendship for several years.",
 "Troy and Its Remains, ch. XIX (29 Mar 1873); Bennet review of Allen.",quote="I must positively deny Mr. Calvert's assertion")
e("1873-04-10","10 April 1873","day","frederick-calvert","Thymbra Farm","A letter from the farm",
 "Frederick Calvert wrote to Schliemann from the Thymbra farm during the spring season; the letter survives in Schliemann's papers. The brothers' farm, a short ride from the mound, would soon serve as a depot.",
 "ASCSA, Heinrich Schliemann Papers, B68 no. 118 (catalogue record).")
e("1873-05-10","10 May 1873","day","schliemann","Hisarlık","Scaean Gate and Priam's palace",
 "He reported that he had found what he called the Scaean Gate and the palace of Priam, beside the Great Tower. These names, taken from the Iliad, framed every find that followed.",
 "Troy and Its Remains, ch. XXII (10 May 1873).")
e("1873-05-15","May 1873","month","sophia","Athens","Called home by her father's death",
 "Sophia's father died unexpectedly and she left the dig for Athens, where she remained through the end of the season. Schliemann's own letters and diary place her there, not at Hisarlık, when the treasure was found.",
 "Sophia Schliemann (Wikipedia); Traill, JHS 104 (1984) and later.",conf="approx")
e("1873-05-31","31 May 1873 (19 May Julian)","day","schliemann","Hisarlık, by the 'city wall'","The gold cut from the wall",
 "Near the structure he called the city wall he uncovered a mass of copper, silver and gold objects, including diadems and thousands of small gold beads. His diary and letters give 31 May; some accounts derived from his publications give about 27 May. Traill has argued the 'treasure' may combine objects from more than one spot.",
 "Traill, Hesperia (late 1980s) PDF; Staatliche Museen zu Berlin (31 May 2023); Wikipedia (Treasure of Priam) for the 27 May variant.")
e("1873-05-31","31 May 1873","day","frederick-calvert","Thymbra Farm, Akça Köy","Six baskets and a bag to keep",
 "The same day Schliemann wrote asking Calvert to keep six baskets and a bag for him, and the finds went to Frederick Calvert's farm rather than the dig house. From there they could be moved without passing the overseer.",
 "Traill, 'How Schliemann smuggled Priam's Treasure', Hesperia (PDF), on the letter of 31 May 1873.")
e("1873-05-31","late May – June 1873","range","amin","Hisarlık","The watcher who saw nothing",
 "Amin Effendi, the government overseer, was meant to record every significant find for the state's share. According to later accounts he was afterwards imprisoned for the lapse, and Ottoman customs officials were also tried.",
 "Treasure of Priam (Wikipedia); Aslan (2019) on the investigation of officials.",conf="approx")
e("1873-06-06","6 June 1873 (25 May Julian)","day","frederick-calvert","Karanlık harbour","Chests loaded on the Taxiarches",
 "Schliemann's men Demetriou and Yannakis probably reached the anchorage at Karanlık that evening and loaded chests of antiquities onto the ship Taxiarches for Greece. A letter of the same date to the shipping agent Tzerlent refers to six chests and a bag.",
 "Traill, Hesperia (PDF): reconstruction from letters.",conf="approx")
e("1873-06-17","17 June 1873","day","schliemann","Hisarlık","The published story: païdos, a knife and a shawl",
 "His closing report tells how he had the rest break called so the workmen would leave, cut the treasure out with a knife, and had his wife carry it away in her shawl. He closed the excavations the same day, thanking God that no one had been killed in three years.",
 "Troy and Its Remains, ch. XXIII (17 June 1873).",quote="I cut out the Treasure with a large knife.")
e("1873-06-17","17 June 1873","day","sophia","Athens","Written into a scene she missed",
 "The report placing Sophia beside him at the find was written while she was in Athens. Schliemann later conceded that the shawl story was untrue.",
 "Troy and Its Remains, ch. XXIII; Sophia Schliemann (Wikipedia); Traill, JHS 104 (1984).",conf="approx")
e("1873-06-26","26 June 1873","day","schliemann","Athens","Unpacking in Athens",
 "Back home, he unpacked the chests the day he arrived and the next day telegraphed his publisher Brockhaus. Sophia was soon photographed in the diadem and necklaces and wore the jewels in public, which alerted Ottoman officials.",
 "Traill, Hesperia (PDF); Treasure of Priam (Wikipedia).")
e("1873-08-05","5 August 1873","day","schliemann","Athens / Augsburg","The world reads of 'Priam's Treasure'",
 "His report of the find appeared in the Augsburger Allgemeine Zeitung, the paper that had carried his dispatches. The name 'Treasure of Priam' was fixed from then on.",
 "Traill, Hesperia (PDF).")
e("1873-08-15","August 1873","month","safvet","Istanbul","The ministry learns and investigates",
 "Ottoman officials opened an inquiry into how the objects had left the country, and the harbour master at Kumkale, the Çanakkale customs director and some customs officers were tried. Schliemann meanwhile proposed leaving his finds to the Imperial Museum on terms the ministry did not accept.",
 "Aslan (2019); Uslu (2009).",conf="approx")
e("1874-04-06","6 April 1874","day","dethier","Istanbul → Athens","The museum director sails to court",
 "An Ottoman document dated 5 April 1874 records that Dethier would leave the next day for Athens to press the state's claim, with 800 francs for expenses against the 1,000 requested.",
 "Aslan (2019), citing the document of 5 April 1874.")
e("1874-05-03","3 May 1874","day","safvet","Athens (court)","A Greek court declines the case",
 "The first Greek court ruled it had no jurisdiction over a dispute between two non-citizen parties. A higher court reversed this and ordered provisional measures.",
 "Aslan (2019).")
e("1874-12-24","Christmas Eve 1874 (editor's preface)","day","schliemann","Hampstead (editor) / Athens","Lawsuit nearly over",
 "The editor of the English edition, Philip Smith, wrote that Schliemann's latest letter announced the approaching end of his lawsuit with the Turkish government, to be settled by a cash payment.",
 "Troy and Its Remains, Editor's Preface, dated Hampstead, Christmas Eve 1874.",quote="the approaching termination of his lawsuit with the Turkish Government")
e("1875-04-13","5–13 April 1875","range","safvet","Istanbul / Athens","Settlement: 50,000 francs",
 "After a Greek verdict ordering Schliemann to pay 10,000 francs, the parties settled: he paid 50,000 gold francs and kept the treasure. Safvet Pasha's ministry cited legal costs and the advice of its Athens envoy; the Berlin museums describe the larger sum as paid to the Imperial Museum.",
 "Aslan (2019) gives 5 April and 13 April 1875; Staatliche Museen zu Berlin (2023).")
e("1878-06-01","1878","year","frank-calvert","Troad","Reconciliation",
 "Calvert and Schliemann made up their quarrel and worked together for most of the next twelve years. Calvert's point about the missing thousand years was confirmed when Mycenaean pottery appeared in the sixth city shortly before 1890.",
 "Bennet review of Allen (1999).",conf="approx")
e("1879-04-05","early April 1879","range","virchow","Hisarlık","A pathologist in the trenches",
 "Virchow arrived at Hisarlık for about four weeks. He studied the geology of the plain, gathered plants and animals, kept weather records, examined shells, bones and grain from the trenches, and treated sick villagers.",
 "E. Meyer, 'Virchows Anteil an Schliemanns Werk' (Gießen).",conf="approx")
e("1881-01-01","1881","year","schliemann","Berlin","The collection given to Berlin",
 "Schliemann gave his Trojan antiquities, the treasure included, to the Royal Museums in Berlin on condition they be kept together.",
 "Staatliche Museen zu Berlin (2023).")
e("1882-03-01","1882","year","dorpfeld","Hisarlık","An architect joins the dig",
 "Dörpfeld, fresh from Olympia, came to Hisarlık and began assigning walls and finds to layers. His plans made Schliemann's sequence of cities intelligible to other scholars.",
 "Wilhelm Dörpfeld (Wikipedia); arthistorians.info.",conf="approx")
e("1890-03-15","spring 1890","range","virchow","Hisarlık","Called in against the 'necropolis' theory",
 "Virchow joined an international meeting at the site convened by Schliemann and Dörpfeld to answer Ernst Bötticher's claim that Hisarlık was a fire-necropolis, not a city. Afterwards he again rode through the Troad and climbed Ida.",
 "E. Meyer (Gießen).",conf="approx")
e("1890-12-26","26 December 1890","day","schliemann","Naples","Death in Naples",
 "After collapsing in the street on Christmas Day, Schliemann died in a Naples hotel. It was Dörpfeld's 37th birthday; he was buried in Athens' First Cemetery.",
 "Wikipedia (Schliemann); Wilhelm Dörpfeld (Wikipedia) for 26 Dec 1853.")
e("1902-01-01","1902","year","dorpfeld","Athens","Troja und Ilion credits Calvert",
 "Dörpfeld's two-volume Troja und Ilion presented the excavations up to 1894, placing Homer's Troy in the sixth city, and publicly acknowledged Calvert's part in the discovery. Calvert died six years later.",
 "Bennet review of Allen (1999); Wikipedia (Dörpfeld).")
e("1945-05-26","26 May 1945","day","unverzagt","Zoo flak tower, Berlin","Three crates leave the bunker",
 "After the Red Army took the Zoo anti-aircraft tower, Unverzagt handed the crates holding the Trojan gold to Soviet officials; on 26 May they were driven away by truck. The silver and pottery stayed in Germany.",
 "Wikipedia (Schliemann; Treasure of Priam); Staatliche Museen zu Berlin (2023).")
e("1945-06-30","30 June 1945","day","unverzagt","Berlin → Moscow","Flown to Moscow",
 "The crates were flown to Moscow and about ten days later went into storage at the Pushkin Museum, where their presence was kept secret.",
 "Wikipedia (Schliemann).",conf="approx")
e("1984-01-01","1984","year","traill","Davis, California","Re-examining the find",
 "In the Journal of Hellenic Studies Traill set Schliemann's diaries and letters against his published account, arguing that the date, the circumstances and Sophia's role had been altered and that the treasure may have been assembled from several finds.",
 "D. A. Traill, 'Schliemann's discovery of Priam's Treasure: a re-examination of the evidence', JHS 104 (1984).",conf="verified")
e("1988-01-01","late 1980s","year","traill","Davis, California","How the treasure was smuggled",
 "In Hesperia Traill reconstructed the route from letters: the find sent to Frederick Calvert's farm on 31 May 1873, chests loaded at Karanlık on 6 June, unpacked in Athens on 26 June.",
 "Traill, Hesperia PDF (footnotes cite works to 1988).",conf="approx")
e("1996-03-09","March 1996","month","traill","—","A reviewer pushes back",
 "Reviewing Traill's Schliemann of Troy: Treasure and Deceit (1995), Edmund Bloedow called it one-sided and said no major conclusion of Schliemann's had been shown to need revision because of deceit. The dispute over how far to trust Schliemann remains open.",
 "BMCR 1996.03.09.")

claims=[
 dict(date_iso="1863-01-01",date_display="1863–65",eye="frank-calvert",claim="Test trenches dug on Calvert's part of Hisarlık",form="other",evidence="Allen (1999) via Bennet review; Dyck (1990)",confidence="approx"),
 dict(date_iso="1868-08-15",date_display="c. 15 Aug 1868",eye="frank-calvert",claim="Calvert tells Schliemann the mound is Troy",form="diary",evidence="Schliemann's 1868 diary (ABSA studies)",confidence="approx"),
 dict(date_iso="1870-04-15",date_display="April 1870",eye="schliemann",claim="Unpermitted trench cut at north-west corner",form="report",evidence="Troy and Its Remains, ch. I",confidence="verified"),
 dict(date_iso="1871-09-27",date_display="27 Sept 1871",eye="schliemann",claim="Ottoman firman in hand at the Dardanelles",form="permit",evidence="Troy and Its Remains, ch. I",confidence="verified"),
 dict(date_iso="1871-10-18",date_display="18 Oct 1871",eye="sarkis",claim="Overseer Georgios Sarkis paid 23 piasters a day by the excavator",form="report",evidence="Troy and Its Remains, ch. I",confidence="verified"),
 dict(date_iso="1872-08-04",date_display="4 Aug 1872",eye="schliemann",claim="'Great Tower' exposed and named",form="report",evidence="Troy and Its Remains, ch. XII",confidence="verified"),
 dict(date_iso="1872-09-28",date_display="28 Sept 1872",eye="renkoi",claim="Excavated stones taken for Yenişehir belfry and Çıplak houses",form="report",evidence="Troy and Its Remains, ch. XIV",confidence="verified"),
 dict(date_iso="1873-01-25",date_display="25 Jan 1873",eye="frank-calvert",claim="Disputes the age of the lowest city in the Levant Herald",form="newspaper",evidence="Cited in Troy and Its Remains, ch. XIX",confidence="verified"),
 dict(date_iso="1873-05-31",date_display="31 May 1873",eye="schliemann",claim="Gold, silver and copper hoard found; named 'Treasure of Priam'",form="diary",evidence="Diary and letters per Traill; SMB 2023",confidence="verified"),
 dict(date_iso="1873-05-31",date_display="31 May 1873",eye="frederick-calvert",claim="Six baskets and a bag sent to Thymbra Farm, bypassing the overseer",form="letter",evidence="Letter to Calvert, 31 May 1873 (Traill, Hesperia)",confidence="verified"),
 dict(date_iso="1873-06-06",date_display="6 June 1873",eye="frederick-calvert",claim="Chests shipped on the Taxiarches from Karanlık without export permit",form="letter",evidence="Letter to Tzerlent 25 May/6 June 1873 (Traill)",confidence="approx"),
 dict(date_iso="1873-06-17",date_display="17 June 1873",eye="sophia",claim="Published as present at the find; diary shows her in Athens",form="report",evidence="Troy and Its Remains, ch. XXIII; Traill 1984",confidence="verified"),
 dict(date_iso="1874-05-03",date_display="3 May 1874",eye="safvet",claim="Ottoman claim to half the treasure refused on jurisdiction",form="other",evidence="Aslan (2019)",confidence="verified"),
 dict(date_iso="1875-04-13",date_display="April 1875",eye="safvet",claim="Claim settled for 50,000 francs; treasure stays with Schliemann",form="other",evidence="Aslan (2019); SMB (2023)",confidence="verified"),
 dict(date_iso="1881-01-01",date_display="1881",eye="schliemann",claim="Trojan collection given to the Royal Museums, Berlin",form="other",evidence="SMB (2023)",confidence="verified"),
 dict(date_iso="1945-05-26",date_display="26 May 1945",eye="unverzagt",claim="Gold removed from Berlin by Soviet authorities; now in the Pushkin Museum, Moscow",form="other",evidence="Wikipedia (Schliemann); SMB (2023); CSMonitor (17 Apr 1996)",confidence="verified"),
]

conv=[
 dict(date="1868-08-15",label="The meeting at the Dardanelles",eyes=["frank-calvert","schliemann"],note="The landowner with the idea and no money meets the rich visitor fresh from digging at the wrong hill; the diary and the book later tell the meeting differently."),
 dict(date="1871-10-18",label="First week of the first season",eyes=["schliemann","sarkis","renkoi","sophia"],note="The excavator writes; the overseer he pays, the villagers he hires and the wife he praises appear only in his pages."),
 dict(date="1872-09-28",label="The ruins as a quarry",eyes=["renkoi","schliemann"],note="What Schliemann called the Pergamus of Troy was, for Yenişehir and Çıplak, good cut stone for a belfry and houses."),
 dict(date="1873-03-29",label="Calvert v. Schliemann in print",eyes=["frank-calvert","schliemann"],note="The Levant Herald article of 25 January and the reply of 29 March open the argument about the missing millennium that Calvert would eventually win."),
 dict(date="1873-05-31",label="The treasure day",eyes=["schliemann","frederick-calvert","amin","sophia","renkoi"],note="One day, five positions: the excavator cutting gold from the wall, the neighbour receiving baskets, the overseer who missed it, the wife in mourning in Athens, and the workmen sent off on their break."),
 dict(date="1873-06-17",label="Closing day, and the published version",eyes=["schliemann","sophia","traill"],note="The report written that day is the account the world read; the diaries read a century later are the account Traill set beside it."),
 dict(date="1875-04-13",label="The settlement",eyes=["safvet","dethier","schliemann"],note="The ministry that granted the permit, the museum that expected half, and the excavator who kept everything for a cash payment."),
 dict(date="1879-04-05",label="Science comes to Hisarlık",eyes=["virchow","schliemann","frank-calvert"],note="Virchow's geology and medicine, Schliemann's Homer and Calvert's reconciled local knowledge work together on the same season."),
 dict(date="1890-12-26",label="Schliemann's death, Dörpfeld's birthday",eyes=["schliemann","dorpfeld"],note="The excavator dies on the day his successor turns 37; Dörpfeld would go on to move Homer's Troy two layers up."),
]

ties=[
 dict(a="schliemann",b="frank-calvert",kind="met",note="Met in August 1868; partners, public adversaries from 1873, reconciled by 1878."),
 dict(a="frank-calvert",b="frederick-calvert",kind="relative",note="Brothers; the family farm at Thymbra was the depot for the 1873 finds."),
 dict(a="schliemann",b="sophia",kind="relative",note="Married 24 September 1869; he wrote her into the treasure scene."),
 dict(a="schliemann",b="sarkis",kind="met",note="The excavator paid the government overseer's daily wage."),
 dict(a="schliemann",b="amin",kind="opposite sides",note="The overseer charged with securing the state's share and the excavator who removed the treasure past him."),
 dict(a="schliemann",b="safvet",kind="opposite sides",note="Permit holder and ministry; litigants in Athens 1874–75."),
 dict(a="dethier",b="safvet",kind="met",note="The ministry sent its museum director to Athens to press the claim."),
 dict(a="schliemann",b="renkoi",kind="met",note="Employer and day labourers; strikes, accidents and pay survive only in his reports."),
 dict(a="schliemann",b="virchow",kind="met",note="Collaborators at Hisarlık in 1879 and 1890; exchanged over a hundred letters each way."),
 dict(a="schliemann",b="dorpfeld",kind="met",note="Worked together at Troy from 1882 and Tiryns from 1884; Dörpfeld continued the excavations after 1890."),
 dict(a="dorpfeld",b="frank-calvert",kind="influenced",note="Dörpfeld's 1902 Troja und Ilion publicly recognised Calvert's contribution."),
 dict(a="traill",b="schliemann",kind="read each other",note="Traill's work rests on reading Schliemann's diaries against his books."),
 dict(a="unverzagt",b="schliemann",kind="mentioned",note="Keeper in 1945 of the collection Schliemann gave Berlin in 1881."),
]

threads=[
 dict(to="v1:ww2-europe",note="The Trojan gold was in the Berlin Zoo flak tower when the city fell; on 26 May 1945 Soviet authorities removed it, and it was flown to Moscow on 30 June as part of wartime trophy removals."),
 dict(to="v14:california-1848",note="Schliemann made much of the fortune that paid for Hisarlık buying gold dust as a banker in Sacramento in the early 1850s, during the California gold rush."),
 dict(to="v4:darwin-wallace",note="Rudolf Virchow, Schliemann's scientific ally at Troy in 1879, was at the same time Germany's most prominent critic of teaching Darwinian evolution as settled fact, debating Ernst Haeckel in 1877."),
 dict(to="nineveh-1845",note="Both chapters turn on Ottoman excavation permits and the division of finds; after the Schliemann affair the Ottoman antiquities regulations were tightened in 1874 and 1884, the rules under which later excavations in Ottoman Mesopotamia worked."),
]

images=[
 dict(url="https://www.worldhistory.org/image/17179",title="Sophia Schliemann wearing the 'Jewels of Helen'",caption="Photograph of Sophia Schliemann in the large diadem and necklaces from the 1873 hoard, taken after the treasure had been smuggled to Athens.",date="c. 1874",credit="Unknown photographer; public domain (World History Encyclopedia)"),
 dict(url="https://www.livius.org/pictures/turkey/hisarlik-troy/troy-i-houses-in-the-schliemann-trench",title="Troy I houses in the Schliemann trench",caption="Modern view of the great north–south cutting begun in 1871–73, which reached the earliest settlement but cut through many later layers on the way.",date="modern photograph",credit="Livius.org"),
 dict(url="https://www.livius.org/pictures/turkey/hisarlik-troy/troy-ii-southwest-gate-1",title="Troy II south-west gate",caption="The ramped gateway of the second city that Schliemann identified in May 1873 as Homer's Scaean Gate; the treasure was found near it. Troy II is now dated to the third millennium BC, long before any Trojan War.",date="modern photograph",credit="Livius.org"),
 dict(url=FC1,title="Letter from Frederick Calvert to Schliemann, 10 April 1873",caption="Scanned letter written at Thymbra Farm weeks before the treasure was sent there; the catalogue record and scans are held in the Schliemann Papers.",date="10 April 1873",credit="American School of Classical Studies at Athens, Gennadius Library archives"),
 dict(url="https://gutenberg.org/cache/epub/45190/pg45190-images.html",title="Troy and Its Remains, with plates",caption="The illustrated English edition (1875) of Schliemann's dated reports, including the plate of the Treasure of Priam and the plan marking where it was found.",date="1875",credit="Project Gutenberg"),
 dict(url=SMB,title="150 years since the Treasure of Priam",caption="Berlin State Museums' page on the find of 31 May 1873, the 1881 gift, the wartime bunker, and the present split between Berlin (silver and ceramics) and Moscow (gold).",date="31 May 2023",credit="Staatliche Museen zu Berlin, Museum für Vor- und Frühgeschichte"),
]

further=[
 dict(title="Schliemann, Troy and Its Remains (1875), Project Gutenberg",url=TIR),
 dict(title="D. A. Traill, How Schliemann smuggled 'Priam's Treasure' from the Troad to Athens (Hesperia)",url=HES),
 dict(title="J. Bennet, review of S. H. Allen, Finding the Walls of Troy (1999)",url=BENNET),
 dict(title="E. Bloedow, review of Traill, Schliemann of Troy (BMCR 1996.03.09)",url=BMCR),
 dict(title="A. R. Dyck, 'Schliemann on the excavation of Troy: three unpublished letters' (GRBS)",url=DYCK),
 dict(title="G. Uslu, 'Ottoman appreciation of Trojan heritage 1870–1875' (2009)",url=USLU),
 dict(title="R. Aslan, 'What happened in Athens? Priam's Treasure and the Ottoman state' (2019, Turkish)",url=ASLAN),
 dict(title="'Under protest from Germany, Moscow displays ancient gold treasures', Christian Science Monitor, 17 April 1996",url=CSM),
]

intro=[
 "By the time anyone dug into it, the mound of Hisarlık near the Dardanelles had been a city, a Greek and Roman Ilion, a farm field and a quarry. Travellers had argued for a century over where Homer's Troy lay, most favouring the heights of Bunarbashi. A British resident, Frank Calvert, owned part of Hisarlık and dug test trenches there in 1863–65, but lacked the money to go on. In August 1868 he told a rich German visitor, Heinrich Schliemann, why he thought the mound was Troy.",
 "This chapter follows what came next: an unpermitted trench in April 1870, an Ottoman permit and three seasons from 11 October 1871 to 17 June 1873, and the hoard Schliemann called the Treasure of Priam, found on 31 May 1873 and secretly taken to Athens. The record is unusually rich but lopsided. Schliemann's dated reports, published fortnight by fortnight, are the spine; his private diaries and letters, read against those reports since the 1970s, show where he reshaped events, most famously by placing his wife Sophia at the find when she was in Athens mourning her father.",
 "The other eyes are fewer and often reach us second-hand. Calvert wrote to the press; his brother Frederick's letters from the farm where the treasure was first sent survive in Schliemann's papers. The Ottoman overseers Georgios Sarkis and Amin Effendi, and the Greek and Turkish workmen of Renkoï, Kalifatli, Yenişehir and Çıplak who moved the earth, are known almost only through the excavator's pen. The Ottoman Ministry of Public Instruction and the Imperial Museum's director Philipp Anton Dethier appear through official correspondence studied by Turkish and Dutch historians, which follows their lawsuit in Athens to the settlement of April 1875.",
 "Later witnesses carry the story on: Rudolf Virchow, who brought geology and medicine to the trench in 1879; Wilhelm Dörpfeld, who from 1882 sorted the layers and later moved Homer's Troy from the second city to the sixth; and the Berlin curator Wilhelm Unverzagt, who handed the gold to Soviet officers in May 1945. Modern critics, above all David Traill, appear as dated positions, alongside the scholars who answered them.",
 "Most of the record here is reports, letters and administrative papers rather than private diaries, and the forms are labelled accordingly. Where the people of the Troad speak only through a visitor, the entries say so."
]

d=dict(id="troy-1871",title="Digging for Troy at Hisarlık",short_title="Digging for Troy",
 subtitle="Hisarlık, the Troad, 1863–1890, with the treasure's later fate",span="1863–1996",
 intro=intro,
 calendar_note="All dates are Gregorian. Greece, and the Christian population of the Troad, still used the Julian calendar, twelve days behind in the 19th century, so some of Schliemann's letters carry double dates (e.g. 19/31 May 1873, 25 May/6 June 1873); the Gregorian date is used for date_iso. Ottoman documents used Hijri and Rumi (fiscal) dates; they are given here as converted in the published studies.",
 eyes=eyes,entries=sorted(E,key=lambda x:x["date_iso"]),claims=claims,convergences=conv,ties=ties,threads_out=threads,images=images,further=further,
 vantage_key="0 = the excavator or keeper holding the objects; 1 = on the mound or the farm next to it; 2 = sent to deal with the affair in person; 3 = officials at a distance in Istanbul; 4 = later scholars reading the record.")
json.dump(d,open(OUT,"w",encoding="utf-8"),ensure_ascii=False,indent=1)
print(len(eyes),len(E),len(claims),len(conv),len(ties),len(threads),len(images),len(further))
