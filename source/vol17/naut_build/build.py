import json

OUT = "/tmp/claude-0/-home-claude/fa284f55-6839-573e-8ba4-d29a7355a349/scratchpad/vol17/ch-nautilus-1958.json"

DANFS_N = "https://www.history.navy.mil/research/histories/ship-histories/danfs/n/nautilus-ssn-571-iv.html"
DANFS_S = "https://history.navy.mil/research/histories/ship-histories/danfs/s/skate-ii.html"
IKE = "https://www.eisenhowerlibrary.gov/research/online-documents/uss-nautilus"
AWARDS = "https://generalstaff.org/WW3/Docs/NAVY/1958_SSN-571_Polar_Awards.htm"
UPI = "https://www.upi.com/Archives/1958/08/08/Nautilus-completes-polar-trip/8421501554758/?ur3=1"
USNI = "https://m.usni.org/magazines/naval-history-magazine/2008/august/out-sputniking-soviets"
AMH = "https://americanheritage.com/node/132738"
MUSEUM = "https://ussnautilus.org/?p=1411"
MUSEUM2 = "https://ussnautilus.org/?p=1014"
MCLAREN = "https://pubs.aina.ucalgary.ca/arctic/Arctic41-2-117.pdf"
APS = "https://amphilsoc.org/exhibits/nautilus/chronology.htm"
APS_POLE = "https://amphilsoc.org/exhibits/nautilus/pole.htm"
MDAILY = "https://digital.bentley.umich.edu/midaily/mdp.39015071756790/161"
MEDFORD = "https://oregonnews.uoregon.edu/lccn/sn97071090/1958-08-21/ed-1/seq-21.pdf"
JTA = "https://www.jta.org/archive/admiral-rickover-acts-as-eisenhowers-representative-on-nautilus"
CTDAY = "https://portal.ct.gov/oma/in-the-news/2023-news/nautilus-90-north-65-years-ago-submarines-north-pole-journey-was-a-cold-war-triumph"
EARTH = "https://www.earthmagazine.org/article/benchmarks-august-3-1958-uss-nautilus-crosses-north-pole/"
NAVSOURCE = "https://navsource.net/archives/08/08578.htm"
ALPHA = "https://www.qsl.net/kg0yh/iceskate.htm"
APP_ADEN = "https://www.presidency.ucsb.edu/documents/exchange-messages-between-the-president-and-the-chancellor-germany-they-voyage-the"
SOCST = "https://www.worldsocialism.org/spgb/socialist-standard/1950s/1958/no-649-september-1958/the-nautilus-and-the-sputnik/"
JSTOR = "https://daily.jstor.org/eisenhower-and-the-real-life-nautilus"
ASL = "https://www.sublant.usff.navy.mil/UWDC/ASL/ASL-Dr-Waldo-Lyon/"
TODAY = "https://www.history.navy.mil/today-in-history/august-3.html"
NHHC_NEWS = "https://history.navy.mil/news-and-events/news/2022/nhm-072622.html"
SPECTATOR = "https://archive.spectator.co.uk/article/15th-august-1958/3/portrait-of-the-week"

