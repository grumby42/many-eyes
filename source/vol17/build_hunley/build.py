import json

OUT = "/tmp/claude-0/-home-claude/fa284f55-6839-573e-8ba4-d29a7355a349/scratchpad/vol17/ch-hunley-1864.json"

NHHC_DOCS = "https://history.navy.mil/research/library/online-reading-room/title-list-alphabetically/s/the-sinking-of-the-uss-housatonic-by-the-submarine-css-h-l-hunley.html"
INQ = "https://www.vernianera.com/Hunley/Housatonic-Inquiry.html"
CONTEXT = "https://history.navy.mil/research/underwater-archaeology/sites-and-projects/ship-wrecksites/hl-hunley/the-h-l-hunley-in-historical-context.html"
SHIPHIST = "https://www.history.navy.mil/research/histories/ship-histories/confederate_ships/h-l-hunley.html"
ALEX = "https://navyandmarine.org/ondeck/1862submarineboats.htm"
HLETTER = "https://www.history.navy.mil/research/library/manuscripts/h/h-l-hunley.html"
EOA = "https://encyclopediaofalabama.org/article/h-l-hunley/"
DUKE = "https://today.duke.edu/2017/08/confederate-submarine-crew-killed-their-own-weapon"
FOH_SINK = "https://www.hunley.org/the-hunleys-sinkings/}}"
FOH_DIXON = "https://www.hunley.org/?p=6410"
PD = "https://pddoc.com/skedaddle/026a/"

def pd(n):
    return PD + "hunley%03d.htm" % n

