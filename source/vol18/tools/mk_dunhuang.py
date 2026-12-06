import json
OUT="/tmp/claude-0/-home-claude/fa284f55-6839-573e-8ba4-d29a7355a349/scratchpad/vol18/ch-dunhuang-1907.json"
RDC="https://dsr.nii.ac.jp/toyobunko/VIII-5-B2-8/V-2/page/0241.html.en"
WHIT="https://silkroaddigressions.com/2021/03/01/aurel-stein-at-dunhuang/"
RONG="https://www.aisixiang.com/data/178438.html"
SER="https://dsr.nii.ac.jp/toyobunko/VIII-5-B2-9/V-2/page/0314.html.en"
RIT="https://www.ritsumei.ac.jp/research/aji/asia_map_vol03/china/essay01"
TAK="https://www.zinbun.kyoto-u.ac.jp/hub/~takata/Haken_fanti.pdf"
QIN="https://www.zjujournals.com/soc/CN/Y2018/V4/I3/44"
IDPB="https://idpuk.blogspot.com/2016/02/paul-pelliot-diaries-of-french-explorer.html"

eyes=[
 dict(id="wang-yuanlu",short="Wang Yuanlu",name="Wang Yuanlu (王圓籙)",life="c. 1850–1931",
  role="Daoist priest from Macheng, Hubei, aged about 50 in 1900; self-appointed keeper of the Mogao caves, raising money to clear sand and rebuild shrines",
  side="Dunhuang; local religious custodian",where="Mogao Grottoes (Qianfodong), 25 km south-east of Dunhuang town",
  lat=40.037,lon=94.804,vantage=0,vantage_label="the finder and keeper of the cave",
  form="words recorded by others; donation-funded building work; memorial inscription by his disciples",
  language="Chinese (recorded in English, French and Chinese by others)",
  authenticity="No diary by Wang is used here. What he said survives mostly through Stein's Ruins of Desert Cathay (1912) and Serindia (1921), Pelliot's notebooks and letters, Japanese and Chinese visitors' diaries, and later Chinese accounts gathered by scholars such as Rong Xinjiang. A memorial inscription set up by his disciples after his death in 1931 gives his religious names. Every entry under his name is labelled with who recorded it.",
  bio="A former soldier turned Daoist priest, Wang settled at the half-buried Buddhist caves in the late 1890s and spent the rest of his life raising money to restore them. He found the sealed chamber in 1900, reported it, was told to keep it closed, and then sold large parts of it to every foreign expedition that came, putting the money into his building work. Chinese writing long cast him as the villain of the story; recent scholarship reads him as a custodian with his own aims and very little support from the state.",
  sources=[dict(title="Rong Xinjiang, 'Wang Daoshi: the discoverer of the Dunhuang Library Cave' (Chinese)",url=RONG),
   dict(title="Mélodie Doumy, 'Wang Yuanlu: the first curator of the Stein collection's Dunhuang corpus', JRAS 35.4 (2025)",url="https://resolve.cambridge.org/core/journals/journal-of-the-royal-asiatic-society/article/wang-yuanlu-the-first-curator-of-the-stein-collections-dunhuang-corpus/61CEF46198F8C1321B9C1BE27A4139FE")]),
 dict(id="ye-changchi",short="Ye Changchi",name="Ye Changchi (葉昌熾)",life="1849–1917",
  role="Epigrapher and bibliographer; education commissioner (xuetai) of Gansu, 1903–1904, aged about 54",
  side="Qing provincial administration; Chinese antiquarian scholarship",where="Lanzhou, provincial capital of Gansu",
  lat=36.06,lon=103.83,vantage=3,vantage_label="provincial scholar who saw samples and did not go",
  form="diary",language="Classical Chinese",
  authenticity="His diary, Yuandulu riji (緣督廬日記), was kept for decades and published in abridged form after his death. Its entries on Dunhuang objects are cited in Chinese scholarship; exact days are not given here because they could not be checked against a text of the diary.",
  bio="Ye was the first trained scholar to see objects from the cave and to grasp in his diary how old they were. He received paintings and sutras as gifts from Dunhuang officials, but took the magistrate's word that only a few hundred scrolls were left, and never made the journey west.",
  sources=[dict(title="Rong Xinjiang on Ye Changchi's diary and the Dunhuang gifts (Chinese)",url=RONG)]),
 dict(id="wang-zonghan",short="Wang Zonghan",name="Wang Zonghan (汪宗翰), courtesy name Li'an",life="dates unknown; magistrate from 1902",
  role="Magistrate of Dunhuang county from 1902, a jinshi degree holder",side="Qing local government",where="Dunhuang county seat",
  lat=40.142,lon=94.662,vantage=2,vantage_label="the county magistrate who handled the find",
  form="gifts and reports, as recorded by others",language="Chinese",
  authenticity="No writings of his own are used. His actions are known from Ye Changchi's diary, from later Chinese research on gifts of Dunhuang items to officials, and from the provincial order of 1904. All entries are labelled as recorded by others.",
  bio="The magistrate was the official nearest the cave. He sent scrolls and paintings from it as gifts to his superiors and colleagues, and in 1904 was told to list the contents and leave them sealed where they were, in the priest's keeping. His gifts are among the first leaks of the library into private hands.",
  sources=[dict(title="Rong Xinjiang on Wang Zonghan and the 1904 order (Chinese)",url=RONG)]),
 dict(id="stein",short="Stein",name="Marc Aurel Stein",life="1862–1943",
  role="Hungarian-born British archaeologist in the Indian Education and Archaeological services, aged 44–45 in 1907; leading his second Central Asian expedition for the Government of India and the British Museum",
  side="British India / British Museum",where="Dunhuang and the Mogao caves, March–June 1907 and April 1914",
  lat=40.037,lon=94.804,
  waypoints=[dict(lat=39.2,lon=88.97,label="Miran, early 1907"),dict(lat=40.142,lon=94.662,label="Dunhuang town, 12 March 1907"),dict(lat=40.037,lon=94.804,label="Mogao, 21 May–13 June 1907"),dict(lat=40.52,lon=95.78,label="Anxi, June 1907"),dict(lat=51.519,lon=-0.127,label="British Museum, 1909"),dict(lat=40.037,lon=94.804,label="Mogao again, April 1914")],
  vantage=0,vantage_label="the first foreign buyer",
  form="dated expedition narrative, scholarly report, photographs",language="English",
  authenticity="Ruins of Desert Cathay (2 vols, London 1912) is a personal narrative written up from his diaries and letters; Serindia (5 vols, 1921) is the scholarly report. His diaries and photographs are at the Bodleian Library and the British Library (Photo 392). Day-by-day dates in this chapter follow Susan Whitfield's reconstruction from these sources.",
  bio="Stein heard of the walled-up manuscripts when he reached Dunhuang in March 1907, came back in May, and over three weeks, through his secretary Jiang Xiaowan, persuaded Wang to let him take thousands of scrolls and paintings. He presented himself as a follower of the pilgrim Xuanzang, whom Wang also revered. His narrative is frank about the secrecy and the bargaining, and it is the main record of what Wang said.",
  sources=[dict(title="Ruins of Desert Cathay, vol. 2 (1912), page scans with OCR, Digital Silk Road / Toyo Bunko",url=RDC),
   dict(title="Serindia, vol. 2 (1921), p. 314, Digital Silk Road / Toyo Bunko",url=SER),
   dict(title="Susan Whitfield, 'Aurel Stein at Dunhuang' (2021)",url=WHIT)]),
 dict(id="jiang-xiaowan",short="Jiang Xiaowan",name="Jiang Xiaowan (蔣孝琬), 'Chiang Ssŭ-yeh'",life="dates uncertain",
  role="Chinese secretary and interpreter of Stein's second expedition; a former yamen clerk from Hunan",
  side="Stein's expedition; Chinese",where="Mogao caves and Dunhuang, 1907",
  lat=40.037,lon=94.804,vantage=1,vantage_label="the go-between",
  form="actions and words recorded by Stein",language="Chinese (recorded in English)",
  authenticity="No writings of his own about Dunhuang are used. Everything here comes from Stein's narrative and from Whitfield's reconstruction of the acquisition dates. Stein called him by his title, Ssŭ-yeh ('secretary').",
  bio="Jiang did the talking. He carried the first bundle to Stein's tent, read the colophons that tied the scrolls to Xuanzang, and moved the selected bundles at night. In October 1907 he went back alone and bought more. Without him Stein, who read no Chinese, could not have chosen or bargained.",
  sources=[dict(title="Ruins of Desert Cathay, vol. 2, p. 259 (scan)",url="https://dsr.nii.ac.jp/toyobunko/VIII-5-B2-8/V-2/page-hr/0259.html.en"),dict(title="Whitfield, 'Aurel Stein at Dunhuang'",url=WHIT)]),
 dict(id="pelliot",short="Pelliot",name="Paul Pelliot",life="1878–1945",
  role="French sinologist of the École française d'Extrême-Orient, aged 29 in 1908; leader of the French mission to Central Asia, 1906–1908",
  side="France",where="Mogao caves, February–May 1908; Beijing, September–October 1909",
  lat=40.037,lon=94.804,
  waypoints=[dict(lat=43.82,lon=87.62,label="Urumqi, autumn 1907"),dict(lat=40.142,lon=94.662,label="Dunhuang, Feb 1908"),dict(lat=40.037,lon=94.804,label="Cave 17, from 3 March 1908"),dict(lat=39.9,lon=116.4,label="Beijing, Sept–Oct 1909"),dict(lat=48.85,lon=2.35,label="Paris, 1910")],
  vantage=0,vantage_label="the reader in the cave",
  form="field notebooks and dated letters",language="French",
  authenticity="His notebooks were published in 2008 as Carnets de route 1906–1908. His letter from Dunhuang to Émile Senart was read to the Académie des Inscriptions and printed in 1908 (Comptes rendus; and as 'Une bibliothèque médiévale retrouvée', BEFEO 8). All summaries here are digests of French texts.",
  bio="Pelliot read Chinese fluently, which made his visit unlike Stein's: he sat in the cave for weeks, unrolling about a thousand scrolls a day, and chose the most important texts. Then, in Beijing in 1909, he showed some of them to Chinese scholars, which set off the government's move to save what was left.",
  sources=[dict(title="IDP blog on Pelliot's Carnets de route",url=IDPB),dict(title="Sénart, 'Lettre de M. Pelliot relative à sa mission en Asie', CRAI 1908",url="https://isidore.science/document/10.3406/crai.1908.72273")]),
 dict(id="nouette",short="Nouette",name="Charles Nouette",life="1869–1910",
  role="Photographer of the Pelliot mission",side="France",where="Mogao caves, 1908",
  lat=40.037,lon=94.804,vantage=1,vantage_label="the camera",
  form="dated photographs",language="(images)",
  authenticity="His photographs of the caves were published by Pelliot as Les grottes de Touen-houang (1920–1924). The well-known photograph of Pelliot reading in Cave 17 is held by the Musée Guimet and is usually credited to him.",
  bio="Nouette photographed hundreds of cave walls before many of them were damaged, and took the single image that has come to stand for the whole episode: Pelliot crouched by candlelight among stacked bundles. He died in Paris in 1910, soon after the mission returned.",
  sources=[dict(title="Collège de France, colloquium note on Pelliot (with the cave photograph)",url="https://www.college-de-france.fr/media/lettre-du-college-de-france/UPL50634_J25COLLOQUE_PELLIOT.pdf")]),
 dict(id="luo-zhenyu",short="Luo Zhenyu",name="Luo Zhenyu (羅振玉)",life="1866–1940",
  role="Scholar, publisher and official of the Qing Ministry of Education (Xuebu), aged 43 in 1909",
  side="Chinese scholarship; Qing government",where="Beijing",lat=39.9,lon=116.4,vantage=3,vantage_label="the scholar who raised the alarm",
  form="essays, catalogues and published texts",language="Classical Chinese",
  authenticity="His 1909 account of the find and his editions of Dunhuang texts were printed at the time. Dates within autumn 1909 are approximate, taken from later Chinese and Japanese research.",
  bio="Luo copied the scrolls Pelliot brought to Beijing, wrote the first Chinese account of the discovery within days, and pressed the Ministry of Education to buy what remained at Dunhuang. His work made the find a Chinese scholarly cause, and his texts reached Japan almost at once.",
  sources=[dict(title="Takata Tokio, 2004 article on the 1910 Kyoto mission (Chinese)",url=TAK),dict(title="Qin Hualin on the 1909 banquet (abstract)",url=QIN)]),
 dict(id="jiang-han",short="Jiang Han",name="Jiang Han (江瀚)",life="1857–1935",
  role="Scholar and education official in Beijing",side="Chinese scholarship; Qing government",where="Beijing",lat=39.9,lon=116.4,vantage=3,vantage_label="a guest at the banquet",
  form="diary",language="Classical Chinese",
  authenticity="The Jiang Han diary was published only recently; Qin Hualin (2018) used it to fix the date of the 1909 banquet for Pelliot. It is used here only through that study.",
  bio="Jiang Han's diary is the record that settles when Beijing's scholars and officials met Pelliot over dinner, and who was there. It shows an occasion that was part scholarly courtesy and part lobbying of the ministry.",
  sources=[dict(title="Qin Hualin, 'Further discussion of the 1909 Beijing banquet for Pelliot' (2018)",url=QIN)]),
 dict(id="naito",short="Naitō Konan",name="Naitō Konan (內藤湖南)",life="1866–1934",
  role="Former journalist; professor of Oriental history at Kyoto Imperial University",side="Japan",where="Kyoto; Beijing, September–October 1910",
  lat=35.03,lon=135.78,waypoints=[dict(lat=35.03,lon=135.78,label="Kyoto, 1909"),dict(lat=39.9,lon=116.4,label="Beijing, Sept–Oct 1910")],
  vantage=4,vantage_label="abroad, by letter and newspaper, then in Beijing",
  form="newspaper articles and dated letters",language="Japanese",
  authenticity="His articles in the Osaka Asahi and his letters from the 1910 mission are quoted and dated by Takata Tokio (2004). Digests only.",
  bio="Naitō turned Luo Zhenyu's account into Japanese newspaper articles within weeks, and in 1910 led Kyoto scholars to Beijing to see the scrolls that had just arrived from Gansu. His letters give a dated view of the Beijing collection in its first weeks.",
  sources=[dict(title="Takata Tokio, 2004 (Chinese)",url=TAK)]),
 dict(id="yoshikawa",short="Yoshikawa",name="Yoshikawa Koichirō (吉川小一郎)",life="1885–1978",
  role="Member of the third Ōtani expedition sent by the Kyoto abbot Ōtani Kōzui",side="Japan; Nishi Honganji",where="Dunhuang, October 1911–February 1912",
  lat=40.142,lon=94.662,waypoints=[dict(lat=40.142,lon=94.662,label="Dunhuang town, from 5 Oct 1911"),dict(lat=40.037,lon=94.804,label="Mogao, 30 Jan–1 Feb 1912")],
  vantage=1,vantage_label="the third buyer",
  form="diary",language="Japanese",
  authenticity="His travel diary, Shina kikō, was printed in the Ōtani expedition record Shin Saiikiki (1937). Excerpts with day and month are given by Ritsumeikan University's Asia Map essay; years follow from the expedition's known dates.",
  bio="Yoshikawa waited at Dunhuang for months, short of money, for his colleague Tachibana Zuichō, who was lost somewhere to the west. While he waited he bargained with Wang and photographed murals. The diary shows how much was still in Wang's hands after the 1910 removal.",
  sources=[dict(title="Ritsumeikan University, Asia Map vol. 3, China essay (Japanese)",url=RIT)]),
 dict(id="warner",short="Warner",name="Langdon Warner",life="1881–1955",
  role="American art historian of Harvard's Fogg Art Museum, aged 42 in 1924",side="United States",where="Mogao caves, January 1924; Dunhuang again, May 1925",
  lat=40.037,lon=94.804,waypoints=[dict(lat=40.037,lon=94.804,label="Mogao, Jan 1924"),dict(lat=42.374,lon=-71.114,label="Fogg Museum, Cambridge MA"),dict(lat=40.142,lon=94.662,label="Dunhuang, May 1925")],
  vantage=1,vantage_label="the last foreign remover",
  form="travel book and letters",language="English",
  authenticity="The Long Old Road in China (1926) is his own narrative of the 1923–24 trip. His letter to Stein of 26 December 1926 is cited by Rong Xinjiang. Removed objects are in the Harvard Art Museums.",
  bio="Warner came after the manuscripts had gone. He took sections of Tang wall painting by a glue-and-cloth method and a kneeling bodhisattva statue, believing he was saving them from damage. When he returned in 1925 local people and officials would not let him repeat it.",
  sources=[dict(title="Harvard Library exhibit: Langdon Warner photographs, 1924 Dunhuang expedition",url="https://library.harvard.edu/exhibits/langdon-warner-photographs-1924-dunhuang-expedition"),dict(title="Harvard Art Museums 1924.47",url="https://harvardartmuseums.org/collections/object/210060")]),
 dict(id="chen-wanli",short="Chen Wanli",name="Chen Wanli (陳萬里)",life="1892–1969",
  role="Peking University staff member and photographer attached to the second Fogg expedition, 1925",side="China; Peking University",where="Dunhuang, May 1925",
  lat=40.142,lon=94.662,vantage=1,vantage_label="Chinese observer of the Americans",
  form="diary",language="Chinese",
  authenticity="His Xixing riji (Diary of a Journey West) was published in 1926. It is used here through Rong Xinjiang's citations of the May 1925 entries.",
  bio="Chen travelled with Warner's second party on behalf of a Chinese university. His diary is the chief Chinese eyewitness record of the Americans' return, and of what Wang and local people then said about the first visit.",
  sources=[dict(title="Rong Xinjiang (Chinese), citing Chen's diary",url=RONG)]),
]

