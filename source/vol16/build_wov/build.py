import json, sys
OUT = sys.argv[1]

GUT = {"title": "James Mooney, The Ghost-Dance Religion and the Sioux Outbreak of 1890 (BAE 14th Annual Report, pt. 2, 1896), Project Gutenberg 74335", "url": "https://gutenberg.org/ebooks/74335"}
GUTTXT = {"title": "Mooney 1896, plain text (Project Gutenberg)", "url": "https://www.gutenberg.org/ebooks/74335.txt.utf-8"}
IA = {"title": "Mooney 1896, full OCR text (Internet Archive)", "url": "https://archive.org/stream/ghostdancesioux00moonrich/ghostdancesioux00moonrich_djvu.txt"}
SWORD = {"title": "George Sword, 'The Ghost Dance among the Sioux' (from Mooney 1896, pp. 796–798), edited excerpt, Empire and American Religion", "url": "https://sites.miamioh.edu/empire/files/2024/08/1889-Sword-Ghost-Dance-among-the-Sioux.pdf"}
SDH = {"title": "'Dakota Images: Short Bull', South Dakota History 21:3 (1991)", "url": "https://www.sdhspress.com/journal/south-dakota-history-21-3/dakota-images-short-bull/vol-21-no-3-dakota-images-short-bull.pdf"}
NARA = {"title": "National Archives at Kansas City, 'Sitting Bull Arrest' (McLaughlin to Lt. Bull Head, 14 Dec. 1890)", "url": "https://www.archives.gov/kansas-city/highlights/sitting-bull-arrest"}
DOCS = {"title": "DocsTeach (NARA): McLaughlin's report on the death of Sitting Bull, 16 Dec. 1890 (NAID 300326)", "url": "https://docsteach.org/document/death-sitting-bull/"}
OUP = {"title": "David W. Grua, 'Atoning for the Wounded Knee Massacre: General Nelson A. Miles and the Lakota survivors' pursuit of justice', OUPblog, 29 Dec. 2015", "url": "https://blog.oup.com/2015/12/wounded-knee-nelson-a-miles-lakota-justice/"}
WHE = {"title": "World History Encyclopedia, 'Eastman's Account and Media Coverage of the Wounded Knee Massacre' (excerpts of Eastman 1916)", "url": "https://www.worldhistory.org/article/2368/"}
ENC_BE = {"title": "Encyclopedia.com, 'Black Elk Speaks'", "url": "https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/black-elk-speaks"}
LIT_BE = {"title": "LitCharts, Black Elk Speaks: summary and chapter list", "url": "https://litcharts.com/lit/black-elk-speaks/summary"}
ENC_W = {"title": "Encyclopedia.com, 'Wovoka' (drawing on Hittman, Wovoka and the Ghost Dance)", "url": "https://encyclopedia.com/history/encyclopedias-almanacs-transcripts-and-maps/wovoka"}
ECL = {"title": "EclipseWise (F. Espenak), Path of the Total Solar Eclipse of 1889 Jan 01", "url": "https://eclipsewise.com/solar/SEpath/1801-1900/SE1889Jan01Tpath.html"}
KIOWA = {"title": "James Mooney, Calendar History of the Kiowa Indians (BAE 17th Annual Report, 1898), Project Gutenberg 46479", "url": "https://www.gutenberg.org/ebooks/46479"}
CARTER = {"title": "Amon Carter Museum, Grabill, 'Indian Chiefs and U.S. Officials, Pine Ridge, S.D.' (1891)", "url": "https://cartermuseum.org/collection/indian-chiefs-and-us-officials-pine-ridge-sd-p1967623"}

PR = (43.03, -102.56)
MV = (38.98, -119.17)