chapter = {
  "id": "nautilus-1958",
  "title": "Nautilus Under the Pole",
  "short_title": "Nautilus Under the Pole",
  "subtitle": "USS Nautilus from 'Underway on nuclear power' to the first passage beneath the North Pole, 1955–1958, with USS Skate's surfacing at the Pole in 1959",
  "span": "1955–1959 (prologue 1931)",
  "intro": [
    "At 1100 on 17 January 1955 the first nuclear-powered ship cast off at Groton, Connecticut, and signalled that she was underway on nuclear power. A submarine that no longer had to come up for air could, for the first time, stay under the Arctic pack ice for days. Three and a half years later, at 2315 Eastern Daylight Time on 3 August 1958, USS Nautilus passed beneath the geographic North Pole in water more than 13,000 feet (about 4,000 metres) deep, under ice that hung down as much as 10 to 15 feet and, in places, many times that.",
    "She did not get there at the first try. In September 1957 she ran under the pack from the Greenland side, damaged her periscopes on the ice and lost her gyrocompasses about 180 miles short of the Pole. In June 1958, sailing in secret from Seattle, she found ice keels hanging into the shallow Chukchi Sea and retreated to Pearl Harbor. Between those two failures the Soviet Union put Sputnik into orbit, and the voyage turned from an experiment into a piece of national theatre that President Eisenhower wanted kept secret until it had succeeded. The third attempt, Operation Sunshine, left Pearl Harbor on 23 July 1958, went under the ice off Point Barrow on 1 August and came out in the Greenland Sea on 5 August.",
    "The honest record here is official more than personal. It is the Navy's own: the ship's signals, the times and soundings released by the White House, the award citations, the Navy's ship histories, and a scientist's ice soundings re-analysed thirty years later. Beside it stand the White House press office, the Congressional Record, wire-service dispatches, messages from allied heads of government, and a British socialist monthly that read the voyage as a weapons trial. The captain, William R. Anderson, and his rival, James Calvert of USS Skate, wrote books afterwards (1959 and 1960), and Anderson a second in 2008; these are later memoirs and are given here only as digests. Two enlisted men speak through interviews given in 2023, labelled as such.",
    "The chapter begins with a prologue in 1931, when Sir Hubert Wilkins took a worn-out First World War submarine, also named Nautilus, to the edge of the pack north of Spitsbergen. It ends with an epilogue on 17 March 1959, when Skate broke through the winter ice at the Pole and her crew scattered Wilkins's ashes there. The race to the Pole on foot and by air belongs to Volume III; Sputnik belongs to Volume VII. This chapter follows the men who went underneath."
  ],
  "calendar_note": "All dates are Gregorian. The Navy and the White House gave times in several zones, and they must be read with care: the Pole was reached at 2315 Eastern Daylight Time (GMT minus 4) on 3 August 1958, which was 2015 Pacific Daylight Time on 3 August and 0315 GMT on 4 August; a navigator's slip photographed aboard reads 19:15 in zone U (GMT minus 8), the same instant. The White House release gave Pacific times: under the ice near Point Barrow at 5:37 p.m. PDT on 1 August (0037 GMT, 2 August) and surfacing near Greenland at 6:54 a.m. PDT on 5 August (1354 GMT). One UPI text prints the polar crossing as 8:15 a.m. PDT, which does not agree with the Navy's time and is treated here as a slip. Sources differ on small points: the Seattle departure is 9 June in the Navy's ship history and 5 June in the UPI release; one Navy news page dates the surfacing 7 August, against 5 August in the White House release and the Presidential Unit Citation; '1,830 miles' under the ice is statute miles (about 1,590 nautical miles or 2,945 km). Interviews and memoirs written long after are placed on the date of the event they describe and labelled.",
  "vantage_key": "0 = aboard Nautilus or Skate under the ice; 1 = the ship's scientist and the builders and commanders closest to the boat; 2 = Washington: the White House, the Navy's nuclear office and Congress; 3 = the American press at home; 4 = abroad, reading the news.",
  "eyes": [
    {
      "id": "anderson", "short": "Anderson",
      "name": "William Robert Anderson",
      "life": "1921–2007",
      "role": "Commander, US Navy, aged 36–37; second commanding officer of USS Nautilus from 1957",
      "side": "United States Navy",
      "where": "Aboard Nautilus: Greenland side of the pack in 1957; Seattle, the Chukchi Sea, Pearl Harbor, the Pole and Portland in 1958; flown from Iceland to Washington and back",
      "lat": 90.0, "lon": 0.0,
      "waypoints": [
        {"lat": 87.0, "lon": 0.0, "label": "About 87°N, turn-back, 4 Sept 1957 (approx. position)"},
        {"lat": 21.35, "lon": -157.95, "label": "Pearl Harbor, 23 July 1958"},
        {"lat": 71.39, "lon": -156.48, "label": "Off Point Barrow, under the ice 1 Aug 1958"},
        {"lat": 90.0, "lon": 0.0, "label": "North Pole, 3 Aug 1958, 2315 EDT"},
        {"lat": 50.57, "lon": -2.44, "label": "Portland, Dorset, 12 Aug 1958"},
        {"lat": 40.70, "lon": -74.01, "label": "New York, 25 Aug 1958"}
      ],
      "vantage": 0, "vantage_label": "captain under the ice",
      "form": "ship's signals and messages; dated letter; press conference (8 August 1958); memoirs written later (1959, 2008)",
      "language": "English",
      "authenticity": "His signals ('Nautilus 90 North'), his telegram to Rickover and his letter to Mrs Eisenhower (both August 1958) are in the Eisenhower Library; his press conference is reported in the UPI and AP dispatches of 8–13 August 1958. 'Nautilus 90 North' (with Clay Blair, 1959) and 'The Ice Diaries' (with Don Keith, 2008) are later memoirs, used only as digests. The ship's deck logs for July and August 1958 are held by the US Navy and listed by the Naval History and Heritage Command.",
      "bio": "Born in Tennessee, a Second World War submarine veteran, Anderson took command of Nautilus in 1957 and argued for the under-ice voyage. He planned the 1958 attempt in secret, flew over the Bering Strait under a false name to look at the ice, and turned back once in June. After the crossing he was taken off by helicopter near Iceland, decorated at the White House, and flown back to rejoin his ship in England. He later served in Congress.",
      "sources": [
        {"title": "Eisenhower Presidential Library: USS Nautilus online documents", "url": IKE},
        {"title": "UPI Archives, 8 August 1958: Nautilus completes polar trip", "url": UPI},
        {"title": "DANFS: Nautilus IV (SSN-571)", "url": DANFS_N}
      ]
    },
    {
      "id": "wilkinson", "short": "Wilkinson",
      "name": "Eugene Parks Wilkinson",
      "life": "1918–2013",
      "role": "Commander, US Navy; first commanding officer of Nautilus, 1954–1957",
      "side": "United States Navy",
      "where": "Groton and New London, Connecticut; at sea off the US east coast and to Puerto Rico",
      "lat": 41.35, "lon": -72.08,
      "vantage": 0, "vantage_label": "first captain, at the start of nuclear power at sea",
      "form": "ship's signal; Navy record as given in the ship's official history",
      "language": "English",
      "authenticity": "The signal of 17 January 1955 is recorded in the Navy's Dictionary of American Naval Fighting Ships and in the museum's history; the exact form of words is widely quoted and given by the Navy.",
      "bio": "Chosen by Rickover's office, Wilkinson commissioned Nautilus in September 1954 and took her to sea on nuclear power in January 1955. His trials set the submerged records that made an Arctic voyage thinkable.",
      "sources": [
        {"title": "DANFS: Nautilus IV (SSN-571)", "url": DANFS_N},
        {"title": "Military.com: Admiral Hyman G. Rickover, taking the atom undersea", "url": "https://www.military.com/history/admiral-hyman-g-rickover-taking-the-atom-undersea.html?amp"}
      ]
    },
    {
      "id": "lyon", "short": "Waldo Lyon",
      "name": "Waldo Kampmeier Lyon",
      "life": "1914–1998",
      "role": "Physicist, Navy Electronics Laboratory, San Diego; founder and chief scientist of the Arctic Submarine Laboratory; aboard Nautilus as chief scientist and 'ice pilot' in 1957 and 1958",
      "side": "United States Navy (civilian scientist)",
      "where": "San Diego; over the Arctic by air (1957, 1958); aboard Nautilus under the ice",
      "lat": 90.0, "lon": 0.0,
      "waypoints": [
        {"lat": 32.70, "lon": -117.24, "label": "Navy Electronics Laboratory, San Diego"},
        {"lat": 76.53, "lon": -68.70, "label": "Thule, Greenland, Aug 1957"},
        {"lat": 66.90, "lon": -162.60, "label": "Kotzebue, Alaska, ice reconnaissance 1958"},
        {"lat": 90.0, "lon": 0.0, "label": "North Pole aboard Nautilus, 3 Aug 1958"}
      ],
      "vantage": 1, "vantage_label": "scientist reading the ice overhead",
      "form": "scientific records (upward-beamed sonar recordings and logs); published reports; recollections quoted later",
      "language": "English",
      "authenticity": "The analogue ice-profile recordings and navigation logs of August 1958 were released by Lyon's laboratory and re-analysed by A. S. McLaren (Arctic 41:2, 1988). Lyon's own preliminary analysis appeared in 1961 (Transactions of the New York Academy of Sciences). His remarks from the 1957 voyage come through W. F. Althoff's 'Arctic Mission' and are later recollections.",
      "bio": "A Navy physicist since 1940, Lyon had put sonar on submarines under the ice since the late 1940s and built the upward-looking echo sounder that measured the ice above the boat. On both Nautilus voyages he sat at his instruments telling the captain how thick the roof was. His laboratory later built a test pool also used for deep-submergence craft such as Trieste.",
      "sources": [
        {"title": "US Navy Arctic Submarine Laboratory: Dr. Waldo Lyon", "url": ASL},
        {"title": "McLaren, 'Analysis of the under-ice topography ... USS Nautilus during August 1958', Arctic 41:2 (1988)", "url": MCLAREN}
      ]
    },
    {
      "id": "crew", "short": "Crewmen",
      "name": "Nautilus enlisted crewmen (Joe Degnan, John Yuill)",
      "life": "20th–21st century",
      "role": "Enlisted men: Degnan an electrician (later moved to Skate); Yuill a teenage crewman in 1958",
      "side": "United States Navy, ratings",
      "where": "Aboard Nautilus (Yuill); Nautilus, then Skate (Degnan)",
      "lat": 90.0, "lon": 0.0,
      "vantage": 0, "vantage_label": "ratings below decks",
      "form": "interviews given in 2023 (oral recollection, written down by a newspaper)",
      "language": "English",
      "authenticity": "Recollections given aged 85 and 89 to The Day (New London), August 2023, reprinted by the Connecticut Office of Military Affairs. Sixty-five years after the event; digests only.",
      "bio": "Of 116 men aboard, most left no written record. Degnan, detached from Nautilus during the spring of 1958 and sent to Skate, says he learned of Skate's plans and warned Anderson. Yuill remembered the Pole as a moment that was over almost before it began.",
      "sources": [{"title": "CT Office of Military Affairs / The Day: 'Nautilus 90 North: 65 years ago' (2023)", "url": CTDAY}]
    },
    {
      "id": "rickover", "short": "Rickover",
      "name": "Hyman George Rickover",
      "life": "1900–1986",
      "role": "Rear Admiral, US Navy; head of the Navy's nuclear propulsion programme, 'father' of Nautilus",
      "side": "US Navy and Atomic Energy Commission",
      "where": "Washington, DC; New York, 25 August 1958",
      "lat": 38.89, "lon": -77.03,
      "waypoints": [
        {"lat": 38.89, "lon": -77.03, "label": "Washington"},
        {"lat": 40.70, "lon": -74.01, "label": "New York, 25 Aug 1958"}
      ],
      "vantage": 2, "vantage_label": "builder of the reactor, kept off the stage",
      "form": "as recorded: telegram addressed to him, press reports, congressional statements",
      "language": "English",
      "authenticity": "Rickover left no diary of these weeks. He appears here through Anderson's telegram to him (Eisenhower Library), UPI and JTA reports of 20–26 August 1958, and later accounts of his doubts about the Arctic trip (American Heritage, 2018), which are given as digests.",
      "bio": "Born in Poland, Rickover drove the building of a reactor small enough for a submarine. He had doubts about risking his ship under the ice. He was not invited to the White House ceremony of 8 August 1958, an omission that Congress and the press noticed; Eisenhower then named him his representative at the New York welcome.",
      "sources": [
        {"title": "JTA Archive, 26 August 1958: Admiral Rickover acts as Eisenhower's representative on Nautilus", "url": JTA},
        {"title": "Medford Tribune, 21 August 1958 (UPI): Congress expresses pleasure", "url": MEDFORD}
      ]
    },
    {
      "id": "eisenhower", "short": "Eisenhower",
      "name": "Dwight David Eisenhower and the White House press office (James C. Hagerty)",
      "life": "1890–1969 (Hagerty 1909–1981)",
      "role": "President of the United States; Hagerty his press secretary",
      "side": "United States government",
      "where": "The White House, Washington; in the air to New York, August 1958",
      "lat": 38.8977, "lon": -77.0365,
      "vantage": 2, "vantage_label": "the President who ordered it kept secret",
      "form": "press releases, award citations, presidential messages, press secretary's notes",
      "language": "English",
      "authenticity": "The press releases of 8 August 1958, the citations and the notes on a talk with Anderson (2 July 1958) are in the Eisenhower Library; the citations are printed in full by several sources; the exchange with Adenauer is in the American Presidency Project. US-government records.",
      "bio": "Eisenhower's wife Mamie had launched Nautilus in 1954. After Sputnik and the failure of the first Vanguard launches he approved a secret attempt on the Pole, and the White House announced it only after the ship was safely out, giving Anderson his medal on the same afternoon.",
      "sources": [
        {"title": "Eisenhower Presidential Library: USS Nautilus online documents", "url": IKE},
        {"title": "Press release and citations, 8 August 1958 (transcribed)", "url": AWARDS}
      ]
    },
    {
      "id": "calvert", "short": "Calvert",
      "name": "James Francis Calvert",
      "life": "1920–2009",
      "role": "Commander, US Navy, aged 37–38; commanding officer of the nuclear submarine USS Skate",
      "side": "United States Navy",
      "where": "Aboard Skate: New London, the Arctic Basin, drift station Alpha, the Pole, Bergen (1958); the Pole in winter (1959)",
      "lat": 90.0, "lon": 0.0,
      "waypoints": [
        {"lat": 41.35, "lon": -72.08, "label": "New London, sailed late July 1958"},
        {"lat": 90.0, "lon": 0.0, "label": "North Pole, 11 Aug 1958"},
        {"lat": 85.0, "lon": -136.0, "label": "Drift station Alpha, 14 Aug 1958"},
        {"lat": 60.39, "lon": 5.32, "label": "Bergen, 23 Aug 1958"},
        {"lat": 90.0, "lon": 0.0, "label": "Surfaced at the Pole, 17 Mar 1959"}
      ],
      "vantage": 0, "vantage_label": "the rival captain",
      "form": "Navy messages and ship history; memoir written later ('Surface at the Pole', 1960)",
      "language": "English",
      "authenticity": "Skate's movements are from the Navy's ship history and AP reports of August 1958; his message of March 1959 is quoted in the Washington Evening Star of 28 March 1959. His book 'Surface at the Pole' (1960) is a later memoir, used as digest only.",
      "bio": "Calvert commissioned Skate in December 1957. In August 1958 she went north from the Atlantic side, crossed the Pole eight days after Nautilus and surfaced repeatedly in openings in the pack. In March 1959 he took her back in late winter, when the ice is thickest, and broke through the ice at the Pole itself.",
      "sources": [
        {"title": "DANFS: Skate II (SSN-578)", "url": DANFS_S},
        {"title": "NavSource: Skate (SSN-578) photo archive with 1958–59 press captions", "url": NAVSOURCE}
      ]
    },
    {
      "id": "wilkins", "short": "Wilkins",
      "name": "Sir George Hubert Wilkins",
      "life": "1888–1958",
      "role": "Australian polar explorer and aviator, aged 42; leader of the 1931 Nautilus submarine expedition",
      "side": "Private expedition (Wilkins–Ellsworth), sponsored in part by the Hearst press",
      "where": "Aboard the old submarine Nautilus (ex-O-12) north of Spitsbergen, August–September 1931",
      "lat": 78.22, "lon": 15.65,
      "waypoints": [
        {"lat": 60.39, "lon": 5.32, "label": "Bergen, Aug 1931"},
        {"lat": 78.22, "lon": 15.65, "label": "Longyearbyen, Spitsbergen"},
        {"lat": 81.98, "lon": 16.0, "label": "Farthest north 81°59′N, 28 Aug 1931 (longitude approx.)"}
      ],
      "vantage": 0, "vantage_label": "the forerunner",
      "form": "expedition record (dated chronology compiled from the expedition's papers); his own published accounts (digest)",
      "language": "English",
      "authenticity": "Dates follow the American Philosophical Society's chronology of the expedition, built on its archive of expedition papers and photographs (including chief electrician Arthur Blumberg's scrapbook). Wilkins's books are later than 1928 and are not quoted.",
      "bio": "Already known as a polar aviator, in 1931 Wilkins took a decommissioned US Navy submarine, the O-12, renamed her Nautilus, and tried to sail her under the ice to the Pole. The voyage failed, but the Navy later asked him to write it up, and the 1958 Nautilus followed the course he had planned. He died in November 1958; his ashes went to the Pole aboard Skate.",
      "sources": [
        {"title": "American Philosophical Society: A Nautilus reaches the North Pole (exhibit)", "url": APS_POLE},
        {"title": "APS: Chronology of Nautilus events, 1931", "url": APS}
      ]
    },
    {
      "id": "congress", "short": "Congress",
      "name": "The US Congress (Sen. Prescott Bush, Sen. Clinton P. Anderson, Sen. Henry M. Jackson)",
      "life": "Bush 1895–1972; C. P. Anderson 1895–1975; Jackson 1912–1983",
      "role": "Senators: Bush of Connecticut, where both submarines were built; Anderson and Jackson of the Joint Committee on Atomic Energy",
      "side": "United States Congress",
      "where": "The Capitol, Washington",
      "lat": 38.8899, "lon": -77.0091,
      "vantage": 2, "vantage_label": "lawmakers who paid for the boats",
      "form": "floor speeches and statements as reported (Congressional Record; UPI and AP)",
      "language": "English",
      "authenticity": "Statements as reported by AP (Michigan Daily, 13 August 1958) and UPI (Medford Tribune, 21 August 1958); the floor remarks are in the Congressional Record for August 1958.",
      "bio": "Congress had funded Nautilus and watched Rickover's career closely. In August 1958 it praised both submarines, pressed the Navy to promote Rickover and voted him a gold medal.",
      "sources": [
        {"title": "Michigan Daily, 13 August 1958 (AP)", "url": MDAILY},
        {"title": "Medford Tribune, 21 August 1958 (UPI)", "url": MEDFORD}
      ]
    },
    {
      "id": "press", "short": "Wire services",
      "name": "The American press (AP, UPI and the papers that printed them)",
      "life": "1958",
      "role": "News agencies and newspapers",
      "side": "American press",
      "where": "Washington and New York desks; Portland, England",
      "lat": 40.7128, "lon": -74.006,
      "vantage": 3, "vantage_label": "the news desks",
      "form": "newspaper dispatches",
      "language": "English",
      "authenticity": "UPI Archives text of 8 August 1958; AP dispatches printed in the Michigan Daily, 13 August 1958; the New York Times of 9 August 1958 as described by JSTOR Daily. Digests only.",
      "bio": "The press learned of the voyage only when the White House released it on 8 August. Its reports carry the figures the Navy chose to release and set the voyage against Sputnik.",
      "sources": [
        {"title": "UPI Archives, 8 August 1958", "url": UPI},
        {"title": "Michigan Daily, 13 August 1958", "url": MDAILY},
        {"title": "JSTOR Daily: Eisenhower and the real-life Nautilus", "url": JSTOR}
      ]
    },
    {
      "id": "allies", "short": "Allied leaders",
      "name": "Allied heads of government (Konrad Adenauer; Charles de Gaulle; Amintore Fanfani)",
      "life": "Adenauer 1876–1967; de Gaulle 1890–1970; Fanfani 1908–1999",
      "role": "Chancellor of West Germany; head of the French government (President of the Council, June 1958–January 1959); Prime Minister of Italy",
      "side": "NATO allies",
      "where": "Bonn (Adenauer on holiday); Paris; Rome",
      "lat": 50.73, "lon": 7.10,
      "vantage": 4, "vantage_label": "allies abroad",
      "form": "diplomatic messages",
      "language": "German, French and Italian (released in English by the White House)",
      "authenticity": "Adenauer's message of 14 August and Eisenhower's reply of 18 August are in the American Presidency Project; White House releases of the de Gaulle (11 August) and Fanfani (18 August) exchanges are in the Eisenhower Library. The library's index calls de Gaulle 'President'; he was then head of government and became President in January 1959.",
      "bio": "The voyage was staged for allies as much as for Americans. Within days the heads of government of France, West Germany and Italy sent congratulations, which the White House released.",
      "sources": [
        {"title": "American Presidency Project: Exchange of messages with the Chancellor of Germany on the voyage of the Nautilus", "url": APP_ADEN},
        {"title": "Eisenhower Library: USS Nautilus documents", "url": IKE}
      ]
    },
    {
      "id": "socialist", "short": "Socialist Std",
      "name": "'H.' in the Socialist Standard (Socialist Party of Great Britain)",
      "life": "fl. 1958",
      "role": "Writer, signing only 'H.', in the party's monthly",
      "side": "British socialist critic",
      "where": "London",
      "lat": 51.51, "lon": -0.13,
      "vantage": 4, "vantage_label": "a dissenting reader abroad",
      "form": "magazine article",
      "language": "English",
      "authenticity": "Socialist Standard no. 649, September 1958, 'The Nautilus and the Sputnik', reprinted online by the party. Digest only.",
      "bio": "A small British party's writer who refused the language of exploration and read the voyage, like Sputnik, as a move in an arms race paid for by national rivalry.",
      "sources": [{"title": "Socialist Standard, September 1958: 'The Nautilus and the Sputnik'", "url": SOCST}]
    }
  ],
  "entries": [],
  "claims": [],
  "convergences": [],
  "ties": [],
  "threads_out": [],
  "images": [],
  "further": []
}

