import json
OUT='/tmp/claude-0/-home-claude/fa284f55-6839-573e-8ba4-d29a7355a349/scratchpad/vol17/ch-vostok-1961.json'
RSW='https://russianspaceweb.com/vostok1.html'
RSW_O='https://russianspaceweb.com/vostok1_orbit.html'
RSW_L='https://russianspaceweb.com/vostok1_landing.html'
RSW_P='https://russianspaceweb.com/vostok1_preflight.html'
RSW_LA='https://RussianSpaceWeb.com/vostok1_launch.html'
WC_REP='https://digitalarchive.wilsoncenter.org/document/260544'
WC_BLOG='https://wilsoncenter.org/blog-post/declassified-sources-gagarin'
WC_EXAM='https://digitalarchive.wilsoncenter.org/document/report-results-examinations-held-cosmonaut-students-air-forces-cosmonaut-training-center'
OKB='https://digitalarchive.umd.edu/node/104537'
DJ='https://thediaryjunction.blogspot.com/2018/10/the-name-of-gagarin.html'
RG='https://rg.ru/2021/04/10/chto-bylo-za-dva-dnia-do-starta-iuriia-gagarina-ponedelnik-10-aprelia-1961-goda.html'
HW='https://handwiki.org/wiki/Astronomy:Vostok_1'
NOV='https://novayagazeta.ru/amp/articles/2021/04/11/podlinnaia-istoriia-poleta-gagarina'
TASS='https://orbitalfocus.uk/Diaries/Vostok/VostokTASS.php'
JFK_NC='https://jfklibrary.org/archives/other-resources/john-f-kennedy-press-conferences/news-conference-9'
JFK_ST='https://presidency.ucsb.edu/documents/statement-the-president-the-orbiting-soviet-astronaut'
JFK_MSG='https://www.presidency.ucsb.edu/documents/message-chairman-khrushchev-concerning-the-flight-the-soviet-astronaut'
MEMO='https://www.american-spacecraft.org/documents/sp-4503/document-1.html'
LBJ='https://www.american-spacecraft.org/documents/sp-4503/document-2.html'
SP4201='https://www.american-spacecraft.org/documents/sp-4201/chapter-11.html'
NASA_SH='https://www.nasa.gov/history/may-5-1961-alan-shepard-becomes-the-first-american-in-space/'
FAI='https://fai.org/node/116148'
NASM='https://airandspace.si.edu/stories/editorial/why-yuri-gagarin-remains-first-man-space-even-though-he-did-not-land-inside-his'
AIP='https://www.aip.org/inside-science/yuri-gagarins-space-shot-heard-round-the-world'
VM='https://soviethistory.msu.edu/1961/first-cosmonaut/first-cosmonauts-texts/capital-meets-its-hero/'
JAL='https://jalopnik.com/the-amazing-story-of-what-happened-when-the-first-perso-1846669291'
RSW2='https://russianspaceweb.com/vostok2.html'