eyes = [
 {"id":"wovoka","short":"Wovoka","name":"Wovoka (Jack Wilson)","life":"c. 1856 – September 1932",
  "role":"Numu (Northern Paiute) man of about thirty-three in 1889, ranch hand and woodcutter in Mason Valley, Nevada, son of the dreamer Tävibo; known to settlers as Jack Wilson after the rancher David Wilson",
  "side":"Numu (Northern Paiute), Mason Valley and Walker Lake","where":"Mason Valley, near Pine Grove, Nevada",
  "lat":MV[0],"lon":MV[1],"vantage":0,"vantage_label":"the visionary, heard through others",
  "form":"words recorded by visitors; a message written down by delegates (1891)","language":"Northern Paiute (Numu); English through interpreters",
  "authenticity":"No writing in his own hand is known from 1889–92. His teaching survives through Porcupine's statement (1890), the scout Arthur Chapman's report (Dec. 1890), the 'Messiah Letter' written down in English by the Arapaho delegate Casper Edson in August 1891 and given to Mooney by the Cheyenne Black Short Nose, and Mooney's own interview of 1 January 1892, all printed by Mooney in 1896. Mooney judged the letter the authoritative statement of the doctrine.",
  "bio":"Wovoka told visitors that during an illness, on the day 'the sun died', he was taken up to the other world, saw God and the dead, and was sent back with a dance and a message of peace and right living. Delegations from tribes across the West travelled to Mason Valley in 1889–91 to hear him. He told Mooney he was not Christ and that his religion was one of universal peace. He lived on in Mason Valley until his death in 1932.",
  "sources":[GUT, ENC_W]},
 {"id":"mooney","short":"Mooney","name":"James Mooney","life":"1861–1921",
  "role":"Ethnologist of the Bureau of (American) Ethnology, Smithsonian Institution, sent to investigate the Ghost Dance from late 1890",
  "side":"US government (Smithsonian), investigator","where":"Washington; fieldwork among the Arapaho, Cheyenne and Kiowa in Indian Territory, among the Lakota, and in Nevada, 1890–93",
  "lat":38.89,"lon":-77.03,
  "waypoints":[{"lat":35.07,"lon":-98.24,"label":"Anadarko council, Feb. 1891"},{"lat":43.14,"lon":-102.36,"label":"Wounded Knee battlefield and trench, winter 1891–92"},{"lat":MV[0],"lon":MV[1],"label":"Meets Wovoka near Pine Grove, 1 Jan. 1892"},{"lat":38.89,"lon":-77.03,"label":"Report published, Washington, 1896"}],
  "vantage":3,"vantage_label":"government investigator, arrived after the crisis",
  "form":"official report (printed 1896)","language":"English",
  "authenticity":"Published by the Government Printing Office as part 2 of the 14th Annual Report of the Bureau of Ethnology (1896). It prints many primary documents in full (Porcupine, Sword, the Messiah Letter, agents' and officers' statements, the Lakota testimony of 11 Feb. 1891) beside Mooney's own narrative. The plain-text Gutenberg edition is truncated by some readers; the Internet Archive OCR is complete but garbled in places.",
  "bio":"Mooney was the only investigator who met Wovoka, collected the Messiah Letter, sat in the Kiowa council that heard Apiatan's report and walked the Wounded Knee field. His report sets the Ghost Dance among earlier prophetic movements, from the Delaware Prophet to Joan of Arc, and is openly sympathetic to the dancers while relying heavily on government records.",
  "sources":[GUT, IA, KIOWA]},
 {"id":"porcupine","short":"Porcupine","name":"Porcupine","life":"fl. 1889–1890",
  "role":"Cheyenne man of the Tongue River (Northern Cheyenne) agency, Montana, who travelled to see the messiah in late 1889",
  "side":"Northern Cheyenne","where":"Tongue River agency, Montana; Walker Lake, Nevada",
  "lat":45.62,"lon":-106.67,"waypoints":[{"lat":45.62,"lon":-106.67,"label":"Tongue River, leaves Nov. 1889"},{"lat":38.95,"lon":-118.81,"label":"Walker Lake agency, late 1889"},{"lat":45.62,"lon":-106.67,"label":"Statement to Major Carroll, 15 June 1890"}],
  "vantage":1,"vantage_label":"pilgrim who saw the prophet",
  "form":"statement taken by an army officer","language":"Cheyenne, through an interpreter; printed in English",
  "authenticity":"Statement made on 15 June 1890 to Major Carroll, commanding Camp Crook at the Tongue River agency, forwarded through the War Department to the Indian Office, and printed by Mooney (1896, pp. 793–796).",
  "bio":"Porcupine left his reservation with two other Cheyennes in November 1889 and reached the Paiute country, where he saw the man the people called the messiah. His statement, made months later to an officer, is the earliest detailed eyewitness account of Wovoka's teaching to reach the government. In it he says the messiah claimed to be Christ returned, a point Wovoka later denied to Mooney.",
  "sources":[GUT]},
 {"id":"sword","short":"George Sword","name":"George Sword","life":"c. 1847 – 1910 (approx.)",
  "role":"Oglala Lakota, former captain of the Indian police at Pine Ridge and later judge of the Indian court",
  "side":"Oglala Lakota, agency police","where":"Pine Ridge agency, South Dakota",
  "lat":PR[0],"lon":PR[1],"vantage":2,"vantage_label":"Lakota police officer at the agency",
  "form":"written account (in Lakota)","language":"Lakota (Teton dialect), translated into English",
  "authenticity":"Written by Sword in Lakota; translated by an unnamed Lakota translator for Emma C. Sickels; a copy of the manuscript was in the Bureau of Ethnology archives and the English text was printed by Mooney (1896, pp. 796–798). The date of writing is not given; it was written after the events it describes.",
  "bio":"Sword wrote one of the few Lakota-authored accounts of how the Ghost Dance reached the Oglala. He tells of the delegations, the councils on White Clay Creek and the belief in shirts that bullets would not pierce, from the position of a man who served the agency.",
  "sources":[SWORD, GUT]},
 {"id":"short-bull","short":"Short Bull","name":"Short Bull (Tatanka Ptecila)","life":"mid-1840s – 6 July 1923",
  "role":"Sicangu (Brulé) Lakota holy man from Rosebud; delegate to Wovoka in 1889–90 and a leader of the dance",
  "side":"Sicangu Lakota, Ghost Dance leader","where":"Rosebud; the Stronghold in the Badlands; Pine Ridge",
  "lat":43.23,"lon":-100.85,
  "waypoints":[{"lat":43.23,"lon":-100.85,"label":"Rosebud, 1889"},{"lat":MV[0],"lon":MV[1],"label":"Nevada, visits Wovoka, 1889–90"},{"lat":43.62,"lon":-102.45,"label":"The Stronghold, Dec. 1890"},{"lat":PR[0],"lon":PR[1],"label":"Surrender at Pine Ridge, Jan. 1891"},{"lat":42.21,"lon":-87.81,"label":"Held at Fort Sheridan, 1891"}],
  "vantage":0,"vantage_label":"delegate and leader of the dancers",
  "form":"speech reported by officials; later career recorded by others","language":"Lakota",
  "authenticity":"His October 1890 speech survives only as reported in army papers and Mooney (1896, p. 849). Biographical facts from South Dakota History (1991).",
  "bio":"Short Bull was one of the delegates chosen at a Pine Ridge council in late 1889 who travelled west and met Wovoka. With his brother-in-law Kicking Bear he became a leading teacher of the dance, led dancers to the Stronghold in the Badlands in late 1890, and surrendered at Pine Ridge in January 1891. After a term at Fort Sheridan he toured with Buffalo Bill's Wild West.",
  "sources":[SDH, IA, CARTER]},
 {"id":"apiatan","short":"Apiatan","name":"Apiatan (Wooden Lance)","life":"fl. 1890–1891",
  "role":"Kiowa man who set out in 1890, with the blessing of his tribe, to find the messiah and learn whether he could see his dead child",
  "side":"Kiowa, Indian Territory","where":"Kiowa, Comanche and Apache reservation; travelled to Pine Ridge, Fort Washakie and Nevada",
  "lat":35.07,"lon":-98.24,
  "waypoints":[{"lat":35.07,"lon":-98.24,"label":"Leaves Kiowa country, Sept. 1890"},{"lat":PR[0],"lon":PR[1],"label":"Pine Ridge"},{"lat":43.0,"lon":-108.88,"label":"Fort Washakie"},{"lat":MV[0],"lon":MV[1],"label":"Mason Valley, meets Wovoka"},{"lat":35.07,"lon":-98.24,"label":"Reports at Anadarko, Feb. 1891"}],
  "vantage":1,"vantage_label":"pilgrim who came back disillusioned",
  "form":"report at a council, recorded by Mooney","language":"Kiowa",
  "authenticity":"Known through Mooney, who was present at the council of February 1891 (Mooney 1896, ch. XIV).",
  "bio":"Apiatan's journey is the counter-current of the story: he travelled to Wovoka hoping to meet the dead and came back to tell the Kiowa that there was no other messiah and that they should give up the dance. Most Kiowa accepted his report; other tribes of the reservation kept dancing.",
  "sources":[IA, KIOWA]},
 {"id":"royer","short":"Royer","name":"Daniel F. Royer","life":"fl. 1890–1891",
  "role":"US Indian agent at Pine Ridge from October 1890, newly arrived",
  "side":"US Indian Office","where":"Pine Ridge agency, South Dakota","lat":PR[0],"lon":PR[1],
  "vantage":1,"vantage_label":"agent on the spot",
  "form":"official letters and telegrams","language":"English",
  "authenticity":"His reports of 12 and 30 October and telegram of 15 November 1890 are summarised by Mooney (1896, pp. 848–849) from Indian Office records. Some later writers date the telegram 18 November.",
  "bio":"Royer took over Pine Ridge as the dance spread. Within weeks he reported that more than half his people were dancing and beyond control of the police, and by mid-November he was asking for troops. Mooney describes him as thoroughly frightened; his calls helped bring the army onto the reservations.",
  "sources":[IA]},
 {"id":"mclaughlin","short":"McLaughlin","name":"James McLaughlin","life":"1842–1923",
  "role":"US Indian agent at Standing Rock, Fort Yates, North Dakota",
  "side":"US Indian Office","where":"Standing Rock agency, Fort Yates","lat":46.09,"lon":-100.63,
  "vantage":2,"vantage_label":"agent who ordered the arrest",
  "form":"official letters and reports","language":"English",
  "authenticity":"Original letter to Lt. Bull Head (14 Dec. 1890) at the National Archives at Kansas City; his report to Commissioner Morgan dated 16 Dec. 1890 is NARA RG 75, Special Case 188 (NAID 300326).",
  "bio":"McLaughlin believed Sitting Bull lay behind the dance at Standing Rock and worked to have him arrested by the agency's Lakota police rather than by soldiers. His written order and his report two days after Sitting Bull's death are the official record of 15 December 1890.",
  "sources":[NARA, DOCS, IA]},
 {"id":"miles","short":"Miles","name":"Nelson A. Miles","life":"1839–1925",
  "role":"Major general commanding the Division of the Missouri, in overall command of the army in the Lakota country, 1890–91",
  "side":"US Army","where":"Chicago; Rapid City; Pine Ridge, Jan. 1891","lat":41.88,"lon":-87.63,
  "waypoints":[{"lat":41.88,"lon":-87.63,"label":"Division HQ, Chicago"},{"lat":PR[0],"lon":PR[1],"label":"Pine Ridge, Jan. 1891"}],
  "vantage":2,"vantage_label":"commanding general",
  "form":"official report; later letters","language":"English",
  "authenticity":"His statement on causes is from the Report of the Secretary of War for 1891, as printed by Mooney (pp. 833–836). His later appeal on behalf of survivors (late 1910s) is described by Grua (OUPblog, 2015).",
  "bio":"Miles directed the troop build-up, accepted the surrender of the last dancers in January 1891 and relieved Colonel Forsyth after Wounded Knee, ordering a court of inquiry. In his 1891 report he set hunger and unkept treaties beside the messiah as causes, and decades later he supported Lakota survivors' claims for compensation.",
  "sources":[IA, OUP]},
 {"id":"eastman","short":"Eastman","name":"Charles A. Eastman (Ohiyesa)","life":"1858–1939",
  "role":"Santee Dakota physician, newly graduated from Boston University medical school, government doctor at Pine Ridge agency in 1890–91",
  "side":"Dakota; US Indian Service","where":"Pine Ridge agency","lat":PR[0],"lon":PR[1],
  "vantage":1,"vantage_label":"agency physician treating the wounded",
  "form":"memoir (written later, 1916)","language":"English",
  "authenticity":"From the Deep Woods to Civilization (Boston, 1916), written about 25 years after the events. Quoted here only where the wording was seen in a reproduction of the 1916 text.",
  "bio":"Eastman was a Dakota man trained in Eastern schools, serving his own people's relatives as the government physician when the crisis broke. He ran the hospital set up in the mission chapel after Wounded Knee and led the civilian party that went out to the field. In June 1891 he married the teacher Elaine Goodale, who had nursed beside him.",
  "sources":[WHE]},
 {"id":"black-elk","short":"Black Elk","name":"Black Elk (Heȟáka Sápa)","life":"c. 1863 – 1950",
  "role":"Oglala Lakota holy man in his late twenties, recently returned from touring Europe with a Wild West show",
  "side":"Oglala Lakota, Ghost Dance participant","where":"Pine Ridge reservation; Wounded Knee","lat":43.24,"lon":-102.47,
  "vantage":1,"vantage_label":"dancer who rode to Wounded Knee",
  "form":"oral history (told 1931, published 1932)","language":"Lakota, translated by his son Ben Black Elk and shaped by John G. Neihardt",
  "authenticity":"Black Elk Speaks (1932) was composed by the poet John G. Neihardt from interviews translated by Ben Black Elk and taken down by Neihardt's daughter. Scholars (notably Raymond DeMallie from the transcripts) have shown that Neihardt reworked the material; the book is used here only in digest, as told through Neihardt, about four decades after the events.",
  "bio":"Black Elk was at first doubtful of the news of the messiah but came to see in the dance a likeness to the great vision of his youth, and joined it. On 29 December 1890 he rode toward the sound of the guns at Wounded Knee. His telling, filtered through Neihardt, became the most widely read Lakota account of the dance and its end.",
  "sources":[ENC_BE, LIT_BE]},
 {"id":"chapman","short":"Chapman","name":"Arthur I. Chapman","life":"fl. 1890",
  "role":"Army scout sent by the War Department to the Paiute country to find out who the messiah was",
  "side":"US Army","where":"Walker Lake and Mason Valley, Nevada","lat":38.95,"lon":-118.81,
  "vantage":1,"vantage_label":"government scout sent to the source",
  "form":"official report","language":"English",
  "authenticity":"His report of December 1890 is quoted by Mooney (1896, ch. IX). The exact date of his interview with Wovoka is not given in the passages checked.",
  "bio":"Chapman was the first government man sent to find Wovoka himself, arriving in the weeks before Wounded Knee. His report records Paiute testimony about the first vision and Wovoka's own statement of how long he had been preaching.",
  "sources":[GUT, ENC_W]},
 {"id":"american-horse","short":"American Horse","name":"American Horse (Wašíčuŋ Tȟašúŋke)","life":"1840–1908",
  "role":"Oglala Lakota chief at Pine Ridge; delegate to Washington in February 1891",
  "side":"Oglala Lakota, 'friendly' chiefs","where":"Pine Ridge; Washington, Feb. 1891","lat":PR[0],"lon":PR[1],
  "waypoints":[{"lat":PR[0],"lon":PR[1],"label":"Pine Ridge, 1890"},{"lat":38.89,"lon":-77.03,"label":"Council with Commissioner Morgan, 11 Feb. 1891"}],
  "vantage":1,"vantage_label":"Lakota chief speaking for the survivors",
  "form":"testimony at an official council","language":"Lakota, interpreted into English",
  "authenticity":"His words at the council with Commissioner of Indian Affairs T. J. Morgan in Washington on 11 February 1891 were taken down in English and printed by Mooney as 'The Indian story of Wounded Knee' (1896, pp. 884–886).",
  "bio":"American Horse was a leading Oglala chief at Pine Ridge. In Washington, with Turning Hawk, Spotted Horse and George Sword, he gave the government a Lakota account of Wounded Knee that contradicted the army's,.",
  "sources":[IA, CARTER]},
]

