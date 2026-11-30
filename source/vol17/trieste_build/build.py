import json
OUT="/tmp/claude-0/-home-claude/fa284f55-6839-573e-8ba4-d29a7355a349/scratchpad/vol17/ch-trieste-1960.json"
CD={"lat":11.33,"lon":142.2}
GUAM={"lat":13.44,"lon":144.65}
SD={"lat":32.70,"lon":-117.24}

HGRAM="https://history.navy.mil/about-us/leadership/director/directors-corner/h-grams/h-gram-041/h-041-6.html"
DANFS="https://www.history.navy.mil/research/histories/ship-histories/danfs/t/trieste.html"
NG="https://deepseachallenge.com/?p=413"
SCIAM="https://www.scientificamerican.com/article/diving-deeper-than-any-human-ever-dove/"
CIT="https://www.presidency.ucsb.edu/documents/citation-accompanying-awards-for-oceanographic-research"
DIETZ="https://oac.cdlib.org/findaid/ark:/13030/c8s46zct/entire_text/"
SHUM="https://library.ucsd.edu/speccoll/findingaids/Shumaker2011-11.html"
TOS="https://tos.org/oceanography/article/implosion-in-the-challenger-deep-echo-sounding-with-the-shock-wave"
CONV="https://theconversation.com/race-to-the-bottom-of-the-sea-the-little-known-heroes-of-the-20th-centurys-inner-space-race-130251"
NMUSN="https://history.navy.mil/content/history/museums/nmusn/explore/prior-exhibits/2020/trieste/project-nekton.html"
ONR="https://www.onr.navy.mil/media-center/news-releases/lucky-day-navy-celebrates-60th-anniversary-deepest-ocean-dive"
NAVSOURCE="https://navsource.net/archives/08/08554.htm"
IBIB="https://ibiblio.org/hyperwar/OnlineLibrary/photos/sh-usn/usnsh-t/trste-b.htm"
USNINH="https://cdn04.usni.org/magazines/naval-history-magazine/2020/february/triestes-deepest-dive"
IEEE="https://spectrum.ieee.org/don-walsh-describes-the-trip-to-the-bottom-of-the-mariana-trench"
BRIT="https://www.britannica.com/biography/Jacques-Piccard"
JY="https://fishbase.ca/References/FBRefSummary.php?ID=117314"
USNINEWS="https://news.usni.org/?p=106961"
NAVYREL="https://www.navy.mil/Press-Office/Press-Releases/display-pressreleases/Article/3591704/history-making-oceanographer-and-ret-navy-captain-dies-at-92/"
OBRAG="https://obrag.org/2025/01/point-loma-based-bathyscaph-trieste-plunged-to-the-bottom-of-the-sea-in-january-1960/"