eyes=[
 dict(id='gagarin',short='Gagarin',name='Yuri Alekseyevich Gagarin',life='1934–1968',
  role='Soviet Air Force senior lieutenant, aged 27; ranked first of the cosmonaut trainees in January 1961; promoted to major during the flight',
  side='Soviet Union',where='Vostok 1 in orbit; then the landing field near Smelovka, Engels, Kuibyshev and Moscow',
  lat=51.2706,lon=45.9972,
  waypoints=[{'lat':45.92,'lon':63.342,'label':'Tyuratam (Baikonur), Site 1, 12 Apr'},{'lat':51.2706,'lon':45.9972,'label':'Near Smelovka, landing 10:53'},{'lat':51.48,'lon':46.21,'label':'Engels airfield'},{'lat':53.2,'lon':50.15,'label':'Kuibyshev, report 13 Apr'},{'lat':55.596,'lon':37.267,'label':'Vnukovo airport, 14 Apr'},{'lat':55.754,'lon':37.62,'label':'Red Square, 14 Apr'}],
  vantage=0,vantage_label='the man in the capsule',form='radio transcript; oral report to the State Commission (13 April 1961); a letter to his family',language='Russian',
  authenticity='His air-to-ground exchanges survive as Soviet transcripts and are reconstructed in detail by Anatoly Zak (RussianSpaceWeb). His top-secret oral report to the State Commission of 13 April 1961 (Presidential Archive, APRF f. 3, op. 47, d. 278) was released after the Soviet collapse; an annotated English translation by Gary Goldberg and Angela Greenfield (ed. Asif Siddiqi) was published by the Wilson Center in April 2021. His letter to his family of 10 April 1961 was published only in 1991. Soviet-era public accounts in his name concealed the separate parachute landing. All entries are digests.',
  bio='A foundry apprentice turned fighter pilot from Smolensk region, Gagarin was ranked first by the examining commission in January 1961 and named pilot on 8 April. His own report is the only firsthand account of the 108-minute flight as officially timed, from the soft lift-off to the spinning descent module and the walk across a ploughed field. It is also a record of what was kept secret: the separate landing he was later obliged not to mention.',
  sources=[{'title':'Top Secret Report of Major Yuri Gagarin, 13 April 1961 (Wilson Center Digital Archive)','url':WC_REP},{'title':'Vostok 1 in orbit (RussianSpaceWeb, Anatoly Zak)','url':RSW_O},{'title':'Vostok 1 landing (RussianSpaceWeb)','url':RSW_L}]),
 dict(id='kamanin',short='Kamanin',name='Nikolai Petrovich Kamanin',life='1908–1982',
  role='Lieutenant-General, Soviet Air Force; head of cosmonaut selection and training, aged 52',
  side='Soviet Union',where='Moscow; the Tyuratam range in April 1961; Kuibyshev on the evening of 12 April',
  lat=45.92,lon=63.342,waypoints=[{'lat':55.75,'lon':37.62,'label':'Moscow, January exams'},{'lat':45.92,'lon':63.342,'label':'Tyuratam, 5–12 Apr'},{'lat':53.2,'lon':50.15,'label':'Kuibyshev, 12 Apr evening'}],
  vantage=1,vantage_label='the man who chose the pilot',form='diary (kept secretly; published 1995–2001); examination report he chaired',language='Russian',
  authenticity='Kamanin kept his diary privately from 1960 to 1971; it was published in Russia as Skrytyi kosmos (Hidden Space), four volumes, 1995–2001. Entries here are digests from Russian press extracts (Rossiiskaya Gazeta, 2021) and English summaries; no English translation of the 1961 volume was consulted directly. The January 1961 examination report he chaired is an official document now in the Wilson Center collection.',
  bio='An Arctic rescue hero of 1934 and one of the first Heroes of the Soviet Union, Kamanin ran the cosmonaut group and proposed Gagarin as pilot. His diary shows the choice as close and anxious rather than inevitable, and records the commission, the launch and the first night from the inside.',
  sources=[{'title':'What happened two days before Gagarin\'s launch: Monday 10 April 1961 (Rossiiskaya Gazeta, Kamanin diary extracts, Russian)','url':RG},{'title':'The Diary Junction: The name of Gagarin (Kamanin, 12 April 1961)','url':DJ},{'title':'Report on the Results of the Examinations, January 1961 (Wilson Center)','url':WC_EXAM}]),
 dict(id='korolev',short='Korolev',name='Sergei Pavlovich Korolev',life='1907–1966',
  role='Chief Designer of OKB-1, maker of the R-7 and Vostok; aged 54; his name was a state secret',
  side='Soviet Union',where='Tyuratam: the pad and the launch bunker; the landing area on 13 April; OKB-1 at Podlipki',
  lat=45.92,lon=63.342,waypoints=[{'lat':45.92,'lon':63.342,'label':'Tyuratam, launch bunker'},{'lat':51.2706,'lon':45.9972,'label':'Landing site, 13 Apr'},{'lat':55.92,'lon':37.83,'label':'OKB-1, Podlipki, 3 May report'}],
  vantage=0,vantage_label='chief designer at the microphone',form='radio transcript; remarks recorded by others; signed technical report (3 May 1961)',language='Russian',
  authenticity='Korolev kept no published diary of these days. His words come from the launch radio record, minutes and recollections of the 10 April meetings, and the OKB-1 preliminary report of 3 May 1961, signed by him with K. D. Bushuyev and M. K. Tikhonravov (RKK Energiya archive; English translation by the Wilson Center). Digests only.',
  bio='Korolev had launched Sputnik from the same pad in 1957. On 12 April he was the voice in Gagarin\'s headset through the countdown. His bureau\'s report three weeks later is the plainest account of what went wrong: an orbit almost 100 km higher than planned, a braking engine that shut down on its timer, a capsule that would not let go.',
  sources=[{'title':'Vostok 1 launch (RussianSpaceWeb)','url':RSW_LA},{'title':'Preliminary report on the results of the launch of the third Vostok-3A, 3 May 1961 (Wilson Center, mirrored)','url':OKB}]),
 dict(id='titov',short='Titov',name='Gherman Stepanovich Titov',life='1935–2000',
  role='Senior lieutenant, aged 25; ranked second in January 1961; Gagarin\'s backup; pilot of Vostok 2 in August 1961',
  side='Soviet Union',where='Tyuratam on 12 April; in orbit on 6–7 August 1961; landed near Krasny Kut, Saratov region',
  lat=45.92,lon=63.342,waypoints=[{'lat':45.92,'lon':63.342,'label':'Tyuratam, backup, 12 Apr'},{'lat':50.95,'lon':46.97,'label':'Krasny Kut, Vostok 2 landing, 7 Aug'}],
  vantage=1,vantage_label='the backup in the second suit',form='recorded by others (Kamanin\'s diary; Gagarin\'s report); his own flight record of August 1961',language='Russian',
  authenticity='No contemporary diary of Titov\'s for April 1961 was found. His day as backup is seen through Kamanin\'s diary and Gagarin\'s report; his own flight is documented by the Vostok 2 mission record. His later memoirs are not used here.',
  bio='Titov suited up alongside Gagarin on 12 April and stood ready to take his place. Four months later he flew a full day in orbit, and he too came down by ejection seat, which helped bring the question of how Vostok pilots landed into the open.',
  sources=[{'title':'Vostok 2 (RussianSpaceWeb)','url':RSW2},{'title':'Vostok 1 launch (RussianSpaceWeb)','url':RSW_LA}]),
 dict(id='takhtarova',short='Takhtarova',name='Anikhayat (Anna) Takhtarova and her granddaughter Rumiya (Rita) Nurskanova, later Kudasheva',life='fl. 1961',
  role='A farm woman and a young girl planting potatoes in a field near Smelovka',
  side='Soviet collective-farm village, Ternovsky district near Engels',where='The ploughed field where Gagarin came down',
  lat=51.2706,lon=45.9972,vantage=1,vantage_label='first people he met on the ground',form='later recollections (interviews given many years afterward)',language='Russian',
  authenticity='Their accounts survive only as recollections given decades later to the Russian press and retold in English reports. Spellings vary: RussianSpaceWeb gives Anna Takhtarova and Rumiya (Rita) Nurskanova; other reports give the grandmother\'s name as Anikhayat and the granddaughter\'s married name, Kudasheva. Gagarin\'s own report of 13 April confirms that a woman and a girl were the first to approach him.',
  bio='The first witnesses of the first human return from orbit were not officials but a grandmother and a child at spring planting. Their memory of an orange figure on a parachute is the nearest thing to an independent ground-level view of the landing.',
  sources=[{'title':'Vostok 1 landing (RussianSpaceWeb)','url':RSW_L},{'title':'The amazing story of what happened when the first person returned from space (Jalopnik, citing MetroNews)','url':JAL}]),
 dict(id='tass',short='TASS / Levitan',name='TASS (Telegraph Agency of the Soviet Union), read on Moscow radio by Yuri Levitan',life='TASS 1925–1992',
  role='State news agency; Levitan was the voice of the major wartime and state announcements',side='Soviet Union; official announcement',
  where='Moscow',lat=55.757,lon=37.6,vantage=3,vantage_label='the official announcement',form='dated news announcements (TASS communiqués, 12 April 1961)',language='Russian',
  authenticity='The TASS communiqués of 12 April 1961 are contemporary public texts; the Russian original and an English version are reproduced by Orbital Focus (courtesy of Roscosmos). The preliminary orbital figures they gave differ from the later engineering figures. Digests only.',
  bio='The first announcement went out at 10:02 Moscow time, while Gagarin was still in orbit, after the leadership had agreed in advance to announce even a failure to reach orbit. It named the pilot and his rank and gave preliminary orbit figures, but said nothing of the method of landing.',
  sources=[{'title':'Vostok 1: TASS announcements, 12 April 1961 (Orbital Focus)','url':TASS},{'title':'Vostok 1 in orbit (RussianSpaceWeb)','url':RSW_O}]),
 dict(id='state',short='Soviet leaders',name='Soviet state papers: the Ustinov commission, the CPSU Central Committee Presidium and the Council of Ministers',life='1960–1961 (documents)',
  role='Decrees, reports and minutes that authorised, timed and publicised the flight',side='Soviet Union; Party and government',
  where='Moscow, the Kremlin',lat=55.752,lon=37.617,vantage=3,vantage_label='the decision-makers in Moscow',form='official documents (decrees, reports, minutes)',language='Russian',
  authenticity='Top-secret documents from the Presidential Archive and other Russian archives, released after 1991 and published in English translation in the Wilson Center collection \'Yuri Gagarin: The First Human Space Flight\' (2021). Digests from the collection\'s catalogue descriptions.',
  bio='The papers show the flight as a state programme with deadlines that slipped (a December 1960 target), a final readiness report that weighed what to say if the man did not reach orbit, and, two weeks after the flight, a decree on how to celebrate it.',
  sources=[{'title':'Declassified Sources on Gagarin (Wilson Center blog, list of 20 documents)','url':WC_BLOG}]),
 dict(id='vecherka',short='Vech. Moskva',name='Vecherniaia Moskva (Evening Moscow)',life='newspaper, 1923–',
  role='Moscow\'s evening daily',side='Soviet Union; Moscow press',where='Red Square, Moscow',lat=55.754,lon=37.62,
  vantage=2,vantage_label='the city\'s welcome',form='newspaper report (14 April 1961)',language='Russian',
  authenticity='Front-page report of 14 April 1961, translated by James von Geldern for the Seventeen Moments in Soviet History project (Michigan State University). Digest only.',
  bio='The evening paper recorded the rally almost by the minute: the decorations on GUM and the Historical Museum, a model rocket in the square, the leaders on the Mausoleum and the march-past that followed.',
  sources=[{'title':'The Capital Meets Its Hero (Vecherniaia Moskva, 14 April 1961; Seventeen Moments in Soviet History)','url':VM}]),
 dict(id='kennedy',short='Kennedy',name='John Fitzgerald Kennedy',life='1917–1963',
  role='President of the United States, twelve weeks in office',side='United States',where='The White House and the State Department auditorium, Washington',
  lat=38.8977,lon=-77.0365,vantage=4,vantage_label='the rival president',form='public statements, a telegram, a news conference transcript and a memorandum (US government records)',language='English',
  authenticity='US government records: the White House statement and the message to Khrushchev of 12 April 1961 (Public Papers of the Presidents, via the American Presidency Project and the JFK Library), the transcript of the news conference of 12 April 1961 (JFK Library), and the memorandum to the Vice President of 20 April 1961 (Presidential Files, JFK Library). Short quotations are permitted.',
  bio='Kennedy learned of the flight overnight and spent the day congratulating and explaining. Within eight days, and in the shadow of the Bay of Pigs, he was asking his Vice President in writing whether there was any space race the United States could win.',
  sources=[{'title':'Statement by the President on the orbiting Soviet astronaut, 12 April 1961 (American Presidency Project)','url':JFK_ST},{'title':'News Conference 9, 12 April 1961 (JFK Library)','url':JFK_NC},{'title':'Memorandum for Vice President, 20 April 1961','url':MEMO}]),
 dict(id='johnson',short='Johnson',name='Lyndon Baines Johnson',life='1908–1973',
  role='Vice President of the United States; chairman of the National Aeronautics and Space Council',side='United States',where='Washington',
  lat=38.8899,lon=-77.009,vantage=4,vantage_label='the answer to the President\'s question',form='memorandum (28 April 1961; US government record)',language='English',
  authenticity='Memorandum to the President of 28 April 1961, drafted by Edward C. Welsh, executive secretary of the Space Council, and signed by Johnson; reproduced in NASA\'s documentary history. Short quotations are permitted.',
  bio='Johnson\'s reply turned Kennedy\'s questions into a recommendation: the United States could not beat the Soviets to the next orbital stunt, but a crewed Moon landing was a contest it might win.',
  sources=[{'title':'Johnson to Kennedy, Evaluation of Space Program, 28 April 1961','url':LBJ}]),
 dict(id='shepard',short='Shepard',name='Alan Bartlett Shepard Jr.',life='1923–1998',
  role='US Navy commander and Mercury astronaut, aged 37; pilot of Freedom 7',side='United States',where='Cape Canaveral; the Freedom 7 capsule; USS Lake Champlain',
  lat=28.465,lon=-80.567,waypoints=[{'lat':28.465,'lon':-80.567,'label':'Cape Canaveral LC-5, 5 May'},{'lat':27.23,'lon':-75.88,'label':'Splashdown near USS Lake Champlain'}],
  vantage=1,vantage_label='the American who came second',form='air-to-ground transcript (NASA; US government record)',language='English',
  authenticity='The Freedom 7 air-to-ground exchanges are NASA records, quoted in NASA\'s official Mercury history This New Ocean (SP-4201, 1966). His later memoir is not used.',
  bio='Shepard had been in line to fly before Gagarin until a Redstone booster problem added an uncrewed test in March 1961. His 15-minute suborbital flight on 5 May, broadcast live, was the American answer to the Soviet orbit and the opposite of its secrecy.',
  sources=[{'title':'This New Ocean, ch. 11: Suborbital Flights into Space (NASA SP-4201)','url':SP4201},{'title':'May 5, 1961: Alan Shepard becomes the first American in space (NASA)','url':NASA_SH}]),
 dict(id='nasa',short='NASA',name='NASA (Space Task Group and the NASA History Office)',life='agency founded 1958',
  role='The US civil space agency running Project Mercury; later its own historians',side='United States',where='Langley, Virginia, and Cape Canaveral, Florida',
  lat=37.09,lon=-76.38,vantage=4,vantage_label='the rival programme',form='mission records and official histories (US government publications)',language='English',
  authenticity='NASA\'s official history of Project Mercury, This New Ocean (SP-4201, 1966), and NASA history office articles. US government publications; short quotations are permitted.',
  bio='NASA was preparing its first crewed flight in the open while the Soviet programme worked in secret. Its own historians, writing five years later, recorded how Gagarin\'s orbit both stung and reassured: if a man could survive an orbit, the medical doubts about Mercury were answered.',
  sources=[{'title':'This New Ocean, ch. 11 (NASA SP-4201)','url':SP4201},{'title':'NASA: Alan Shepard becomes the first American in space','url':NASA_SH}]),
 dict(id='fai',short='FAI',name='Fédération Aéronautique Internationale (FAI)',life='founded 1905',
  role='The international body that certifies aviation and space records',side='International (Paris); the Soviet claim came through the Central Aero Club of the USSR',where='Paris',
  lat=48.8566,lon=2.3522,vantage=4,vantage_label='the record-keepers',form='record dossier and later FAI history pages',language='Russian and English (dossier); English and French',
  authenticity='The FAI\'s own history page describes the Soviet record dossier of 26 May 1961: two copies, Russian and English, each of a title page and 16 numbered leaves including Gagarin\'s signed flight report. The Smithsonian\'s National Air and Space Museum (Cathleen Lewis, 2010) describes the later re-examination of the rule that a pilot land inside the craft.',
  bio='Record rules written for aeroplanes asked that a pilot land in his machine. The Soviet dossier did not say that Gagarin had left his capsule at about 7 km and come down on his own parachute; when the practice came out, the FAI decided that launch, orbit and safe return were what counted.',
  sources=[{'title':'History of Manned Spaceflight: the pioneers (FAI)','url':FAI},{'title':'Why Yuri Gagarin remains the first man in space (NASM, 2010)','url':NASM}]),
]