E=[]
def e(d,disp,prec,eye,place,head,dig,conf,src,quote=""):
    E.append(dict(date_iso=d,date_display=disp,precision=prec,eye=eye,place=place,headline=head,digest=dig,quote=quote,confidence=conf,source_note=src))

e("1900-06-22","26th day, 5th month, Guangxu 26 (22 June 1900)","day","wang-yuanlu","Mogao, passage of today's Cave 16",
 "A crack behind the painted wall opens a sealed room",
 "Wang's men were clearing drift sand from the long entrance passage of a large cave. A workman surnamed Yang noticed a hollow behind the painted plaster of the north wall. Behind it was a small chamber, now Cave 17, packed to the ceiling with bundled scrolls, paintings and printed sheets that had been walled up early in the eleventh century. Wang's own account of the moment does not survive in his words; it comes through later Chinese records and the versions he gave visitors.",
 "verified","Rong Xinjiang, 'Wang Daoshi' (aisixiang.com), giving Guangxu 26/5/26 = 22 June 1900 and the workman Yang. Many Western books give 25 June; see calendar note.")
e("1900","Guangxu 26–29 (1900–1903)","range","wang-yuanlu","Mogao and Dunhuang",
 "Samples to officials, and an order to keep the cave shut",
 "Wang took scrolls to local officials and gave others away to patrons, hoping for money to restore the caves. No funds came. The find was known to the county and the province within a few years, but no one in authority sent for the contents.",
 "approx","Rong Xinjiang; Doumy (JRAS 2025). Individual dates and officials of these first reports are not fixed here.")