E = chapter["entries"]
def e(date, disp, prec, eye, place, head, digest, conf, note, quote=""):
    E.append({"date_iso": date, "date_display": disp, "precision": prec, "eye": eye, "place": place,
              "headline": head, "digest": digest, "quote": quote, "confidence": conf, "source_note": note})

# Prologue 1931
e("1931-08-28", "Friday 28 August 1931", "day", "wilkins", "North of Spitsbergen, Arctic Ocean",
  "The old Nautilus reaches 81°59′ north at the pack edge",
  "Wilkins's leased submarine, already missing her diving rudder, pushed along the edge of the pack to her farthest north, 81 degrees 59 minutes. It was a record for a vessel under her own power, but she was still on the surface and fog stopped her the next day.",
  "verified", "APS chronology of the 1931 expedition (28–29 August). American Heritage (2018) rounds the figure to 82°N.")
e("1931-08-31", "Monday 31 August 1931", "day", "wilkins", "Under a floe north of Spitsbergen",
  "A dive beneath a floe three feet thick, then a retreat",
  "Without diving planes the boat was trimmed down and pushed under an ice floe about three feet thick, scraping along its underside. The ice drill meant to bore a breathing hole failed, and she backed out. A week later, with bad weather and a radio message from the Hearst papers urging return, Wilkins ended the attempt.",
  "verified", "APS chronology, 31 August and 5–6 September 1931.")