def E(d,disp,prec,eye,place,head,dig,quote,conf,note):
    return dict(date_iso=d,date_display=disp,precision=prec,eye=eye,place=place,headline=head,digest=dig,quote=quote,confidence=conf,source_note=note)

entries=[
E('1960-08-03','3 August 1960','day','state','Moscow','A decree orders full preparation for a piloted flight',
  'A Council of Ministers decree, signed by Khrushchev, approved full preparations for a crewed spaceflight. It followed a June proposal from Dmitri Ustinov and others for a Cosmonaut Training Center and rules for the new profession.','', 'verified','Decree of 3 August 1960, Wilson Center collection item 260534, as catalogued in the Wilson Center blog list.'),
E('1960-09-10','10 September 1960','day','state','Moscow','First formal request: a man in orbit by December',
  'Ustinov and his colleagues sent the Central Committee the first formal proposal for a crewed mission and set December 1960 as the target. The date would slip by four months.','', 'verified','Proposal of 10 September 1960, Wilson Center item 260535 (catalogue description).'),
E('1960-09-27','27 September 1960','day','state','Moscow','Secret references on the six front-runners',
  'Top-secret service and character references were drawn up for the six trainees of the core group: Bykovsky, Kartashov, Nikolayev, Popovich, Gagarin and Titov. They assessed political reliability as well as flying.','', 'verified','Wilson Center item 260536 (catalogue description).'),
E('1960-10-11','11 October 1960','day','state','Moscow','The Party approves a December flight',
  'A joint decree of the Central Committee and the Council of Ministers approved a piloted Vostok-3A mission for December 1960. A launch-pad disaster with the R-16 missile later that month, and prototype failures, pushed the schedule back.','', 'verified','Wilson Center item 260537; R-16 delay per item 260538 (catalogue descriptions).'),
E('1961-01-18','17–18 January 1961 (report dated 25 January)','range','kamanin','Zhukovsky and the Cosmonaut Training Center, Moscow region','Kamanin\'s commission ranks Gagarin first, Titov second',
  'After a practical test on a Vostok trainer at Zhukovsky on 17 January and theory examinations the next day, the commission Kamanin chaired rated both Gagarin and Titov excellent. Its report set a tentative flight order: Gagarin, Titov, Nelyubov, Nikolayev, Bykovsky, Popovich.','', 'verified','Report on the Results of the Examinations, January 1961, chaired by N. P. Kamanin (Wilson Center).'),
E('1961-01-31','31 January 1961','day','nasa','Cape Canaveral','A chimpanzee flies the American route first',
  'NASA flew the chimpanzee Ham on a Mercury-Redstone suborbital flight of the same profile planned for the first astronaut. He was recovered alive, but the Redstone had performed imperfectly.','', 'verified','NASA, \'May 5, 1961: Alan Shepard becomes the first American in space\'.'),
E('1961-03-24','24 March 1961','day','nasa','Cape Canaveral','An extra uncrewed Redstone test clears Shepard\'s flight',
  'Because of a Redstone electrical relay problem, NASA flew one more uncrewed booster test instead of a piloted flight. It succeeded and cleared the way for Shepard, but the crewed launch now lay weeks ahead.','', 'verified','NASA, \'May 5, 1961: Alan Shepard becomes the first American in space\'.'),
E('1961-03-30','30 March 1961','day','state','Moscow','Readiness report: announce even if he fails to reach orbit',
  'Ustinov and the other programme chiefs reported to the Central Committee that a piloted ship was ready and asked permission to launch. They recommended announcing the flight even if the cosmonaut did not reach orbit.','', 'verified','Wilson Center item 260541 (catalogue description).'),
E('1961-04-03','3 April 1961','day','state','Moscow, the Kremlin','The Presidium approves the launch',
  'The Presidium of the Central Committee approved the launch of the \'satellite-ship\' (minutes no. 322). The pilot was not yet chosen.','', 'verified','Wilson Center item 260542 (catalogue description).'),
E('1961-04-05','5 April 1961','day','kamanin','Tyuratam range','Kamanin still torn between Gagarin and Titov',
  'With the six finalists back at the range, Kamanin wrote that he was still undecided. The only thing holding him back from choosing Titov, he noted, was the need to keep the stronger pilot for the longer, day-long second flight.','', 'approx','Kamanin diary, 5 April 1961, as summarised in English reference accounts of Vostok 1 (HandWiki mirror of the Vostok 1 article); not checked against the Russian edition.'),
E('1961-04-08','8 April 1961','day','kamanin','Tyuratam range','The State Commission names Gagarin, Titov as backup',
  'At the State Commission meeting Kamanin proposed Gagarin as pilot and Titov as backup, and the commission approved it. Two days earlier the craft with its pilot had weighed in at about 4,725 kg, close to the limit.','', 'verified','RussianSpaceWeb, \'Vostok 1 preflight\'.'),
E('1961-04-10','Monday 10 April 1961','day','kamanin','Tyuratam range, by the Syr Darya','Badminton, a riverside talk, and a filmed commission',
  'Kamanin recorded telling the two men the day before that Gagarin would fly: Gagarin glad, Titov somewhat disappointed. In the morning he and Gagarin beat Titov and Nelyubov at badminton 16:5. That evening he formally presented the cosmonauts to a commission session of more than 70 people, filmed and taped; it confirmed Gagarin unanimously and set the launch for 12 April.','', 'verified','Kamanin diary, entry of 10 April 1961, extracts in Rossiiskaya Gazeta, 10 April 2021 (Russian).'),
E('1961-04-10','10 April 1961','day','korolev','Tyuratam range, a gazebo by the river','Korolev: each of the six is ready',
  'At a semi-informal morning meeting by the river with Rudnev, Moskalenko and the six cosmonauts, Korolev gave an optimistic overview. He said that each of the six present was ready to make the first flight, that Gagarin would go first, and that others would follow later in the year.','', 'verified','RussianSpaceWeb, \'Vostok 1 preflight\'; Rossiiskaya Gazeta, 10 April 2021.'),
E('1961-04-10','10 April 1961','day','gagarin','Tyuratam range','A letter home in case he does not return',
  'Gagarin wrote a letter to his wife and family, to be given to them if he died. It became known as his \'testament\' and was published only in 1991.','', 'approx','Novaya Gazeta, 11 April 2021, \'The genuine history of Gagarin\'s flight\' (Russian).'),
E('1961-04-11','11 April 1961','day','korolev','Tyuratam, Launch Pad No. 1','Rocket on the pad; the pilot shown his ship',
  'At 05:00 Moscow time the 8K72 rocket left the assembly building for the pad. Around 13:00 Korolev and Mstislav Keldysh took Gagarin to the pad; that evening engineers briefed Gagarin and Titov and medical staff attached their sensors.','', 'verified','RussianSpaceWeb, \'Vostok 1 preflight\'.'),
E('1961-04-12','Wednesday 12 April 1961, 05:30 Moscow time (02:30 UTC)','day','titov','Tyuratam, Site 2','The backup suits up too',
  'Titov was woken with Gagarin at 05:30, ate the same tube breakfast and went through the same medical checks. He was dressed first, then Gagarin, and rode with him on the bus to the pad, ready to take his seat to the last minute. Gagarin\'s report calls him \'my deputy\'.','', 'verified','RussianSpaceWeb, \'Vostok 1 launch\'; Gagarin\'s report of 13 April 1961 (Wilson Center).'),
E('1961-04-12','12 April 1961, morning','day','kamanin','Tyuratam range','Kamanin signs the flight orders and watches the launch',
  'Kamanin recorded a short 06:00 commission meeting at which every report said the ship was ready, his signature on the flight mission, and the suiting-up on schedule. Marshal Moskalenko arrived around 08:20. He noted a brief loss of contact when the link passed to the Kolpashevo station, then the restored voice; in the afternoon he flew to Kuibyshev to meet Gagarin, and the day ended with toasts at a regional Party dacha.','', 'approx','Kamanin diary, 12 April 1961, as summarised by The Diary Junction (2018) from the Militera online text.'),
E('1961-04-12','12 April 1961, about 09:00 Moscow time (06:00 UTC)','day','korolev','Launch bunker, Tyuratam Site 1','A reclosed hatch and a countdown from the bunker',
  'A contact light failed after the hatch was closed, so it was opened and closed again; Korolev reassured Gagarin that it was a small matter. From the bunker he called the stages of ignition and wished the pilot a good flight. He had not slept the night before.','', 'verified','Gagarin\'s report of 13 April 1961 (Wilson Center); RussianSpaceWeb, \'Vostok 1 launch\'.'),
E('1961-04-12','12 April 1961, 09:06:59.7 Moscow time (06:06:59.7 UTC)','day','gagarin','Vostok 1, lifting off from Tyuratam','Lift-off: a soft start and a famous word',
  'Gagarin answered the ignition call with \'Poyekhali!\' (\'Let\'s go!\'). He later reported a soft lift-off, noise like an aircraft, loads of about 5 g and a jolt as the nose fairing fell away about 150 seconds in, after which he saw the ground through his porthole and called it beautiful.','Poyekhali!','verified','Radio record and timings per RussianSpaceWeb and the OKB-1 report of 3 May 1961; sensations per Gagarin\'s report of 13 April 1961.'),
E('1961-04-12','12 April 1961, 09:25–09:29 Moscow time (06:25–06:29 UTC)','day','gagarin','In orbit over Kamchatka','He asks for his orbit and gets no numbers',
  'Over the Far East station at Elizovo, call-sign Zarya 3, Gagarin (\'Kedr\') asked repeatedly for his orbital data. The ground replied that no instructions had come from Korolev and gave only general reassurances, though he said he felt fine. Nobody told him that his orbit was almost 100 km higher than planned.','', 'verified','RussianSpaceWeb, \'Vostok 1 in orbit\' and \'Vostok 1 launch\'.'),
E('1961-04-12','12 April 1961, 10:02 Moscow time (07:02 UTC)','day','tass','Moscow radio','Levitan announces a man in orbit',
  'Yuri Levitan read the TASS communiqué while Gagarin was still in orbit: a Soviet ship carrying Major Yuri Alekseyevich Gagarin had been placed in orbit. It gave preliminary figures of 175 km perigee, 302 km apogee, 65°4′ inclination and an 89.1-minute period, and a mass of 4,725 kg. Later bulletins said he felt well over South America and over Africa, and that braking had begun for landing in the Soviet Union.','', 'verified','TASS communiqués of 12 April 1961 (Orbital Focus); announcement time per RussianSpaceWeb, \'Vostok 1 in orbit\'.'),
E('1961-04-12','12 April 1961, 10:25:48 Moscow time (07:25:48 UTC)','day','gagarin','Over the Atlantic off West Africa','Braking burn, then a spin and a capsule that will not let go',
  'The braking engine fired for 40 seconds. Then the ship began to turn at about 30 degrees a second, and the instrument module failed to separate in the expected 10 to 12 seconds. Judging that it was not an emergency, he signalled \'VN\', all normal, and noted separation at 10:35, about ten minutes late.','', 'verified','Gagarin\'s report of 13 April 1961 (Wilson Center); RussianSpaceWeb gives separation as about 10:36.'),
E('1961-04-12','12 April 1961, about 10:36–10:53 Moscow time (07:36–07:53 UTC)','day','gagarin','Descending over the Volga, Saratov region','Fire round the shutter, greying vision, a seat ejected at 7 km',
  'He saw crimson light round the porthole shutter, smelled burning and heard crackling. At peak load, over 10 g by his estimate, the instruments blurred and his sight greyed for two or three seconds. At about 7,000 m the hatch blew and he ejected; he came down on two parachutes, freeing a stuck breathing valve with a mirror, and landed facing the wind in soft ploughed ground at 10:53, about 1.5 km from the capsule, which had touched down at 10:48.','', 'verified','Gagarin\'s report of 13 April 1961 (Wilson Center); landing times per the OKB-1 report of 3 May 1961.'),
E('1961-04-12','12 April 1961, about 11:00 Moscow time (08:00 UTC)','day','takhtarova','A field near Smelovka, Ternovsky district, south-west of Engels','An orange figure walks out of the sky',
  'The girl remembered seeing first two red balls, then a large orange object on a parachute with lines trailing. Her grandmother walked toward the stranger in the orange suit and helmet, helped him with the helmet and, by one account, gave him milk; he told them he was a Soviet man who had come down from space. Farm workers with hoes and pitchforks gathered; he was smiling, and later a helicopter took him away.','', 'approx','Later recollections reported in the Russian press (MetroNews) and retold by Jalopnik (2021); the meeting itself is confirmed by Gagarin\'s report of 13 April 1961.'),
E('1961-04-12','12 April 1961, early afternoon Moscow time','day','gagarin','Military unit near Engels, then Engels airfield','Reporting to Moscow; a telephone call with Khrushchev',
  'A truck brought Major Gasiev of a nearby missile unit, through whose command post Gagarin reported to Moscow. Flown by helicopter to Engels, he received a telegram from Khrushchev, reported to Marshal Vershinin, who confirmed his promotion to major, and spoke by telephone with Brezhnev and Khrushchev, who asked after his family. He then flew on to Kuibyshev.','', 'verified','Gagarin\'s report of 13 April 1961 (Wilson Center), with editorial footnotes; RussianSpaceWeb, \'Vostok 1 landing\'.'),
E('1961-04-12','12 April 1961, Washington','day','kennedy','The White House','A statement and a telegram of congratulation',
  'The White House issued a statement congratulating Soviet scientists and engineers on putting a man in orbit and bringing him back. It said exploring the solar system was a goal the two countries shared and that Mercury aimed at the same end. A telegram to Khrushchev hoped the two nations could work together in space.','an outstanding technical accomplishment','verified','Statement by the President and Message to Chairman Khrushchev, 12 April 1961 (American Presidency Project); telegram press release, JFK Library (Google Arts & Culture).'),
E('1961-04-12','12 April 1961, 4 p.m. EST (21:00 UTC; midnight in Moscow)','day','kennedy','State Department auditorium, Washington','\'The news will be worse before it is better\'',
  'Asked about the Soviet man in orbit, Kennedy called it a most impressive scientific accomplishment and said a January task force had expected the Soviets to be first because of their larger boosters. Pressed on catching up, he pointed to Saturn and Rover, warned of the expense, and said the United States hoped to lead in other fields. He denied that the flight showed the free world weakening.','the news will be worse before it is better','verified','Transcript of News Conference 9, 12 April 1961 (JFK Library).'),
E('1961-04-13','13 April 1961','day','gagarin','A State Commission meeting at Kuibyshev (Samara)','The pilot reports, in secret',
  'Gagarin gave his oral report to the State Commission and answered its questions: the soft launch, the loads, the colours of the horizon from light blue to violet to black, eating and drinking without trouble, a pencil that floated away and a tape recorder that ran out. He described the spin and late separation calmly, and his two-parachute landing in detail. The report went to the Central Committee on 19 April and was reported to Khrushchev on 21 April.','', 'verified','Top Secret Report of Major Yuri Gagarin, 13 April 1961, and Questions to Yu. A. Gagarin and Answers (Wilson Center items 260544–260545).'),
E('1961-04-13','13 April 1961','day','korolev','Landing site near Smelovka','The designers inspect the landing ground',
  'Korolev flew by helicopter with Mstislav Keldysh and Mikhail Ryazansky to the landing area, where the descent module lay in the field.','', 'verified','RussianSpaceWeb, \'Vostok 1 landing\'.'),
E('1961-04-14','14 April 1961','day','gagarin','Vnukovo airport, Moscow','Khrushchev meets the cosmonaut at the airport',
  'After two days at a country house near Kuibyshev, Gagarin flew to Moscow. At Vnukovo, Khrushchev greeted him, a meeting photographed by Leonid Lazarev, before the drive to Red Square.','', 'verified','RussianSpaceWeb, \'Vostok 1 landing\'; Lazarev photograph, Vnukovo, 14 April 1961 (Oscar Niemeyer Museum).'),
E('1961-04-14','14 April 1961, 14:30–15:12 Moscow time','day','vecherka','Red Square, Moscow','Red Square: the Mausoleum, a model rocket and a Pioneer\'s scarf',
  'The evening paper described a crimson banner with Lenin\'s portrait on GUM, a mural of Gagarin and his ship on the Historical Museum and a 22-foot rocket in the square. At 14:30 the leaders and Gagarin mounted the Mausoleum; F. R. Kozlov opened the meeting, the square rose to Gagarin, and Khrushchev spoke. Children made him an honorary Pioneer, and at 15:12 the march-past of thousands began.','', 'verified','Vecherniaia Moskva, 14 April 1961, trans. James von Geldern (Seventeen Moments in Soviet History).'),
E('1961-04-20','20 April 1961','day','kennedy','The White House','\'Is there any other space program... in which we could win?\'',
  'A day after the Bay of Pigs invasion collapsed, Kennedy sent his Vice President, as chairman of the Space Council, a set of questions. He asked whether the United States could beat the Soviets with a laboratory in space, a trip around the Moon, a landing on the Moon or a crewed round trip, and how much it would cost.','Do we have a chance of beating the Soviets','verified','Memorandum for Vice President, 20 April 1961 (Presidential Files, JFK Library), as reproduced in NASA\'s documentary history.'),
E('1961-04-26','26 April 1961','day','state','Moscow, the Kremlin','A decree on how to celebrate the flight',
  'The Presidium decided on the further commemoration and popularisation of the flight, ordering books, articles and pamphlets. The story to be told did not include the ejection.','', 'verified','Wilson Center item 260546 (catalogue description).'),
E('1961-04-28','28 April 1961','day','johnson','Washington','Johnson\'s answer: the Moon is the race to run',
  'Johnson\'s memorandum judged that the Soviets led in world prestige because they had built big engines first. It saw a crewed lunar landing by 1966 or 1967 as the first dramatic goal the United States might reach first, and called for a bold, open programme costing about a billion dollars a year more.','Soviets are ahead of the United States in world prestige','verified','Lyndon B. Johnson to the President, \'Evaluation of Space Program\', 28 April 1961, drafted by E. C. Welsh.'),
E('1961-05-03','3 May 1961','day','korolev','OKB-1, Podlipki (Kaliningrad), near Moscow','The designers\' report: what went wrong',
  'The preliminary report signed by Korolev, Bushuyev and Tikhonravov gave the orbit as 181 km perigee and 327 km apogee, 64°57′ inclination, 89.44 minutes. It recorded that the braking engine was shut down by its timer rather than the integrator, that the craft over-spun after the separation command for reasons not fully found, that the survival kit was lost and that the pilot came down on two canopies facing the wind. It stated that the pilot felt normal throughout.','', 'verified','Preliminary Report on the Results of the Launch of the Third Vostok-3A, 3 May 1961 (RKK Energiya archive; Wilson Center translation).'),
E('1961-05-05','Friday 5 May 1961, 9:34 a.m. EST (14:34 UTC)','day','shepard','Freedom 7, Cape Canaveral LC-5','Freedom 7: fifteen minutes, broadcast live',
  'After more than two hours of holds, Shepard lifted off on a Redstone and reported the clock started. He took manual control of the capsule\'s attitude, rose to about 116 statute miles and came down in the Atlantic about 300 miles downrange after 15 minutes 22 seconds. Some 45 million Americans watched on television.','Ahh, Roger; lift-off and the clock is started','verified','This New Ocean, ch. 11 (NASA SP-4201); NASA history article, 5 May 1961.'),
E('1961-05-05','5 May 1961','day','kennedy','The White House','The President watches, then telephones the carrier',
  'Kennedy watched the launch on television at the White House with the Vice President and Mrs Kennedy, and then telephoned Shepard aboard USS Lake Champlain to congratulate him.','', 'verified','This New Ocean, ch. 11 (NASA SP-4201); NASA photograph caption.'),
E('1961-05-26','26 May 1961','day','fai','Paris (submission from Moscow)','The record dossier: 108 minutes, 327 km, 4,725 kg',
  'The Central Aero Club of the USSR submitted the flight to the FAI in two copies, Russian and English, each of a title page and 16 numbered leaves including Gagarin\'s signed flight report. It asked for world records for duration (108 minutes), altitude (327 km) and mass lifted (4,725 kg). The dossier did not disclose that the pilot had left his craft before landing.','', 'verified','FAI, \'History of Manned Spaceflight: the pioneers\'; NASM (Lewis, 2010) on the omission.'),
E('1961-08-07','6–7 August 1961','range','titov','Vostok 2; landing near Krasny Kut, Saratov region','Titov\'s day in orbit ends on an ejection seat',
  'Titov lifted off at 08:59:57 Moscow time on 6 August and landed at 10:11 the next day after 25 hours 18 minutes. Like Gagarin, he ejected from the descent module and came down by parachute, bumping his nose on the helmet in the jolt.','', 'verified','RussianSpaceWeb, \'Vostok 2\'.'),
E('1961-08-07','after August 1961 (date not established)','range','fai','Paris','The rule bends: launch, orbit and safe return are what count',
  'When it emerged that Titov had ejected, the FAI re-examined how a space record should be judged. Its delegates ruled that the essential achievement was the launch, orbit and safe return of the person, not the manner of landing, and both Soviet records stood.','', 'approx','NASM, Cathleen Lewis, \'Why Yuri Gagarin remains the first man in space\' (2010); exact date of the FAI meeting not found.'),
E('1966','1966','year','nasa','NASA, Washington','NASA\'s own historians on the sting of second place',
  'NASA\'s official history of Mercury, published five years later, recorded that most Americans felt the Soviet lead keenly, and that Shepard\'s flight seemed anticlimactic beside an orbit. It also noted that Vostok had removed lingering medical doubts about sending a man up at all.','felt a twinge of nationalistic pain','verified','This New Ocean: A History of Project Mercury (NASA SP-4201, 1966), ch. 11.'),
E('1971','1971','year','fai','—','The separate landing is acknowledged',
  'About ten years after the flight, Soviet accounts acknowledged that Gagarin had ejected and landed by parachute apart from his capsule. The figure of 108 minutes stayed in reference works; the descent-module and pilot touchdown times in the engineering record give about 106 minutes from launch to the pilot\'s landing.','', 'approx','AIP Inside Science and other English accounts (\'not admitted until 1971\'; no named Soviet source found); duration per RussianSpaceWeb and the OKB-1 report.'),
]