e("1903-12","Guangxu 29 (c. 1903)","year","ye-changchi","Lanzhou",
 "A Song-period Guanyin and a sutra arrive from Dunhuang",
 "The education commissioner noted in his diary gifts from the Dunhuang magistrate: a painting of the Water-Moon Guanyin and a copy of the Mahāparinirvāṇa sutra. Ye, an expert on inscriptions, saw at once that they were very old and recorded their dates and features.",
 "approx","Rong Xinjiang, citing Yuandulu riji. Exact day of entry not checked against the diary text.")
e("1903-12","Guangxu 29 (c. 1903)","year","wang-zonghan","Dunhuang",
 "The magistrate sends pieces of the cave to his superior",
 "As recorded in Ye Changchi's diary, Magistrate Wang Zonghan, in office at Dunhuang since 1902, sent the Gansu education commissioner a painting and sutras from the cave. His own reports on the find have not been used here.",
 "approx","Rong Xinjiang, citing Ye's diary.")
e("1904","Guangxu 30 (1904)","year","ye-changchi","Lanzhou",
 "More gifts, and a reassurance he accepts",
 "Another local official, Wang Zonghai, sent Ye more sutras and a painting of the bodhisattva Dizang with a Khotanese princess as donor. Ye recorded the gifts with care, but believed the magistrate's claim that only a few hundred scrolls remained and had already been shared out. He left Gansu without going to see the cave.",
 "approx","Rong Xinjiang, citing Ye's diary.")
e("1904","Guangxu 30 (1904)","year","wang-zonghan","Dunhuang",
 "Ordered to list the scrolls and seal them in place",
 "The provincial treasurer told the magistrate to make an inventory of the cave's contents and leave them sealed where they were, with the priest as keeper. Sending them to Lanzhou was judged too costly. The order is known from later Chinese research; how far an inventory was really made is unclear.",
 "approx","Rong Xinjiang on the 1904 order.")
e("1907-03-12","Tuesday 12 March 1907","day","stein","Dunhuang town",
 "Entering Dunhuang with rumours of a hidden library",
 "After the winter digs at Miran and Loulan, Stein's caravan made its formal entry into Dunhuang. He had heard from a trader of manuscripts found in a cave, and he set about getting to know the town's officials and recruiting labour for work on the old frontier wall.",
 "verified","Ruins of Desert Cathay (1912), vol. 2, as quoted in the Rolf Gross digital edition of Stein's Second Expedition narrative.")