eyes=[
 {"id":"jpiccard","short":"Jacques Piccard","name":"Jacques Piccard","life":"1922–2008",
  "role":"Swiss engineer and oceanographer, aged 37 at the 1960 dive; co-builder and principal pilot of Trieste since 1953, retained by the US Navy as consultant after the 1958 sale",
  "side":"Piccard family; civilian consultant to the US Navy","where":"Inside Trieste's pressure sphere, Guam and the Challenger Deep, 1959–60",
  **CD,"waypoints":[{"lat":40.70,"lon":14.48,"label":"Castellammare di Stabia, 1953"},{"lat":40.90,"lon":12.96,"label":"Off Ponza, 30 Sep 1953"},{**SD,"label":"San Diego, 1958–59"},{**GUAM,"label":"Apra Harbor, Guam, Nov 1959"},{**CD,"label":"Challenger Deep, 23 Jan 1960"},{"lat":46.45,"lon":6.86,"label":"La Tour-de-Peilz, d. 2008"}],
  "vantage":0,"vantage_label":"co-pilot inside the sphere","form":"published account written months after (magazine article; book); dictated recordings",
  "language":"French and English",
  "authenticity":"His English account 'Man's Deepest Dive' appeared in National Geographic, vol. 118 (August 1960), pp. 224–239, written up after the event with clock times and depths; 'Seven Miles Down' (1961), with Robert Dietz, is a fuller book. Dictated recordings of 'The Big Dive' survive among the Dietz Papers at Scripps (UC San Diego). These are post-1928 publications and appear here as digests only.",
  "bio":"Son of the bathyscaphe's inventor, Jacques Piccard had piloted Trieste since its first trial in 1953 and had made more than sixty dives by 1960. His account is the most minute-by-minute record of the descent, kept with the eye of the engineer who knew every ton of ballast. He later built mesoscaphes, including the Ben Franklin of 1969.",
  "sources":[{"title":"'Man's Deepest Dive' (National Geographic, Aug 1960), reprinted by the Deepsea Challenge project","url":NG},{"title":"Britannica: Jacques Piccard","url":BRIT}]},
 {"id":"walsh","short":"Don Walsh","name":"Don Walsh","life":"1931–2023",
  "role":"Lieutenant, US Navy, aged 28; submarine officer and Trieste's officer in charge from 1959",
  "side":"US Navy, Navy Electronics Laboratory (NEL), San Diego","where":"Inside Trieste's pressure sphere beside Piccard; later at sea and in Washington",
  **CD,"waypoints":[{**SD,"label":"San Diego, 1959"},{**GUAM,"label":"Apra Harbor, Guam, Nov 1959 – Jan 1960"},{**CD,"label":"Challenger Deep, 23 Jan 1960"},{"lat":38.90,"lon":-77.04,"label":"White House, 4 Feb 1960"},{"lat":43.06,"lon":-124.14,"label":"Myrtle Point, Oregon, d. 2023"}],
  "vantage":0,"vantage_label":"Navy pilot inside the sphere","form":"magazine accounts and interviews, 1960–2016 (recollections)",
  "language":"English",
  "authenticity":"He wrote an account for Life soon after the dive (issue of 15 February 1960) and returned to the dive many times: in his Proceedings 'Oceans' column (from 1997), in Scientific American (April 2014), in a 2016 oral history quoted by the Naval History and Heritage Command, and in interviews. The later accounts are recollections and differ in small details (start time, depth of the bang) from Piccard's 1960 text. Statements printed in US Navy publications are quoted; the rest are digests.",
  "bio":"An enlisted aircrewman turned Naval Academy graduate and submariner, Walsh volunteered for the bathyscaphe when few officers wanted it. He became the Navy's first deep-submersible pilot, later took a doctorate in oceanography, and outlived everyone else aboard and around Trieste, telling the story for sixty years. He died in Oregon on 12 November 2023, aged 92.",
  "sources":[{"title":"Don Walsh, 'Diving Deeper Than Any Human Ever Dove', Scientific American","url":SCIAM},{"title":"NHHC H-Gram 041-6 (quotes his 2016 oral history)","url":HGRAM},{"title":"IEEE Spectrum interview, 2012","url":IEEE}]},
 {"id":"apiccard","short":"Auguste Piccard","name":"Auguste Piccard","life":"1884–1962",
  "role":"Swiss physicist, professor at Brussels; stratosphere balloonist (1931–32) and inventor of the bathyscaphe",
  "side":"Belgian FNRS, then Swiss and Italian backers of Trieste","where":"Brussels, Dakar, Trieste and Castellammare; aboard Trieste off Ponza, 1953",
  "lat":40.70,"lon":14.48,"waypoints":[{"lat":14.69,"lon":-17.45,"label":"FNRS-2 trials off West Africa, 1948"},{"lat":45.65,"lon":13.78,"label":"Trieste, 1952"},{"lat":40.70,"lon":14.48,"label":"Castellammare di Stabia, 1953"},{"lat":40.90,"lon":12.96,"label":"Off Ponza, 30 Sep 1953"}],
  "vantage":1,"vantage_label":"inventor; background to 1960","form":"published book and articles (written after the events)",
  "language":"French",
  "authenticity":"His account of the bathyscaphe years appeared in French in 1954 and in English as 'Earth, Sky and Sea' (1956). Dated detail of the Trieste dives in this chapter is taken from US Navy histories and later summaries rather than his own text, and appears as digest only.",
  "bio":"Famous first for balloon flights into the stratosphere, Auguste Piccard turned the same principle downwards: a float of light liquid in place of a gas bag, a sealed sphere for the crew, and iron shot for ballast. His FNRS-2 ran into trouble after its 1948 trials; Trieste, built with his son in Italy, was the design that worked.",
  "sources":[{"title":"DANFS: Trieste I (Bathyscaphe)","url":DANFS},{"title":"The Conversation: the inner-space race","url":CONV}]},
 {"id":"dietz","short":"Robert Dietz","name":"Robert Sinclair Dietz","life":"1914–1995",
  "role":"Marine geologist; Scientific Liaison Officer, Office of Naval Research (ONR) London, 1954–58; later co-author with Jacques Piccard",
  "side":"US Office of Naval Research","where":"London, Italy, San Diego",
  "lat":51.51,"lon":-0.13,"waypoints":[{"lat":51.51,"lon":-0.13,"label":"ONR London, 1955"},{"lat":40.70,"lon":14.48,"label":"Castellammare, 1956–57"},{**SD,"label":"San Diego, 1958–60"}],
  "vantage":2,"vantage_label":"the Navy scientist who brought Trieste to America","form":"papers, dictated recordings and transcripts; co-written book",
  "language":"English",
  "authenticity":"The Robert S. Dietz Papers at Scripps Institution of Oceanography (UC San Diego, SMC 28) hold Trieste reports and memoranda (1956–60), live-action transcripts of dives 61 and 64, dictabelts of Piccard's 'The Big Dive', and the publishing contract for 'Seven Miles Down' dated 13 April 1960. The book (1961) is post-1928: digest only.",
  "bio":"Dietz met Jacques Piccard in London in 1955, offered to argue for ONR support, and saw Trieste in Italy the next year. With Piccard and Andreas Rechnitzer he planned the manned deep dive that became Project Nekton. A geologist best known later for work on sea-floor spreading and impact craters, he kept the dictated record from which much of the story was written.",
  "sources":[{"title":"Robert S. Dietz Papers, finding aid (OAC)","url":DIETZ},{"title":"DANFS: Trieste I","url":DANFS}]},
 {"id":"rechnitzer","short":"Rechnitzer","name":"Andreas Buchwald Rechnitzer","life":"1924–2005",
  "role":"Oceanographer at the Navy Electronics Laboratory, San Diego, aged 35; scientist in charge of Project Nekton",
  "side":"US Navy Electronics Laboratory (civilian)","where":"Aboard Trieste (Nov 1959); aboard USS Lewis over the Challenger Deep (Jan 1960)",
  **GUAM,"waypoints":[{**SD,"label":"NEL San Diego, 1958–59"},{**GUAM,"label":"Guam, Nov 1959"},{**CD,"label":"USS Lewis over the Deep, 20–23 Jan 1960"},{"lat":38.90,"lon":-77.04,"label":"White House, 4 Feb 1960"}],
  "vantage":1,"vantage_label":"project chief on the surface","form":"technical reports; dictated notes; later recollections reported by others",
  "language":"English",
  "authenticity":"His report 'The 1957 Diving Program of the Bathyscaph Trieste' (dated 28 December 1959) and dictabelts on the 19,000-foot dive survive in the Dietz Papers. The story that he stalled a cancel order on 23 January 1960 comes from later accounts that disagree on who did the stalling.",
  "bio":"Rechnitzer, a Scripps-trained biologist commissioned in the naval reserve, helped persuade the Navy to buy Trieste and ran Project Nekton from the surface. He shared the record-breaking dive of 15 November 1959 with Piccard, and directed the TNT echo-sounding that found the deepest spot for the January dive.",
  "sources":[{"title":"Naval History magazine, 'Trieste's Deepest Dive' (Feb 2020)","url":USNINH},{"title":"Robert S. Dietz Papers (Rechnitzer report and dictabelts)","url":DIETZ}]},
 {"id":"shumaker","short":"Larry Shumaker","name":"Lawrence Allen Shumaker","life":"1932–2008",
  "role":"Lieutenant, US Navy, aged 27; assistant officer in charge of Trieste and Walsh's alternate pilot",
  "side":"US Navy, NEL Trieste detachment","where":"On the surface ships over the Challenger Deep, 23 January 1960",
  **CD,"waypoints":[{**SD,"label":"San Diego, 1959"},{**GUAM,"label":"Guam, Nov 1959 – Jan 1960"},{**CD,"label":"Surface party, 23 Jan 1960"},{"lat":38.90,"lon":-77.04,"label":"White House, 4 Feb 1960"}],
  "vantage":1,"vantage_label":"alternate pilot on the surface","form":"dive records, operations review, résumé (papers)",
  "language":"English",
  "authenticity":"The Lawrence Allen Shumaker Papers at UC San Diego (1958–2009) include a personal dive record begun in 1959, a Trieste dive summary (1960–61) and a 'Review of Bathyscaph Trieste Operations' (December 1961). No diary is listed. His voice on 23 January 1960 survives only as Piccard reported it.",
  "bio":"Shumaker piloted Trieste on test dives and on a deep dive the finding aid gives as 19,000 feet, then stood on the surface during the record dive, taking the underwater-telephone call at 10,000 feet. He later became chief pilot of Trieste II in 1964–65. He described the 1960 dive on his résumé as a team effort rather than his own.",
  "sources":[{"title":"Lawrence Allen Shumaker Papers, finding aid","url":SHUM}]},
 {"id":"crew","short":"Trieste crew","name":"Giuseppe Buono, CPO John Michel and the Trieste ground crew","life":"—",
  "role":"Engineer who had prepared Trieste for all her earlier dives (Buono); Navy chief petty officer and machinist (Michel); enlisted men and NEL technicians",
  "side":"Trieste's maintenance crew (civilian engineer and US Navy enlisted)","where":"Apra Harbor, Guam, and the surface ships over the Deep",
  **GUAM,"waypoints":[{**GUAM,"label":"Apra Harbor repairs, Dec 1959"},{**CD,"label":"Over the Deep, 23 Jan 1960"}],
  "vantage":1,"vantage_label":"the men who kept the craft working","form":"words and work reported by others",
  "language":"English (as reported by others)",
  "authenticity":"No diary or log by Buono or Michel has been found. What they said and did is known from Piccard's August 1960 account and Walsh's later writing; Michel also appears in US Navy photo captions as chief of the boat during the 1963 Thresher search.",
  "bio":"Buono had readied Trieste for every one of its sixty-four earlier dives and questioned whether the 23 January dive was too risky after the tow had damaged the craft; he spoke to the sphere by underwater telephone at 5,600 feet. Michel repaired the cracked sphere joint with metal bands and gasket compound in December 1959, the work that made the deep dive possible.",
  "sources":[{"title":"Piccard, 'Man's Deepest Dive' (1960), reprint","url":NG},{"title":"Walsh, Scientific American","url":SCIAM},{"title":"NavSource: Trieste photo captions","url":NAVSOURCE}]},
 {"id":"navy","short":"US Navy record","name":"US Navy official record (Navy Electronics Laboratory releases; DANFS; Naval History and Heritage Command)","life":"—",
  "role":"Photo releases and captions of 1959–60; the Dictionary of American Naval Fighting Ships entry; NHHC histories and museum exhibits",
  "side":"US Navy","where":"San Diego, Guam and Washington",
  **SD,"waypoints":[{**SD,"label":"NEL San Diego"},{**GUAM,"label":"Guam releases, Nov 1959"},{"lat":38.87,"lon":-76.99,"label":"Navy Museum, Washington Navy Yard, 1980"}],
  "vantage":2,"vantage_label":"the institution that owned the craft","form":"official photo releases, ship history and later institutional histories",
  "language":"English",
  "authenticity":"Contemporary photographs carry NEL release dates (e.g. 28 November 1959). DANFS is a later official summary; the H-Gram of January 2020 and the National Museum of the US Navy exhibit (2020) are institutional histories that quote Walsh's 2016 oral history. US-government text; short quotes allowed.",
  "bio":"The Navy's own record is spare: captions, a ship history, a purchase price and, decades later, anniversary histories. It is also where the corrections live, from the gauge reading of 37,800 feet to the surveyed depth and the acknowledgement that the 'flatfish' is now doubted.",
  "sources":[{"title":"DANFS: Trieste I (Bathyscaphe)","url":DANFS},{"title":"NHHC H-Gram 041-6","url":HGRAM},{"title":"NMUSN exhibit: Project Nekton","url":NMUSN},{"title":"Naval Historical Center photo page","url":IBIB}]},
 {"id":"eisenhower","short":"Eisenhower","name":"Dwight D. Eisenhower","life":"1890–1969",
  "role":"President of the United States","side":"US government","where":"The President's office, White House",
  "lat":38.90,"lon":-77.04,"vantage":3,"vantage_label":"the President awarding the crew","form":"official citation (Public Papers)",
  "language":"English",
  "authenticity":"The citation accompanying the awards, dated 4 February 1960, is printed in the Public Papers of the Presidents and reproduced by the American Presidency Project. US-government text; short quotes allowed.",
  "bio":"Eleven days after the dive Eisenhower received the four men in his office. One citation covered them all; the depth it names, 37,800 feet, was the uncorrected gauge figure.",
  "sources":[{"title":"Citation accompanying awards for oceanographic research, 4 Feb 1960","url":CIT}]},
 {"id":"jamieson","short":"Jamieson-Yancey","name":"Alan J. Jamieson and Paul H. Yancey","life":"—",
  "role":"Deep-sea biologists (hadal-zone ecology; deep-sea fish physiology)","side":"Academic science","where":"Aberdeen, Scotland, and Walla Walla, Washington",
  "lat":57.15,"lon":-2.10,"vantage":4,"vantage_label":"later scientists weighing the fish","form":"scientific paper",
  "language":"English",
  "authenticity":"'On the validity of the Trieste flatfish: dispelling the myth', Biological Bulletin 222 (2012): 171–175. Post-1928: digest only.",
  "bio":"Specialists in life at hadal depths and in the body chemistry of deep-sea animals, they re-examined the one observation of a fish on the floor of the Challenger Deep and argued that it does not stand.",
  "sources":[{"title":"FishBase reference: Jamieson and Yancey 2012","url":JY},{"title":"NHHC H-Gram 041-6 (notes the doubts)","url":HGRAM}]},
 {"id":"cameron","short":"James Cameron","name":"James Cameron","life":"b. 1954",
  "role":"Canadian film director and explorer, aged 57; designer-pilot of the one-man submersible Deepsea Challenger",
  "side":"Private expedition (DEEPSEA CHALLENGE)","where":"Alone in Deepsea Challenger, Challenger Deep",
  **CD,"vantage":4,"vantage_label":"the second visit, 52 years on","form":"dive record as published",
  "language":"English",
  "authenticity":"His depth of 10,908 m on 26 March 2012 is tabulated from the dive records in the 2021 Oceanography paper; Walsh's 2014 account also dates the dive. Digest only.",
  "bio":"Cameron's dive ended fifty-two years in which no person had returned to the floor of the Challenger Deep. It is included here as a dated epilogue, not retold.",
  "sources":[{"title":"Loranger, Barclay and Buckingham (2021), table of measurements","url":TOS},{"title":"Walsh, Scientific American","url":SCIAM}]},
 {"id":"loranger","short":"Loranger et al.","name":"Scott Loranger, David Barclay and Michael Buckingham","life":"—",
  "role":"Ocean acousticians who re-measured the Challenger Deep from the echo of an imploding instrument housing (recorded 17 December 2014)",
  "side":"Academic science (ocean acoustics)","where":"Over the Challenger Deep (2014); laboratories in North America",
  **CD,"vantage":4,"vantage_label":"later generations re-measuring the trench","form":"scientific paper",
  "language":"English",
  "authenticity":"'Implosion in the Challenger Deep: Echo sounding with the shock wave', Oceanography 34 (2), 2021. Its table gathers earlier measurements, including Vityaz (1957), Trieste (1960), Cameron (2012) and Limiting Factor (2019). Digest only.",
  "bio":"Their paper sets every depth ever claimed for the Challenger Deep in one table, with methods and errors, so that Trieste's 1960 figure can be read against what came before and after.",
  "sources":[{"title":"Oceanography 34 (2), 2021","url":TOS}]},
]