claims=[
 dict(date_iso='1961-04-12',date_display='12 April 1961, 09:06:59.7 Moscow time (06:06:59.7 UTC)',eye='korolev',claim='Lift-off of Vostok 1 from Tyuratam Site 1; spacecraft separates from the third stage at 09:18:28 (another record gives 09:18:07), about 11.5 minutes after launch',form='report',evidence='OKB-1 preliminary report, 3 May 1961; RussianSpaceWeb, Vostok 1 in orbit',confidence='verified'),
 dict(date_iso='1961-04-12',date_display='12 April 1961, about 09:07–09:12',eye='gagarin',claim='Ascent loads of about 5 g on the first stage; 10–15 seconds of weightlessness between second-stage cut-off (about 211 s) and third-stage ignition',form='report',evidence='Gagarin\'s report to the State Commission, 13 April 1961',confidence='verified'),
 dict(date_iso='1961-04-12',date_display='12 April 1961, 10:02 Moscow time',eye='tass',claim='Preliminary orbit announced: perigee 175 km (109 mi), apogee 302 km (188 mi), inclination 65°4′, period 89.1 min; mass 4,725 kg (10,417 lb)',form='newspaper',evidence='TASS communiqué of 12 April 1961 (Orbital Focus)',confidence='verified'),
 dict(date_iso='1961-04-12',date_display='12 April 1961',eye='korolev',claim='Actual orbit: perigee 181 km (112 mi), apogee 327 km (203 mi), inclination 64°57′, period 89.44 min, against a planned 180 × 230 km; a core-stage over-burn of about half a second caused the excess',form='report',evidence='OKB-1 report, 3 May 1961; planned figures and over-burn per RussianSpaceWeb (US radar later gave 190.6 × 326.2 km)',confidence='verified'),
 dict(date_iso='1961-04-12',date_display='12 April 1961, 10:25:48 Moscow time (07:25:48 UTC)',eye='gagarin',claim='Braking engine burns 40 seconds; the craft then spins at about 30° per second',form='report',evidence='Gagarin\'s report, 13 April 1961; ignition time per RussianSpaceWeb',confidence='verified'),
 dict(date_iso='1961-04-12',date_display='12 April 1961, 10:35–10:36 Moscow time',eye='gagarin',claim='Descent and instrument modules separate about 10 minutes late (expected 10–12 seconds after the burn)',form='report',evidence='Gagarin\'s report gives 10:35; RussianSpaceWeb\'s analysis about 10:36',confidence='verified'),
 dict(date_iso='1961-04-12',date_display='12 April 1961, re-entry',eye='gagarin',claim='Peak re-entry load over 10 g by the pilot\'s estimate; vision greys for 2–3 seconds',form='report',evidence='Gagarin\'s report, 13 April 1961; OKB-1 report, 3 May 1961',confidence='approx'),
 dict(date_iso='1961-04-12',date_display='12 April 1961, about 10:42 Moscow time',eye='gagarin',claim='Hatch jettisoned and pilot ejected at about 7,000 m (23,000 ft); descends on main and reserve parachutes',form='report',evidence='Gagarin\'s report, 13 April 1961; ejection time per RussianSpaceWeb (planned 10:44:12)',confidence='approx'),
 dict(date_iso='1961-04-12',date_display='12 April 1961, 10:48 and 10:53 Moscow time (07:48 and 07:53 UTC)',eye='korolev',claim='Descent module lands at 10:48; pilot lands at 10:53, about 1.5 km (0.9 mi) away, roughly 26–27 km (16–17 mi) south-west of Engels',form='report',evidence='OKB-1 report, 3 May 1961; landing site per Wilson Center footnote (about 27 km south of Engels) and other accounts (26 km south-west)',confidence='verified'),
 dict(date_iso='1961-04-12',date_display='12 April 1961',eye='gagarin',claim='Flight time from launch to pilot\'s landing about 106 minutes; the official figure was 108 minutes',form='report',evidence='Times in the OKB-1 report (09:07–10:53); RussianSpaceWeb; Novaya Gazeta (2021)',confidence='verified'),
 dict(date_iso='1961-05-05',date_display='5 May 1961, 9:34 a.m. EST (14:34 UTC)',eye='shepard',claim='Freedom 7 suborbital flight: peak altitude 116.5 statute miles (187.5 km), 302 miles (486 km) downrange, 15 min 22 s; peak loads about 6 g on ascent and under 12 g on re-entry',form='report',evidence='This New Ocean, ch. 11 (NASA SP-4201); NASA gives 116 miles and about 11 g',confidence='verified'),
 dict(date_iso='1961-05-26',date_display='26 May 1961',eye='fai',claim='Records claimed: duration 108 min, altitude 327 km (203 mi), mass lifted 4,725 kg (10,417 lb); landing method not disclosed',form='other',evidence='FAI history page on the Soviet record dossier; NASM (Lewis, 2010)',confidence='verified'),
 dict(date_iso='1961-08-07',date_display='6–7 August 1961',eye='titov',claim='Vostok 2: 25 h 18 min in orbit; pilot ejects before landing near Krasny Kut',form='report',evidence='RussianSpaceWeb, Vostok 2',confidence='verified'),
 dict(date_iso='1971',date_display='1971',eye='fai',claim='Soviet acknowledgement that Gagarin ejected and landed apart from his capsule, about ten years after the flight',form='other',evidence='AIP Inside Science; Vice; Amusing Planet (no named Soviet source)',confidence='approx'),
]