e("1907-03-16","Saturday 16 March 1907","day","stein","Mogao caves",
 "First visit: the priest away, the door locked",
 "Stein rode out to the Caves of the Thousand Buddhas for a first look. The Daoist keeper was away collecting funds, so a single borrowed roll was brought out instead; Stein unrolled it at the hidden recess and found Chinese writing well preserved. He was told the recess was full and that the viceroy had ordered it sealed.",
 "verified","Ruins of Desert Cathay vol. 2, p. 67 (Digital Silk Road scan); date from Rolf Gross edition.",
 quote="completely filled with manuscript rolls")
e("1907-05-21","Tuesday 21 May 1907","day","stein","Mogao caves",
 "Camping at the caves, talking of Xuanzang",
 "Stein moved his camp to the caves and met Wang. He found him shy and hard to read, and steered the talk to the seventh-century pilgrim Xuanzang, whose journey Wang had painted on the walls of his new loggia. Stein saw Wang's face brighten and concluded the priest admired the monk as he did.",
 "verified","Whitfield 2021 (date); Ruins of Desert Cathay vol. 2, p. 241 (scan).",
 quote="naive ignorance, and astute tenacity of purpose")
e("1907-05-22","Wednesday 22 May 1907","day","jiang-xiaowan","Mogao caves, Stein's tent",
 "A secret bundle at night: Xuanzang's own translations",
 "As Stein recorded it, Jiang came to the tent late at night carrying a bundle of Chinese rolls that Wang had handed over in secret. Jiang spent the night reading them and found that the colophons named Xuanzang as translator. Both men took this as a sign that the pilgrim approved, and Jiang used it to press Wang further.",
 "verified","Whitfield 2021 (date); Ruins of Desert Cathay vol. 2, p. 245 (scan).")
e("1907-05-22","Wednesday 22 May 1907","day","stein","Mogao caves",
 "An omen in the colophons",
 "Stein had sent his secretary to press for the promised specimens, which Wang kept putting off. When Jiang arrived with the bundle, Stein read the news as luck sent by his 'patron saint'. He wrote that it was a most favourable sign.",
 "verified","Ruins of Desert Cathay vol. 2, p. 245 (scan); Whitfield 2021.",
 quote="struck both of us as a most auspicious omen")
e("1907-05-23","Thursday 23 May 1907","day","stein","Cave 17",
 "The door is opened by candlelight",
 "Wang opened the chamber and let Stein look inside. By Stein's account the bundles rose in layers to nearly ten feet in a room only a few metres square. Wang brought out bundles one or two at a time for Stein to examine in a side room, and selection began.",
 "verified","Whitfield 2021, reconstructed from Stein's narrative and photographs.")
e("1907-05-25","Saturday 25 May 1907","day","stein","Cave 17",
 "A Uyghur confession text appears among the 'miscellaneous' bundles",
 "On the third day of searching, Stein recorded the appearance of a remarkable manuscript in Turkic script, later identified as the Manichaean confession text Xuastvanift. Wang was handing over the mixed bundles he seemed to value least, and keeping back the regular Buddhist sutras.",
 "verified","Serindia (1921), p. 819, as quoted on the IDP blog 'Shaping the Stein collection's Dunhuang corpus (2)'.")
e("1907-05-28","Tuesday 28 May 1907","day","stein","Mogao, Cave 16 passage",
 "The cave emptied into the corridor",
 "By now Wang had brought every bundle out of the small chamber and stacked them along the passage of the main cave. Stein used the chance to photograph the stacks and look through more than he had been allowed to before.",
 "verified","Whitfield 2021.")
e("1907-05-31","Friday 31 May 1907","day","wang-yuanlu","Mogao caves",
 "Everything carried back inside",
 "As Stein recorded, Wang took fright at the scale of it and over two days carried all the bundles back into the chamber, finishing on the morning of 31 May. By then the material set aside for Stein came to roughly ninety bundles and about 1,200 separate items.",
 "verified","Whitfield 2021, from Stein's narrative.")
e("1907-06","late May – early June 1907","range","jiang-xiaowan","Mogao caves",
 "Seven nights of carrying",
 "In Stein's telling, Wang agreed to the removals only on condition that no one but the three of them knew, and that the source would not be revealed while Stein was in China. Jiang carried the chosen bundles to Stein's quarters alone, at night, for seven nights, the loads growing heavier each time.",
 "verified","Ruins of Desert Cathay vol. 2, p. 259 (scan).")
e("1907-06-11","Tuesday 11 June 1907","day","stein","Mogao caves",
 "Photographing the priest",
 "Stein took a portrait of Wang Yuanlu standing in front of the caves. It is the best-known image of him, and the date is written on the British Library print.",
 "verified","British Library Photo 392/26(327), dated 11 June 1907, as given by Whitfield 2021.")
e("1907-06-13","Thursday 13 June 1907","day","stein","Mogao caves",
 "Leaving with the Diamond Sutra among the loads",
 "Stein's first acquisition ended. In payment Wang received four 'horse-shoes' of silver, which Stein put at about 500 rupees, given as a donation to his restoration work. Among the items was a printed Diamond Sutra whose colophon gives a date equal to 11 May 868, now the earliest dated complete printed book known.",
 "verified","Whitfield 2021 (span 21 May–13 June); Ruins of Desert Cathay (payment); British Library Or.8210/P.2 (Diamond Sutra).")
e("1907-10-01","Tuesday 1 October 1907","day","jiang-xiaowan","Dunhuang / Mogao",
 "Back alone for more",
 "Jiang returned from Anxi without Stein and bought further bundles from Wang, including Chinese sutra rolls. This second purchase was arranged by letter and carried out entirely by the secretary.",
 "verified","Whitfield 2021 ('Ac2', 1 October 1907).")
e("1908-02","early February 1908","month","pelliot","Dunhuang town",
 "Arriving with news heard at Urumqi",
 "Pelliot had heard of the find from Chinese officials at Urumqi in the autumn of 1907, and reached Dunhuang at the beginning of February 1908 and did not yet know Stein had been there.",
 "verified","Serindia vol. 2, p. 314 (Digital Silk Road scan).")
e("1908-02-26","Wednesday 26 February 1908","day","pelliot","Mogao caves",
 "Starting with the first ten caves",
 "Delayed by a guide's missing horse, Pelliot reached the caves late the previous evening. On this day he began a survey of the grottoes, starting with the first ten, noting paintings and inscriptions.",
 "verified","Carnets de route 1906–1908 (2008), entry of 26 February 1908, as summarised on the IDP blog.")
e("1908-03-03","Tuesday 3 March 1908","day","pelliot","Cave 17",
 "Inside the chamber, a thousand rolls a day",
 "Wang let Pelliot into the chamber itself. He decided to open every bundle, and for the first ten days or so went through about a thousand rolls a day, sorting them in the cave by candlelight. He estimated the hoard at some 15,000 separate texts.",
 "verified","Serindia vol. 2, p. 314, giving Pelliot's date and figures.")