E = []
def e(date_iso, date_display, precision, eye, place, headline, digest, quote, conf, sk, note):
    E.append({"date_iso":date_iso,"date_display":date_display,"precision":precision,"eye":eye,"place":place,
              "headline":headline,"digest":digest,"quote":quote,"confidence":conf,"source_kind":sk,"source_note":note})

e("1889-01-01","1 January 1889 (as dated by Mooney, from Wovoka's words of 1 Jan. 1892)","day","wovoka","Mason Valley, Nevada",
  "On the day the sun died, a journey to heaven",
  "Wovoka told Mooney that when the sun died he went up to heaven, saw God and the people who had died long ago, and was told to go back and teach his people to be good, love one another, and not fight, steal or lie. He said he was given a dance to bring back. Mooney recorded this three years after the event and printed it in 1896; the date rests on Wovoka's remark that it was about two years since the sun died, when the two men met.",
  "When the sun died, I went up to heaven and saw God","approx","secondhand","Mooney 1896, ch. IX (epigraph and text); Gutenberg 74335.")
e("1889-01-01","1 January 1889, early afternoon local time","day","mooney","Mason Valley (calculated)",
  "Mooney matches the vision to the New Year eclipse",
  "Writing in the 1890s, Mooney concluded that the one of 1 January 1889 fitted best with what Wovoka had told him. He added that in Paiute belief the sun is a living being and an eclipse a monster's attack on it, met with shouting and gunfire. Modern path tables show the band of totality that afternoon crossed northern California and Nevada about 90 km north of Mason Valley, where the eclipse was deep but partial.",
  "The total eclipse of January 1, 1889, agrees best with his statement","verified","later firsthand","Mooney 1896, ch. IX; EclipseWise path table (southern limit near 39°50'N at 119°12'W, 21:54 UT).")
e("1888-12","December 1888 – January 1889","range","chapman","Walker Lake country, Nevada",
  "A Paiute witness tells the scout of the first inspiration",
  "In his report Chapman recorded the account of a Paiute man, Josephus, of the occasion of Wovoka's first inspiration, and Mooney also printed the statement of a neighbouring rancher who had nursed Wovoka through a severe fever at about that time. Both were set down in 1890–92, about two to three years after the illness and vision they describe.",
  "","approx","secondhand","Mooney 1896, ch. IX (Josephus to Chapman; the rancher's account).")