e("1931-11-20", "Friday 20 November 1931", "day", "wilkins", "Off Bergen, Norway",
  "The first Nautilus scuttled in a Norwegian fjord",
  "With the US Shipping Board's approval, the worn-out submarine was towed out from Bergen in a small procession and sunk in water about 350 metres deep. Her name went back to the Navy, which gave it to its first nuclear submarine.",
  "verified", "APS chronology, 29 September–20 November 1931.")

# 1954-1955
e("1954-01-21", "Thursday 21 January 1954", "day", "eisenhower", "Electric Boat yard, Groton, Connecticut",
  "Mamie Eisenhower launches the first nuclear submarine",
  "The President's wife sponsored the launching of Nautilus at the General Dynamics yard, eighteen months after President Truman laid the keel. The printed programme for the day survives in the Eisenhower Library. She would receive a letter from the ship's captain written on the day the ship reached the Pole.",
  "verified", "DANFS (launched 21 January 1954, sponsored by Mrs Eisenhower); Eisenhower Library, launching programme, Arthur L. Minnich Papers.")
e("1955-01-17", "Monday 17 January 1955", "day", "wilkinson", "Thames River, Groton, Connecticut",
  "'Underway on nuclear power': the reactor drives a ship",
  "At 1100 Wilkinson ordered the lines cast off, and the ship moved out under the power of her reactor. The signal that went out is the one the Navy has repeated ever since. For the crew it meant the end of the snorkel and battery charging; the boat could now stay down as long as her food and air held out.",
  "verified", "DANFS (at 1100, 'underway on nuclear power'); Military.com.", "Underway on nuclear power.")
e("1955-05-10", "May 1955 (departed 10 May)", "month", "wilkinson", "New London to San Juan, Puerto Rico",
  "1,381 miles submerged to Puerto Rico in 89.8 hours",
  "On her shakedown cruise south Nautilus ran submerged all the way to Puerto Rico, 1,381 miles in 89.8 hours, the longest submerged passage any submarine had made. It was a hint of what an Arctic voyage under the ice would need: days without surfacing.",
  "verified", "DANFS (shakedown departed 10 May 1955; 1,381 miles in 89.8 hours).")

# 1957
e("1957-08-05", "c. 5 August 1957", "day", "lyon", "Over the Arctic Ocean from Thule, Greenland",
  "Looking at the pack from the air before the first try",
  "Lyon, Anderson and the Navy planner Robert McWethy flew out from Thule over the Arctic to look at the ice they meant to go under. McWethy had argued since 1952 that a submarine could find openings in the pack. The flight is reported in a later account rather than in a dated log.",
  "approx", "American Heritage, 'Secret Race to the Pole' (Spring 2018), giving 5 August 1957.")
e("1957-08-19", "Monday 19 August 1957", "day", "anderson", "New London, Connecticut",
  "Nautilus sails for her first voyage under the pack",
  "Under her new captain the ship left New London for the Arctic, ahead of a NATO exercise. Her orders called for about 83° north, with the word 'approximately' added so that the captain could go further if he judged it safe.",
  "verified", "DANFS (19 August 1957); CT Office of Military Affairs / The Day (2023) on the 83°N orders.")
e("1957-09-01", "Sunday 1 September 1957, about 2100", "day", "anderson", "Ice edge between Greenland and Spitsbergen, about 80°N",
  "Diving under the pack beside the diesel boat Trigger",
  "With the diesel submarine Trigger holding station near 80° north at the ice edge, Anderson prepared to dive at about 2100 and ran north under the pack at 300 to 500 feet. Echo sounders on deck traced the ice overhead. Trigger could not follow.",
  "approx", "Althoff, Arctic Mission, pp. 64–65, as summarised on the Nautilus museum's site.")
e("1957-09-02", "Monday 2 September 1957", "day", "anderson", "Under the pack, north of the ice edge",
  "Surfacing into a gap, the periscopes are smashed",
  "Coming up into what looked like open water, the boat hit ice. The sail was damaged and both periscopes were bent, leaving the crew blind upward. The ship turned back by steering on her known turning circle, and the periscopes were later repaired.",
  "approx", "Althoff via the Nautilus museum site; American Heritage (2018); USNI Naval History (2008).")
e("1957-09-04", "Wednesday 4 September 1957, 2000", "day", "anderson", "About 87°N, under the ice",
  "Both gyrocompasses fail about 180 miles from the Pole",
  "Within about 180 miles of the Pole a blown fuse cut the power to both gyrocompasses, and the magnetic compasses were useless so far north. Anderson would not trust dead reckoning under the ice and turned for home. A year later he described the voyage to reporters as having run into some difficulties.",
  "approx", "Althoff via the Nautilus museum site (2000, fuse); Earth Magazine (87°N, about 290 km short); USNI (180 miles); UPI, 8 August 1958.")
e("1957-09-04", "Early September 1957 (recalled later)", "range", "lyon", "Aboard Nautilus, under the ice",
  "'Every direction is south': steering without a compass",
  "Lyon later recalled the strange navigation of the retreat: near the Pole every direction is south, and with the gyros gone the crew could only hope they were heading south the right way. He kept the echo sounders running and logged the ice above them all the way out.",
  "approx", "Althoff, Arctic Mission, as summarised on the Nautilus museum site; a recollection, not a dated log.")
e("1957-10-04", "Friday 4 October 1957", "day", "eisenhower", "Washington",
  "Sputnik in orbit; the Pole becomes a national priority",
  "The Soviet Union launched the first artificial satellite a few weeks after Nautilus came home. With the first US Vanguard attempts then failing, the White House wanted a success it could show. In the months after, Eisenhower approved top-secret orders for Nautilus to try again from the Pacific side.",
  "approx", "American Heritage (2018); USNI Naval History (2008); JSTOR Daily. Date of the President's approval not pinned; entry placed on Sputnik's launch.")