eyes = [
 {"id": "mcclintock", "short": "McClintock", "name": "James R. McClintock",
  "life": "c. 1829–1879", "role": "Mississippi river-boat captain and engineer; co-designer of the Pioneer (New Orleans), the American Diver and the Hunley (Mobile)",
  "side": "Confederate private builders (with Baxter Watson and Horace Hunley)", "where": "Mobile, then briefly Charleston in August 1863; after the war Halifax and Boston",
  "lat": 30.694, "lon": -88.043,
  "waypoints": [{"lat": 29.951, "lon": -90.071, "label": "New Orleans, Pioneer 1862"}, {"lat": 30.694, "lon": -88.043, "label": "Mobile, Park & Lyons 1863"}, {"lat": 32.776, "lon": -79.931, "label": "Charleston, August 1863"}, {"lat": 44.649, "lon": -63.575, "label": "Halifax, October 1872"}],
  "vantage": 1, "vantage_label": "designer and builder",
  "form": "letter (undated, c. 1871) and a narrative recorded by Royal Navy officers (1872)", "language": "English",
  "authenticity": "His letter to Matthew F. Maury is undated and catalogued c. 1871 (Maury papers, Library of Congress). His 1872 narrative survives in a report by Royal Navy officers at Halifax dated 21 October 1872 (UK National Archives, ADM 1/6236). Both are post-war, written by a man offering his designs for sale.",
  "bio": "McClintock and Baxter Watson built the Pioneer in New Orleans and, after the city fell in April 1862, moved to Mobile with their backer Horace Hunley. He tried electric and other engines before settling on hand power. He went to Charleston with the boat in August 1863 and later tried to sell submarine designs to the Royal Navy; he died in an explosion in Boston Harbor in 1879.",
  "sources": [{"title": "US Navy, 'The H. L. Hunley in Historical Context' (cites the Maury letter and the 1872 Admiralty file)", "url": CONTEXT}]},
 {"id": "hunley", "short": "Hunley", "name": "Horace Lawson Hunley",
  "life": "1823–1863", "role": "Louisiana lawyer, customs official and planter, aged 39; financier of the three submarines",
  "side": "Confederate private backers", "where": "Mobile; Camp near Enterprise, Mississippi (August 1863); Charleston from September 1863",
  "lat": 32.776, "lon": -79.931,
  "waypoints": [{"lat": 30.694, "lon": -88.043, "label": "Mobile, 1863"}, {"lat": 32.174, "lon": -88.818, "label": "Camp near Enterprise, Miss., 15 Aug 1863"}, {"lat": 32.776, "lon": -79.931, "label": "Charleston, Sept–Oct 1863"}],
  "vantage": 0, "vantage_label": "backer, then commander of the boat",
  "form": "dated letter", "language": "English",
  "authenticity": "His autograph letter of 15 August 1863 to McClintock is held by the Navy Department Library (Naval History and Heritage Command). Unpublished before 1929; paraphrased here.",
  "bio": "Born in Tennessee in 1823, Hunley paid for the boats and pressed for the Charleston venture. After the first sinking he asked for the boat back, was given charge of it on 21 September 1863, and brought a crew from the Mobile machine shop. He died with seven others on 15 October 1863; the boat was named for him afterwards.",
  "sources": [{"title": "NHHC Navy Department Library: H. L. Hunley letter to McClintock, 15 August 1863", "url": HLETTER}, {"title": "NHHC ship history: H. L. Hunley", "url": SHIPHIST}]},
 {"id": "alexander", "short": "Alexander", "name": "William A. Alexander",
  "life": "dates uncertain (active 1862–1903)", "role": "Engineer at the Park & Lyons machine shop, Mobile; lieutenant, 21st Alabama Infantry; Dixon's partner in training the last crew",
  "side": "Confederate (Mobile builders)", "where": "Mobile; Mount Pleasant and Battery Marshall near Charleston (late 1863 to 5 Feb 1864); Mobile after",
  "lat": 32.794, "lon": -79.862,
  "waypoints": [{"lat": 30.694, "lon": -88.043, "label": "Mobile, building 1863"}, {"lat": 32.794, "lon": -79.862, "label": "Mount Pleasant, winter 1863–64"}, {"lat": 30.694, "lon": -88.043, "label": "Recalled to Mobile, Feb 1864"}],
  "vantage": 1, "vantage_label": "builder and crew trainer, writing 38 years later",
  "form": "memoir (written later)", "language": "English",
  "authenticity": "'The Work of Submarine Boats', signed W. A. Alexander, Mobile, June 1902, Southern Historical Society Papers vol. 30 (1902), pp. 164–174; a version appeared in the New Orleans Picayune in 1902. Written from memory: his boat dimensions and his account of the first Charleston losses do not match the 1863 record.",
  "bio": "Alexander helped build the boat and its spar and drilled the final crew with Dixon through the winter of 1863–64. Orders of 5 February 1864 sent him back to Mobile to build a repeating gun, so he was not at Charleston on the 17th. His 1902 account is the main inside source for daily life in the boat, and also a lesson in how memory shifts numbers.",
  "sources": [{"title": "W. A. Alexander, 'The Work of Submarine Boats', SHSP vol. 30 (1902), transcribed", "url": ALEX}]},
 {"id": "dixon", "short": "Dixon", "name": "George E. Dixon",
  "life": "c. 1837–1864", "role": "First lieutenant, Company E, 21st Alabama Infantry; former steamboat engineer; commander of the Hunley from December 1863",
  "side": "Confederate Army", "where": "Mobile; Mount Pleasant; Battery Marshall, Sullivan's Island; at sea off Charleston, 17 February 1864",
  "lat": 32.774, "lon": -79.810,
  "waypoints": [{"lat": 35.15, "lon": -88.34, "label": "Shiloh, 6 April 1862"}, {"lat": 30.694, "lon": -88.043, "label": "Mobile, 1863"}, {"lat": 32.794, "lon": -79.862, "label": "Mount Pleasant, Dec 1863"}, {"lat": 32.774, "lon": -79.810, "label": "Battery Marshall, Breach Inlet"}, {"lat": 32.72, "lon": -79.77, "label": "Off Charleston bar, 17 Feb 1864"}],
  "vantage": 0, "vantage_label": "commander of the boat",
  "form": "dated letters", "language": "English",
  "authenticity": "His letter to Henry Willey of Mobile (printed by Friends of the Hunley; dated by editors to about 31 January 1864) survives; other notes are known only through Alexander's 1902 account. None published before 1929; paraphrased.",
  "bio": "Dixon was wounded at Shiloh on 6 April 1862, when a gold coin in his pocket deflected the ball. He conducted trials at Mobile and was given command of the Hunley at Charleston on 14 December 1863. For weeks he took the boat out from Breach Inlet on calm nights, waiting for weather and a target. His remains and the bent coin were recovered after the boat was raised in 2000.",
  "sources": [{"title": "Friends of the Hunley: Dixon's letter to Henry Willey", "url": FOH_DIXON}, {"title": "Special Orders No. 271, 14 Dec 1863 (OR)", "url": pd(42)}]},
 {"id": "beauregard", "short": "Beauregard HQ", "name": "Gen. P. G. T. Beauregard and his headquarters staff (Brig. Gen. Thomas Jordan, chief of staff)",
  "life": "Beauregard 1818–1893; Jordan 1819–1895", "role": "Commander of the Department of South Carolina, Georgia and Florida, and his chief of staff, under Union siege at Charleston",
  "side": "Confederate Army", "where": "Department headquarters, Charleston",
  "lat": 32.776, "lon": -79.931,
  "vantage": 2, "vantage_label": "commanders who ordered the boat into action",
  "form": "orders, telegrams and an operations journal", "language": "English",
  "authenticity": "Printed in the Official Records of the Union and Confederate Armies (Series 1, vols 26, 28, 35) and the Official Records of the Navies (Series 1, vol. 15), US Government Printing Office, 1889–1902. Beauregard's 1878 recollection of the boat is a later memoir and is not used for dated entries.",
  "bio": "Beauregard, who had opened the war at Fort Sumter, saw the boat as a defence against the ironclads besieging Charleston and had it brought from Mobile by rail. His headquarters wrote the orders that gave it to Payne, to Hunley and to Dixon, and kept the journal that recorded the second sinking. Its telegrams after 17 February move from hope to the near certainty that the crew was lost.",
  "sources": [{"title": "pddoc.com transcriptions of OR documents on the Hunley (index)", "url": PD + "name_to_page_index.htm"}, {"title": "Beauregard, 7 Aug 1863, 'Whitney's submarine boat' (OR)", "url": pd(55)}]},
 {"id": "olmstead", "short": "Olmstead", "name": "Charles H. Olmstead",
  "life": "1837–1926", "role": "Colonel, 1st Georgia Volunteers, commanding at Fort Johnson, James Island",
  "side": "Confederate Army", "where": "Fort Johnson, James Island, Charleston Harbor",
  "lat": 32.751, "lon": -79.900,
  "vantage": 1, "vantage_label": "post commander at the wharf where the boat first sank",
  "form": "daily reports", "language": "English",
  "authenticity": "His daily reports from Fort Johnson are printed in the Official Records of the Armies, Series 1, vol. 28, part 1 (1890).",
  "bio": "Olmstead had surrendered Fort Pulaski in 1862 and after exchange commanded at Fort Johnson during the siege of Charleston. His routine reports, mostly about enemy works and troop boats, include two sentences each on the submarine accident at his wharf.",
  "sources": [{"title": "Olmstead reports, 30–31 Aug 1863 (OR)", "url": pd(49)}]},
 {"id": "dantzler", "short": "Dantzler", "name": "Olin M. Dantzler",
  "life": "d. 1864", "role": "Lieutenant colonel, commanding Battery Marshall, Sullivan's Island",
  "side": "Confederate Army", "where": "Battery Marshall, by Breach Inlet, the Hunley's last base",
  "lat": 32.774, "lon": -79.810,
  "vantage": 1, "vantage_label": "commander of the battery the boat left from",
  "form": "report", "language": "English",
  "authenticity": "Report of 19 February 1864 with Beauregard's endorsement of 20 February, printed in both the Army and the Navy Official Records.",
  "bio": "Dantzler commanded the earthwork at the north end of Sullivan's Island where Dixon kept the boat in its last weeks. His short report is the last Confederate record of the boat in action, and it carries the question that has followed it since: what signal his men saw that night.",
  "sources": [{"title": "Report of Lt. Col. Dantzler, 19 Feb 1864 (ORN/OR)", "url": pd(34)}]},
 {"id": "dahlgren", "short": "Dahlgren", "name": "John A. Dahlgren",
  "life": "1809–1870", "role": "Rear admiral commanding the South Atlantic Blockading Squadron; ordnance inventor",
  "side": "United States Navy", "where": "Flagship Philadelphia off Morris Island and at Port Royal",
  "lat": 32.70, "lon": -79.88,
  "waypoints": [{"lat": 32.70, "lon": -79.88, "label": "Off Morris Island, Jan 1864"}, {"lat": 32.25, "lon": -80.67, "label": "Port Royal, Feb 1864"}],
  "vantage": 2, "vantage_label": "Union squadron commander",
  "form": "orders and reports", "language": "English",
  "authenticity": "Orders and numbered reports to Secretary Gideon Welles, printed in the Official Records of the Navies, Series 1, vol. 15 (1902), and reproduced by the Naval History and Heritage Command.",
  "bio": "Dahlgren had been warned of the 'Diver' by deserters a month before the attack and had ordered nets, fenders and boat patrols. He was away supporting the Florida expedition when the Housatonic sank. His reports turn quickly from loss to countermeasures and to the fear that cheap torpedo craft would wear down the blockade.",
  "sources": [{"title": "NHHC: Original US Navy documents on the sinking of the Housatonic", "url": NHHC_DOCS}, {"title": "Dahlgren Report No. 69, 19 Feb 1864", "url": pd(38)}]},
 {"id": "crosby", "short": "Crosby", "name": "John K. Crosby",
  "life": "dates not found", "role": "Acting master, USS Housatonic; officer of the deck on 17 February 1864",
  "side": "United States Navy", "where": "Quarterdeck of the Housatonic at anchor off Charleston",
  "lat": 32.72, "lon": -79.77,
  "vantage": 0, "vantage_label": "officer of the deck on the ship attacked",
  "form": "testimony (court of inquiry)", "language": "English",
  "authenticity": "Testimony of 26 February 1864, Housatonic court of inquiry, National Archives microcopy M273, roll 160, case 4345; transcribed by Rachel Lance (2016). His sighting is also summarised in Higginson's report of 18 February (ORN).",
  "bio": "Crosby was the first officer to see the boat and gave the orders that set the ship's last minutes in motion. As first witness he set the frame every later witness answered: an object like a plank or log, about 100 yards off, too close for the guns.",
  "sources": [{"title": "Housatonic court of inquiry transcript", "url": INQ}]},
 {"id": "flemming", "short": "Flemming", "name": "Robert F. Flemming",
  "life": "dates not found", "role": "Landsman, USS Housatonic; lookout on the starboard forecastle",
  "side": "United States Navy (enlisted)", "where": "Starboard forecastle of the Housatonic",
  "lat": 32.72, "lon": -79.77,
  "vantage": 0, "vantage_label": "rating on lookout",
  "form": "testimony (court of inquiry)", "language": "English",
  "authenticity": "Testimony of 1 March 1864, court of inquiry case 4345 (National Archives M273, roll 160), as transcribed by Rachel Lance.",
  "bio": "Flemming was one of the lowest-rated men aboard and one of the first to judge the object correctly. His testimony also records a blue light seen on the water after the sinking, the detail later read as the Hunley's signal to shore.",
  "sources": [{"title": "Housatonic court of inquiry transcript", "url": INQ}]},
 {"id": "higginson", "short": "Higginson", "name": "Francis J. Higginson",
  "life": "1843–1931", "role": "Lieutenant, executive officer of USS Housatonic, aged 20",
  "side": "United States Navy", "where": "Housatonic, then aboard USS Canandaigua",
  "lat": 32.72, "lon": -79.77,
  "vantage": 0, "vantage_label": "second in command of the ship attacked",
  "form": "report and testimony", "language": "English",
  "authenticity": "Report of 18 February 1864 to Dahlgren (ORN Series 1, vol. 15); testimony of 29 February 1864 (court of inquiry, case 4345).",
  "bio": "With Captain Pickering injured, Higginson wrote the ship's first official account from the Canandaigua the next day. He later rose to rear admiral. His report gave the Navy the image of a 'plank' in the water that recurs in nearly every Union account.",
  "sources": [{"title": "Report of Lieutenant Higginson, 18 Feb 1864 (ORN)", "url": pd(36)}, {"title": "Court of inquiry transcript", "url": INQ}]},
 {"id": "pickering", "short": "Pickering", "name": "Charles W. Pickering",
  "life": "1815–1888", "role": "Captain, commanding USS Housatonic",
  "side": "United States Navy", "where": "His cabin and quarterdeck; blown into the water; then USS Canandaigua",
  "lat": 32.72, "lon": -79.77,
  "vantage": 0, "vantage_label": "captain of the ship attacked",
  "form": "testimony (court of inquiry)", "language": "English",
  "authenticity": "Testimony taken aboard USS Canandaigua on 5 March 1864 (case 4345); his injuries are recorded in Green's and Higginson's reports of 18 February (ORN).",
  "bio": "Pickering was below at the table when the alarm came. He fired at the boat himself and was thrown overboard and badly bruised by the blast. Too hurt to report, he testified last, and his short answers carry the weight of the commander who lost his ship.",
  "sources": [{"title": "Court of inquiry transcript", "url": INQ}, {"title": "NHHC original documents (Green and Higginson reports)", "url": NHHC_DOCS}]},
 {"id": "press", "short": "Charleston press", "name": "The Charleston Daily Courier and the Charleston Mercury",
  "life": "Courier 1803–1873; Mercury 1822–1868", "role": "Charleston's two main daily newspapers under siege",
  "side": "Confederate civilian press", "where": "Charleston",
  "lat": 32.778, "lon": -79.931,
  "vantage": 2, "vantage_label": "city newspapers reporting from prisoners and reprints",
  "form": "newspaper", "language": "English",
  "authenticity": "Courier of 29 February 1864 as extracted in ORN Series 1, vol. 15; Mercury of 14 March and 11 May 1864 as reprinted by the American Battlefield Trust.",
  "bio": "Under military censorship the Charleston papers learned of the sinking chiefly from captured Union sailors and from Northern papers. Their reports mix accurate detail with errors of date, and in May they printed the first published theory of the boat's loss.",
  "sources": [{"title": "Charleston Daily Courier, 29 Feb 1864 (ORN extract)", "url": pd(12)}, {"title": "Charleston Mercury, 14 Mar 1864", "url": "https://www.battlefields.org/learn/primary-sources/css-hunley-destruction-housatonic-charleston"}]},
 {"id": "project", "short": "Hunley Project", "name": "Friends of the Hunley and the Warren Lasch Conservation Center (Clemson University)",
  "life": "Hunley Commission 1996–; Friends of the Hunley 1997–", "role": "Non-profit, state commission and university conservation team that raised and study the boat",
  "side": "Modern investigators", "where": "Off Sullivan's Island (1995–2000); Warren Lasch Conservation Center, North Charleston",
  "lat": 32.86, "lon": -79.97,
  "vantage": 4, "vantage_label": "investigators 130 years later",
  "form": "institutional record and published findings", "language": "English",
  "authenticity": "Dates from Friends of the Hunley, the Encyclopedia of Alabama and US Navy historians. The 2017 blast study cited here was published by Duke University researchers, not by the project itself.",
  "bio": "The wreck was located in 1995, raised on 8 August 2000 and opened at a conservation laboratory in North Charleston, where the crew's remains were excavated. The project has published finds in stages and has treated the cause of the loss as an open question; the dated positions below are given as positions, not verdicts.",
  "sources": [{"title": "Friends of the Hunley: the Hunley's sinkings", "url": FOH_SINK}, {"title": "Duke Today, 23 Aug 2017", "url": DUKE}]},
]