e("1889-11","November 1889","month","porcupine","Tongue River agency, Montana",
  "Three Cheyennes set out westward",
  "Porcupine later said that he left the reservation in November 1889 with two other Cheyennes to find the holy man of whom news was spreading.",
  "In November last I left the reservation with two other Cheyennes","verified","later firsthand","Statement of 15 June 1890, in Mooney 1896, pp. 793ff.")
e("1889","Late 1889","year","sword","Pine Ridge agency",
  "The Oglala hear the Son of God is in the west",
  "Sword wrote that the Oglala heard in 1889 that the Son of God had truly come on earth in the west, and that Good Thunder and four or five others went to find the place. They came back with news of the holy man and also of trouble with the agent, who arrested them until they promised not to hold councils about their journey.",
  "the Son of God was truly on earth in the west","verified","later firsthand","Sword's account, in Mooney 1896, pp. 796–798.")
e("1889","Late 1889","year","short-bull","Pine Ridge council; journey west",
  "Delegates chosen to go west",
  "In late 1889 a council on the Pine Ridge reservation chose a group of delegates, Short Bull and Kicking Bear among them, to travel west and learn the truth of the rumours of a new religion. Their journey took them across several reservations to Nevada, where they met Wovoka.",
  "","approx","secondhand","South Dakota History 21:3 (1991), p. 332; Mooney 1896, p. 820 (delegates sent in the fall of 1889).")
e("1889-12","Late 1889 (as recalled in June 1890)","range","porcupine","Walker Lake agency, Nevada",
  "At Walker Lake, the holy man looks like an Indian",
  "Porcupine said that at the Walker Lake agency he was told Christ would come in two days. When the man appeared he was surprised: he had always pictured the Great Father as a white man. In his telling the man claimed to be Christ returned, a claim Wovoka later denied to Mooney.",
  "this man looked like an Indian","approx","later firsthand","Porcupine's statement, Mooney 1896, pp. 793ff.")
e("1890-04","April 1890","month","short-bull","Pine Ridge agency",
  "The delegates report and the dance comes to Pine Ridge",
  "The delegates returned in the spring and made their report at Pine Ridge in April 1890, which Mooney says caused intense excitement among the Lakota. The Ghost Dance was taken up at Pine Ridge that spring, and the agent, Gallagher, had Good Thunder and two others arrested.",
  "","verified","official record","Mooney 1896, pp. 820–821.")
e("1890-04","Spring 1890","month","sword","White Clay Creek, Pine Ridge",
  "Councils gather on White Clay Creek",
  "Sword recorded that in the following spring the people at Pine Ridge began gathering on White Clay Creek for councils, and that in 1890 Good Thunder, Cloud Horse, Yellow Knife and Short Bull went west again. Writing as a former police captain, he describes the agency's suspicion of the councils as much as the teaching itself.",
  "","approx","later firsthand","Sword's account, Mooney 1896, pp. 796–798.")
e("1890-06-15","15 June 1890","day","porcupine","Camp Crook, Tongue River agency, Montana",
  "Porcupine tells an army major what he saw",
  "Porcupine gave his account to Major Carroll, commanding at Tongue River, who forwarded it through the War Department to the Indian Office. It describes his journey, the gathering at Walker Lake and the holy man's teaching, about six months after the events. It was the first detailed report of Wovoka's teaching in government hands.",
  "","verified","later firsthand","Mooney 1896, p. 793 (date and addressee).")
e("1890","Spring–summer 1890 (as told in 1931)","year","black-elk","Pine Ridge reservation",
  "Doubt gives way, and Black Elk joins the dance",
  "As told through Neihardt, Black Elk first heard of the Wanekia, the one who makes live, with doubt. He changed his mind when the dance seemed to echo the great vision of his boyhood, and joined it hoping to help his people; a chapter of the book tells of visions of the other world he received while dancing. This was recorded about forty years later and reshaped by Neihardt.",
  "","approx","later firsthand","Black Elk Speaks (1932), chs. 21–22, as summarised by Encyclopedia.com and LitCharts.")
e("1890","1890","year","sword","Pine Ridge",
  "Shirts said to turn bullets",
  "Sword wrote that the dancers came to say bullets would not go through their ghost shirts and dresses, and that all of them now had such garments 'for war'. This belief, recorded by a Lakota police officer, became central to how officials read the dance. Mooney later reported that Wovoka called his own talk of invulnerability a joke; the shirts are not mentioned in the Messiah Letter.",
  "the bullets will not go through these shirts and dresses","verified","later firsthand","Sword's account, Mooney 1896, pp. 796–798; Encyclopedia.com 'Wovoka' on Wovoka's later remark.")
e("1890-09","September 1890","month","apiatan","Kiowa country, Indian Territory",
  "The Kiowa bless Apiatan on his journey",
  "Mooney records that the tribe assembled to bless Apiatan before he left for the north in September 1890, to see the messiah and, he hoped, his dead child. He travelled first to Pine Ridge, then to Fort Washakie in Wyoming, and on to Nevada.",
  "left for the north in September, 1890","verified","secondhand","Mooney 1896, ch. XIV.")
e("1890-10","October 1890","month","royer","Pine Ridge agency",
  "A new agent takes over Pine Ridge",
  "Royer took charge of Pine Ridge in October 1890, as the dance was spreading. McGillycuddy, agent there in the 1880s, noted in a letter of January 1891 that a new agent had taken over 'in October last'.",
  "","approx","official record","Mooney 1896, pp. 831–833 (McGillycuddy letter, 'in October last').")
e("1890-10-12","12 October 1890","day","royer","Pine Ridge agency",
  "More than half the agency is dancing",
  "Royer reported that more than half of the roughly 6,000 people at Pine Ridge were dancing and were beyond the control of the police, and suggested that the military might have to be called out.",
  "","verified","official record","Mooney 1896, p. 848.")
e("1890-10","October 1890","month","mclaughlin","Standing Rock agency",
  "Kicking Bear brings the dance to Sitting Bull's camp",
  "Kicking Bear came to Standing Rock at Sitting Bull's invitation and began the dance there. McLaughlin sent police to arrest him and put him off the reservation, but they came back without carrying out the order.",
  "","approx","official record","Mooney 1896, p. 847 (day of month illegible in OCR).")
e("1890-10-30","30 October 1890","day","royer","Pine Ridge agency",
  "A long letter: only force will serve",
  "Mooney describes Royer as now thoroughly frightened, writing a long letter on 30 October that argued military force was the only remedy for the dancing.",
  "","verified","official record","Mooney 1896, p. 849.")
e("1890-10-31","Late October 1890 (Mooney's report gives 31 October)","day","short-bull","Rosebud reservation",
  "Short Bull urges the dancers to gather and hold firm",
  "In a speech reported by army officers, Short Bull urged believers to gather in one place and to keep dancing even if soldiers surrounded them. Officials read the speech as a threat; it survives only in their copies.",
  "","approx","secondhand","Mooney 1896, p. 849 (speech referred to; exact date line not checked).")
e("1890-11-15","15 November 1890 (some later writers give 18 November)","day","royer","Pine Ridge agency",
  "The agent wires for a thousand soldiers",
  "Royer telegraphed that the people were wild and crazy and that at least a thousand soldiers were needed. The first troops reached Pine Ridge four days later.",
  "","approx","official record","Mooney 1896, p. 849.")
e("1890-11-19","19 November 1890","day","royer","Pine Ridge agency",
  "The first troops arrive",
  "The first troops reached Pine Ridge from Fort Robinson, Nebraska. Some accounts date the arrival 20 November.",
  "","verified","official record","Mooney 1896, ch. XIII ('On November 19 the first troops arrived').")