# 1958 spring
e("1958-04-25", "Friday 25 April 1958", "day", "anderson", "New London, Connecticut",
  "West through Panama, without saying why",
  "Nautilus left New London for the Pacific by way of the Panama Canal, with stops at San Diego, San Francisco and Seattle. Officially it was a routine visit to the West Coast. In Seattle, crewmen in civilian clothes bought 130 quarts of a commercial radiator sealant at petrol stations to stop a leak in the condenser system.",
  "verified", "DANFS (25 April 1958); USNI Naval History (2008) on the sealant.")
e("1958-06-09", "Monday 9 June 1958", "day", "anderson", "Seattle, Washington",
  "Operation Sunshine begins in secret from Seattle",
  "The ship sailed north from Seattle for the Bering Strait. Her hull numbers were painted over to hide her identity.",
  "verified", "DANFS (9 June 1958); NHHC news (2022); USNI (numbers painted over). The UPI release of 8 August gives 5 June.")
e("1958-06-19", "Thursday 19 June 1958", "day", "anderson", "Chukchi Sea, north of the Bering Strait",
  "Ice keels in shallow water force a retreat",
  "In the Chukchi Sea the ship found drift ice hanging far deeper than expected, with one huge block reaching down 63 feet, in water so shallow that she was squeezed between ice and sea floor with about 20 feet to spare below. Anderson reluctantly turned back.",
  "verified", "DANFS (19 June, 'deep draft ice' in shallow waters); USNI Naval History (2008) for 63 feet and 20 feet.")
e("1958-06-28", "Saturday 28 June 1958", "day", "anderson", "Pearl Harbor, Hawaii",
  "Waiting in Pearl Harbor for the ice to retreat",
  "The ship reached Pearl Harbor to wait for the summer melt to push the ice edge north.",
  "verified", "DANFS (28 June 1958).")
e("1958-07-02", "Wednesday 2 July 1958", "day", "eisenhower", "The White House, Washington",
  "The press secretary notes a talk with the captain",
  "James Hagerty kept notes headed as a talk with the skipper of Nautilus (the file names him 'Robert'), made while the second attempt was still secret. The notes survive among his papers; the White House was already planning how the success, if it came, would be announced.",
  "approx", "Eisenhower Library, 'Notes on Talk with Commander Robert Anderson, USN, Skipper of the Nautilus', 2 July 1958, Hagerty Papers Box 7. The scanned text could not be read; content inferred from title and context.")
e("1958-07-15", "July 1958", "month", "lyon", "Over the Bering Strait from Kotzebue, Alaska",
  "Scouting the ice from a chartered plane under false names",
  "Anderson and Lyon flew to Alaska, Anderson travelling as 'Charles A. Henderson', and chartered a light aircraft at Kotzebue to look at the ice over the Bering Strait. They judged it not ideal but worth a try, and Anderson flew back to his ship.",
  "approx", "Althoff, Arctic Mission, as summarised on the Nautilus museum site. Exact date not found.")
e("1958-07-10", "July 1958 (recalled in 2023)", "month", "crew", "New London, Connecticut / Pearl Harbor",
  "A warning that Skate meant to race them",
  "Joe Degnan, an electrician who had left Nautilus during the spring and been reassigned to Skate, remembered realising that Skate's captain meant to try for the Pole from the Atlantic. He said he warned Anderson, who later told him that this was why Nautilus left a week early.",
  "approx", "Degnan, interviewed aged 89 by The Day, August 2023 (CT Office of Military Affairs). Sixty-five years after the event; unconfirmed by documents.")
e("1958-07-23", "Wednesday 23 July 1958", "day", "anderson", "Pearl Harbor, Hawaii",
  "Out of Pearl Harbor at night, 116 men aboard",
  "Under top-secret orders Nautilus left Pearl Harbor for the north with 116 men aboard, among them civilian scientists. The White House release later gave the departure as 11 p.m. Pacific Daylight Time.",
  "verified", "Submarine Force Museum history (NHHC); UPI 8 August 1958 (time, 116 crewmen); USNI gives 15 officers, 103 enlisted and four civilians.")

# Under the ice
e("1958-08-01", "Friday 1 August 1958, 5:37 p.m. PDT", "day", "anderson", "Barrow Sea Valley, off Point Barrow, Alaska",
  "Under the ice off Point Barrow, following a sea valley",
  "Off Point Barrow the ship dived into the Barrow Sea Valley, a trough on the sea bed between 300 and 1,200 feet deep that led out into the deep Arctic basin. From here there was no way up except through the ice or out the other side.",
  "verified", "UPI, 8 August 1958 (5:37 p.m. PDT; valley 300–1,200 feet); DANFS (1 August, Barrow Sea Valley).")
e("1958-08-01", "1–5 August 1958", "range", "lyon", "Aboard Nautilus, Arctic Basin",
  "The upward sonar draws the underside of the ice",
  "Lyon's upward-beamed sonar recorded the depth of the ice along most of the track to the Greenland Sea. Re-analysed in 1988, the record gives an average draft of about 3.7 metres, with more than 260 keels running off the 16.8-metre scale of the paper chart. Roughly a quarter of the route lay under thin, refrozen leads where a boat might have broken through.",
  "verified", "McLaren, Arctic 41:2 (1988), using the 1958 analogue recordings released by Lyon's laboratory.")
e("1958-08-03", "Sunday 3 August 1958, 2315 EDT", "day", "anderson", "Geographic North Pole, under the ice",
  "Countdown on the loudspeaker: the Pole at 2315",
  "Anderson spoke to the whole crew over the loudspeaker and counted down the last seconds as the navigators' instruments ran down to 90 degrees north. The Navy has kept his words to the crew. Beneath them the sounder showed 13,410 feet of water, nearly 2,000 feet more than expected.",
  "verified", "NHHC Today in History, 3 August; Submarine Force Museum history (11:15 p.m.); UPI (13,410 feet, 1,927 more than expected).",
  "For the world, our country, and the Navy - the North Pole.")
e("1958-08-03", "3 August 1958 (recalled in 2023)", "day", "crew", "Aboard Nautilus, under the Pole",
  "Like waiting for Christmas, and then it was over",
  "John Yuill, a teenager when he joined the boat, remembered the long build-up and then how the moment was over almost before it began, like a child waiting for Christmas morning. Sixty-five years later he said he still stood in awe of the men he had served with.",
  "approx", "Yuill, interviewed aged 85 by The Day, August 2023 (CT Office of Military Affairs).")
e("1958-08-03", "Sunday 3 August 1958", "day", "anderson", "Aboard Nautilus, Arctic Ocean",
  "A letter to the woman who launched the ship",
  "The captain wrote to Mamie Eisenhower, who had sponsored the ship's launching in 1954, with a letter dated the day of the crossing. It survives in her personal papers.",
  "approx", "Eisenhower Library: letter, W. R. Anderson to Mamie Eisenhower, 3 August 1958 (Mamie Eisenhower Papers, Box 2). The scan could not be read; contents not verified.")
e("1958-08-05", "Tuesday 5 August 1958, 6:54 a.m. PDT", "day", "anderson", "Greenland Sea, northeast of Greenland",
  "Out from under the ice: 'Nautilus 90 North'",
  "After 96 hours and 1,830 miles under the pack, the ship came out into the Greenland Sea only about ten miles from where her navigators had reckoned. A signal went out to Washington with the news.",
  "verified", "UPI (6:54 a.m. PDT, 1,830 miles); AP in Michigan Daily, 13 August (ten miles); Nautilus museum site and The Day (message). NHHC news (2022) gives 7 August.",
  "Nautilus 90 North.")
e("1958-08-07", "c. 7 August 1958", "day", "anderson", "Off Iceland; Reykjavik; Washington",
  "Lifted by helicopter off Iceland and flown to Washington",
  "Near Iceland a helicopter took Anderson off the ship to Reykjavik, and a Navy transport flew him to Washington, while the executive officer, Frank Adams, took Nautilus on toward England.",
  "approx", "Nautilus museum site (in Iceland 7 August); USNI (helicopter to Reykjavik); UPI (Adams in command).")