conv=[
 dict(date='1961-04-10',label='The choice is made public to the team',eyes=['kamanin','korolev','gagarin','titov'],note='Kamanin\'s diary mixes badminton scores with the filmed commission; Korolev tells the six that each is ready; Gagarin writes a letter to be opened if he dies; Titov, by Kamanin\'s account, is a little disappointed.'),
 dict(date='1961-04-12',label='Morning at Tyuratam: lift-off at 09:07',eyes=['gagarin','korolev','kamanin','titov'],note='The same countdown heard from the capsule, the bunker microphone and the commission\'s room, with the backup suited and waiting. Gagarin remembers a gentle start; Kamanin remembers a gap in the radio link.'),
 dict(date='1961-04-12',label='Announced while still in orbit',eyes=['tass','gagarin','state'],note='At 10:02 Moscow heard that a man was in orbit; the man himself had just been refused his orbital figures over Kamchatka. The leadership had decided on 30 March to announce even a failure.'),
 dict(date='1961-04-12',label='Down in a potato field',eyes=['gagarin','takhtarova'],note='Gagarin\'s report, given the next day, and the recollections of a grandmother and a child, given decades later, agree on the essentials: a woman and a girl, an orange suit, a man saying he came from space.'),
 dict(date='1961-04-12',label='Washington answers by evening',eyes=['kennedy','tass','nasa'],note='The President congratulates, telegraphs Khrushchev and tells reporters the news will get worse before it gets better. NASA, weeks from its first crewed flight, has been beaten by a man in a full orbit.'),
 dict(date='1961-04-14',label='Moscow\'s welcome',eyes=['gagarin','vecherka'],note='The airport embrace with Khrushchev and the evening paper\'s minute-by-minute account of the Red Square rally: the public face of a flight whose problems were still secret.'),
 dict(date='1961-04-20',label='From congratulation to competition',eyes=['kennedy','johnson'],note='Eight days after Vostok and a day after the Bay of Pigs ended, Kennedy asks which space race the United States could win; Johnson answers on 28 April: a crewed Moon landing.'),
 dict(date='1961-05-05',label='Freedom 7',eyes=['shepard','kennedy','nasa'],note='Fifteen minutes on live television against 108 minutes announced after the fact. Kennedy watches and phones the carrier; NASA\'s historians later called the flight anticlimactic beside an orbit.'),
 dict(date='1961-05-26',label='The record and its silence',eyes=['fai','gagarin','titov'],note='The dossier carries Gagarin\'s signed report but not the ejection. Titov\'s flight in August brought the practice into the open and the FAI changed the test of a record.'),
]