e("1890-11-28","28 November 1890","day","mclaughlin","Fort Yates, Standing Rock",
  "Buffalo Bill arrives to fetch Sitting Bull",
  "William F. Cody arrived at Fort Yates with orders to induce Sitting Bull to come in. At McLaughlin's urging the order was countermanded; the agent wanted the arrest made by his own Lakota police at a time of his choosing.",
  "","verified","official record","Mooney 1896, p. 855.")
e("1890-12","December 1890","month","chapman","Walker Lake and Mason Valley, Nevada",
  "The army's scout finds the messiah",
  "Chapman, sent by the War Department, reached the Paiute country and spoke with Wovoka, who told him he had been preaching to the Indians for about three years. Mooney used Chapman's report as one of his main sources on the first vision.",
  "","approx","official record","Mooney 1896, ch. IX.")
e("1890-12","December 1890","month","mooney","Indian Territory",
  "An ethnologist goes to the dancers",
  "Mooney began his Ghost Dance fieldwork among the Arapaho and Cheyenne in the winter of 1890–91, collecting songs and information while the crisis in the north was at its height.",
  "","approx","later firsthand","Mooney 1896, ch. XIV ('their first winter').")
e("1890-12-14","14 December 1890","day","mclaughlin","Fort Yates, Standing Rock",
  "The written order to Lieutenant Bull Head",
  "McLaughlin wrote to Lieutenant Bull Head of the Indian police that the moment had come to arrest Sitting Bull and that the police could do it without much risk. The arrest was set for daylight next morning.",
  "the time has arrived for the arrest of Sitting Bull","verified","official record","NARA Kansas City, 'Sitting Bull Arrest'; Mooney 1896, p. 855.")
e("1890-12-15","15 December 1890","day","mooney","(from records) Grand River, Standing Rock",
  "Sitting Bull is killed at his cabin",
  "At dawn the Lakota police, led by Bull Head, Shave Head and Red Tomahawk, came to take Sitting Bull; his followers gathered and firing broke out. In Mooney's count six police were killed or mortally wounded and eight of Sitting Bull's people killed, among them Sitting Bull and his son Crow Foot. About fifty of those who fled went on to join Big Foot or to Pine Ridge.",
  "","verified","later firsthand","Mooney 1896, pp. 855ff.")
e("1890-12-16","16 December 1890","day","mclaughlin","Standing Rock agency",
  "The agent reports the death of Sitting Bull",
  "McLaughlin reported to Commissioner Morgan the fight of the morning of the 15th, gave the police losses at that point as four killed and three wounded, and praised the police for judgment and bravery. He asked for rewards for them and enclosed the telegrams authorising the arrest and a sketch map. The report was received in Washington on 22 December.",
  "the Indian police behaved nobly","verified","official record","NARA RG 75, Special Case 188, NAID 300326, via DocsTeach.")
e("1890-12","Mid–late December 1890","range","short-bull","The Stronghold, Badlands",
  "Dancers hold out in the Stronghold",
  "With Kicking Bear and Two Strike, Short Bull led several hundred dancers to a high table in the Badlands known as the Stronghold, where they stayed through December while the army gathered around the reservations.",
  "","approx","secondhand","South Dakota History 21:3 (1991).")
e("1890-12-29","29 December 1890","day","black-elk","Wounded Knee Creek",
  "Black Elk rides toward the guns",
  "As told through Neihardt, Black Elk heard the guns on the morning after Big Foot's band had given itself up and rode toward Wounded Knee. Unarmed, he reached the place where soldiers were firing into a ravine where women and children had fled, and he charged and survived.",
  "","verified","later firsthand","Black Elk Speaks (1932), ch. 24, as summarised by Encyclopedia.com.")
e("1890-12-29","29 December 1890","day","eastman","Pine Ridge agency, Episcopal mission chapel",
  "The chapel becomes a hospital",
  "Eastman recalled that the missionary, Mr. Cook, offered the chapel for a hospital, the Christmas tree still standing inside. General Brooke put Eastman in charge and he did nearly all the work, treating wounded Lakota brought in from Wounded Knee. He wrote this account in 1916.",
  "the mission chapel, in which the Christmas tree still stood","verified","later firsthand","Eastman 1916, as excerpted by World History Encyclopedia.")
e("1890-12-29","29 December 1890","day","mooney","(from records) Wounded Knee Creek",
  "Mooney counts the dead at Wounded Knee",
  "Mooney set the army's force under Colonel Forsyth at about 470 men with four Hotchkiss guns, against 106 warriors of Big Foot's band of some 370 people. He gave the figures as positions: the Adjutant-General's 128 Lakota killed and 33 wounded, Commissioner Morgan's 146, and his own estimate that those killed or who later died of wounds and exposure were very nearly 300. The Adjutant-General reported 31 soldiers killed in the battle.",
  "probably very nearly 300","verified","later firsthand","Mooney 1896, ch. XIII.")
e("1891-01-01","1 January 1891 (date as usually given)","day","eastman","Wounded Knee",
  "Eastman leads the search party onto the field",
  "After a blizzard, Eastman wrote, it cleared on the third day, leaving fresh snow on the ground, and he was put in charge of about a hundred civilians sent out to Wounded Knee.",
  "On the third day, it cleared","verified","later firsthand","Eastman 1916, as excerpted by World History Encyclopedia (date 'usually thought to relate to 1 January 1891').")
e("1891-01-01","1 January 1891","day","mooney","(from records) Wounded Knee",
  "A burial detail and a long trench",
  "Mooney recorded that on New Year's Day 1891, three days after the battle, troops were sent to gather and bury the Lakota dead in a long trench. He later saw the trench himself and gave no exact count of those buried.",
  "","verified","later firsthand","Mooney 1896, ch. XIII.")
e("1891-01","January 1891","month","miles","Pine Ridge",
  "Miles relieves Forsyth and orders an inquiry",
  "Miles relieved Colonel Forsyth of command and convened a court of inquiry into Wounded Knee, persisting when the War Department wanted it stopped. The court, relying mainly on Forsyth's officers, cleared him, and the War Department restored him to command.",
  "","approx","official record","Grua, OUPblog 2015 (no day given).")
e("1891-01-15","15–16 January 1891","range","short-bull","Pine Ridge agency",
  "The last dancers surrender",
  "Short Bull, Kicking Bear and the people with them came in to Pine Ridge and surrendered to General Miles's forces. South Dakota History gives the date as 15 January; Mooney gives the 16th. Short Bull was later held at Fort Sheridan near Chicago.",
  "","approx","official record","South Dakota History 21:3 (1991); Mooney 1896, ch. XIV.")
e("1891-01-16","16 January 1891","day","miles","Pine Ridge agency",
  "Miles receives the surrender",
  "Mooney dates the surrender of the remaining dancers to 16 January 1891, after Miles had telegraphed reports of its progress. The same day the photographer John Grabill photographed Short Bull, Kicking Bear, American Horse and other Lakota leaders with Buffalo Bill and other officials at Pine Ridge.",
  "","verified","official record","Mooney 1896, ch. XIV; Amon Carter Museum P1967.623 (inscribed 16 Jan. 1891).")
e("1891-02-10","10 February 1891 (Mooney also says Apiatan returned in mid-February)","day","apiatan","Anadarko agency, Indian Territory",
  "Apiatan tells the Kiowa there is no other messiah",
  "At a council at Anadarko Apiatan reported that Wovoka could not show him his dead, that there was no other messiah, and that the Lakota had twisted things and made trouble; Wovoka had told him to go home and tell his people to quit the dance. Most Kiowa accepted his report, and the dance among them dwindled; the Caddo, Wichita and others kept on.",
  "","approx","secondhand","Mooney 1896, ch. XIV (council date as printed; OCR partly garbled).")