# 8 August
e("1958-08-08", "Friday 8 August 1958, 2:00 p.m. EDT", "day", "eisenhower", "The White House, Washington",
  "The secret is released, with a medal and a citation",
  "At 2 p.m. the White House released the news, with the captain present. Eisenhower gave Anderson the Legion of Merit and awarded the ship the Presidential Unit Citation, the first given in peacetime. Both citations spoke of a future sea route for nuclear cargo submarines under the ice.",
  "verified", "Press release and citations, 8 August 1958 (generalstaff.org transcription; Eisenhower Library Hagerty Papers); DANFS (first in peacetime).",
  "the first voyage in history across the top of the world")
e("1958-08-08", "Friday 8 August 1958", "day", "anderson", "The White House press room, Washington",
  "Ice 10 to 15 feet thick; cruising 400 feet down",
  "At a news conference with Hagerty, Anderson gave the figures: ice 10 to 15 feet thick, a little thinner than in winter; the ship cruising more than 400 feet below it at about 20 knots; unknown undersea mountain ranges found on the way. He admitted the 1957 attempt had come within 180 miles before it ran into difficulties.",
  "verified", "UPI, 8 August 1958; Eisenhower Library: News Conference, Anderson and Hagerty (Hagerty Papers Box 52).")
e("1958-08-08", "Friday 8 August 1958", "day", "rickover", "Washington",
  "A telegram to the admiral who was not invited",
  "Anderson sent Rickover a telegram reporting the mission complete; it is filed in the White House naval aides' records. Rickover himself was not asked to the White House ceremony that afternoon, an omission members of Congress and the press complained about within days.",
  "verified", "Eisenhower Library: telegram, Anderson to Rickover, 8 August 1958 (Beach and Aurand Records Box 24); UPI in Medford Tribune, 21 August 1958 (not invited to the 8 August ceremonies).")
e("1958-08-09", "Saturday 9 August 1958", "day", "press", "New York and across the US",
  "Front pages: the submarine that out-Sputniked the Soviets",
  "The New York Times put the story on the front page above the fold, and papers across the country ran the White House times and figures: Honolulu to the Atlantic, four days under the ice, 13,410 feet of water at the Pole. Commentators set it at once against Sputnik.",
  "verified", "JSTOR Daily (NYT front page, 9 August); UPI, 8 August 1958; Reno Gazette-Journal, 9 August, p. 1 (per Newspapers.com).")
e("1958-08-11", "Monday 11 August 1958 (night)", "day", "calvert", "North Pole, under the ice",
  "Skate crosses the Pole eight days after Nautilus",
  "Skate, sailing from New London by the Atlantic side, passed beneath the Pole on Monday night, eight days after Nautilus. Unlike Nautilus, she was looking for openings in the ice and would surface again and again in the pack.",
  "verified", "AP in Michigan Daily, 13 August 1958 ('Monday night', eight days after Nautilus); DANFS (second ship to reach the Pole).")
e("1958-08-12", "Tuesday 12 August 1958", "day", "anderson", "Portland, Dorset, England",
  "Portland in sunshine: the citation read on deck",
  "After 8,147 miles from Pearl Harbor and 19 days without seeing land, Nautilus docked at Portland to crowds and bands, flying a new flag reading 'Submerged Polar Transit, Nautilus, 1958'. Anderson, flown back across the Atlantic, stood on deck while Ambassador John Hay Whitney read the Presidential Unit Citation.",
  "verified", "AP dateline Portland in Michigan Daily, 13 August 1958; DANFS (citation presented by Ambassador Whitney at Portland).")
e("1958-08-12", "12–13 August 1958", "range", "eisenhower", "In the air over Philadelphia, bound for New York",
  "Told of Skate in flight; the President 'very pleased'",
  "Eisenhower was told of Skate's crossing while flying toward New York, where he was to address the United Nations on the Middle East. Hagerty said the President was very pleased, though he had expected the news.",
  "approx", "AP in Michigan Daily, 13 August 1958. The exact day of the flight is uncertain from the dispatch.",
  "very pleased")
e("1958-08-12", "c. 12 August 1958", "day", "congress", "US Senate, Washington",
  "A Connecticut senator salutes a 'one-two punch'",
  "Senator Prescott Bush of Connecticut, where both submarines had been built, praised the Navy on the Senate floor for the two polar crossings in little more than a week, Nautilus and then Skate.",
  "approx", "AP in Michigan Daily, 13 August 1958; Congressional Record, August 1958 (page not checked).",
  "this one-two punch")
e("1958-08-14", "Thursday 14 August 1958", "day", "calvert", "Drift station Alpha, about 85°N 136°W",
  "Skate surfaces beside the scientists on drift station Alpha",
  "Skate found the US Air Force's drifting ice station Alpha and surfaced in an opening nearby at about 85° north, 136° west, the meeting of a submarine and a camp on the floating ice. Covers postmarked for the occasion survive in collectors' hands.",
  "approx", "Polar philately page on Project Ice Skate (rendezvous 14 August 1958, 85°N 136°W); NavSource photo of Skate moored at Alpha (undated).")
e("1958-08-14", "Thursday 14 August 1958", "day", "allies", "West Germany (Adenauer on holiday)",
  "Adenauer sends congratulations from his holiday",
  "Chancellor Adenauer wrote that he had only just learned the details because he was on holiday, and congratulated the President on a new achievement of the American pioneer spirit. Eisenhower answered on 18 August that the feat would benefit the whole free world.",
  "verified", "American Presidency Project: exchange of messages, 14 and 18 August 1958.")
e("1958-08-11", "Monday 11 August 1958", "day", "allies", "Paris",
  "De Gaulle's message, released by the White House",
  "The White House released a message from the head of the French government, Charles de Gaulle, about the voyage. The Italian premier Fanfani's exchange followed on 18 August, part of a wave of allied congratulation the administration was glad to publish.",
  "approx", "Eisenhower Library: press release, 11 August 1958 (Beach and Aurand Records Box 24) and Fanfani press release, 18 August 1958. Contents not read.")
e("1958-08-20", "Wednesday 20 August 1958", "day", "congress", "Washington",
  "Senators press for Rickover's third star",
  "Members of Congress welcomed the President's choice of Rickover as his personal representative at the Nautilus homecoming, reported as a way of making amends for the White House ceremony. Senators Clinton Anderson and Henry Jackson pressed the Navy not to delay his promotion to vice admiral, which Navy Secretary Gates had said would take a little while.",
  "verified", "UPI (Washington) in Medford Tribune, 21 August 1958.")
e("1958-08-23", "Saturday 23 August 1958", "day", "calvert", "Bergen, Norway",
  "Skate comes in to Bergen",
  "Skate reached Bergen after ten days under the ice, nine surfacings and more than 2,400 miles beneath the pack. It was the port from which the first Nautilus had been towed out to be scuttled 27 years before.",
  "verified", "DANFS Skate II (23 August 1958; figures); APS chronology (1931 scuttling off Bergen).")
e("1958-08-25", "Monday 25 August 1958", "day", "rickover", "New York harbour",
  "Rickover boards Nautilus as the President's representative",
  "Rickover went aboard Nautilus as Eisenhower's personal representative to bring the crew New York's greetings, a role reported as partly making up for the earlier snub. The same week Congress voted him a gold medal, and the Jewish press noted suspicions that prejudice lay behind the slights, which the Navy denied.",
  "approx", "JTA, 26 August 1958. The day of boarding is inferred from the dispatch date.")
e("1958-08-27", "c. 27 August 1958", "day", "press", "Lower Broadway, New York",
  "Ticker tape for a submarine crew",
  "New York gave the crew a ticker-tape parade and the city presented medallions to Anderson and Rickover. A 25-ship escort had brought the submarine into the harbour, and the crew were later taken to Yankee Stadium.",
  "approx", "JTA, 26 August 1958 (medallions 'the following day'); connecticuthistory.org (escort); CT Office of Military Affairs (Yankee Stadium). Parade date not confirmed from a dated report.")
e("1958-08-29", "Friday 29 August 1958", "day", "anderson", "New London, Connecticut",
  "Home up the Thames River to New London",
  "Nautilus came up the Thames River and berthed at New London, back where the 1957 attempt had started a year and ten days before. She had gone halfway round the world to reach the Pole from the far side.",
  "verified", "DANFS (29 August 1958).")