E = []
def e(date_iso, date_display, precision, eye, place, headline, digest, quote, conf, note):
    E.append({"date_iso": date_iso, "date_display": date_display, "precision": precision, "eye": eye,
              "place": place, "headline": headline, "digest": digest, "quote": quote,
              "confidence": conf, "source_note": note})

e("1862-04-06", "Sunday 6 April 1862", "day", "dixon", "Shiloh, Tennessee",
  "A coin in his pocket stops a ball at Shiloh",
  "On the first day of Shiloh, Dixon of the 21st Alabama was hit in the upper thigh. The ball struck a twenty-dollar gold piece he carried and was deflected. A fellow officer wrote two days later that he would probably recover. Dixon had the coin engraved and kept it.",
  "", "verified",
  "James M. Williams to his wife, 8 April 1862 (ed. Folmer, From That Terrible Field, 1981), as cited in the Wikipedia article on Dixon; coin inscription per Friends of the Hunley.")

e("1863-07-31", "Friday 31 July 1863", "day", "alexander", "Mobile, Alabama",
  "A demonstration for the admiral: a barge blown up",
  "The finished boat dragged a towed charge into an old coal barge anchored for the purpose, and the barge was destroyed. Admiral Franklin Buchanan watched and noted that the boat could make about four knots. Alexander's memoir describes such trials against old flatboats in the river without giving a date; the date comes from later research.",
  "", "approx",
  "Alexander, SHSP 30 (1902); date from Encyclopedia of Alabama; Buchanan's four knots per US Navy 'Historical Context'.")

e("1863-08-07", "Friday 7 August 1863", "day", "beauregard", "Charleston",
  "Beauregard asks the railways to rush 'Whitney's submarine boat'",
  "With Morris Island under Union attack, Beauregard telegraphed quartermasters and railway agents between Mobile and Charleston to expedite the boat. He called it by the name of B. A. Whitney, one of its backers, not Hunley. The boat travelled on covered flat cars and arrived within about a week.",
  "It is much needed.", "verified",
  "OR Series 1, vol. 28, pt 2 (1890), p. via pddoc.com hunley055.")

e("1863-08-15", "Saturday 15 August 1863", "day", "hunley", "Camp near Enterprise, Mississippi",
  "From a camp in Mississippi: 'dead silence' and a second try",
  "Away from the boat, Hunley wrote to McClintock that what mattered was not just sinking a ship but bringing a real, lasting benefit to the Confederacy. He urged complete silence so the enemy would stay uncertain, advised taking any success to Beauregard to press an advantage at Morris Island, and told McClintock to try again if the first attempt failed. He asked him to remind the crew of Manassas and Shiloh, and to read the letter to Whitney.",
  "", "verified",
  "Autograph letter, NHHC Navy Department Library (manuscripts: H. L. Hunley).")

e("1863-08-15", "Saturday 15 August 1863", "day", "beauregard", "Charleston",
  "Jordan offers private bounties for sinking the ironclads",
  "Beauregard's chief of staff wrote to Whitney that the Charleston firm of John Fraser & Co. would pay $100,000 for destroying the ironclad New Ironsides, the same for the frigate Wabash, and $50,000 for each monitor. Other wealthy men were expected to add to the sums, and money was being raised for the families of men killed or captured in the attempt.",
  "", "verified",
  "Jordan to Whitney, 15 Aug 1863, OR Series 1, vol. 28, pt 2, via pddoc.com hunley041.")

e("1863-08-30", "Sunday 30 August 1863", "day", "olmstead", "Fort Johnson, James Island",
  "Five seamen of the Chicora drowned at the wharf",
  "Olmstead's daily report gave a line to the accident of the day before. The submarine, moored at the Fort Johnson wharf with a Navy crew under Lt. John A. Payne, became entangled in ropes, was pulled onto its side, filled and sank. Five seamen from the ironclad Chicora drowned; their bodies had not been recovered.",
  "submarine torpedo-boat became entangled", "verified",
  "Olmstead report, 30 Aug 1863, OR Series 1, vol. 28, pt 1, via pddoc.com hunley049. Accounts differ on the cause: the wake or lines of the steamer Etiwan.")

e("1863-08-31", "Monday 31 August 1863", "day", "olmstead", "Fort Johnson, James Island",
  "The boat still on the bottom",
  "The next day's report was mostly about troop boats under fire from Fort Moultrie. It closed by noting that the torpedo boat lay where it had sunk near the wharf and had not yet been raised.",
  "", "verified",
  "Olmstead report, 31 Aug 1863, OR Series 1, vol. 28, pt 1, via pddoc.com hunley049.")