ties=[
 dict(a='kamanin',b='gagarin',kind='met',note='Kamanin chaired the January 1961 examinations that ranked Gagarin first and proposed him as pilot on 8 April; he met him at Kuibyshev on the evening of the flight.'),
 dict(a='kamanin',b='titov',kind='met',note='Kamanin weighed Titov against Gagarin in his diary and kept him back for the longer second flight, which Titov flew in August.'),
 dict(a='gagarin',b='titov',kind='met',note='Pilot and backup, woken together, suited together and driven together to the pad; Gagarin\'s report calls Titov his deputy.'),
 dict(a='korolev',b='gagarin',kind='met',note='Korolev showed Gagarin the pad on 11 April and talked him through the hatch problem and the countdown on 12 April.'),
 dict(a='korolev',b='kamanin',kind='met',note='Both sat on the State Commission process that set the launch for 12 April; Korolev reported the ship ready, Kamanin presented the pilots.'),
 dict(a='gagarin',b='takhtarova',kind='met',note='The grandmother and the girl were the first people Gagarin met after landing; he told them he had come from space.'),
 dict(a='state',b='tass',kind='influenced',note='The 30 March readiness report recommended an announcement even if orbit was not reached; TASS spoke while the flight was still under way.'),
 dict(a='tass',b='kennedy',kind='opposite sides',note='Kennedy\'s statement and telegram of 12 April answered the Soviet announcement of the same morning, congratulating the scientists who had kept their own names out of it.'),
 dict(a='kennedy',b='johnson',kind='read each other',note='Kennedy\'s questions of 20 April and Johnson\'s memorandum of 28 April are the two halves of one exchange.'),
 dict(a='kennedy',b='shepard',kind='met',note='Kennedy telephoned Shepard aboard USS Lake Champlain on 5 May and presented him with NASA\'s Distinguished Service Medal on 8 May.'),
 dict(a='shepard',b='nasa',kind='influenced',note='Shepard flew NASA\'s first crewed Mercury mission after the extra uncrewed Redstone test of 24 March delayed it beyond Gagarin\'s flight.'),
 dict(a='fai',b='gagarin',kind='mentioned',note='The FAI dossier included Gagarin\'s own signed flight report but omitted the manner of his landing.'),
 dict(a='fai',b='titov',kind='influenced',note='Titov\'s ejection on Vostok 2 led the FAI to re-examine the landing rule under which Gagarin\'s records had been claimed.'),
 dict(a='vecherka',b='gagarin',kind='mentioned',note='The paper reported his ovation and his honorary Pioneer scarf on Red Square, without his words or any hint of the ejection.'),
]