e("1908-03","March 1908","month","nouette","Cave 17",
 "The photograph of Pelliot among the bundles",
 "The mission photographer recorded Pelliot crouched in the small chamber, reading a scroll with bundles stacked around him. It became the emblem of the whole affair. Nouette also photographed hundreds of cave walls, published from 1920 as Les grottes de Touen-houang.",
 "approx","Photograph in the Musée Guimet (reproduced in the Collège de France note); credit to Nouette and the month are the usual attribution.")
e("1908-03-26","26 March 1908","day","pelliot","Mogao caves",
 "Writing to Paris about a medieval library",
 "Pelliot wrote to Émile Senart describing what he had found: texts in Chinese, Tibetan, Sanskrit, Uyghur and other languages, the latest from the early eleventh century, when the chamber must have been sealed. He explained he had had to choose, and listed the kinds of material he had set aside. The letter was read in Paris and printed the same year.",
 "approx","Sénart, 'Lettre de M. Pelliot…', CRAI 1908; printed also as 'Une bibliothèque médiévale retrouvée', BEFEO 8 (1908). Date of the letter as usually cited; text not consulted.")
e("1908-05","late May 1908","month","pelliot","Dunhuang",
 "Leaving with several thousand items",
 "Pelliot paid Wang 500 taels and left with several thousand manuscripts and paintings in Chinese, Tibetan and other languages. They are now in the Bibliothèque nationale de France (manuscripts) and the Musée Guimet (paintings and objects).",
 "approx","Rong Xinjiang (500 taels); Collège de France note (BnF holdings). Exact departure day not checked.")
e("1908","Guangxu 34 (1908)","year","wang-zonghan","Dunhuang",
 "A Healing Buddha painting for a colleague",
 "Even after two foreign purchases, the magistrate was still giving items from the cave away: a painting of Bhaiṣajyaguru, the Medicine Buddha, went to the official Lu Jiliang. Such gifts scattered pieces into Chinese private collections.",
 "approx","Rong Xinjiang.")
e("1909-01","January 1909","month","stein","London",
 "The cases reach the British Museum",
 "Stein returned to England, and the cases from Dunhuang were opened at the British Museum. When Pelliot came back to Paris early in 1910, Stein asked him to catalogue the Chinese scrolls; a first look found more than 9,000 Chinese items.",
 "approx","Ruins of Desert Cathay vol. 2, p. 319 (scan). Month of arrival not checked.")
e("1909-09","September 1909","month","pelliot","Beijing",
 "Showing the scrolls to Beijing's scholars",
 "Passing through Beijing on his way home, Pelliot brought some of his Dunhuang manuscripts and let Chinese scholars see and copy them at his lodgings. It was the first time the capital's learned world learned what had been in the cave, and how much had gone.",
 "verified","Takata Tokio (2004); Guiyang Daily article, 2 June 2025.")
e("1909-09","September 1909","month","luo-zhenyu","Beijing, Pelliot's lodgings",
 "Copying all day, writing the first account by night",
 "Luo and Wang Guowei went to see the scrolls. After the first day of copying, Luo wrote an account of the discovery and a list of the texts, the first Chinese report of the find. He was struck by how much remained at Dunhuang, unguarded.",
 "approx","Guiyang Daily, 2 June 2025; Takata Tokio (2004). Exact day not given.")
e("1909-10-04","Monday 4 October 1909 (21st day, 8th month, Xuantong 1)","day","jiang-han","Beijing",
 "Eighteen at table for the Frenchman",
 "Jiang Han's diary records the banquet given by Beijing scholars and officials for Pelliot. Eighteen attended, among them Luo Zhenyu, Wang Guowei, Dong Kang, the American journalist Frederick McCormick, and officials of the Ministry of Education and the Imperial University. Earlier writers had put the dinner in early September.",
 "verified","Qin Hualin (2018), abstract, using the Jiang Han diary.")
e("1909-10-04","Monday 4 October 1909","day","pelliot","Beijing",
 "Promising photographs to his hosts",
 "At the banquet Pelliot was asked to help Chinese scholars publish texts now in Paris, and he agreed to send photographs. The occasion also put officials of the Ministry of Education in the same room as the scholars urging them to act.",
 "approx","Qin Hualin (2018), abstract; the promise of photographs from later Chinese accounts.")
e("1909-10","autumn 1909 (Xuantong 1)","month","luo-zhenyu","Beijing",
 "Pressing the ministry to buy what is left",
 "Luo urged the Ministry of Education to secure the rest of the cave's contents. The ministry instructed the Gansu authorities to buy the remaining scrolls and send them to the capital.",
 "approx","Rong Xinjiang. Exact dates of the petition and the order not checked.")
e("1909-11-12","Friday 12 November 1909","day","naito","Kyoto / Osaka Asahi",
 "Japanese readers learn of the find",
 "Naitō published an article on the Dunhuang discovery in the Asahi newspaper, based on Luo Zhenyu's account. News of the cave reached Japanese readers within weeks of Beijing.",
 "verified","Takata Tokio (2004), giving Meiji 42.11.12.")
e("1910","Xuantong 2 (1910)","year","wang-yuanlu","Mogao caves",
 "The state takes the rest, and pays him 300 taels",
 "Under the ministry's order the remaining Chinese scrolls were packed and carted east. Of the 6,000 taels set aside, Wang received 300 as an offering for the temple. He later told visitors he resented the removal and that much of the money went elsewhere.",
 "approx","Rong Xinjiang (6,000 taels; 300 to Wang). Wang's resentment is reported by later visitors, not in his own writing.")
e("1910-09-08","Thursday 8 September 1910","day","naito","Beijing",
 "Kyoto's scholars arrive to see the scrolls",
 "Naitō and his Kyoto colleagues reached Beijing after a delay over cabin space. He wrote to his wife the same day. The mission's purpose was to examine the Dunhuang manuscripts newly brought to the capital.",
 "verified","Takata Tokio (2004), citing Naitō's and Ogawa's letters of 8 September 1910.")
e("1910-09-18","Sunday 18 September 1910","day","naito","Beijing",
 "Five days among about 800 rolls",
 "Viewing of the manuscripts began. Over five days the Kyoto party examined roughly 800 rolls. Later study of a list of dated scrolls shows that some of the best pieces had already been taken by officials before the collection was registered.",
 "verified","Takata Tokio (2004).")
e("1910","Xuantong 2 (1910)","year","luo-zhenyu","Beijing",
 "The convoy arrives, lighter than it left",
 "The scrolls from Gansu reached the capital, but officials along the way and in Beijing, notably the collector Li Shengduo, took choice pieces before the rest were deposited. Takata's study of one list finds that six of nine dated scrolls ended up in Li's private collection. What survived became the core of today's National Library of China collection.",
 "approx","Takata Tokio (2004). Luo's own words on the losses not consulted; entry placed under his name as the scholar who had urged the transfer.")
e("1910-10-31","31 October 1910","day","naito","Beijing / Kyoto",
 "A letter of thanks to Li Shengduo",
 "Naitō wrote to Li Shengduo thanking him for his help, a letter that misdates itself to Meiji 13 instead of Meiji 43. Li would later be accused of keeping some of the best Dunhuang scrolls; his collection was sold in the 1930s.",
 "verified","Takata Tokio (2004).")
e("1911-10-05","5 October 1911","day","yoshikawa","Dunhuang town",
 "Renting a house in Dunhuang",
 "Yoshikawa arrived and took lodgings in the town. Five days after his arrival, revolution broke out in Wuchang, though news reached Gansu only slowly.",
 "verified","Shina kikō, as excerpted by Ritsumeikan Asia Map essay; year from expedition dates.")