e("1863-09-09", "Wednesday 9 September 1863", "day", "beauregard", "Charleston",
  "Headquarters loses patience with the salvage",
  "In orders to Gen. Ripley mostly about concentrating fire on the ironclads, Jordan added that if the submarine had not yet been raised, Lt. Payne was to be relieved of the work. Ripley was to put a competent man in charge of the salvage.",
  "if the submarine torpedo boat is not already raised", "verified",
  "Jordan to Ripley, 9 Sep 1863, OR Series 1, vol. 28, pt 2, via pddoc.com hunley027.")

e("1863-09-21", "Monday 21 September 1863", "day", "hunley", "Charleston",
  "The raised boat is handed to Hunley",
  "After the first loss Hunley asked for the boat back, and the military authorities turned it over to him for fitting out and manning. He brought a crew from the Park & Lyons shop in Mobile and began practice runs in the harbour.",
  "", "verified",
  "NHHC ship history, H. L. Hunley (date of transfer); Friends of the Hunley on the Mobile crew.")

e("1863-10-15", "Thursday 15 October 1863", "day", "beauregard", "Cooper River, Charleston",
  "'Disappeared at 9:35': Hunley and seven men lost",
  "The headquarters journal recorded that the boat left the wharf at 9:25 in the morning with Hunley and seven men for a practice dive under the receiving ship Indian Chief, and went down ten minutes later in about nine fathoms. No one came up. On 18 October a man named Smith located the wreck.",
  "", "verified",
  "Journal of Operations, Charleston, 15–18 Oct 1863, as reproduced by NHHC (original documents page). Dead as named by Friends of the Hunley and US Navy historians: H. L. Hunley, Thomas W. Park, Robert Brockbank, Joseph Patterson, Charles McHugh, Henry Beard, John Marshall, Charles L. Sprague.")

e("1863-12-14", "Monday 14 December 1863", "day", "beauregard", "Charleston",
  "Special Orders No. 271: Dixon takes command",
  "By Beauregard's command, Dixon was ordered to take the submarine to the mouth of the harbour, or beyond as far as the boat could go, and attack any enemy vessel. All Army and Navy officers in the department were to help him when asked.",
  "sink and destroy any vessel of the enemy", "verified",
  "Special Orders No. 271, para. VII, OR Series 1, vol. 28, pt 2, via pddoc.com hunley042.")

e("1863-12-20", "Winter 1863–64 (one evening, date not given)", "range", "alexander", "Back Bay, near Mount Pleasant",
  "Two and a half hours on the bottom: no one would say 'up'",
  "To test endurance the crew sank the boat and lay on the bottom, agreeing that any man could call 'up' to surface. The candle went out after about twenty-five minutes; they stayed down in the dark for about two hours more, each unwilling to be first, until at last they called it together and brought the boat up.",
  "he would not be the first to say 'Up.'", "approx",
  "Alexander, SHSP 30 (1902), pp. 164–174. Date not given in the account; placed in the training period Nov 1863–Feb 1864.")

e("1864-01-07", "Thursday 7 January 1864", "day", "dahlgren", "Flagship Philadelphia, off Morris Island",
  "Deserters describe the 'Diver'; Dahlgren orders nets and fenders",
  "Two Confederate deserters were questioned about a hand-turned boat with two manholes. One said it was about 35 feet long and had drowned three crews, 17 men; another put it nearer 20 feet and said it was iron. Dahlgren ordered fenders, nets, canister-loaded howitzers and tug patrols across the squadron.",
  "have two torpedo boats ready for service", "verified",
  "Dahlgren order and interrogation records, 7–8 Jan 1864, ORN Series 1, vol. 15, via NHHC original documents page.")

e("1864-01-13", "Wednesday 13 January 1864", "day", "dahlgren", "Off Morris Island",
  "Report to Welles: the boat that can 'submerge completely'",
  "Dahlgren told Secretary Welles that ten 'Davids' were being built at Charleston and that the 'Diver' lay ready at Mount Pleasant. Unlike the semi-submersible Davids, it was meant to go fully under and pass beneath a ship. He asked for small torpedo boats of his own, about 40 feet long.",
  "", "verified",
  "Dahlgren Report No. 16, ORN Series 1, vol. 15, via NHHC original documents page.")

e("1864-01-31", "c. 31 January 1864", "day", "dixon", "Battery Marshall, Sullivan's Island",
  "Waiting for a calm sea, living on soldier's rations",
  "Dixon wrote to his Mobile friend Henry Willey that he had gone out nearly every night between Sullivan's and Long Islands, waiting for smooth water that the winter Atlantic rarely gave. He thought the Federal fleet had drawings of the boat and had taken precautions, but he still hoped to outflank them. He resented critics at home who judged his delay, and praised his crew.",
  "", "approx",
  "Letter to Henry Willey, printed by Friends of the Hunley; date assigned by editors (17 days before his death).")

e("1864-02-05", "Friday 5 February 1864", "day", "alexander", "Charleston, then Mobile",
  "Alexander ordered away from the boat",
  "Alexander received orders to report to General Jordan and was then sent back to Mobile to build a breech-loading repeating gun. He left Dixon with the crew they had trained together. He later recalled notes from Dixon saying he had found two volunteers from the German artillery to fill the crew.",
  "", "verified",
  "Alexander, SHSP 30 (1902); the 5 February date also in US Navy 'Historical Context'.")

e("1864-02-17", "Wednesday 17 February 1864, evening", "day", "dixon", "Breach Inlet to the Housatonic anchorage",
  "On a calm, moonlit night the boat goes out",
  "Dixon had written to Alexander that the wind had turned fair and he would go out. On a clear, cold night with a light sea, he and seven men cranked the boat out from Breach Inlet toward the screw sloop Housatonic, anchored about five and a half miles from Fort Sumter. No letter or log from the crew survives for that night.",
  "", "approx",
  "Alexander, SHSP 30 (1902) on Dixon's note; weather and position from the court of inquiry findings (ORN vol. 15). Crew per Gray (29 Apr 1864) and later identification.")

e("1864-02-17", "Wednesday 17 February 1864, c. 8:45 p.m.", "day", "crosby", "Quarterdeck, USS Housatonic",
  "Something like a plank, about 100 yards off",
  "Crosby saw an object moving toward the starboard beam and took it at first for something drifting. When he judged it was coming at the ship, he ordered the crew to quarters, the anchor chain slipped and the engine backed. It came in too close to bring any gun to bear.",
  "slip the chain and back the engine", "verified",
  "Testimony 26 Feb 1864 (court of inquiry case 4345); Higginson report 18 Feb 1864 (ORN).")

e("1864-02-17", "Wednesday 17 February 1864, c. 8:45 p.m.", "day", "flemming", "Starboard forecastle, USS Housatonic",
  "The lookout sees it cross the tide",
  "On lookout, Flemming saw what others called a log and judged that it was moving across the tide, not with it. He reported it, and an officer at first dismissed it. He fired his musket after the explosion and survived the sinking.",
  "not floating with the tide as a log would", "verified",
  "Testimony 1 Mar 1864, court of inquiry case 4345 (Lance transcription).")

e("1864-02-17", "Wednesday 17 February 1864, c. 9 p.m.", "day", "pickering", "Cabin and quarterdeck, USS Housatonic",
  "The captain fires from the horse block, then the blast",
  "Called from his table by the alarm, Pickering ran on deck and fired at the object himself. About a minute later the charge exploded under the starboard quarter. He was thrown into the water and badly bruised. The ship settled stern first in about 27 feet of water, and most of the crew climbed into the rigging.",
  "", "verified",
  "Pickering testimony 5 Mar 1864; court findings 7 Mar 1864 (ORN vol. 15).")

e("1864-02-17", "Wednesday 17 February 1864, night", "day", "dantzler", "Battery Marshall, Sullivan's Island",
  "Signals seen and answered",
  "At Battery Marshall the agreed signals were seen and answered, and the officer of the day believed the boat had come back. It had not. Union sailors in the water reported a blue light near the Canandaigua at about the same hour; whether that was the Hunley's signal is still debated.",
  "", "approx",
  "Dantzler report, 19 Feb 1864 (ORN/OR); blue light in Flemming's testimony and US Navy 'Historical Context' (c. 9:30 p.m.).")