E=[]
def e(d,disp,prec,eye,place,head,dig,conf,src,quote=""):
    E.append({"date_iso":d,"date_display":disp,"precision":prec,"eye":eye,"place":place,"headline":head,"digest":dig,"quote":quote,"confidence":conf,"source_note":src})

e("1948","1948","year","apiccard","Off West Africa","FNRS-2 dives empty to about 1,400 metres",
  "Auguste Piccard's first bathyscaphe, FNRS-2, paid for by Belgium's national science fund, was tested unmanned to about 1,400 m (4,600 ft). The test dive worked but the craft ran into difficulties afterwards, and the project passed to the French Navy. The lessons went into a second design.",
  "approx","The Conversation (2020), 'Race to the bottom of the sea'; exact date and place not confirmed from his own text.")
e("1952","1952","year","apiccard","Trieste, Italy","Invited to Trieste to build a new bathyscaphe",
  "Piccard was invited to the city of Trieste, which with Italian industry backed the building of a new bathyscaphe. The float was built there and the craft took the city's name; the hull work was done by Navalmeccanica near Naples.",
  "verified","DANFS, Trieste I; NavSource (Navalmeccanica).")
e("1953-08-11","11 August 1953","day","apiccard","Off Castellammare di Stabia","Father and son make the first trial dive",
  "Trieste had been put in the water that August, and Auguste and Jacques Piccard made a trial dive to just five fathoms (9 m; 30 ft). Sources disagree on the exact launch day; the Navy's ship history gives the trial dive as 11 August.",
  "approx","DANFS, Trieste I ('placed in the water' August 1953; trial dive 11 August). Some later summaries give 26 August for the launch.")
e("1953-09-30","30 September 1953","day","jpiccard","Off Ponza, Tyrrhenian Sea","Father and son reach 3,150 metres",
  "Jacques and Auguste Piccard took Trieste down off the island of Ponza to a record of about 3,150 m (10,330 ft), more than three times the depth Beebe and Barton's tethered bathysphere had reached in 1934. Britannica gives the figure as 3,099 m (10,168 ft). Piccard would later count 1953 as the first year Trieste entered depths no one had seen.",
  "verified","The Conversation (2020); Britannica, Jacques Piccard; Piccard, National Geographic (Aug 1960).")
e("1953-09-30","30 September 1953","day","apiccard","Off Ponza","The inventor dives in his own design",
  "At sixty-nine Auguste Piccard rode Trieste with his son to its first deep record. The free-diving bathyscaphe, with no cable to the surface, had now gone further down than any vessel with people inside.",
  "approx","The Conversation (2020); Britannica. His own narrative ('Earth, Sky and Sea', 1956) not consulted directly.")