e("1911-10-10","10 October 1911","day","yoshikawa","Mogao / Dunhuang",
 "A long talk with the Daoist about Tang sutras",
 "Yoshikawa met Wang to negotiate for Tang-period sutras still in the priest's keeping, and recorded a long discussion. The diary does not say a deal was struck that day.",
 "verified","Shina kikō excerpt, Ritsumeikan.")
e("1911-10-19","19 October 1911","day","yoshikawa","Mogao caves",
 "Photographing Tang murals",
 "Yoshikawa spent the day photographing wall paintings in the caves, an ordinary working day for a man waiting for orders and money.",
 "verified","Shina kikō excerpt, Ritsumeikan.")
e("1912-01-26","26 January 1912","day","yoshikawa","Dunhuang town",
 "Tachibana walks in, thought lost",
 "With remittances from Japan stopped and no word from his colleague for months, Yoshikawa had telegraphed for a search. Tachibana Zuichō, who had crossed the desert from the west, turned up unannounced at his lodgings.",
 "verified","Shina kikō excerpt, Ritsumeikan.")
e("1912-02-01","1 February 1912","day","yoshikawa","Mogao caves",
 "169 Tang sutras loaded onto horses",
 "The two Japanese bought 169 Tang sutras from a cabinet in Wang's keeping, where Yoshikawa noted there were many more, and left the caves in the afternoon. They left Dunhuang on 6 February. The Ōtani material is now divided between Ryūkoku University, the Tokyo National Museum, the Lüshun Museum and the National Museum of Korea, among others.",
 "verified","Shina kikō excerpt, Ritsumeikan (count and dates). Present holders from Galambos & Kitsudō (BSOAS 2012) listing.")
e("1914-04","April 1914","month","stein","Mogao caves",
 "Return visit: 570 more scrolls",
 "On his third expedition Stein came back and bought 570 Chinese scrolls from Wang for 500 taels, filling five cases. Wang told him he regretted not having let him take everything in 1907, given what had happened since.",
 "verified","Whitfield 2021 (April 1914, five cases); Rong Xinjiang (570 scrolls, 500 taels). Wang's remark is from Stein's later account.")
e("1924-01","January 1924","month","warner","Mogao caves",
 "Glue, cloth and a kneeling bodhisattva",
 "Warner reached the caves in the depth of winter, found the library long empty, and photographed the halls. He removed a number of Tang wall-painting fragments, from caves including 320 and 335, by a strip-and-glue method, and took a kneeling attendant bodhisattva statue from Cave 328. All are now in the Harvard Art Museums.",
 "verified","Harvard Library exhibit (January 1924); Harvard Art Museums objects 1924.43 and 1924.47 (First Fogg Expedition, 1923–24).")
e("1925-05","10–26 May 1925","range","chen-wanli","Dunhuang",
 "With the Americans again, under watch",
 "Chen's diary for these weeks records the second Fogg party at Dunhuang, local feeling against the previous year's removals, and what Wang said about his dealings with Warner, including a payment of about 70 taels for a statue. The party was not allowed to take more paintings.",
 "approx","Rong Xinjiang, citing Chen Wanli's Xixing riji entries of 10 and 26 May 1925.")
e("1926","1926","year","warner","Cambridge, Massachusetts",
 "The Long Old Road in China",
 "Warner published his account of the 1923–24 journey, presenting the removals as rescue from vandalism and decay. In a letter to Stein in December 1926 he wrote that he had given Wang 75 taels; later rumour multiplied the figure enormously.",
 "approx","Rong Xinjiang (letter of 26 December 1926; 75 taels). Book published 1926.")
e("1931-06-03","18th day, 4th month (lunar), 1931 (3 June 1931)","day","wang-yuanlu","Mogao caves",
 "Death of the keeper; a stupa from his disciples",
 "Wang died at the caves. With the permission of local gentry his disciples built a stupa for him at Mogao with a memorial inscription recording his religious names and his work restoring the caves. It still stands near the site.",
 "approx","Rong Xinjiang (lunar 4/18; the memorial). Gregorian date by conversion.")

claims=[
 dict(date_iso="1900-06-22",date_display="Guangxu 26/5/26 (22 June 1900)",eye="wang-yuanlu",claim="Sealed chamber behind the wall of Cave 16 found full of scrolls",form="oral history",evidence="Later Chinese records gathered by Rong Xinjiang; visitors' versions of Wang's account",confidence="verified"),
 dict(date_iso="1903-12",date_display="Guangxu 29 (c. 1903)",eye="ye-changchi",claim="Receives and identifies a Water-Moon Guanyin painting and sutras from the cave",form="diary",evidence="Yuandulu riji, cited by Rong Xinjiang",confidence="approx"),
 dict(date_iso="1904",date_display="Guangxu 30 (1904)",eye="wang-zonghan",claim="Ordered to inventory the contents and keep them sealed in place",form="permit",evidence="Provincial order, as reconstructed by Rong Xinjiang",confidence="approx"),
 dict(date_iso="1907-03-16",date_display="16 March 1907",eye="stein",claim="Sees one borrowed roll at the closed chamber",form="journal",evidence="Ruins of Desert Cathay vol. 2, p. 67",confidence="verified"),
 dict(date_iso="1907-05-23",date_display="23 May 1907",eye="stein",claim="Shown the chamber; selection of bundles begins",form="journal",evidence="Ruins of Desert Cathay; Whitfield 2021",confidence="verified"),
 dict(date_iso="1907-06-13",date_display="13 June 1907",eye="stein",claim="Leaves with c. 1,200 items incl. the Diamond Sutra of 868 for four 'horse-shoes' of silver (now British Library, British Museum, New Delhi)",form="journal",evidence="Ruins of Desert Cathay; Whitfield 2021; BL Or.8210/P.2",confidence="verified"),
 dict(date_iso="1907-10-01",date_display="1 October 1907",eye="jiang-xiaowan",claim="Buys further bundles from Wang on Stein's behalf",form="other",evidence="Whitfield 2021 (Stein acquisition 2)",confidence="verified"),
 dict(date_iso="1908-03-03",date_display="3 March 1908",eye="pelliot",claim="Admitted to the chamber; reads through the whole hoard",form="journal",evidence="Serindia vol. 2, p. 314; Carnets de route",confidence="verified"),
 dict(date_iso="1908-05",date_display="late May 1908",eye="pelliot",claim="Takes several thousand items for 500 taels (now BnF and Musée Guimet)",form="letter",evidence="Rong Xinjiang; BnF Pelliot chinois",confidence="approx"),
 dict(date_iso="1909-10-04",date_display="4 October 1909",eye="jiang-han",claim="Banquet for Pelliot; ministry officials and scholars at one table",form="diary",evidence="Jiang Han diary, via Qin Hualin 2018",confidence="verified"),
 dict(date_iso="1910",date_display="Xuantong 2 (1910)",eye="wang-yuanlu",claim="Remaining Chinese scrolls removed to Beijing; Wang paid 300 taels (now National Library of China)",form="report",evidence="Rong Xinjiang",confidence="approx"),
 dict(date_iso="1910-09-18",date_display="18 September 1910",eye="naito",claim="Kyoto mission examines about 800 rolls in Beijing; losses to private hands traced later",form="letter",evidence="Takata Tokio 2004",confidence="verified"),
 dict(date_iso="1912-02-01",date_display="1 February 1912",eye="yoshikawa",claim="Ōtani expedition buys 169 Tang sutras from Wang",form="diary",evidence="Shina kikō, via Ritsumeikan Asia Map",confidence="verified"),
 dict(date_iso="1914-04",date_display="April 1914",eye="stein",claim="Buys 570 more Chinese scrolls for 500 taels",form="journal",evidence="Whitfield 2021; Rong Xinjiang",confidence="verified"),
 dict(date_iso="1924-01",date_display="January 1924",eye="warner",claim="Removes Tang mural fragments and a statue (now Harvard Art Museums)",form="memoir",evidence="The Long Old Road in China (1926); Harvard Art Museums 1924.43, 1924.47",confidence="verified"),
 dict(date_iso="1925-05",date_display="May 1925",eye="chen-wanli",claim="Second Fogg party prevented from removing more paintings",form="diary",evidence="Xixing riji, via Rong Xinjiang",confidence="approx"),
]