threads=[
 dict(to='v7:rockets',note='Korolev, an eye there as the young test leader of 1933 and the Chief Designer of 1957, launched Vostok 1 from the same Tyuratam pad as Sputnik, on an 8K72 rocket derived from the R-7.'),
 dict(to='v2:apollo-11',note='Kamanin, who ranked Gagarin first in January 1961, is a diarist in the Apollo 11 chapter, watching the Soviet lunar effort fail in July 1969. Kennedy\'s 20 April question and Johnson\'s 28 April answer led to the Moon landing goal that chapter completes.'),
 dict(to='apollo13-1970',note='Alan Shepard\'s crew was originally assigned to Apollo 13 and exchanged with Jim Lovell\'s crew to give Shepard more training time; he flew Apollo 14 instead.'),
 dict(to='v1:long-threads',note='The Prozhito diary archive described in the Long Threads chapter lets readers look up everyone writing around a given event, and names Gagarin\'s flight as one such day.'),
]

images=[
 dict(url='https://artsandculture.google.com/asset/yuri-gagarin-and-nikita-khrushchov-leonid-lazarev/9AFJ1nLkurGh0Q',title='Yuri Gagarin and Nikita Khrushchev',caption='Leonid Lazarev\'s photograph of Khrushchev greeting Gagarin at Vnukovo airport on his arrival in Moscow, two days after the flight.',date='14 April 1961',credit='Leonid Lazarev; Oscar Niemeyer Museum, Curitiba (Google Arts & Culture)'),
 dict(url='https://time.com/3880525/yuri-gagarin-celebration-in-red-square-april-1961',title='Celebration in Red Square in honour of Yuri Gagarin',caption='LIFE photographer James Whitmore\'s view of the Red Square celebration for the first cosmonaut, spring 1961.',date='April 1961',credit='James Whitmore, The LIFE Picture Collection/Getty Images (TIME)'),
 dict(url='https://digitalarchive.wilsoncenter.org/document/260544',title='Top Secret Report of Major Yuri Gagarin',caption='The archive page for Gagarin\'s oral report to the State Commission at Kuibyshev, the day after the flight, with the English translation published in 2021; the original is in the Russian Presidential Archive.',date='13 April 1961',credit='Archive of the President of the Russian Federation; Wilson Center Digital Archive'),
 dict(url='https://artsandculture.google.com/asset/press-release-of-telegram-to-soviet-premier-nikita-khrushchev/pwGE_LBCA1pyHQ',title='Press release of telegram to Soviet Premier Nikita Khrushchev',caption='The White House press release of Kennedy\'s congratulatory telegram to Khrushchev, issued on the day of the flight.',date='12 April 1961',credit='John F. Kennedy Presidential Library and Museum (Google Arts & Culture)'),
 dict(url='https://spacenews.com/rsc-energia-vostok-1-anniversary-photo-album-the-space-age-has-begun',title='RSC Energia Vostok 1 anniversary photo album',caption='An anniversary album from Korolev\'s former design bureau, including Korolev congratulating Gagarin in April 1961 and Gagarin with Khrushchev on the Mausoleum on 14 April.',date='April 1961 (photographs)',credit='RSC Energia, via SpaceNews'),
 dict(url='https://www.nasa.gov/image-article/60-years-ago-alan-shepard-becomes-first-american-space',title='Alan Shepard becomes the first American in space',caption='NASA\'s gallery of Freedom 7: the launch, Kennedy watching on television at the White House, and the recovery of Shepard by USS Lake Champlain.',date='5 May 1961 (photographs)',credit='NASA'),
]