e("1864-02-18", "Thursday 18 February 1864", "day", "higginson", "USS Canandaigua, off Charleston",
  "The executive officer's report: five missing",
  "Higginson wrote that the object looked like a plank moving in the water, came alongside in about two minutes, and exploded a minute later. The Canandaigua came to help and took off nearly everyone. Five men were missing and presumed drowned: Ensign E. C. Hazeltine, Captain's Clerk C. O. Muzzey, Quartermaster John Williams, Landsman Theodore Parker and Second-Class Fireman John Walsh.",
  "had the appearance of a plank moving in the water", "verified",
  "Higginson to Dahlgren, 18 Feb 1864, ORN Series 1, vol. 15 (pddoc.com hunley036); Capt. J. F. Green of Canandaigua reported 21 officers and 129 men rescued.")

e("1864-02-19", "Friday 19 February 1864", "day", "dantzler", "Battery Marshall, Sullivan's Island",
  "'Has not yet returned'",
  "Two days after the attack Dantzler reported that the torpedo boat stationed at his post had gone out on Wednesday night and not come back. He explained the delay: his officer of the day had believed it returned. Once he knew otherwise, he telegraphed headquarters.",
  "has not yet returned", "verified",
  "Dantzler to Lt. J. A. Wilson, 19 Feb 1864, ORN Series 1, vol. 15 and OR Series 1, vol. 35, pt 1 (pddoc.com hunley034).")

e("1864-02-19", "Friday 19 February 1864", "day", "dahlgren", "Port Royal Harbor",
  "Dahlgren to Welles: cheap boats that could wear down the blockade",
  "Away at Port Royal for the Florida operation, Dahlgren reported the loss to Welles and put the time from sighting to sinking at five to seven minutes. He feared the whole blockade would be harassed by such craft and proposed a prize of $20,000 to $30,000 for each one taken or destroyed. A squadron order the same day told ships at anchor to rig nets and keep under way at night.",
  "cheap, convenient, and formidable defenses", "verified",
  "Dahlgren Report No. 69 and Order No. 50, 19 Feb 1864, ORN Series 1, vol. 15 (pddoc.com hunley038).")

e("1864-02-20", "Saturday 20 February 1864", "day", "beauregard", "Charleston",
  "Beauregard's endorsement: honour the crew once its fate is known",
  "Beauregard endorsed Dantzler's report with an order to pay proper tribute to the crew's gallantry as soon as their fate was known. At this point headquarters did not yet know for certain that a ship had been sunk.",
  "", "verified",
  "Endorsement on Dantzler's report, 20 Feb 1864 (pddoc.com hunley034).")

e("1864-02-21", "Sunday 21 February 1864", "day", "beauregard", "Charleston",
  "A gunboat sunk; the boat not heard of since",
  "Beauregard telegraphed that a Union gunboat had been sunk off Battery Marshall, apparently by the Mobile torpedo boat under Dixon of the 21st Alabama. He added with regret that nothing had been heard of the boat since it went out.",
  "has not been heard of since", "verified",
  "Beauregard telegram, 21 Feb 1864, ORN Series 1, vol. 15 (pddoc.com hunley051).")

e("1864-02-22", "Monday 22 February 1864", "day", "dahlgren", "Port Royal Harbor",
  "A court of inquiry is convened",
  "Dahlgren ordered Captains Green and De Camp and Lt. Cdr. Williamson to form a court to establish the facts of the disaster, with a Marine lieutenant as judge-advocate. He asked to be told which officers and men were needed as witnesses so they would not be sent away.",
  "through the agency of a rebel torpedo", "verified",
  "Dahlgren convening order, 22 Feb 1864, ORN Series 1, vol. 15 (pddoc.com hunley023).")

e("1864-02-26", "Friday 26 February 1864", "day", "crosby", "USS Wabash, off Charleston",
  "First witness at the court of inquiry",
  "Crosby testified first. He described the object near the starboard beam, put its length at 25 to 30 feet, and said no gun could have been trained on it in time. His account framed the questions the court put to the eighteen witnesses after him.",
  "", "verified",
  "Court of inquiry case 4345, session of 26 Feb 1864 (Lance transcription).")

e("1864-02-27", "Saturday 27 February 1864", "day", "beauregard", "Charleston",
  "Prisoners name the ship; 'little hope' for Dixon",
  "Beauregard reported to Richmond that prisoners had identified the ship as the twelve-gun Housatonic, sunk on the night of the 17th by the torpedo boat under Lt. Dixon of Alabama. Because none of the crew had been captured, he wrote, there was little hope for their safety.",
  "little hope of safety", "verified",
  "Beauregard telegram, 27 Feb 1864, OR Series 1, vol. 35, pt 1 (pddoc.com hunley033).")

e("1864-02-29", "Monday 29 February 1864", "day", "press", "Charleston",
  "The Courier hears the story from captured sailors",
  "Reporting the capture of a Union picket boat, the Courier passed on what the prisoners said: the Housatonic had seen the boat, fired without effect, slipped her cable and backed into it, and sank in about three minutes, with the crew saving themselves in the rigging. The paper dated the attack to the 16th, a day early, and praised Lt. Dixon of Mobile.",
  "The steamer sunk in three minutes' time", "verified",
  "Charleston Daily Courier, 29 Feb 1864, extract in ORN Series 1, vol. 15 (pddoc.com hunley012).")

e("1864-02-29", "Monday 29 February 1864", "day", "higginson", "USS Wabash, off Charleston",
  "Testimony: a rifle that misfired, a muffled crash",
  "Higginson told the court he fired a rifle at the object and that his second shot misfired. It looked like a plank sharp at both ends, 15 to 20 feet long. The explosion was a low, muffled crash rather than a loud report. He recalled the captain firing but giving no orders.",
  "It had the appearance of a plank, sharp at both ends", "verified",
  "Court of inquiry case 4345, session of 29 Feb 1864 (Lance transcription).")

e("1864-03-01", "Tuesday 1 March 1864", "day", "flemming", "USS Wabash, off Charleston",
  "The lookout's testimony and the blue light",
  "Flemming repeated that the object moved across the tide and that his first report was brushed aside. He also told the court that after the sinking, from the rigging, he saw a blue light on the water near the Canandaigua. The court did not pursue it; later historians did.",
  "", "verified",
  "Court of inquiry case 4345, session of 1 Mar 1864 (Lance transcription).")

e("1864-03-05", "Saturday 5 March 1864", "day", "pickering", "USS Canandaigua, off Charleston",
  "The captain, still injured, testifies last",
  "Pickering estimated about a minute between his shot and the explosion. Asked whether anything more could have been done, he said that with two more minutes he could probably have saved the ship. Two days later the court found that the watch and battery had been ready and that no further proceedings were needed.",
  "If I had had two minutes to work in", "verified",
  "Court of inquiry case 4345, session of 5 Mar 1864; findings 7 Mar 1864, ORN Series 1, vol. 15 (pddoc.com hunley026).")

e("1864-03-10", "Thursday 10 March 1864", "day", "beauregard", "Charleston",
  "A letter to Marietta: 'nothing since has been heard'",
  "Writing for Beauregard to a correspondent in Marietta, Georgia, Capt. H. W. Feilden confirmed that the Hunley under Dixon had sunk the Housatonic, that nothing had been heard of the boat since, and that the officer and crew were feared dead.",
  "nothing since has been heard", "verified",
  "Feilden to H. J. Leary, 10 Mar 1864, ORN Series 1, vol. 15 (pddoc.com hunley015).")

e("1864-03-14", "Monday 14 March 1864", "day", "press", "Charleston",
  "The Mercury reprints a Union sailor's letter",
  "The Mercury printed a letter from the Boston Herald by someone aboard the Housatonic. It described the cold night, the long object sighted at the edge of the water, the stern torn open, the ship gone in under eight minutes, and the injured Pickering taken to the Canandaigua. It ended that the ship was a total loss.",
  "The Housatonic is a total loss.", "verified",
  "Charleston Mercury, 14 Mar 1864, p. 2 (American Battlefield Trust primary source).")