e("1955","1955","year","dietz","London","An ONR geologist meets Jacques Piccard",
  "Robert Dietz, the Office of Naval Research's scientific liaison officer in London, met Jacques Piccard and offered to argue for American support. The Piccards needed money: the French Navy's FNRS-3 had taken their depth record in February 1954.",
  "verified","DANFS, Trieste I; Dietz Papers finding aid; The Conversation (FNRS-3, 15 Feb 1954, 4,050 m).")
e("1956","1956","year","dietz","Italy","Visiting the bathyscaphe and inviting Piccard to America",
  "Dietz went to Italy to see Trieste for himself and invited Jacques Piccard to the United States. Piccard crossed to look for funding that year, and under a Navy contract the Piccards began redesigning the craft for the deepest known water.",
  "approx","DANFS, Trieste I; Britannica, Jacques Piccard; Encyclopedia.com summary (1956 contract).")
e("1957","Summer 1957","month","rechnitzer","Castellammare, Italy","ONR charters Trieste for a Mediterranean season",
  "American oceanographers and underwater-sound specialists worked with Trieste at Castellammare in a season paid for by ONR, and recommended that the Navy buy her. Rechnitzer's own report on that programme was not finished until 28 December 1959, written in Guam between the Nekton dives.",
  "verified","DANFS, Trieste I; Dietz Papers, Box 4 F14 ('The 1957 Diving Program of the Bathyscaph Trieste', 28 Dec 1959).")
e("1958","1958","year","navy","Washington and San Diego","The Navy buys Trieste for $250,000",
  "The Office of Naval Research bought Trieste from the Piccards for $250,000 and kept Jacques as consultant. In the autumn she was shipped to San Diego, where the Navy Electronics Laboratory ran her, and in December she began diving off the California coast. A new, thicker sphere forged by Krupp was later fitted for the trench.",
  "verified","NHHC H-Gram 041-6 (price); DANFS, Trieste I (fall 1958 shipment; December 1958 dives; Krupp sphere).")
e("1959-10-05","5 October 1959","day","navy","San Diego","Lifted aboard a freighter for Guam",
  "A Navy photographer recorded Trieste being lifted from a floating crane onto the merchant ship Santa Maria for the voyage to Guam. Project Nekton, named by Dietz, had begun: a series of ever-deeper dives in the Mariana Trench.",
  "verified","NMUSN photo 428-GX-KN-678 (5 Oct 1959); Project Nekton summaries (departure 5 Oct).")
e("1959-11-15","15 November 1959","day","rechnitzer","Nero Deep, off Guam","A world record to 18,150 feet, and a failed joint",
  "Rechnitzer and Piccard took Trieste to the floor of the Nero Deep, about 5,530 m (18,150 ft) after recalibration (first announced as 18,600 ft). Telephone contact with the surface was lost on the way down. On the way up a glued joint in the new sphere failed with a loud bang near the surface, and the craft went back to Apra Harbor for repair.",
  "verified","Walsh, Scientific American; Naval History (Feb 2020); Dietz Papers dictabelts 15–16 (dive 61, Piccard and Rechnitzer).")
e("1959-11-15","15 November 1959","day","jpiccard","Nero Deep, off Guam","Loading shot for the first deep Nekton dive",
  "A Navy photograph shows Piccard with Ernest Virgil loading iron-shot ballast before the dive. In his 1960 account Piccard counts 1959 as one of the years Trieste entered depths no one had seen.",
  "verified","NH 96804 (release of 28 Nov 1959); Piccard, National Geographic (Aug 1960).")
e("1959-11-28","28 November 1959","day","navy","Guam / San Diego","Photographs released of the record dive",
  "The Navy released pictures of the 15 November dive, one showing the tug USS Wandank (ATA-204) waiting to tow the bathyscaphe out. The released caption gave the depth as 18,600 feet, the figure before recalibration.",
  "verified","NH 96802 and NH 96804, Naval Historical Center captions.")
e("1959-12","Mid-December 1959","range","crew","Apra Harbor, Guam","The chief petty officer bands the sphere",
  "Chief Petty Officer John Michel repaired the failed sphere joint with metal bands and gasket compound. A harbour test followed on 14 December and, days later, a dive offshore by Piccard and Walsh. Walsh remembered the crew working seven days a week and fearing that news of the damage would end the project.",
  "approx","Walsh, Scientific American (recollection).")
e("1959-12-18","About 18 December 1959","day","walsh","West of Guam","Walsh's checkout dive to about 5,500 feet",
  "Walsh and Piccard dived about 50 miles off Guam to test the repaired sphere and instruments, reaching some 1,700 m (5,450–5,700 ft by different accounts). Walsh was building toward the six dives that would qualify him to pilot.",
  "approx","Walsh, Scientific American (5,450 ft, 'a few days' after 14 Dec); Project Nekton summaries (dive 63, 18 Dec, 1,700 m).")
e("1959-12-28","28 December 1959","day","rechnitzer","Guam","Writing up the 1957 diving programme",
  "Between the Nekton dives Rechnitzer dated his report on Trieste's 1957 Mediterranean dives, the season that had persuaded the Navy to buy her. It is kept in Dietz's papers.",
  "verified","Dietz Papers, Box 4 F14.")
e("1960-01-15","About 15 January 1960","day","walsh","Nero Deep, off Guam","Down to 23,000 feet without touching bottom",
  "Walsh and Piccard took Trieste to roughly 7,000–7,300 m (23,000–24,000 ft) in the Nero Deep. Damage on the topside kept them from making the craft heavy enough to land, and implosion noises were heard below 20,000 ft. Accounts give dates from 7 to 15 January; Piccard later called it Walsh's latest dive, to 24,000 feet.",
  "approx","Walsh, Scientific American (15 Jan, 23,000 ft); Piccard, National Geographic (24,000 ft); Project Nekton summaries (dive 64).")
e("1960-01-19","19 January 1960","day","walsh","Apra Harbor to the Challenger Deep","The tow out: 200 miles at five knots",
  "The flotilla left Apra Harbor with USS Wandank towing Trieste some 200 miles at about five knots. Walsh, Rechnitzer and Shumaker went in the destroyer escort USS Lewis, the headquarters ship. Walsh recalled only minor damage from the tow.",
  "approx","Walsh, Scientific American (recollection).")
e("1960-01-20","20–22 January 1960","range","rechnitzer","USS Lewis, over the Challenger Deep","Finding the deepest spot with TNT and a stopwatch",
  "Lewis's echo sounder could not reach bottom, so Rechnitzer's team dropped small TNT charges and timed each echo back to the ship's hydrophone with a stopwatch. They plotted a zone about four miles by one; Walsh said they compared times rather than computing exact depths. Accounts put the number of charges at over 300 or over 800.",
  "approx","Walsh, Scientific American; Piccard, National Geographic (more than 800 explosions); Project Nekton summaries (over 300; Lewis on site 20 Jan).")
e("1960-01-23","23 January 1960, early morning","day","crew","Over the Challenger Deep","The mechanic asks whether it is too risky",
  "After four days under tow the surface telephone had been torn away, the tachometer smashed and a current meter broken. Giuseppe Buono, who had prepared Trieste for sixty-four dives, asked whether this one was too dangerous. Flares on the water marked the dive point.",
  "approx","Piccard, National Geographic (Aug 1960), as reprinted; Buono's words known only through Piccard.")
e("1960-01-23","23 January 1960, morning","day","rechnitzer","USS Lewis","A cancel order, and how it was handled",
  "Later accounts say a message from the laboratory ordering the dive cancelled reached the ships as Trieste was going down. One says Rechnitzer replied that Trieste was already passing 20,000 feet; the Navy's 2020 accounts credit Rechnitzer, or a chief petty officer, with delaying it until the craft was deep. No contemporary text of the message has been found.",
  "approx","Naval History (Feb 2020); NHHC H-Gram 041-6; ONR news release (2020).")