conv=[
 dict(date="1903-12",label="Gifts from the cave reach Lanzhou",eyes=["ye-changchi","wang-zonghan","wang-yuanlu"],note="The priest hands over samples, the magistrate passes them up as gifts, the scholar recognises their age in his diary. Each acts sensibly in his own frame; no one is responsible for the whole."),
 dict(date="1907-05-22",label="The secret bundle and the opening of the chamber",eyes=["stein","jiang-xiaowan","wang-yuanlu"],note="Stein reads the Xuanzang colophons as an omen, Jiang uses them as an argument, and Wang, as far as can be told through Stein, sees a way to fund his temple without being blamed."),
 dict(date="1907-05-31",label="Wang carries everything back inside",eyes=["wang-yuanlu","stein","jiang-xiaowan"],note="The one moment in Stein's account when Wang plainly changes his mind, and the secret night carrying that followed."),
 dict(date="1908-03-03",label="Pelliot in the chamber",eyes=["pelliot","nouette","wang-yuanlu"],note="A reader of Chinese sorting the whole hoard, a photographer making the episode's lasting image, and the keeper who let a second foreigner in within nine months."),
 dict(date="1909-10-04",label="The Beijing banquet",eyes=["jiang-han","pelliot","luo-zhenyu"],note="For Pelliot a courtesy and a promise of photographs; for Luo and his circle a chance to put ministry officials in the room; for the diarist a guest list."),
 dict(date="1910-09",label="The remainder reaches Beijing",eyes=["naito","luo-zhenyu","wang-yuanlu"],note="Japanese scholars examine the new arrivals within days, Chinese scholars count what is missing, and at Dunhuang the priest has his 300 taels and a cabinet of scrolls still kept back."),
 dict(date="1912-01-26",label="Revolution, a lost colleague, and more sutras",eyes=["yoshikawa","wang-yuanlu"],note="While the Qing dynasty falls, a Japanese diarist in Dunhuang waits for money and buys 169 scrolls the 1910 removal had missed."),
 dict(date="1924-01",label="After the manuscripts, the walls",eyes=["warner","wang-yuanlu","chen-wanli"],note="Warner calls it rescue; Chen's diary a year later records the local anger, and Wang's account of what he was paid."),
]

ties=[
 dict(a="wang-yuanlu",b="stein",kind="met",note="Met at Mogao in May–June 1907 and again in April 1914; nearly all of Wang's recorded words come from Stein."),
 dict(a="stein",b="jiang-xiaowan",kind="met",note="Employer and secretary; Jiang negotiated, read the texts and carried the bundles."),
 dict(a="jiang-xiaowan",b="wang-yuanlu",kind="met",note="The negotiations were in Chinese between these two; Jiang returned alone in October 1907."),
 dict(a="wang-yuanlu",b="pelliot",kind="met",note="Wang admitted Pelliot to the chamber on 3 March 1908 and took 500 taels."),
 dict(a="pelliot",b="nouette",kind="met",note="Leader and photographer of the same French mission."),
 dict(a="pelliot",b="luo-zhenyu",kind="met",note="Luo copied Pelliot's scrolls in Beijing in 1909; Pelliot later sent photographs that Luo published."),
 dict(a="luo-zhenyu",b="jiang-han",kind="same street",note="Fellow guests at the 4 October 1909 banquet recorded in Jiang's diary."),
 dict(a="luo-zhenyu",b="naito",kind="read each other",note="Naitō's Asahi articles were built on Luo's account; the two worked together closely, and Luo later lived in Kyoto."),
 dict(a="ye-changchi",b="wang-zonghan",kind="mentioned",note="The magistrate sent Ye gifts from the cave, and Ye accepted his assurance that little remained."),
 dict(a="wang-zonghan",b="wang-yuanlu",kind="opposite sides",note="The official who was supposed to keep the cave sealed, and the priest who was its keeper."),
 dict(a="stein",b="pelliot",kind="read each other",note="Pelliot catalogued Stein's Chinese scrolls from 1910; Stein's Serindia gives Pelliot's dates and figures."),
 dict(a="yoshikawa",b="wang-yuanlu",kind="met",note="Negotiated in October 1911; bought 169 sutras on 1 February 1912."),
 dict(a="warner",b="chen-wanli",kind="met",note="Travelled together on the 1925 expedition; Chen's diary is the Chinese view of it."),
 dict(a="warner",b="stein",kind="read each other",note="Warner wrote to Stein in December 1926 about what he had paid Wang."),
]

threads=[
 dict(to="v5:benin-1897",note="The British Museum took in the Benin objects seized in 1897 and, from 1909, the Dunhuang paintings Stein brought back; both collections are central to long-running debates about return."),
 dict(to="tutankhamun-1922",note="Warner was cutting murals at Mogao in January 1924; the next month Howard Carter was locked out of Tutankhamun's tomb by the Egyptian authorities. Both mark the years when source countries began to control their antiquities."),
 dict(to="v1:japan-1945",note="Langdon Warner was later credited in Japan with persuading US planners to spare Kyoto and Nara, and memorials to him stand there; historians have since argued the credit rests on little evidence."),
]