e("1864-02-24", "late February 1864 (days after the 17th)", "range", "alexander", "Mobile",
  "Daily wires to Charleston: no news",
  "In Mobile, Alexander learned that the Housatonic had been sunk. He telegraphed General Jordan every day and every day had the same answer. Long afterwards he concluded that the ship's lookout had seen the boat surface and that the ship's backing had drawn the two together.",
  "No news of the torpedo boat.", "approx",
  "Alexander, SHSP 30 (1902). Days not specified.")

e("1864-05-11", "Wednesday 11 May 1864", "day", "press", "Charleston",
  "The Mercury prints the first theory of the loss",
  "The Mercury published a letter of 29 April from Capt. M. M. Gray, in charge of torpedoes, to Gen. Maury in Mobile. Gray listed the men Dixon had drawn from the Navy and from Wagener's artillery and gave his opinion that the boat, with its charge at the bow, had been drawn into the hole it made and lacked the power to back out.",
  "did not have sufficient power to back out", "verified",
  "Charleston Mercury, 11 May 1864, p. 2; Gray to Maury, 29 Apr 1864, ORN Series 1, vol. 15 (pddoc.com hunley014).")

e("1864-11-28", "Monday 28 November 1864", "day", "dahlgren", "Off Charleston",
  "Divers on the Housatonic: no sign of the torpedo boat",
  "Dahlgren forwarded a diver's report. The Housatonic sat upright, settled about five feet into the sand, worm-eaten, its rudder and stern blown off. Dragging the bottom for several hundred yards around found nothing of the torpedo boat. Metal fittings would be recovered when divers could be spared.",
  "nothing of the torpedo boat", "verified",
  "Churchill to Dahlgren, 27 Nov 1864, forwarded 28 Nov, ORN Series 1, vol. 15 (pddoc.com hunley039).")

e("1871", "c. 1871 (undated letter)", "year", "mcclintock", "Mobile or Canada",
  "McClintock to Maury: why the boat was turned by hand",
  "Writing to the oceanographer Matthew Fontaine Maury, McClintock described the three boats he had built. He explained that he had wanted an electromagnetic engine and that hand cranks were the only practical alternative left to him.",
  "", "approx",
  "Undated letter, c. 1871, Maury papers, Library of Congress, as summarised by US Navy 'Historical Context' and Encyclopedia of Alabama; not seen in full here.")

e("1872-10-21", "Monday 21 October 1872", "day", "mcclintock", "Halifax, Nova Scotia",
  "Selling the idea to the Royal Navy",
  "At Halifax McClintock gave Royal Navy officers a narrative of the Confederate boats, and they reported to the Admiralty that he impressed them as intelligent and well informed. McClintock is recorded as favouring the view that the Hunley was lost to weather after its attack rather than to the attack itself.",
  "", "approx",
  "Report of Nicholson and Ellis, 21 Oct 1872, UK National Archives ADM 1/6236 file 39455, as cited by US Navy 'Historical Context' and Mike Dash (2014).")

e("1902-06", "June 1902", "month", "alexander", "Mobile, Alabama",
  "An old engineer writes it all down, from memory",
  "Alexander, now one of the last men who had known the boat inside, published his account. He gave its size as about 30 feet by 4 by 5, described the crew seated along one side turning the cranks while the commanding officer steered, and admitted that his figures came from memory. Measurement of the raised hull later showed it was nearer 40 feet long.",
  "about 30 feet long, 4 feet wide, and 5 feet deep", "verified",
  "Alexander, 'The Work of Submarine Boats', SHSP 30 (1902), pp. 164–174; hull survey figure from US Navy 'Historical Context' (1996: c. 39 ft 5 in).")

e("1995-05-03", "c. 3 May 1995", "day", "project", "Off Sullivan's Island",
  "The wreck located under the sand",
  "A team from the National Underwater and Marine Agency, the author Clive Cussler's group, with divers Ralph Wilbanks, Wes Hall and Harry Pecorelli, located the Hunley buried in sediment off Sullivan's Island. E. Lee Spence had earlier claimed to have found it in 1970; the claim is disputed.",
  "", "approx",
  "US Navy 'Historical Context' (Wilbanks, Hall, Pecorelli, 1995); Encyclopedia of Alabama (Spence 1970 claim; April/May 1995).")

e("2000-08-08", "Tuesday 8 August 2000", "day", "project", "Off Sullivan's Island to North Charleston",
  "The Hunley raised",
  "After months of work the boat was lifted in a sling truss, still filled with sediment, and taken to the Warren Lasch Conservation Center. Inside, archaeologists later excavated the remains of the eight crew from the sediment that filled the hull.",
  "", "verified",
  "Encyclopedia of Alabama (raising date); Friends of the Hunley.")

e("2004-04-17", "Saturday 17 April 2004", "day", "project", "Magnolia Cemetery, Charleston",
  "The last crew buried beside the others",
  "The eight men of the last crew were buried in Magnolia Cemetery with military and Masonic rites. Among the finds made with Dixon's remains in 2001 was the coin from Shiloh, bent by the ball, which confirmed the story of his wound.",
  "", "verified",
  "Encyclopedia of Alabama; Wikipedia, George E. Dixon (burial and coin).")

e("2017-08-23", "Wednesday 23 August 2017", "day", "project", "Durham, North Carolina, and North Charleston",
  "A dated position: the blast itself killed the crew",
  "Researchers at Duke University led by Rachel Lance published a study arguing that the shock wave of the boat's own charge, set about 16 feet away on its spar, passed through the hull and very probably killed the crew at once. The Clemson conservation team was still weighing other explanations, including suffocation and flooding, and the question remained open in the project's own publications.",
  "", "verified",
  "Duke Today, 23 Aug 2017 (Lance, Stalcup, Wojtylak and Bass, PLOS ONE, 23 Aug 2017). Filed with the modern investigators' record; not a Friends of the Hunley finding.")

E.sort(key=lambda x: x["date_iso"])