e("1960-01-23","23 January 1960, 08:23","day","jpiccard","Trieste, Challenger Deep","Under at 08:23; the cold layers hold her up",
  "Trieste left the surface at 08:23 with the hatch sealed by a single bolt. About ten minutes down, at 300 ft, she stopped on a colder, denser layer, and again at about 335, 425 and 530 ft; Piccard released gasoline each time while Walsh logged the temperatures. Piccard had never met such repeated layering in 65 dives. By 1,500 ft it was completely dark.",
  "verified","Piccard, National Geographic (Aug 1960), as reprinted by the Deepsea Challenge project.")
e("1960-01-23","23 January 1960, morning","day","walsh","Trieste","Water weeping in at the penetrators",
  "Walsh recalled starting the descent at about 08:30 and seeing drops of water seep in where cables passed through the hull between about 4,000 and 7,000 ft. The weeping slowed as pressure sealed the fittings, and they went on.",
  "approx","Walsh, Scientific American (recollection); USNI News obituary, 2023.")
e("1960-01-23","23 January 1960, descent","day","crew","Wandank, over the Deep","Buono's voice at 5,600 feet",
  "About an hour and a quarter into the dive, at 5,600 ft, the first underwater-telephone call came through: Buono reporting that all was normal on the surface.",
  "verified","Piccard, National Geographic (Aug 1960).")
e("1960-01-23","23 January 1960, descent","day","shumaker","Surface party over the Deep","Shumaker on the line at 10,000 feet",
  "At 10,000 ft the sphere had clear telephone contact with Lieutenant Shumaker on the surface. Walsh had arranged a code for when voice failed: even-numbered tone signals for good news, odd for bad; they never needed the odd ones.",
  "approx","Piccard, National Geographic (Shumaker call); OB Rag / Point Loma-OB Monthly (2025) citing Walsh's account in Life (signal code).")
e("1960-01-23","23 January 1960, about 11:30","day","jpiccard","Trieste, about 26,000 ft","Past every record, slowing the fall",
  "They passed 18,600 and 24,000 ft, depths no one had seen, and Walsh remarked on it. At about 11:30, near 26,000 ft, the telephone still picked up the talk between tug and destroyer. Piccard had dropped six tons of ballast and slowed to about a foot a second.",
  "verified","Piccard, National Geographic (Aug 1960).")
e("1960-01-23","23 January 1960, about 32,500 ft","day","jpiccard","Trieste","A crack and a shock",
  "At about 32,500 ft a sharp crack shook the sphere. The echo sounder showed no bottom, so it was not a collision; they heard more crackling, saw a few jellyfish, checked the instruments and kept going.",
  "verified","Piccard, National Geographic (Aug 1960).")
e("1960-01-23","23 January 1960, about 31,000 ft","day","walsh","Trieste","A muted bang, lower than the others",
  "Walsh put the jolt at about 31,000 ft and described a muted bang, lower in pitch than earlier implosion noises, as if something large had broken. In a 2016 oral history quoted by the Navy he said that, had it been serious, they would both have been red mush.",
  "verified","Walsh, Scientific American; NHHC H-Gram 041-6 (oral history of 16 Nov 2016).",quote="red mush")
e("1960-01-23","23 January 1960, 13:06","day","jpiccard","Floor of the Challenger Deep","Landing at 13:06; a fish swims away",
  "At 12:56 the echo sounder showed bottom 300 ft below; at 13:06 Trieste settled on pale, fine sediment. Piccard saw a fish about a foot long, flat like a sole, swim slowly off, and later a shrimp. He took it as proof that vertebrates could live at the greatest depth.",
  "verified","Piccard, National Geographic (Aug 1960).")
e("1960-01-23","23 January 1960, 13:06","day","walsh","Floor of the Challenger Deep","Six thousand three hundred fathoms",
  "Walsh called the depth up to the surface as six thousand three hundred fathoms, the gauge figure of 37,800 ft, and the reply came back that the message was understood, with surfacing expected at 5 p.m. Each voice message took some seven seconds to reach the ship. The landing raised a cloud that Walsh later likened to looking into a bowl of milk, and no photographs could be taken.",
  "verified","Piccard, National Geographic (Aug 1960); Project Nekton summaries (seven-second delay); IEEE Spectrum (2012).")
e("1960-01-23","23 January 1960, on the bottom","day","walsh","Floor of the Challenger Deep","The cracked window in the entrance tunnel",
  "With the rear light Walsh found the source of the bang: the Plexiglas window looking into the flooded entrance tunnel was cracked, probably by cold contraction rather than pressure. It was not part of the crew's pressure boundary, but if it failed it could trap them. They cut the planned thirty minutes on the bottom to about twenty.",
  "verified","Piccard, National Geographic; Walsh, Scientific American; NHHC H-Gram 041-6.")
e("1960-01-23","23 January 1960, 13:26–16:56","range","jpiccard","Trieste, ascending","Up through the dark to 16:56",
  "Releasing shot sent up a great cloud of sediment that they watched as they rose. The ascent quickened from about 1.5 to 5 ft a second; a warm layer near the top made the craft about a ton heavier. Trieste broke surface at 16:56, almost exactly on the forecast, but blowing the entrance tube took nearly fifteen minutes because they bled the air slowly to spare the cracked window.",
  "verified","Piccard, National Geographic (Aug 1960). Departure from the bottom inferred from ~20 minutes on the floor; Walsh recalled 13:30.")
e("1960-01-23","23 January 1960, late afternoon","day","navy","Over the Challenger Deep","Jets overhead and a salute on the deck",
  "Navy jets and a Guam air-rescue plane circled as Lewis and Wandank closed in; photographers in a rubber boat circled the craft and the two men saluted from the deck. A Navy photograph taken before the dive shows the sea they had boarded in, with waves of five to six feet and Lewis behind.",
  "verified","Piccard, National Geographic (Aug 1960); USN 710619 caption (NHHC).")
e("1960-02-04","4 February 1960","day","eisenhower","The President's office, White House","Four awards and one citation",
  "Eisenhower gave Piccard the Distinguished Public Service Award, Walsh the Legion of Merit, Rechnitzer the Distinguished Civilian Service Award, and Shumaker the Navy Commendation Ribbon. One citation credited all four for the dive of 23 January, giving the depth as the uncorrected 37,800 ft.",
  "verified","Citation accompanying awards for oceanographic research, 4 Feb 1960, Public Papers (American Presidency Project).",quote="the deepest spot on the ocean floor known to man")
e("1960-02-04","4 February 1960","day","walsh","White House","The only lieutenant with a Legion of Merit",
  "Walsh received the Legion of Merit from the President. The Navy later noted that he was then the only lieutenant in the service to wear one.",
  "verified","NHHC H-Gram 041-6; citation of 4 Feb 1960.")
e("1960-02-04","4 February 1960","day","shumaker","White House","A commendation for the alternate pilot",
  "Shumaker, who had not made the deep dive, was decorated alongside the three who planned and made it. On his later résumé he described 23 January as a team effort, putting the depth at 35,803 ft.",
  "verified","Citation of 4 Feb 1960; Shumaker Papers finding aid (résumé wording, undated).")
e("1960-02-15","Issue of 15 February 1960","day","walsh","San Diego / New York","Walsh's own story in Life",
  "Life magazine printed Walsh's account of the dive with a cover photograph by John Launois. It was the first version in the pilot's own words; he would retell it for six decades.",
  "approx","OB Rag / Point Loma-OB Monthly (2025), citing Life of 15 Feb 1960; the Life text itself not consulted.")