e("1891-02-10","10 February 1891","day","mooney","Anadarko agency, Indian Territory",
  "Mooney sits in the Kiowa council",
  "Mooney was among those present when Apiatan reported. He records that Apiatan later received a medal from President Harrison for his stand against the dance, and that the Arapaho apostle Sitting Bull lost standing as his predictions failed.",
  "","verified","later firsthand","Mooney 1896, ch. XIV ('the author being among those present').")
e("1891-02-11","11 February 1891","day","american-horse","Washington, DC, council with the Commissioner",
  "Lakota leaders give their story of Wounded Knee",
  "At a council with Commissioner Morgan, Turning Hawk, Captain George Sword, Spotted Horse and American Horse gave the Lakota account of Wounded Knee. American Horse spoke of women and children killed as they fled, one woman with an infant as she almost reached the flag of truce.",
  "","verified","official record","Mooney 1896, 'The Indian story of Wounded Knee', pp. 884–886.")
e("1891-06","June 1891","month","eastman","Pine Ridge / New York",
  "The doctor marries the teacher",
  "Eastman married the teacher Elaine Goodale, who had worked with him among the wounded. Both later wrote about the winter of 1890–91.",
  "","verified","official record","World History Encyclopedia (marriage, June 1891).")
e("1891-08","August 1891","month","wovoka","Mason Valley, Nevada",
  "The Messiah Letter: dance, work, and do not fight",
  "To a delegation of Cheyenne and Arapaho, Wovoka gave a message written down on the spot by the Arapaho Casper Edson, a Carlisle student. It told them to dance every six weeks, to do right always, not to tell lies, not to fight, and not to tell the white people about the message. It left the time of the coming change an open question. Mooney obtained it from the Cheyenne Black Short Nose and called it the genuine statement of the doctrine.",
  "You must not fight.","verified","secondhand","Mooney 1896, ch. X (Arapaho, Cheyenne and free-rendering texts).")
e("1891","1891 (Report of the Secretary of War)","year","miles","Chicago",
  "Miles lists hunger and broken treaties as causes",
  "In his annual report Miles wrote that the agents and officers admitted the Lakota had not received enough food, and that the people claimed the government had not kept its treaties. Mooney printed the passage among statements on the causes of the outbreak.",
  "They claimed that the government had not fulfilled its treaties","verified","official record","Report of the Secretary of War for 1891, vol. I, pp. 133–134, 149, in Mooney 1896, p. 833.")
e("1892-01-01","1 January 1892","day","mooney","Near Pine Grove, Mason Valley, Nevada",
  "Snow, a rabbit hunt, and the messiah",
  "With a young man named Dyer as guide and interpreter, Mooney drove up the valley in deep snow and found Wovoka hunting jack rabbits. In a circular lodge by a sagebrush fire Wovoka, who said he was about 35, told of his vision, said he was not Christ, and denied any hostility toward whites. He asked two and a half dollars to be photographed, which Mooney refused.",
  "New Year's day of 1892, and there was deep snow","verified","later firsthand","Mooney 1896, ch. IX.")
e("1892-01-01","1 January 1892","day","wovoka","Near Pine Grove, Mason Valley, Nevada",
  "Wovoka tells the ethnologist his religion is peace",
  "As Mooney recorded him, Wovoka said God had given him control of the weather and made him his deputy for affairs in the west, but he made no claim to be Christ. He earnestly rejected the idea that he had preached hostility to whites and called his religion one of universal peace.",
  "","verified","secondhand","Mooney 1896, ch. IX.")
e("1896","1896","year","mooney","Washington, DC",
  "Mooney's report sets the dance among other prophecies",
  "Mooney's report, issued as part of the Bureau of Ethnology's annual report, printed the Messiah Letter, Porcupine, Sword and the Lakota testimony in full and placed the Ghost Dance beside earlier movements from the Delaware Prophet to Joan of Arc, the Shakers and the Adventists. An appendix on 'The Mormons and the Indians' reprinted a Salt Lake pamphlet claiming that the Messiah had come in March 1890.",
  "","verified","later firsthand","Mooney 1896, contents and ch. X appendix.")
e("1917","Late 1910s","range","miles","Washington, DC",
  "The old general asks the government to atone",
  "At the request of the survivors Joseph Horn Cloud and Dewey Beard, Miles asked the federal government to atone in part for what he now called the cruel and unjustifiable massacre at Wounded Knee. Government inquiries in 1917 and 1920 followed; a proposal of $20,000 for property taken was not acted on, and Miles died in 1925.",
  "to atone in part for the cruel and unjustifiable massacre","approx","later firsthand","Grua, OUPblog 2015 (no date or recipient given for the letter).")
e("1931","1931 (published 1932)","year","black-elk","Near Manderson, Pine Ridge",
  "Black Elk tells his story to Neihardt",
  "Black Elk, then in his late sixties, told his life to the poet John G. Neihardt, with his son Ben translating and Neihardt's daughter taking notes. Neihardt ended the book at Wounded Knee and left out Black Elk's later Catholic life, choices later scholars have questioned.",
  "","approx","later firsthand","Encyclopedia.com, 'Black Elk Speaks'.")
e("1932-09","September 1932","month","wovoka","Mason Valley, Nevada",
  "Death of Wovoka",
  "Wovoka died in September 1932, a month after his wife. Indian agents had reported in 1912 and 1914 that he was still revered, and he had kept up a correspondence with people asking for things he had worn.",
  "","approx","official record","Encyclopedia.com, 'Wovoka' (gives 29 Sept.; other sources 20 Sept.).")