e("1958-09-01", "September 1958", "month", "socialist", "London",
  "'The Nautilus and the Sputnik': a dissent from London",
  "Writing in the Socialist Standard, 'H.' noted the cost, nearly £13 million, and the captain's talk of a commercial sea route, but argued that the military meaning mattered more: submarines carrying missiles could now threaten Russia's Arctic coast. He set the voyage beside British talk of a Sputnik of its own and called both products of national rivalry.",
  "verified", "Socialist Standard no. 649, September 1958.")
e("1958-11-30", "Sunday 30 November 1958", "day", "wilkins", "Framingham, Massachusetts",
  "Wilkins dies; his ashes are kept for the Pole",
  "Wilkins died in Massachusetts a few months after the two submarines had followed the route he had tried in 1931. He had visited Calvert aboard Skate during 1958. His ashes were kept for Skate's next voyage north.",
  "approx", "Date of death from standard biographies (not re-checked); visit to Skate per Evening Star caption, 3 April 1959, on NavSource.")
e("1959-03-17", "Tuesday 17 March 1959", "day", "calvert", "North Pole, surfaced through the ice",
  "Skate breaks through at the Pole and scatters Wilkins's ashes",
  "Sent north in the cold of late winter, when the ice is thickest, Skate broke through at the Pole, the first submarine to surface there. Calvert conducted a service and Wilkins's ashes were scattered. On this voyage she ran 3,900 miles under the pack and surfaced ten times. His message home said it in a line.",
  "verified", "DANFS Skate II (17 March 1959; 3,900 miles; ten surfacings); Evening Star, 28 March 1959, quoting Calvert's message (NavSource); APS exhibit.",
  "the ashes of Sir Hubert Wilkins were scattered at the North Pole")

C = chapter["claims"]
def c(date, disp, eye, claim, form, ev, conf):
    C.append({"date_iso": date, "date_display": disp, "eye": eye, "claim": claim, "form": form, "evidence": ev, "confidence": conf})

c("1931-08-28", "28 August 1931", "wilkins", "Wilkins's Nautilus reaches 81°59′N at the pack edge, on the surface; a dive under a floe about 3 ft (0.9 m) thick follows on 31 August", "report", "APS chronology of the 1931 expedition", "verified")
c("1955-01-17", "17 January 1955, 1100", "wilkinson", "First ship to move under nuclear power ('underway on nuclear power')", "log", "DANFS Nautilus IV", "verified")
c("1955-05-10", "May 1955", "wilkinson", "1,381 miles submerged, New London to Puerto Rico, in 89.8 hours: the longest submerged passage to that date", "report", "DANFS Nautilus IV", "verified")
c("1957-09-01", "1 September 1957", "anderson", "Runs north under the pack at 300–500 ft (90–150 m)", "memoir", "Althoff, Arctic Mission, via the Nautilus museum site", "approx")
c("1957-09-04", "4 September 1957", "anderson", "Turns back at about 87°N, some 180 miles (about 290 km) from the Pole, after both gyrocompasses fail", "report", "UPI 8 Aug 1958 (Anderson's own '180 miles'); Earth Magazine (87°N)", "approx")
c("1958-06-19", "19 June 1958", "anderson", "Chukchi Sea: an ice block reaching 63 ft (19 m) down; about 20 ft (6 m) left between keel and sea floor; ice to about 60 ft (18 m) below the surface in the Bering Strait", "report", "USNI Naval History (2008); DANFS ('deep draft ice')", "approx")
c("1958-08-01", "1 August 1958, 5:37 p.m. PDT (0037 GMT 2 Aug)", "anderson", "Dives under the ice in the Barrow Sea Valley, 300–1,200 ft (90–365 m) deep, off Point Barrow", "report", "White House release via UPI, 8 August 1958", "verified")
c("1958-08-03", "3 August 1958, 2315 EDT (0315 GMT 4 Aug)", "anderson", "First ship at the geographic North Pole; sounding 13,410 ft (4,087 m), 1,927 ft (587 m) deeper than charted", "report", "DANFS; UPI 8 August 1958", "verified")
c("1958-08-03", "3 August 1958", "anderson", "Ice overhead 10–15 ft (3–4.6 m) thick; ship cruising more than 400 ft (122 m) down", "report", "Anderson's press conference, UPI 8 August 1958", "verified")
c("1958-08-01", "1–5 August 1958 (analysed 1988)", "lyon", "Mean ice draft 3.68 m (12.1 ft); deepest keel measured 20.47 m (67 ft), with 260+ keels off the 16.8 m (55 ft) chart scale and some estimated at 30–38 m (98–125 ft)", "report", "McLaren, Arctic 41:2 (1988), from Lyon's 1958 recordings; Lyon's own 1961 figures were higher", "verified")
c("1958-08-05", "5 August 1958, 6:54 a.m. PDT (1354 GMT)", "anderson", "Surfaces in the Greenland Sea after 96 hours and 1,830 statute miles (about 1,590 nautical miles, 2,945 km) under the ice", "report", "UPI 8 August 1958; DANFS (96 hours, 1,830 miles)", "verified")
c("1958-08-11", "11 August 1958", "calvert", "Skate becomes the second ship to reach the North Pole, eight days after Nautilus", "newspaper", "AP in Michigan Daily, 13 August 1958; DANFS Skate II", "verified")
c("1958-08-12", "12 August 1958", "anderson", "8,147 miles from Pearl Harbor to Portland, England, 19 days without seeing land", "newspaper", "AP in Michigan Daily, 13 August 1958", "verified")
c("1958-08-23", "10–23 August 1958", "calvert", "Skate: ten days under the ice, nine surfacings, more than 2,400 miles (3,860 km) beneath the pack", "report", "DANFS Skate II", "verified")
c("1959-03-17", "17 March 1959", "calvert", "Skate is the first submarine to surface at the North Pole, in winter; 3,900 miles (6,280 km) under the pack, ten surfacings", "report", "DANFS Skate II", "verified")

chapter["claims"].sort(key=lambda x: x["date_iso"])

chapter["convergences"] = [
  {"date": "1957-09-04", "label": "The first attempt turns back", "eyes": ["anderson", "lyon"],
   "note": "The captain's decision is a matter of instruments and fuses; the scientist's memory is of a boat where every direction was south. A year later Anderson told reporters only that there had been some difficulties."},
  {"date": "1958-08-03", "label": "Under the Pole at 2315 EDT", "eyes": ["anderson", "crew", "lyon"],
   "note": "The captain's words over the loudspeaker became the Navy's record; a teenage crewman remembered how quickly it was over; Lyon's sonar kept drawing the ice overhead and the depth below."},
  {"date": "1958-08-08", "label": "The White House releases the secret", "eyes": ["eisenhower", "anderson", "rickover"],
   "note": "The President pinned on a medal and read a citation about future cargo submarines; the captain gave the press the depths and thicknesses; the man who built the reactor got a telegram and no invitation."},
  {"date": "1958-08-12", "label": "Portland and the second crossing", "eyes": ["anderson", "calvert", "eisenhower", "congress"],
   "note": "On the day Nautilus docked in England to bands, Skate's crossing became news; the President heard of it in the air and a Connecticut senator claimed both boats for his state."},
  {"date": "1958-08-14", "label": "Ice camp and chancellery", "eyes": ["calvert", "allies"],
   "note": "Skate surfaced beside a camp of scientists drifting on the pack on the same day that Adenauer, on holiday, wrote to congratulate the President; the voyage was exploration and diplomacy at once."},
  {"date": "1958-08-25", "label": "The New York welcome", "eyes": ["rickover", "press", "congress"],
   "note": "Congress had pressed for Rickover's promotion; he came aboard as the President's representative; the city gave the crew ticker tape. Recognition for the builder came after a public quarrel about it."},
  {"date": "1958-09-01", "label": "Two readings of the voyage", "eyes": ["socialist", "press"],
   "note": "American papers wrote of a new sea route and a reply to Sputnik; the London socialist monthly saw missiles off Russia's Arctic coast."},
  {"date": "1959-03-17", "label": "Wilkins at the Pole", "eyes": ["calvert", "wilkins"],
   "note": "The man whose dive under a three-foot floe failed in 1931 reached the Pole as ashes carried by a nuclear submarine that broke through the winter ice."}
]