images=[
 dict(url="https://idp.bl.uk/exhibition/buddhism-on-the-silk-roads/articles/buddhism-on-the-ground/buddhist-texts-the-diamond-sutra",title="The Diamond Sutra (British Library Or.8210/P.2)",caption="The printed Diamond Sutra from Cave 17, dated by its colophon to 11 May 868 and taken by Stein in 1907. It is the earliest dated complete printed book known.",date="868",credit="Commissioned by Wang Jie; British Library / International Dunhuang Project"),
 dict(url="https://dsr.nii.ac.jp/toyobunko/VIII-5-B2-8/V-2/page/0067.html.en",title="Ruins of Desert Cathay, vol. 2, p. 67",caption="Scan of the page where Stein reports the first news of the walled-up manuscripts and unrolls a borrowed scroll at the closed chamber in March 1907.",date="1912",credit="M. Aurel Stein; Toyo Bunko via NII Digital Silk Road"),
 dict(url="https://dsr.nii.ac.jp/toyobunko/VIII-5-B2-8/V-2/page/0241.html.en",title="Ruins of Desert Cathay, vol. 2, p. 241",caption="Scan of Stein's description of Wang Yuanlu and their talk about the pilgrim Xuanzang in May 1907, the main source for what Wang said.",date="1912",credit="M. Aurel Stein; Toyo Bunko via NII Digital Silk Road"),
 dict(url="https://harvardartmuseums.org/collections/object/210060",title="Three Kneeling Adoring Bodhisattva, from Mogao Cave 335",caption="A Tang wall-painting fragment removed in 1923–24 by the First Fogg Expedition under Langdon Warner (accession 1924.47).",date="7th–8th century; removed 1924",credit="Harvard Art Museums / Arthur M. Sackler Museum"),
 dict(url="https://hvrd.art/o/209350",title="Bust of an Attendant Bodhisattva, from Mogao Cave 320",caption="Another fragment taken from a Mogao cave wall in 1924 (accession 1924.43).",date="Tang dynasty; removed 1924",credit="Harvard Art Museums"),
 dict(url="https://library.harvard.edu/exhibits/langdon-warner-photographs-1924-dunhuang-expedition",title="Langdon Warner's photographs, 1924",caption="Harvard Library's online exhibit of Warner's photographs from Mogao in January 1924, including Cave 328, where he obtained the kneeling bodhisattva statue.",date="1924",credit="Langdon Warner; Harvard-Yenching Library"),
]

further=[
 dict(title="Susan Whitfield, 'Aurel Stein at Dunhuang' (Silk Road Digressions, 2021)",url=WHIT),
 dict(title="Rong Xinjiang, 'Wang Daoshi: discoverer of the Library Cave' (Chinese)",url=RONG),
 dict(title="IDP blog: Paul Pelliot's diaries (Carnets de route)",url=IDPB),
 dict(title="IDP blog: Shaping the Stein collection's Dunhuang corpus (2)",url="https://idp.bl.uk/?p=6596"),
 dict(title="Mélodie Doumy, 'Wang Yuanlu: the first curator…', JRAS 2025",url="https://resolve.cambridge.org/core/journals/journal-of-the-royal-asiatic-society/article/wang-yuanlu-the-first-curator-of-the-stein-collections-dunhuang-corpus/61CEF46198F8C1321B9C1BE27A4139FE"),
 dict(title="Galambos & Kitsudō, 'Japanese exploration of Central Asia: the Ōtani expeditions', BSOAS 2012",url="https://www.cambridge.org/core/services/aop-cambridge-core/content/view/754C2E9F2122C43B7DB1E28D383C6978/S0041977X1100125Xa.pdf/japanese_exploration_of_central_asia_the_otani_expeditions_and_their_british_connections.pdf"),
 dict(title="Takata Tokio on the 1910 Kyoto mission and Li Shengduo (Chinese)",url=TAK),
 dict(title="Stein, Ruins of Desert Cathay (Cambridge reprint)",url="https://www.cambridge.org/core/books/ruins-of-desert-cathay/0DB9F61ADF93817FBB9A84E3A14EC3C3"),
]

intro=[
 "In June 1900, as the Boxer crisis gripped north China, a Daoist priest clearing sand from a Buddhist cave temple in the Gansu desert found a doorway behind a painted wall. The room beyond, now Cave 17 at the Mogao Grottoes near Dunhuang, held tens of thousands of manuscripts, paintings and prints, sealed early in the eleventh century: Buddhist sutras, contracts, letters, calendars, and texts in Chinese, Tibetan, Sanskrit, Khotanese, Sogdian, Uyghur and Hebrew. The library was already ancient. What happened to it over the next twenty-five years is the subject of this chapter.",
 "The record is uneven, and the form tags say so. The finder, Wang Yuanlu, left no diary; his words survive mostly through Aurel Stein's narrative of 1912, Pelliot's notebooks and Japanese and Chinese visitors, and through later Chinese research. The Dunhuang magistrate Wang Zonghan and Stein's secretary Jiang Xiaowan are seen only through others. The fullest dated sources are Stein's published narrative, Pelliot's notebooks and letters, the diaries of the Gansu education commissioner Ye Changchi, the Beijing scholar Jiang Han, the Japanese traveller Yoshikawa Koichirō and the Chinese photographer Chen Wanli, and the letters of the Kyoto historian Naitō Konan.",
 "The removals are set out as dated facts. Stein took about ninety bundles and many paintings in May–June 1907, among them the Diamond Sutra of 868, and 570 more scrolls in 1914; they are now in the British Library, the British Museum and the National Museum in New Delhi. Pelliot chose several thousand items in 1908, now in the Bibliothèque nationale de France and the Musée Guimet. The Qing government ordered the remainder to Beijing in 1909–10, and officials took choice pieces on the way; the rest is in the National Library of China. The Ōtani expedition bought more in 1912, now divided between Japan, China and Korea; Sergei Oldenburg's Russian expedition took material in 1914–15, now in St Petersburg; and Langdon Warner removed wall paintings and a statue in 1924, now at Harvard.",
 "Views on all this have been put in dated terms. Stein and Warner presented their work as rescue. In 1930 the historian Chen Yinke called Dunhuang a history of grief for Chinese scholarship. Later Chinese scholars, among them Rong Xinjiang, have revisited Wang Yuanlu as a custodian without state support rather than a simple villain. Calls for the return of the collections have been made by Chinese scholars and public figures at various times; the holding institutions have kept them. Since 1994 the International Dunhuang Project, begun at the British Library, has worked with libraries in China, France, Russia, Japan and elsewhere to photograph and publish the scattered library online. This chapter takes no side.",
]

cal="Chinese sources date by reign year and lunar month: Guangxu 26 is 1900, Guangxu 29–30 are 1903–04, Xuantong 1–2 are 1909–10. The discovery date, Guangxu 26, 5th month, 26th day, converts to 22 June 1900; many Western books give 25 June, but that date does not fit the lunar date. The Beijing banquet of Xuantong 1, 8th month, 21st day, is 4 October 1909. Stein, Pelliot, Naitō and Yoshikawa used the Gregorian calendar (Japan from 1873), and the new Republic of China adopted it on 1 January 1912, so Yoshikawa's January 1912 entries fall in the last weeks of the Qing (Xuantong 3, 12th month). Wang Yuanlu's death on the 18th day of the 4th lunar month of 1931 converts to 3 June 1931. The Diamond Sutra's colophon, Xiantong 9, 4th month, 15th day, is 11 May 868 (Julian)."

ch=dict(id="dunhuang-1907",title="The Library Cave at Dunhuang",short_title="Dunhuang's Library Cave",
 subtitle="Wang Yuanlu, Stein, Pelliot and the scattering of the Mogao manuscripts, Gansu, 1900–1925",
 span="1900–1931",intro=intro,calendar_note=cal,eyes=eyes,entries=E,claims=claims,convergences=conv,ties=ties,threads_out=threads,images=images,further=further,
 vantage_key="0 = the finder and the buyers who handled the scrolls in the cave; 1 = their helpers, photographers and later visitors on site; 2 = the county officials in Dunhuang; 3 = scholars and officials in Lanzhou and Beijing; 4 = abroad, by letter and newspaper.")
E.sort(key=lambda x:x["date_iso"])
json.dump(ch,open(OUT,"w"),ensure_ascii=False,indent=1)
print(len(eyes),len(E),len(claims),len(conv),len(ties))