e("1960-04-13","13 April 1960","day","dietz","San Diego","A contract for 'Seven Miles Down'",
  "Dietz signed a publishing contract for the book he would write with Piccard. His papers also hold dictabelts of Piccard narrating 'The Big Dive' to 37,800 ft, recorded before the depth was corrected.",
  "verified","Dietz Papers, Box 22 F11 (contract, 13 Apr 1960); Box 24 F1 (dictabelts).")
e("1960-08","August 1960","month","jpiccard","National Geographic, Washington","'Man's Deepest Dive' gives the corrected depth",
  "Piccard's account in National Geographic gave the clock times of the dive and a corrected depth of 35,800 ft (10,912 m), about 2,000 ft less than the gauge had shown. He credited his father, the inventor, and counted the two January 1960 dives among Trieste's entries into new depths.",
  "verified","National Geographic 118 (Aug 1960), pp. 224–239 (MIT Museum record; Deepsea Challenge reprint).")
e("1961","1961","year","dietz","New York","'Seven Miles Down' published",
  "Piccard and Dietz published their book on the bathyscaphe from Castellammare to the Challenger Deep, built partly from the dictated recordings and dive transcripts Dietz had kept.",
  "verified","Dietz Papers finding aid; Britannica.")
e("1961-12","December 1961","month","shumaker","San Diego","Reviewing three years of Trieste operations",
  "A 'Review of Bathyscaph Trieste Operations' covering 1958 to 1961 was completed; Shumaker kept a copy with his Trieste dive summary. He left that year to return to submarine duty.",
  "approx","Shumaker Papers finding aid; Walsh, Scientific American (1961 return to submarines).")
e("1980","1980","year","navy","Washington Navy Yard","Trieste goes on display",
  "After the 1963 search for USS Thresher and her retirement, Trieste was placed on exhibit at the Navy Memorial Museum in Washington, where she remains. The Navy's ship history sums up the record descent as nine hours, top to bottom and back.",
  "verified","DANFS, Trieste I.")
e("2008-11-01","1 November 2008","day","jpiccard","La Tour-de-Peilz, Switzerland","Death of Jacques Piccard",
  "Jacques Piccard died at 86 on Lake Geneva. For more than half a century he and Walsh were the only people to have reached the floor of the Challenger Deep.",
  "verified","Britannica, Jacques Piccard.")
e("2012-03-26","26 March 2012","day","cameron","Challenger Deep","A second visit, alone",
  "James Cameron took the one-man Deepsea Challenger to the floor of the Challenger Deep, reaching 10,908 m (35,787 ft). He was the third person and the first solo diver to get there, fifty-two years after Trieste.",
  "verified","Loranger et al., Oceanography 2021 (table); Walsh, Scientific American (date); NHHC H-Gram 041-6 (35,787 ft).")
e("2012-06","2012","year","jamieson","Aberdeen / Walla Walla","'Dispelling the myth' of the flatfish",
  "In a paper whose title promises to dispel the myth, Jamieson and Yancey argued that the animal seen from Trieste in 1960 was not a flatfish. The Navy's own later history calls the sighting erroneous, while Walsh continued to describe a whitish flatfish about a foot long.",
  "approx","Jamieson and Yancey, Biological Bulletin 222 (2012): 171–175 (citation verified; argument summarised from the title and later Navy summary, abstract not read); NHHC H-Gram 041-6.")
e("2016-11-16","16 November 2016","day","navy","Washington","Walsh's oral history for the Navy",
  "The Naval History and Heritage Command recorded Walsh's recollections: the shudder at 32,400 ft, the cracked port, the gauge that read 37,800 ft and was later found miscalibrated, and the fish that scientists now doubt.",
  "verified","NHHC H-Gram 041-6 (cites the oral history of 16 Nov 2016).")
e("2020-01","January 2020","month","walsh","Washington","Sixty years on: a lucky day",
  "At the Navy's sixtieth-anniversary ceremony, Walsh, the last surviving crewman, credited ONR with rolling the dice on buying Trieste and recalled the chocolate he and Piccard took down as rations.",
  "verified","ONR news release, 60th anniversary (Jan 2020).",quote="was a lucky day")
e("2023-11-12","12 November 2023","day","walsh","Myrtle Point, Oregon","Death of Don Walsh",
  "Walsh died at 92 at home in Oregon. The Navy's notice recalled the decision to make the descent and the twenty minutes in a cloud of silt on the deepest floor.",
  "verified","Legacy.com obituary (date and place); US Navy press release, 16 Nov 2023; USNI News, 13 Nov 2023.",quote="made the very daring decision")

claims=[
 {"date_iso":"1953-09-30","date_display":"30 September 1953","eye":"jpiccard","claim":"Trieste reaches about 3,150 m (10,330 ft) off Ponza with both Piccards aboard (Britannica: 3,099 m; 10,168 ft)","form":"other","evidence":"The Conversation (2020); Britannica","confidence":"approx"},
 {"date_iso":"1957","date_display":"1957 (published 1959)","eye":"loranger","claim":"Soviet research ship Vityaz echo-sounds the Mariana Trench at 11,034 ± 50 m (36,201 ft); revised in 2005 to 10,983 ± 50 m","form":"report","evidence":"Hanson et al. 1959, as tabulated in Loranger et al., Oceanography 2021","confidence":"verified"},
 {"date_iso":"1958","date_display":"1958","eye":"navy","claim":"US Navy (ONR) buys Trieste for $250,000","form":"report","evidence":"NHHC H-Gram 041-6; NavSource","confidence":"verified"},
 {"date_iso":"1959-11-15","date_display":"15 November 1959","eye":"rechnitzer","claim":"Nero Deep floor at 5,530 m (18,150 ft) after recalibration, first given as 18,600 ft (5,670 m); sphere joint fails on ascent","form":"report","evidence":"Walsh, Scientific American; NH 96804 caption; Naval History (2020)","confidence":"verified"},
 {"date_iso":"1960-01-15","date_display":"January 1960 (7–15 Jan by different accounts)","eye":"walsh","claim":"About 7,000–7,300 m (23,000–24,000 ft) in the Nero Deep without landing","form":"memoir","evidence":"Walsh, Scientific American; Piccard, National Geographic","confidence":"approx"},
 {"date_iso":"1960-01-23","date_display":"23 January 1960, 08:23","eye":"jpiccard","claim":"Dive begins; thermoclines halt the descent at about 300, 335, 425 and 530 ft (91–162 m)","form":"memoir","evidence":"Piccard, National Geographic, Aug 1960","confidence":"verified"},
 {"date_iso":"1960-01-23","date_display":"23 January 1960","eye":"jpiccard","claim":"Crack and shock at about 32,500 ft (9,900 m); Walsh later gave 31,000 ft (9,450 m), the Navy 32,400 ft: the entrance-tunnel window cracks","form":"memoir","evidence":"Piccard, National Geographic; Walsh, Scientific American; NHHC H-Gram 041-6","confidence":"verified"},
 {"date_iso":"1960-01-23","date_display":"23 January 1960, 13:06","eye":"walsh","claim":"On the bottom: gauge reads 37,800 ft (11,521 m), reported as 6,300 fathoms; outside pressure about 103 MPa (about 15,000 psi)","form":"radio transcript","evidence":"Piccard, National Geographic; IEEE Spectrum 2012 (pressure); Navy citation of 4 Feb 1960","confidence":"verified"},
 {"date_iso":"1960-01-23","date_display":"23 January 1960","eye":"jpiccard","claim":"Descent about 4 h 43–48 min (08:23–13:06); about 20 min on the floor; ascent about 3 h 15–30 min; surfaced 16:56","form":"memoir","evidence":"Piccard, National Geographic; DANFS; NHHC H-Gram 041-6; Walsh, Scientific American","confidence":"verified"},
 {"date_iso":"1960-01-23","date_display":"23 January 1960","eye":"jpiccard","claim":"Sees a flat fish about 1 ft (30 cm) long, and a shrimp, on the floor","form":"memoir","evidence":"Piccard, National Geographic; Walsh, Scientific American","confidence":"verified"},
 {"date_iso":"1960-02-04","date_display":"4 February 1960","eye":"eisenhower","claim":"Presidential citation gives the depth as 37,800 ft (11,521 m), uncorrected","form":"report","evidence":"Citation of 4 Feb 1960, Public Papers","confidence":"verified"},
 {"date_iso":"1960-08","date_display":"August 1960","eye":"jpiccard","claim":"Corrected depth published as 35,800 ft (10,912 m); the figure now usually cited is 10,916 m (35,814 ft)","form":"memoir","evidence":"National Geographic, Aug 1960; Loranger et al. 2021 (citing Piccard and Dietz, and Walsh 2009)","confidence":"verified"},
 {"date_iso":"2012-03-26","date_display":"26 March 2012","eye":"cameron","claim":"Solo dive to 10,908 m (35,787 ft) in Deepsea Challenger","form":"report","evidence":"Loranger et al., Oceanography 2021; NHHC H-Gram 041-6","confidence":"verified"},
 {"date_iso":"2012-06","date_display":"2012","eye":"jamieson","claim":"The 1960 'flatfish', seen at about 10,900 m (35,800 ft), argued not to have been a flatfish","form":"report","evidence":"Biological Bulletin 222 (2012): 171–175; NHHC H-Gram 041-6","confidence":"approx"},
 {"date_iso":"2019-04-28","date_display":"28 April 2019","eye":"loranger","claim":"Limiting Factor (Victor Vescovo) measures 10,925 ± 4 m (35,843 ft)","form":"report","evidence":"Loranger et al., Oceanography 2021; NHHC H-Gram 041-6","confidence":"verified"},
 {"date_iso":"2021","date_display":"Recorded 17 Dec 2014; published 2021","eye":"loranger","claim":"Implosion-echo depth of the Challenger Deep: 10,983 ± 6 m (36,033 ft); Trieste's 1960 figure tabulated as 11,521 m revised to 10,916 m","form":"report","evidence":"Loranger, Barclay and Buckingham, Oceanography 34 (2), 2021","confidence":"verified"},
]