further=[
 dict(title='Wilson Center Digital Archive: Yuri Gagarin: The First Human Space Flight (20 declassified documents)',url='https://digitalarchive.wilsoncenter.org/collection/736/yuri-gagarin-the-first-human-space-flight'),
 dict(title='Anatoly Zak, Vostok 1 (RussianSpaceWeb: preflight, launch, orbit, landing)',url=RSW),
 dict(title='Cathleen Lewis, Why Yuri Gagarin remains the first man in space (NASM, 2010)',url=NASM),
 dict(title='Swenson, Grimwood and Alexander, This New Ocean: A History of Project Mercury (NASA SP-4201), ch. 11',url=SP4201),
 dict(title='JFK Library: News Conference 9, 12 April 1961',url=JFK_NC),
 dict(title='Memorandum for Vice President, 20 April 1961 (NASA documentary history)',url=MEMO),
 dict(title='Seventeen Moments in Soviet History: The Capital Meets Its Hero',url=VM),
 dict(title='FAI: History of Manned Spaceflight, the pioneers',url=FAI),
]

ch=dict(id='vostok-1961',title='One Orbit: Yuri Gagarin and Vostok 1',short_title='One Orbit: Vostok 1',
 subtitle='Tyuratam, the Volga and Washington: the first human spaceflight, 1960–1961',span='1960–1961 (epilogue 1966–1971)',
 intro=[
 'At 09:07 Moscow time on 12 April 1961 a 27-year-old Soviet Air Force pilot lifted off from the Tyuratam range in Kazakhstan, later called Baikonur, in a sphere he could not steer. He circled the Earth once, higher than planned, and came down by parachute beside the Volga, about 1.5 km from his capsule. TASS announced the flight while he was still in orbit. By evening the President of the United States was explaining to reporters why the news would get worse before it got better.',
 'This chapter sets the flight among the people who made it, watched it and answered it. The record is not a set of diaries in the usual sense. On the Soviet side there is one true diary, kept secretly by General Nikolai Kamanin, who chose the pilot; Gagarin\'s own oral report to the State Commission, top secret for thirty years; radio exchanges; the technical report of Korolev\'s design bureau; decrees of the Party leadership; TASS communiqués and a Moscow evening paper. On the American side there are public statements, a news conference, two memoranda and the Mercury flight record. Soviet sources are given as digests; short quotations are taken only from US government records and from the one famous word of the launch.',
 'Several eyes show the gap between what happened and what was said. The orbit was almost 100 km higher than intended, the braking engine shut down on a timer, and the capsule spun for ten minutes before its instrument module broke away. Gagarin ejected at about 7 km, as the Vostok design required, but the record claim sent to the Fédération Aéronautique Internationale in May did not say so, because the rules then expected a pilot to land in his craft. The figure of 108 minutes stayed in the books; the touchdown times in the engineering record make it closer to 106.',
 'The first witnesses on the ground were a grandmother and her granddaughter at spring planting; their memories, given decades later, sit beside Gagarin\'s report of the next day. Gherman Titov, the backup who suited up beside him, flew a full day in orbit four months later, and his own ejection helped bring the practice into the open.',
 'In Washington the flight arrived in the same week as the Bay of Pigs. Within sixteen days Kennedy had asked whether there was any space race the United States could win, and Johnson had answered with the Moon. Alan Shepard\'s fifteen-minute flight on 5 May, watched live by tens of millions, was the first American reply. The rockets that made all this possible, and Sputnik, belong to Volume VII; the Moon landing that followed belongs to Volume II.'],
 calendar_note='All dates are Gregorian. Moscow time in 1961 was UTC+3, and the Tyuratam range worked on Moscow time; UTC is given in brackets where a time matters. Washington was on Eastern Standard Time (UTC−5) on 12 April and 5 May 1961, so Kennedy\'s news conference at 4 p.m. on 12 April fell at midnight in Moscow. Times differ between sources: the descent-module and pilot landings are given as 10:48 and 10:53 in the OKB-1 report, while some accounts give 10:55. The official duration of 108 minutes was retained by the Soviet claim; the engineering times imply about 106 minutes from launch to the pilot\'s landing.',
 eyes=eyes,entries=entries,claims=claims,convergences=conv,ties=ties,threads_out=threads,images=images,further=further,
 vantage_key='0 = in the capsule or at the launch microphone; 1 = at the range or on the landing field; 2 = Moscow streets and press; 3 = the Soviet leadership and official announcements; 4 = Washington, NASA and the record-keepers abroad.')
json.dump(ch,open(OUT,'w'),ensure_ascii=False,indent=1)
print(len(eyes),len(entries),len(claims),len(conv),len(ties),len(threads),len(images),len(further))
for e in eyes: assert len(e['short'])<=16,e['short']
ids={e['id'] for e in eyes}
for x in entries: assert x['eye'] in ids
for c in claims: assert c['eye'] in ids
for c in conv:
  for i in c['eyes']: assert i in ids
for t in ties: assert t['a'] in ids and t['b'] in ids
for x in entries:
  q=x['quote']; assert len(q.split())<=12,q
print(len(ch['short_title']))