claims = [
 {"date_iso": "1863-07-31", "date_display": "31 July 1863", "eye": "alexander", "claim": "Mobile trial: a towed charge destroys a coal barge; the boat makes about 4 knots (7.4 km/h)", "form": "memoir", "evidence": "Alexander, SHSP 30 (1902); Buchanan's speed per US Navy 'Historical Context'", "confidence": "approx"},
 {"date_iso": "1863-08-15", "date_display": "15 August 1863", "eye": "beauregard", "claim": "Private bounties posted: $100,000 for New Ironsides, $100,000 for Wabash, $50,000 per monitor", "form": "letter", "evidence": "Jordan to Whitney, OR Series 1, vol. 28, pt 2", "confidence": "verified"},
 {"date_iso": "1863-08-29", "date_display": "29 August 1863", "eye": "olmstead", "claim": "First sinking at the Fort Johnson wharf: 5 seamen of the Chicora drowned; Payne and 2 others escaped", "form": "report", "evidence": "Olmstead report, 30 Aug 1863 (OR vol. 28 pt 1); survivors per Friends of the Hunley", "confidence": "verified"},
 {"date_iso": "1863-10-15", "date_display": "15 October 1863", "eye": "beauregard", "claim": "Second sinking: left wharf 9:25 a.m., lost 9:35 a.m. in about 9 fathoms (16.5 m / 54 ft); 8 dead including Hunley", "form": "report", "evidence": "Journal of Operations, Charleston, 15–18 Oct 1863", "confidence": "verified"},
 {"date_iso": "1863-12-20", "date_display": "Winter 1863–64", "eye": "alexander", "claim": "Endurance trial: about 2 h 35 min submerged on the bottom, candle out after about 25 min", "form": "memoir", "evidence": "Alexander, SHSP 30 (1902)", "confidence": "approx"},
 {"date_iso": "1864-01-07", "date_display": "7 January 1864", "eye": "dahlgren", "claim": "Deserters tell the Union of a 35-ft (10.7 m) boat that had drowned '3 crews, 17 men' (the record then showed 13 dead in 2 sinkings)", "form": "report", "evidence": "Interrogation of deserters, ORN Series 1, vol. 15", "confidence": "verified"},
 {"date_iso": "1864-02-17", "date_display": "17 February 1864", "eye": "crosby", "claim": "Object sighted about 75–100 yards (70–90 m) off; explosion about 3 minutes after first sighting", "form": "inquiry", "evidence": "Court of inquiry findings, 7 Mar 1864 (ORN vol. 15)", "confidence": "verified"},
 {"date_iso": "1864-02-17", "date_display": "17 February 1864", "eye": "higginson", "claim": "Housatonic sinks in 27 ft (8.2 m) of water about 5½ miles (8.9 km) from Fort Sumter; 5 dead; 21 officers and 129 men rescued", "form": "report", "evidence": "Court findings; Higginson and Green reports, 18 Feb 1864 (ORN vol. 15)", "confidence": "verified"},
 {"date_iso": "1864-02-17", "date_display": "17 February 1864", "eye": "dixon", "claim": "Hunley lost with all 8 men after the attack: 21 Confederate dead across 3 sinkings (5 + 8 + 8)", "form": "report", "evidence": "Dantzler report 19 Feb 1864; Gray to Maury 29 Apr 1864; Friends of the Hunley", "confidence": "verified"},
 {"date_iso": "1864-02-19", "date_display": "19 February 1864", "eye": "dantzler", "claim": "Agreed signals seen and answered at Battery Marshall; the boat 'has not yet returned'", "form": "report", "evidence": "Dantzler report (ORN vol. 15; OR vol. 35 pt 1)", "confidence": "verified"},
 {"date_iso": "1864-11-27", "date_display": "27 November 1864", "eye": "dahlgren", "claim": "Housatonic wreck settled about 5 ft (1.5 m) into sand; dragging 500–600 yards (460–550 m) around finds no trace of the boat", "form": "report", "evidence": "Churchill to Dahlgren, ORN vol. 15 (NHHC gives 500 yards; pddoc transcription 600)", "confidence": "verified"},
 {"date_iso": "1902-06", "date_display": "June 1902", "eye": "alexander", "claim": "Remembered as 'about 30 feet' (9.1 m) long; 1996 survey measured about 39 ft 5 in (12.0 m)", "form": "memoir", "evidence": "SHSP 30 (1902); US Navy 'Historical Context' (1996 survey)", "confidence": "verified"},
 {"date_iso": "1995-05-03", "date_display": "1995", "eye": "project", "claim": "Wreck located buried in sediment off Sullivan's Island, 131 years after its loss", "form": "report", "evidence": "US Navy 'Historical Context'; Encyclopedia of Alabama", "confidence": "approx"},
 {"date_iso": "2000-08-08", "date_display": "8 August 2000", "eye": "project", "claim": "Hull raised intact, about 39.5 ft (12.0 m) long and 3.8 ft (1.17 m) wide", "form": "report", "evidence": "Encyclopedia of Alabama; Friends of the Hunley", "confidence": "verified"},
 {"date_iso": "2001", "date_display": "2001", "eye": "dixon", "claim": "Gold coin inscribed 'Shiloh / April 6, 1862 / My life Preserver / G. E. D.' found with Dixon's remains", "form": "report", "evidence": "Friends of the Hunley (2004 release); Wikipedia, George E. Dixon", "confidence": "verified"},
 {"date_iso": "2017-08-23", "date_display": "23 August 2017", "eye": "project", "claim": "Blast study: at least 85 percent chance of immediately fatal lung trauma for each crewman, charge about 16 ft (4.9 m) from the bow", "form": "report", "evidence": "Duke Today; PLOS ONE, 23 Aug 2017", "confidence": "verified"},
]
claims.sort(key=lambda x: x["date_iso"])

convergences = [
 {"date": "1863-08-29", "label": "The first sinking at Fort Johnson", "eyes": ["olmstead", "beauregard", "alexander"],
  "note": "Olmstead recorded five Chicora seamen drowned in two flat sentences; headquarters soon threatened to replace Payne over the slow salvage. Alexander, writing 39 years later, remembered two swampings and larger losses, a reminder that memory inflates numbers."},
 {"date": "1863-10-15", "label": "Hunley and seven men lost in the Cooper River", "eyes": ["beauregard", "hunley", "alexander"],
  "note": "The operations journal gives the minute the boat vanished; Hunley's own last letter, two months earlier, had urged silence and a second try. Alexander later explained the loss as a valve left open."},
 {"date": "1864-01-13", "label": "Each side guesses at the other", "eyes": ["dahlgren", "dixon"],
  "note": "Dahlgren, warned by deserters, rigged nets and asked for torpedo boats; two weeks later Dixon wrote that he believed the Federals had drawings of his boat and had taken precautions. Both were right."},
 {"date": "1864-02-17", "label": "The attack on the Housatonic", "eyes": ["dixon", "crosby", "flemming", "pickering", "dantzler"],
  "note": "From the Union deck the boat was a plank, a log, a capsized boat, a thing moving across the tide; from Battery Marshall it was a signal answered in the dark. No one aboard the Hunley left a word."},
 {"date": "1864-02-19", "label": "Reports go up both chains of command", "eyes": ["dantzler", "dahlgren", "beauregard", "higginson"],
  "note": "Dantzler reported a boat that had not returned; Dahlgren reported a ship lost and asked for prize money and countermeasures. Neither side yet knew what had become of the other's men."},
 {"date": "1864-02-29", "label": "The court of inquiry and the Charleston press", "eyes": ["crosby", "higginson", "flemming", "pickering", "press"],
  "note": "While Union officers testified aboard the Wabash, the Courier printed the same story from captured sailors, a day off in its date. The lookout's account and the captain's 'two minutes' are the most human lines of the record."},
 {"date": "1864-05-11", "label": "Waiting for news of the crew", "eyes": ["beauregard", "alexander", "press"],
  "note": "Headquarters wrote 'nothing since has been heard'; Alexander wired daily from Mobile and got the same answer; by May the Mercury printed Gray's guess that the boat had gone down with its victim."},
 {"date": "2017-08-23", "label": "Why the crew died: 1864, 1872, 2017", "eyes": ["press", "mcclintock", "dahlgren", "project"],
  "note": "Gray (1864) thought the boat was dragged into the hole; McClintock (1872) blamed weather; Union divers found nothing. A 2017 study proposed the blast wave itself, a position, not a closed case."},
]

ties = [
 {"a": "hunley", "b": "mcclintock", "kind": "met", "note": "Partners from New Orleans to Mobile. Hunley's letter of 15 August 1863 is addressed to McClintock, who was then with the boat at Charleston."},
 {"a": "alexander", "b": "mcclintock", "kind": "met", "note": "Both worked at the Park & Lyons shop in Mobile where the boat was built."},
 {"a": "alexander", "b": "dixon", "kind": "met", "note": "Fellow officers of the 21st Alabama who trained the last crew together; Dixon's notes to Alexander are the last messages he is known to have sent."},
 {"a": "beauregard", "b": "dixon", "kind": "mentioned", "note": "Beauregard's Special Orders No. 271 gave Dixon command; his telegrams of February 1864 named him and gave up hope for him."},
 {"a": "beauregard", "b": "hunley", "kind": "mentioned", "note": "Beauregard had the boat brought from Mobile and handed it to Hunley after the first loss; his headquarters journal recorded Hunley's death."},
 {"a": "dantzler", "b": "dixon", "kind": "same street", "note": "Dixon kept the boat at Dantzler's Battery Marshall; Dantzler's report is the last record of it leaving."},
 {"a": "crosby", "b": "flemming", "kind": "same street", "note": "Officer of the deck and lookout on the same watch; their testimony disagrees on how fast the object was recognised for what it was."},
 {"a": "higginson", "b": "pickering", "kind": "same street", "note": "Executive officer and captain of the Housatonic; Higginson reported because Pickering was too injured to."},
 {"a": "dixon", "b": "pickering", "kind": "opposite sides", "note": "Attacker and commander of the ship attacked, a few yards apart for a few minutes; Pickering fired at the boat Dixon was steering."},
 {"a": "dahlgren", "b": "beauregard", "kind": "opposite sides", "note": "Opposing commanders in the siege of Charleston; each reported the same night's events to his own government."},
 {"a": "alexander", "b": "beauregard", "kind": "mentioned", "note": "Alexander wired Beauregard's chief of staff Jordan daily from Mobile for news that never came."},
 {"a": "press", "b": "beauregard", "kind": "read each other", "note": "The Courier's story and Beauregard's telegram of 27 February both rested on the same Union prisoners."},
 {"a": "project", "b": "dixon", "kind": "mentioned", "note": "The modern excavation recovered Dixon's remains and the Shiloh coin, confirming the story his fellow officer had told in 1862."},
]