claims = [
 {"date_iso":"1889-01-01","date_display":"1 Jan. 1889","eye":"wovoka","claim":"When the sun died he went up to heaven, saw God and the dead, and was given a dance; event 1889, told to Mooney 1892, printed 1896","form":"vision account","evidence":"Mooney 1896, ch. IX","confidence":"approx"},
 {"date_iso":"1889-01-01","date_display":"1 Jan. 1889","eye":"mooney","claim":"The eclipse of 1 Jan. 1889 'agrees best' with Wovoka's dating; deep partial in Mason Valley, total 90 km north","form":"report","evidence":"Mooney 1896, ch. IX; EclipseWise path table","confidence":"verified"},
 {"date_iso":"1889","date_display":"1889","eye":"sword","claim":"The Oglala heard the Son of God was on earth in the west and sent Good Thunder's party; written later","form":"other","evidence":"Sword's Lakota account, Mooney 1896, pp. 796–798","confidence":"verified"},
 {"date_iso":"1890-06-15","date_display":"15 June 1890","eye":"porcupine","claim":"Saw the holy man at Walker Lake in late 1889; said he claimed to be Christ returned","form":"report","evidence":"Statement to Major Carroll, Mooney 1896, pp. 793ff.","confidence":"verified"},
 {"date_iso":"1890-10-12","date_display":"12 Oct. 1890","eye":"royer","claim":"More than half of Pine Ridge dancing and beyond police control","form":"report","evidence":"Mooney 1896, p. 848","confidence":"verified"},
 {"date_iso":"1890-10-31","date_display":"late Oct. 1890","eye":"short-bull","claim":"Urged believers to gather and to dance on even if soldiers surrounded them","form":"other","evidence":"Speech as reported by army officers, Mooney 1896, p. 849","confidence":"approx"},
 {"date_iso":"1890-11-15","date_display":"15 Nov. 1890","eye":"royer","claim":"Telegraphed that at least a thousand soldiers were needed","form":"report","evidence":"Mooney 1896, p. 849 (some give 18 Nov.)","confidence":"approx"},
 {"date_iso":"1890-12","date_display":"Dec. 1890","eye":"chapman","claim":"Wovoka said he had been preaching about three years","form":"report","evidence":"Chapman's report, quoted in Mooney 1896, ch. IX","confidence":"approx"},
 {"date_iso":"1890-12-14","date_display":"14 Dec. 1890","eye":"mclaughlin","claim":"Ordered the Indian police to arrest Sitting Bull","form":"letter","evidence":"NARA Kansas City","confidence":"verified"},
 {"date_iso":"1890-12-16","date_display":"16 Dec. 1890","eye":"mclaughlin","claim":"Reported Sitting Bull killed in the arrest; praised the police","form":"report","evidence":"NARA RG 75, SC 188 (NAID 300326)","confidence":"verified"},
 {"date_iso":"1890-12-29","date_display":"29 Dec. 1890","eye":"mooney","claim":"Lakota dead given as 128 (Adjutant-General), 146 (Morgan) and 'very nearly 300' (Mooney); 31 soldiers killed","form":"report","evidence":"Mooney 1896, ch. XIII","confidence":"verified"},
 {"date_iso":"1891-02-10","date_display":"10 Feb. 1891","eye":"apiatan","claim":"Told the Kiowa there was no other messiah and to quit the dance","form":"other","evidence":"Council at Anadarko, recorded by Mooney 1896, ch. XIV","confidence":"approx"},
 {"date_iso":"1891-02-11","date_display":"11 Feb. 1891","eye":"american-horse","claim":"Women and children were killed while fleeing, even near the flag of truce","form":"court record","evidence":"Council with Commissioner Morgan, Mooney 1896, pp. 884–886","confidence":"verified"},
 {"date_iso":"1891-08","date_display":"Aug. 1891","eye":"wovoka","claim":"Message: dance every six weeks, do right, do not fight, 'Do not tell the white people about this'","form":"letter","evidence":"Messiah Letter (Casper Edson), Mooney 1896, ch. X","confidence":"verified"},
 {"date_iso":"1892-01-01","date_display":"1 Jan. 1892","eye":"mooney","claim":"Wovoka made no claim to be Christ and called his religion one of universal peace","form":"report","evidence":"Mooney 1896, ch. IX","confidence":"verified"},
 {"date_iso":"1931","date_display":"1931 (pub. 1932)","eye":"black-elk","claim":"Joined the dance seeing his boyhood vision in it; rode to Wounded Knee; told four decades later through Neihardt","form":"oral history","evidence":"Black Elk Speaks (1932)","confidence":"approx"},
]

convergences = [
 {"date":"1889-01-01","label":"The day the sun died","eyes":["wovoka","mooney","chapman"],"note":"The vision is dated only through others: Wovoka's words to Mooney three years later, Paiute testimony gathered by Chapman, and Mooney's matching of an eclipse. None of the three was written on the day itself."},
 {"date":"1889-12","label":"Pilgrims reach the Paiute country","eyes":["porcupine","short-bull","sword"],"note":"A Cheyenne and the Lakota delegates arrive in Nevada in the same winter. Porcupine describes a holy man who looked like an Indian; Sword, writing for the agency's side, dwells on the trouble the delegates met at home."},
 {"date":"1890-04","label":"The report at Pine Ridge","eyes":["short-bull","sword","mooney"],"note":"The delegates' return starts the dance among the Lakota and the first arrests by the agent; Sword's account and Mooney's narrative describe the same spring from inside and outside."},
 {"date":"1890-11-15","label":"The call for troops","eyes":["royer","short-bull","mclaughlin"],"note":"In the same weeks Royer asks for a thousand soldiers, Short Bull tells the dancers to hold firm, and McLaughlin manoeuvres to keep the army away from Sitting Bull and arrest him with his own police."},
 {"date":"1890-12-15","label":"Sitting Bull killed","eyes":["mclaughlin","mooney"],"note":"McLaughlin's report written the next day gives four police dead; Mooney's later count gives six police and eight of Sitting Bull's people. The agent's report treats the event as ending the dance at Standing Rock."},
 {"date":"1890-12-29","label":"Wounded Knee","eyes":["black-elk","eastman","mooney","american-horse"],"note":"A Lakota rider who reached the ravine, a Dakota doctor in the chapel hospital, an ethnologist weighing official figures from 128 to nearly 300, and a chief testifying in Washington six weeks later."},
 {"date":"1891-01-16","label":"Surrender at Pine Ridge","eyes":["short-bull","miles","american-horse"],"note":"The last dancers come in; Grabill's photograph of that day sets Short Bull and Kicking Bear beside American Horse and Buffalo Bill."},
 {"date":"1891-02-10","label":"Two councils, two days apart","eyes":["apiatan","mooney","american-horse"],"note":"At Anadarko a Kiowa pilgrim tells his people to quit the dance; the next day in Washington Lakota leaders tell the Commissioner what happened at Wounded Knee."},
 {"date":"1892-01-01","label":"Three years after the eclipse","eyes":["mooney","wovoka"],"note":"On New Year's Day 1892 the investigator and the visionary meet in the snow of Mason Valley; the vision's own date comes from this conversation."},
]

ties = [
 {"a":"mooney","b":"wovoka","kind":"met","note":"Mooney interviewed Wovoka near Pine Grove on 1 January 1892, the only investigator to publish a full account of him."},
 {"a":"porcupine","b":"wovoka","kind":"met","note":"Porcupine saw and heard Wovoka at Walker Lake in late 1889 and reported his teaching in June 1890."},
 {"a":"short-bull","b":"wovoka","kind":"met","note":"Short Bull was one of the Lakota delegates who met Wovoka in Nevada in 1889–90."},
 {"a":"apiatan","b":"wovoka","kind":"met","note":"Apiatan met Wovoka in Mason Valley in the winter of 1890–91 and came home disillusioned."},
 {"a":"chapman","b":"wovoka","kind":"met","note":"The War Department's scout interviewed Wovoka in December 1890."},
 {"a":"mooney","b":"apiatan","kind":"met","note":"Mooney was present at the Anadarko council where Apiatan gave his report in February 1891."},
 {"a":"sword","b":"american-horse","kind":"met","note":"Both spoke for the Oglala at the council with Commissioner Morgan in Washington on 11 February 1891."},
 {"a":"royer","b":"short-bull","kind":"opposite sides","note":"Royer called in the army while Short Bull urged the dancers to stand firm against it."},
 {"a":"eastman","b":"black-elk","kind":"same street","note":"Both were at Pine Ridge on 29 December 1890, one riding toward Wounded Knee, the other receiving the wounded in the chapel."},
 {"a":"miles","b":"short-bull","kind":"met","note":"Short Bull surrendered to Miles's command in January 1891; in 1913 both appeared in the film Cody made at Pine Ridge."},
 {"a":"mooney","b":"porcupine","kind":"read each other","note":"Mooney printed Porcupine's statement in full and set it against Wovoka's own denial that he claimed to be Christ."},
 {"a":"mooney","b":"sword","kind":"read each other","note":"Mooney obtained Sword's Lakota manuscript in translation and printed it as a chief source on the dance among the Lakota."},
]