conv=[
 {"date":"1953-09-30","label":"First deep record off Ponza","eyes":["apiccard","jpiccard"],"note":"The inventor sees his float-and-sphere idea proved at sixty-nine; the son, who will pilot every later record, makes his first descent into depths no one has seen."},
 {"date":"1959-11-15","label":"The Nero Deep record and the failed joint","eyes":["rechnitzer","jpiccard","navy"],"note":"The scientist rides the record dive; Piccard loads the shot; the Navy's release, a fortnight later, prints the depth before it was recalibrated."},
 {"date":"1959-12","label":"Repairing the sphere at Guam","eyes":["crew","walsh"],"note":"The chief petty officer's bands and gasket compound hold the sphere together; the young pilot worries that reporting the damage will end the project."},
 {"date":"1960-01-23","label":"The descent","eyes":["jpiccard","walsh","crew","shumaker","rechnitzer"],"note":"Inside, Piccard times the thermoclines and Walsh watches the leaks; on the surface the mechanic and the alternate pilot speak down the underwater telephone, while later accounts argue over who held back the cancel order."},
 {"date":"1960-01-23","label":"On the floor at 13:06","eyes":["jpiccard","walsh","jamieson"],"note":"Piccard sees a flatfish and Walsh sees mostly milk-white silt; half a century later, two biologists argue the fish was something else."},
 {"date":"1960-02-04","label":"The White House awards","eyes":["eisenhower","walsh","shumaker","rechnitzer"],"note":"One citation for four men; it fixes the uncorrected 37,800 ft in the official record six months before Piccard prints 35,800."},
 {"date":"1960-08","label":"The depth corrected","eyes":["jpiccard","loranger"],"note":"Piccard publishes 35,800 ft; sixty years later a single table sets that figure among every sounding before and since."},
 {"date":"2012-03-26","label":"The second visit","eyes":["cameron","loranger","walsh"],"note":"Cameron reaches the floor alone; the acousticians tabulate his depth; Walsh, then 80, writes the date into his own retelling."},
]

ties=[
 {"a":"jpiccard","b":"apiccard","kind":"relative","note":"Father and son built Trieste together and dived her to 3,150 m in 1953; Jacques's 1960 account credits his father as the inventor."},
 {"a":"jpiccard","b":"walsh","kind":"met","note":"The Swiss pilot and the Navy lieutenant shared the sphere on the Nero Deep and Challenger Deep dives; their accounts differ by minutes and by a thousand feet on the bang."},
 {"a":"jpiccard","b":"dietz","kind":"read each other","note":"Co-authors of 'Seven Miles Down' (1961); Dietz recorded Piccard dictating the story of 'The Big Dive'."},
 {"a":"dietz","b":"rechnitzer","kind":"met","note":"With Piccard they planned the manned deep dive that became Project Nekton; Rechnitzer's 1957 report survives in Dietz's papers."},
 {"a":"rechnitzer","b":"jpiccard","kind":"met","note":"Crewmates on the record dive of 15 November 1959 to 18,150 ft."},
 {"a":"walsh","b":"shumaker","kind":"met","note":"Officer in charge and assistant officer in charge of Trieste; both on the surface ships during the January tow, Shumaker on the telephone while Walsh was below."},
 {"a":"crew","b":"jpiccard","kind":"mentioned","note":"Buono's doubts and his telephone call at 5,600 ft are known only from Piccard's 1960 account."},
 {"a":"crew","b":"walsh","kind":"mentioned","note":"Walsh credited Chief Petty Officer John Michel with the December 1959 repair that saved the project."},
 {"a":"eisenhower","b":"walsh","kind":"met","note":"The President presented Walsh's Legion of Merit in his office on 4 February 1960."},
 {"a":"jamieson","b":"jpiccard","kind":"opposite sides","note":"The 2012 paper argues against Piccard's identification of a flatfish on the floor of the Deep."},
 {"a":"loranger","b":"jpiccard","kind":"read each other","note":"The 2021 table gives Trieste's depth from Piccard and Dietz: 11,521 m revised to 10,916 m."},
 {"a":"cameron","b":"walsh","kind":"mentioned","note":"Walsh's 2014 retrospective dates Cameron's 2012 dive as the first return to the floor since his own."},
 {"a":"navy","b":"walsh","kind":"mentioned","note":"The Naval History and Heritage Command's histories quote Walsh's 2016 oral history for the crack, the gauge error and the fish."},
]

threads=[
 {"to":"challenger-1872","note":"The trench Trieste reached is named after HMS Challenger, whose 1875 sounding at Station 225 first found water over 8,000 m deep there; the name was fixed after HMS Challenger II's 1951 survey. Piccard and Walsh landed on its floor in January 1960."},
 {"to":"bathysphere-1934","note":"Beebe and Barton's tethered bathysphere reached 923 m in 1934; Auguste Piccard's bathyscaphe dropped the cable for a buoyant float and shot ballast, and Trieste's 1953 dive to about 3,150 m was more than three times as deep."},
 {"to":"v3:everest-1953","note":"Trieste was launched in August 1953, the summer after Hillary and Tenzing reached the summit of Everest on 29 May; Navy and encyclopedia retrospectives of the 1960 dive set the two together as the highest and deepest points, reached seven years apart."},
]