chapter["ties"] = [
  {"a": "anderson", "b": "wilkinson", "kind": "met", "note": "Successive commanding officers of Nautilus: Wilkinson took her to sea on nuclear power in 1955, Anderson took over in 1957."},
  {"a": "anderson", "b": "lyon", "kind": "met", "note": "Captain and chief scientist on both under-ice voyages; they flew together over the Arctic in 1957 and over the Bering Strait in 1958, Anderson under a false name."},
  {"a": "anderson", "b": "rickover", "kind": "met", "note": "Rickover's office chose and supervised Nautilus officers; he doubted the Arctic venture. Anderson telegraphed him on 8 August 1958 that the mission was complete."},
  {"a": "anderson", "b": "eisenhower", "kind": "met", "note": "Eisenhower gave Anderson the Legion of Merit at the White House on 8 August 1958; Anderson had written to Mrs Eisenhower, the ship's sponsor, on the day of the crossing."},
  {"a": "anderson", "b": "calvert", "kind": "opposite sides", "note": "Rival captains in the same submarine force, racing for the same Pole from opposite oceans in the same month; Nautilus got there first by eight days."},
  {"a": "crew", "b": "calvert", "kind": "met", "note": "Joe Degnan moved from Nautilus to Calvert's Skate in 1958 and, by his own account, warned Anderson of Skate's plans."},
  {"a": "calvert", "b": "wilkins", "kind": "met", "note": "Wilkins visited Calvert aboard Skate in 1958; in March 1959 Calvert conducted the service at which his ashes were scattered at the Pole."},
  {"a": "wilkins", "b": "anderson", "kind": "influenced", "note": "The 1958 Nautilus followed the course Wilkins had planned for his own Nautilus in 1931, and the Navy had asked Wilkins in 1947 to write up his expedition."},
  {"a": "lyon", "b": "calvert", "kind": "met", "note": "A Woods Hole archive caption of Skate's surfacing at the Pole names Dr W. K. Lyon, and the Navy photograph of that surfacing is credited to his Arctic Submarine Laboratory."},
  {"a": "eisenhower", "b": "allies", "kind": "mentioned", "note": "The White House released Adenauer's, de Gaulle's and Fanfani's congratulations and Eisenhower's replies within ten days of the announcement."},
  {"a": "eisenhower", "b": "rickover", "kind": "mentioned", "note": "Left out of the ceremony of 8 August, Rickover was then named the President's personal representative for the New York homecoming."},
  {"a": "congress", "b": "rickover", "kind": "influenced", "note": "Senators pressed the Navy to promote Rickover and Congress voted him a gold medal in August 1958."},
  {"a": "socialist", "b": "press", "kind": "opposite sides", "note": "The same figures read two ways: a commercial sea route and a reply to Sputnik for the American papers, a missile route to Russia's coast for the London monthly."}
]

chapter["threads_out"] = [
  {"to": "v3:north-pole", "note": "Peary claimed the Pole on foot in April 1909, and that chapter follows the long dispute over whether he reached it. Nautilus fixed 90 degrees north by inertial navigation on 3 August 1958; Skate surfaced there in March 1959."},
  {"to": "v7:rockets", "note": "The rockets chapter ends with Sputnik 1 on 4 October 1957, a few weeks after Nautilus's failed first attempt. The satellite and the failed Vanguard launches that followed are why Eisenhower ordered the second attempt and kept it secret until it succeeded."},
  {"to": "trieste-1960", "note": "Waldo Lyon's Navy Electronics Laboratory in San Diego, which read the ice for Nautilus, built a test pool that was also used for equipment for deep-submergence craft such as Trieste. The same Navy laboratory served both voyages, under the Arctic ice and to the floor of the Pacific."},
  {"to": "turtle-1776", "note": "The preserved Nautilus is the centrepiece of the Submarine Force Library and Museum at Groton, Connecticut, which tells the Turtle's story as the first chapter of American submarine history."}
]

chapter["images"] = [
  {"url": "https://history.navy.mil/our-collections/photography/numerical-list-of-images/nara-series/usn/usn-1030000/usn-1037146-uss-nautilus--ssn-571--passes-under-polar-ice-pack.html",
   "title": "Control room of USS Nautilus under the polar ice, August 1958",
   "caption": "The watch keeping exact course and depth as the ship passes under the ice cap. A Navy photograph from the voyage, held in the USS Nautilus Photo Collection.",
   "date": "August 1958", "credit": "US Navy, USN 1037146; Naval History and Heritage Command"},
  {"url": "https://history.navy.mil/our-collections/photography/numerical-list-of-images/nara-series/usn/usn-1030000/usn-1037077-uss-nautilus--ssn-571--.html",
   "title": "Checking position on the inertial navigation system",
   "caption": "A crewman checks the ship's position on the inertial navigation system during the final approach to the Pole. The archive dates the photograph 12 August 1958, but the approach to the Pole was on 3 August, so the date is the archive's, not the event's.",
   "date": "August 1958", "credit": "US Navy, USN 1037077; Naval History and Heritage Command"},
  {"url": "https://www.eisenhowerlibrary.gov/sites/default/files/research/online-documents/uss-nautilus/map.pdf",
   "title": "Map of the USS Nautilus voyage under the polar ice pack",
   "caption": "The route as the White House press office filed it in August 1958, from the Bering Strait across the Pole to the Greenland Sea.",
   "date": "1958", "credit": "James C. Hagerty Papers, Eisenhower Presidential Library (NAID 12006958)"},
  {"url": "https://www.eisenhowerlibrary.gov/sites/default/files/research/online-documents/uss-nautilus/program.pdf",
   "title": "Launching programme, 21 January 1954",
   "caption": "General Dynamics' printed programme for the launch of Nautilus, sponsored by Mamie Eisenhower.",
   "date": "1954", "credit": "Arthur L. Minnich Papers, Eisenhower Presidential Library (NAID 7542679)"},
  {"url": "https://amphilsoc.org/exhibits/nautilus/intro.htm",
   "title": "Crew of the 1931 Nautilus on an ice floe",
   "caption": "Wilkins's men on the pack beside their converted submarine, from the expedition photographs held by the American Philosophical Society.",
   "date": "1931", "credit": "American Philosophical Society"},
  {"url": APS_POLE,
   "title": "The Skate surfacing through ice",
   "caption": "The American Philosophical Society's exhibit page on the nuclear Nautilus and on Skate surfacing through the ice, the voyage that carried Wilkins's ashes to the Pole.",
   "date": "1958–1959", "credit": "American Philosophical Society exhibit (photograph from US Navy sources)"}
]

chapter["further"] = [
  {"title": "DANFS: Nautilus IV (SSN-571)", "url": DANFS_N},
  {"title": "DANFS: Skate II (SSN-578)", "url": DANFS_S},
  {"title": "Eisenhower Presidential Library: USS Nautilus online documents", "url": IKE},
  {"title": "A. S. McLaren, 'Analysis of the Under-Ice Topography in the Arctic Basin as Recorded by the USS Nautilus during August 1958', Arctic 41:2 (1988)", "url": MCLAREN},
  {"title": "Naval History (USNI), August 2008: 'Out-Sputniking the Soviets'", "url": USNI},
  {"title": "Edwin S. Grosvenor, 'Secret Race to the Pole', American Heritage 63:1 (2018)", "url": AMH},
  {"title": "American Philosophical Society: The 1931 Wilkins Nautilus expedition (online exhibit)", "url": APS_POLE},
  {"title": "Submarine Force Library and Museum: History of USS Nautilus", "url": "https://www.history.navy.mil/content/history/museums/subforce/about-us/history.html"}
]

chapter["entries"].sort(key=lambda x: x["date_iso"])
json.dump(chapter, open(OUT, "w"), ensure_ascii=False, indent=1)

# checks
ids = {x["id"] for x in chapter["eyes"]}
for x in chapter["entries"]:
    assert x["eye"] in ids, x
    q = x["quote"]
    assert len(q.split()) <= 12, q
for x in chapter["claims"]:
    assert x["eye"] in ids
for x in chapter["convergences"]:
    for y in x["eyes"]:
        assert y in ids, y
for x in chapter["ties"]:
    assert x["a"] in ids and x["b"] in ids
for x in chapter["eyes"]:
    assert len(x["short"]) <= 16, x["short"]
print(len(chapter["eyes"]), len(chapter["entries"]), len(chapter["claims"]), len(chapter["convergences"]), len(chapter["ties"]))