threads_out = [
 {"to": "v1:us-civil-war", "note": "Dahlgren's reports on the Housatonic went to Navy Secretary Gideon Welles, a diarist in the Civil War chapter. The Hunley was a weapon of the siege of Charleston, in the war that chapter follows from Beauregard's bombardment of Fort Sumter in April 1861."},
 {"to": "v7:steam-water", "note": "Robert Fulton, central to the steam chapter, built a hand-powered submarine for France decades before McClintock's boats; the Hunley is the first such craft to sink a warship, though no source examined here shows its builders drew on Fulton."},
 {"to": "v13:zimmermann-1917", "note": "Dahlgren's fear in 1864 that cheap underwater craft could wear down a blockade became Germany's strategy of unrestricted submarine warfare in 1917, the policy the Zimmermann telegram announced."},
]

images = [
 {"url": "https://www.eurekalert.org/multimedia/771437", "title": "Submarine Torpedo Boat H. L. Hunley, Dec. 6, 1863", "caption": "Conrad Wise Chapman's oil painting of the boat on shore near Charleston, with a sentry, made from his sketches of 2 and 6 December 1863, the only views drawn while it was in service.", "date": "1863–64", "credit": "Conrad Wise Chapman; American Civil War Museum (Museum of the Confederacy), Richmond"},
 {"url": "https://ibiblio.org/hyperwar/OnlineLibrary/photos/images/h53000/h53544.jpg", "title": "Inboard profile and plan, after W. A. Alexander's sketches", "caption": "Alexander's drawings of the crank shaft, ballast tanks and hatches. They are memory drawings and differ in places from the raised hull.", "date": "c. 1902", "credit": "W. A. Alexander; US Naval History and Heritage Command NH 53544"},
 {"url": "https://ibiblio.org/hyperwar/OnlineLibrary/photos/images/h00001/h00999.jpg", "title": "Sepia wash drawing of the Hunley (1902)", "caption": "R. G. Skerrett's 1902 drawing after Chapman's painting, made for the Navy in the same year Alexander published his account.", "date": "1902", "credit": "R. G. Skerrett; US Naval History and Heritage Command NH 999"},
 {"url": "https://ibiblio.org/hyperwar/OnlineLibrary/photos/images/h53000/h53543.jpg", "title": "Park & Lyons machine shop, Mobile", "caption": "The building in Mobile where the boat was built in 1863, photographed about 1960.", "date": "c. 1960", "credit": "US Naval History and Heritage Command NH 53543"},
 {"url": "https://encyclopediaofalabama.org/media/james-r-mcclintock/", "title": "James R. McClintock", "caption": "Daguerreotype of the boat's co-designer, who outlived both partners and spent the 1870s trying to sell submarine designs.", "date": "19th century", "credit": "US Naval Historical Center, via Encyclopedia of Alabama"},
 {"url": HLETTER, "title": "Horace L. Hunley to James McClintock, 15 August 1863", "caption": "Hunley's letter from a camp in Mississippi urging silence and a second attempt, two months before he died in the boat.", "date": "1863-08-15", "credit": "Navy Department Library, Naval History and Heritage Command"},
]

further = [
 {"title": "NHHC: The sinking of USS Housatonic by the submarine CSS H. L. Hunley (original US Navy documents)", "url": NHHC_DOCS},
 {"title": "Housatonic court of inquiry, full transcript (transcribed by Rachel Lance)", "url": INQ},
 {"title": "US Navy Underwater Archaeology: The H. L. Hunley in Historical Context", "url": CONTEXT},
 {"title": "W. A. Alexander, 'The Work of Submarine Boats' (SHSP vol. 30, 1902)", "url": ALEX},
 {"title": "Encyclopedia of Alabama: H. L. Hunley Submarine", "url": EOA},
 {"title": "NHHC ship history: H. L. Hunley", "url": SHIPHIST},
 {"title": "pddoc.com: Official Records documents on the Hunley, indexed by name", "url": PD + "name_to_page_index.htm"},
 {"title": "Duke Today: Confederate submarine crew killed by their own weapon (2017)", "url": DUKE},
]

intro = [
 "In the summer of 1863 a cylinder of iron about forty feet long, turned by eight men at a hand crank, came by railway from Mobile to besieged Charleston. In six months it sank twice in the harbour, drowning five men and then eight, among them Horace Hunley, the man who had paid for it. Raised each time, it went out again under Lt. George Dixon, and on the night of 17 February 1864 it drove a charge on a spar into the screw sloop USS Housatonic off Sullivan's Island. The Housatonic sank in minutes with five men. The Hunley never came back.",
 "No one on the boat kept a diary, and no one aboard survived its last night. The record is official: Confederate orders, telegrams and an operations journal; Union reports, a squadron commander's dispatches and the transcript of a naval court of inquiry; two Charleston newspapers; and three men who wrote later, the designer McClintock, the engineer Alexander and the Royal Navy officers McClintock tried to sell his idea to. This chapter says so plainly and uses the forms as they are.",
 "The Union record is unusually rich because the Navy held an inquiry. Nineteen officers and men testified, from the captain to landsmen on lookout, and their descriptions of the thing in the water (a plank, a log with two lumps, a capsized boat, something moving against the tide) are the only eyewitness accounts of the attack. The lookout Robert Flemming, one of the lowest-rated men aboard, read it correctly first and also saw the blue light later read as the Hunley's signal.",
 "The dead are given as the records give them: five Confederate seamen on 29 August 1863, eight men with Hunley on 15 October, eight with Dixon on 17 February 1864, twenty-one in all; and five men of the Housatonic, Ensign Hazeltine, Clerk Muzzey, Quartermaster Williams, Landsman Parker and Fireman Walsh. Neither side's dead are treated here as more deserving of note.",
 "The epilogue is modern: the wreck was found in 1995, raised on 8 August 2000 and excavated in North Charleston, and the last crew was buried in 2004. Why the crew died is still argued. Positions on it are given with their dates, from Captain Gray's guess in 1864 to the blast study of 2017.",
]

chapter = {
 "id": "hunley-1864",
 "title": "The Fish Boat: Three Crews of the H. L. Hunley",
 "short_title": "The H. L. Hunley",
 "subtitle": "Mobile and Charleston, the Confederate submarine and USS Housatonic, 1863–1864 (with the 1995–2017 epilogue)",
 "span": "1863–1864 (epilogue 1995–2017)",
 "intro": intro,
 "calendar_note": "All dates are Gregorian; times are local and as the witnesses gave them (the Housatonic's witnesses put the attack between about 8:45 and 9 p.m.). The Charleston Daily Courier of 29 February 1864 misdated the attack to the 16th. Alexander's 1902 memoir gives almost no dates; entries drawn from it are placed by other records and marked approximate. Dixon's letter to Henry Willey is dated by its editors.",
 "eyes": eyes,
 "entries": E,
 "claims": claims,
 "convergences": convergences,
 "ties": ties,
 "threads_out": threads_out,
 "images": images,
 "further": further,
 "vantage_key": "0 = aboard or commanding the Hunley or the Housatonic; 1 = builders and officers on the harbour shore; 2 = headquarters, the squadron commander and the city press; 4 = investigators working more than a century later.",
}

with open(OUT, "w", encoding="utf-8") as f:
    json.dump(chapter, f, ensure_ascii=False, indent=1)
print(len(eyes), len(E), len(claims), len(convergences), len(ties))