images=[
 {"url":"https://history.navy.mil/our-collections/photography/numerical-list-of-images/nara-series/usn/usn-71000/usn-710619-bathyscaphe-trieste--.html","title":"Trieste at sea just before the record dive","caption":"Navy photograph of Trieste at the dive site in January 1960, with USS Lewis behind; the caption notes waves of five to six feet when Walsh and Piccard boarded from a rubber raft.","date":"January 1960","credit":"US Navy; NHHC, USN 710619"},
 {"url":"https://www.history.navy.mil/content/history/museums/nmusn/explore/photography/underwater-search-and-recovery-equipment/bathyscaph-trieste/428-gx-kn-678.html","title":"Trieste lifted aboard SS Santa Maria for Guam","caption":"Trieste being lifted from a floating crane onto the freighter that carried her to Guam for Project Nekton.","date":"5 October 1959","credit":"US Navy photograph by Adcock; National Archives / National Museum of the US Navy, 428-GX-KN-678"},
 {"url":"https://www.history.navy.mil/our-collections/photography/numerical-list-of-images/nhhc-series/nh-series/NH-96000/NH-96799.html","title":"Trieste hoisted by a floating crane","caption":"Trieste lifted from the water by the Navy Electronics Laboratory near San Diego, being prepared for shipment to the Marianas.","date":"1959","credit":"US Naval History and Heritage Command, NH 96799"},
 {"url":"https://ibiblio.org/hyperwar/OnlineLibrary/photos/images/h96000/h96804c.htm","title":"Loading shot ballast before the 15 November 1959 dive","caption":"Jacques Piccard and Ernest Virgil load iron-shot ballast before the Nero Deep record dive; released by the Navy on 28 November 1959.","date":"November 1959","credit":"US Naval Historical Center, NH 96804 (online library copy)"},
 {"url":IBIB,"title":"Naval Historical Center photo page: Trieste 1959–60","caption":"A page of Navy photographs and the general-arrangement drawing (NH 96807) released for the 23 January 1960 dive, showing the float, the sphere and the entrance tunnel whose window cracked.","date":"1959–1960","credit":"US Naval Historical Center (online library, 1999)"},
 {"url":"https://mitmuseum.mit.edu/collections/object/HEE-SC-05177","title":"Walsh and Piccard on Trieste's deck after the dive","caption":"A reproduction, held in the Harold Edgerton collection, of a photograph of the two men on deck after surfacing, from Piccard's 'Man's Deepest Dive' in National Geographic, August 1960.","date":"1960","credit":"National Geographic Society; MIT Museum, HEE-SC-05177"},
]

further=[
 {"title":"NHHC H-Gram 041-6: Trieste and the First Dive to Deepest Part of the Oceans","url":HGRAM},
 {"title":"DANFS: Trieste I (Bathyscaphe)","url":DANFS},
 {"title":"National Museum of the US Navy: Project Nekton exhibit","url":NMUSN},
 {"title":"Don Walsh, 'Diving Deeper Than Any Human Ever Dove' (Scientific American)","url":SCIAM},
 {"title":"Jacques Piccard, 'Man's Deepest Dive' (National Geographic, Aug 1960), reprint","url":NG},
 {"title":"Citation accompanying awards for oceanographic research, 4 Feb 1960","url":CIT},
 {"title":"Robert S. Dietz Papers, Scripps Institution of Oceanography (finding aid)","url":DIETZ},
 {"title":"Loranger, Barclay and Buckingham, 'Implosion in the Challenger Deep' (Oceanography, 2021)","url":TOS},
]

intro=[
 "On the morning of 23 January 1960, some two hundred miles south-west of Guam, two men climbed down a flooded tunnel into a steel sphere hung beneath a fifty-foot float of gasoline. Jacques Piccard, a Swiss engineer whose father had invented the craft, and Lieutenant Don Walsh of the US Navy let Trieste sink for nearly five hours into the Challenger Deep, the lowest known point of the ocean floor. They stayed twenty minutes on the bottom, saw little through a cloud of silt, and came back up before dark.",
 "The craft had a long road there. Auguste Piccard, the stratosphere balloonist, had applied his balloon's principle to the sea: a float of light liquid for lift, iron shot for ballast, a crew sphere beneath. Trieste was built in Italy in 1952–53 and took father and son to about 3,150 metres off Ponza in September 1953. Money ran short, the French Navy's FNRS-3 took the record in 1954, and an Office of Naval Research geologist, Robert Dietz, brought Trieste to the Navy, which bought her in 1958 for $250,000. Project Nekton then went to Guam in late 1959 and dived by stages: 18,150 feet in November, a cracked sphere joint repaired with steel bands in December, about 23,000 feet in January, and finally the Deep.",
 "The voices here are not diaries. The fullest is Piccard's article in National Geographic (August 1960), timed to the minute. Walsh wrote for Life a few weeks after the dive and retold it for sixty years, so his versions are recollections and differ from Piccard's in small details. Around them stand the Navy's spare official record, the President's citation, and the papers of Dietz, of the project chief Andreas Rechnitzer and of the alternate pilot Larry Shumaker, which hold dive transcripts and dictated recordings. The men on the tug Wandank and the destroyer escort Lewis left no records found here; the voice of the Italian mechanic Giuseppe Buono, and the repair work of Chief Petty Officer John Michel, survive only through Piccard and Walsh.",
 "Two things recorded that day were later corrected. The depth gauge read 37,800 feet, the figure the President's citation gave in February; by August Piccard was printing a corrected 35,800 feet (10,912 m), and 10,916 m (35,814 ft) is the figure usually given now. The flat fish Piccard saw on the floor is now doubted: biologists have argued since 2012 that no fish could have been there, and the Navy's own history calls the sighting erroneous. The depth ledger sets these figures beside the Soviet Vityaz's 1957 sounding and the measurements that followed.",
 "No one went back for fifty-two years. James Cameron reached the floor alone on 26 March 2012; Walsh, the last survivor of the 1960 dive, died in November 2023. Both appear here only as dated facts at the end."
]

ch={"id":"trieste-1960","title":"Trieste in the Challenger Deep","short_title":"Trieste in the Challenger Deep",
 "subtitle":"The bathyscaphe from Castellammare to the floor of the Mariana Trench, 1953–1960, and the figures revised since",
 "span":"1948–2023 (dive 23 January 1960)","intro":intro,
 "calendar_note":"All dates are Gregorian. Clock times on 23 January 1960 are Guam local time (UTC+10) as Piccard gave them in his 1960 account; Walsh's later recollections round them (about 08:30 for the start, 13:30 for leaving the bottom). Because Guam lies west of the date line, news of the dive was dated 22 January in the continental United States. The duration of the descent is given as 4 h 47 or 4 h 48 min in Navy and later summaries, while Piccard's own times (08:23 to 13:06) make 4 h 43 min; the ascent is given as 3 h 15 min by the Navy and about three and a half hours by Walsh and by Piccard's clock. Depths are given as recorded, in feet or fathoms (1 fathom = 6 ft = 1.8288 m), with conversions in brackets.",
 "eyes":eyes,"entries":sorted(E,key=lambda x:x["date_iso"]),"claims":claims,"convergences":conv,"ties":ties,"threads_out":threads,"images":images,"further":further,
 "vantage_key":"0 = the two men inside Trieste; 1 = the builders, project staff and crew around the craft; 2 = the Navy and its scientists ashore; 3 = Washington; 4 = later scientists and divers re-examining the dive."}
json.dump(ch,open(OUT,"w"),ensure_ascii=False,indent=1)
print(len(eyes),len(E),len(claims),len(conv),len(ties))
ids={x["id"] for x in eyes}
for x in E: assert x["eye"] in ids,x
for x in claims: assert x["eye"] in ids
for c in conv:
  for i in c["eyes"]: assert i in ids
for t in ties: assert t["a"] in ids and t["b"] in ids
for x in E:
  if x["quote"]: print(len(x["quote"].split()),x["quote"])
for x in eyes: assert len(x["short"])<=16,x["short"]