threads_out = [
 {"to":"smith-1820","note":"Mooney's report carries an appendix, 'The Mormons and the Indians', reprinting a Salt Lake pamphlet which said the Messiah had come in March 1890 and cited Joseph Smith's saying that he would see the face of the Son of Man if he lived to eighty-five, a span that ended in 1890. It also quotes the Deseret Evening News: '1890 has passed, and no Messiah has come.'"},
 {"to":"joan-1429","note":"In his chapter on parallels to the Ghost Dance, Mooney gives a section to Joan of Arc, setting the Paiute prophet's visions beside hers as cases of a vision that moved a people."},
 {"to":"v12:medicine-lodge-1867","note":"Apiatan's report was heard at Anadarko on the Kiowa, Comanche and Apache reservation set out by the Medicine Lodge treaty of 1867; Mooney's Kiowa calendar records the treaty in its winter count for 1867–68."},
]

images = [
 {"url":"https://eclipsewise.com/solar/SEpath/1801-1900/SE1889Jan01Tpath.html","title":"Path of the Total Solar Eclipse of 1889 Jan 01","caption":"Modern path table and map for the eclipse Mooney linked to Wovoka's vision. The band of totality crossed northern California and Nevada; Mason Valley lay roughly 90 km south of its southern edge, under a deep partial eclipse.","date":"calculated, modern","credit":"Fred Espenak, EclipseWise.com"},
 {"url":"https://si.edu/object/archives/components/sova-naa-photolot-24-ref10250","title":"Wovoka (Jack Wilson) with Non-Native Man and Automobile (Rio?)","caption":"Wovoka photographed in 1912 beside a motor car with a non-Native man; the place is uncertain. Collected by Hugh Lenox Scott.","date":"1912","credit":"National Anthropological Archives, Smithsonian Institution (Hugh Lenox Scott collection)"},
 {"url":"https://special.library.unlv.edu/node/337472","title":"Wovoka (Jack Wilson)","caption":"Portrait of Wovoka in later life, catalogued as taken between 1900 and 1920.","date":"1900–1920","credit":"UNLV Special Collections; Inter-Tribal Council of Nevada, courtesy of the National Archives"},
 {"url":"https://www.archives.gov/kansas-city/highlights/sitting-bull-arrest","title":"Letter from James McLaughlin to Lieutenant Bull Head, 14 December 1890","caption":"The Standing Rock agent's written order to the Indian police to arrest Sitting Bull, the day before he was killed.","date":"14 December 1890","credit":"National Archives at Kansas City"},
 {"url":"https://docsteach.org/document/death-sitting-bull/","title":"McLaughlin's report on the death of Sitting Bull","caption":"The agent's report to the Commissioner of Indian Affairs, dated 16 December 1890, with its enclosures including a sketch map of the fight.","date":"16 December 1890","credit":"National Archives, RG 75 (NAID 300326)"},
 {"url":"https://cartermuseum.org/collection/indian-chiefs-and-us-officials-pine-ridge-sd-p1967623","title":"Indian Chiefs and U.S. Officials, Pine Ridge, S.D.","caption":"Grabill's photograph inscribed as taken at Pine Ridge on 16 January 1891, the day of the surrender; the numbered list names Two Strike, Short Bull, Kicking Bear, Young Man Afraid of His Horses, American Horse and William F. Cody among sixteen men.","date":"16 January 1891","credit":"John C. H. Grabill; Amon Carter Museum of American Art, P1967.623"},
]

further = [
 GUT, IA,
 {"title":"Mooney, Calendar History of the Kiowa Indians (1898), Project Gutenberg","url":"https://www.gutenberg.org/ebooks/46479"},
 SWORD, SDH, OUP, ENC_W,
 {"title":"'The Mormons and the Ghost Dance of 1890', South Dakota History 16:3 (1986)","url":"https://www.sdhspress.com/journal/south-dakota-history-16-3/mormons-and-the-ghost-dance-of-1890/vol-16-no-3-the-mormons-and-the-ghost-dance-of-1890.pdf"},
]

intro = [
 "In the early afternoon of 1 January 1889 the moon slid across the sun over the western United States. In Mason Valley, Nevada, a Numu (Northern Paiute) ranch hand named Wovoka, known to his white neighbours as Jack Wilson, had been gravely ill with fever. He later said that on the day the sun died he was taken up to the other world, saw God and the people who had died long ago, and was sent back with a dance and a message: be good, love one another, do not fight, work, and the dead and the old world would return.",
 "Within a year delegations from the Cheyenne, Arapaho, Lakota, Shoshoni, Kiowa and others had crossed the West to hear him. Each nation carried the teaching home and danced it in its own way. Among the Lakota, hungry, recently stripped of much of their land and watched by agents who feared any gathering, the dance met an alarmed government. Troops came onto the reservations in November 1890; Sitting Bull was killed by agency police on 15 December; and on 29 December the Seventh Cavalry opened fire on Big Foot's band at Wounded Knee Creek. The last dancers surrendered in mid-January 1891.",
 "Almost nothing here is a diary. Wovoka wrote nothing in 1889–92; his words survive as a Cheyenne pilgrim's statement to an army officer, a scout's report, a message written down by an Arapaho student, and the notes of James Mooney, the Smithsonian ethnologist who met him on New Year's Day 1892. The government side speaks through agents' letters and telegrams and a general's report; the Lakota side through George Sword's account written in Lakota, testimony given in Washington in February 1891, and memories set down much later by Charles Eastman (1916) and Black Elk (through John Neihardt, 1932). Each entry is labelled by how close its writer stood to the event and when it was written.",
 "The witnesses do not agree. Porcupine said the holy man called himself Christ returned; Wovoka told Mooney he made no such claim. Sword records belief in shirts that bullets would not pierce; the message Wovoka sent to the Cheyenne and Arapaho says only to dance, to do right and not to fight. Officials counted the dead of Wounded Knee at 128 or 146; Mooney thought nearly 300. The book reports each position with its date and gives no verdict on the vision itself.",
]

calendar_note = "All dates are Gregorian. The date of the vision is Mooney's inference: on 1 January 1892 Wovoka said it was about two years since 'the sun died', and Mooney chose the eclipse of 1 January 1889 as the best fit; in Mason Valley that eclipse was deep but not total, the path of totality passing about 90 km to the north at about 21:54 UT (early afternoon local time). Royer's telegram for troops is dated 15 November 1890 by Mooney and 18 November by some later writers; Mooney dates the first troops' arrival 19 November (others say 20). Mooney gives 10 February 1891 for the Anadarko council while also saying Apiatan returned in mid-February. The final surrender at Pine Ridge is dated 15 January 1891 by South Dakota History and 16 January by Mooney. Wovoka's death is given as 20 or 29 September 1932."

ch = {"id":"wovoka-1889","title":"The Ghost Dance: Wovoka's Vision and the Road to Wounded Knee","short_title":"The Ghost Dance","subtitle":"Mason Valley, Nevada, and the Lakota reservations, 1889–1892","span":"1889–1892",
      "intro":intro,"calendar_note":calendar_note,"eyes":eyes,"entries":sorted(E,key=lambda x:x["date_iso"]),"claims":claims,
      "convergences":convergences,"ties":ties,"threads_out":threads_out,"images":images,"further":further,
      "vantage_key":"0 = the visionary and a delegate who led the dance; 1 = pilgrims and people on the ground at the agencies and Wounded Knee; 2 = agents and commanders directing events from agency or headquarters; 3 = the government investigator who came afterwards; 4 = not used."}
json.dump(ch, open(OUT,"w"), ensure_ascii=False, indent=1)
print(len(eyes), len(E), len(claims), len(convergences), len(ties))
