import json

OUT = "/tmp/claude-0/-home-claude/fa284f55-6839-573e-8ba4-d29a7355a349/scratchpad/vol16/ch-handsome-lake-1799.json"

FO_NOTE = "https://founders.archives.gov/documents/Jefferson/01-37-02-0026-0001"
FO_HL10 = "https://founders.archives.gov/documents/Jefferson/01-37-02-0026-0002"
FO_D13 = "https://founders.archives.gov/documents/Jefferson/01-37-02-0026-0003"
FO_HL15a = "https://founders.archives.gov/documents/Jefferson/01-37-02-0026-0004"
FO_HL15b = "https://founders.archives.gov/documents/Jefferson/01-37-02-0026-0006"
FO_BE = "https://founders.archives.gov/documents/Jefferson/01-37-02-0026-0007"
FO_D17 = "https://founders.archives.gov/documents/Jefferson/01-37-02-0026-0008"
FO_TJ1802 = "https://founders.archives.gov/documents/Jefferson/01-38-02-0563"
FO_TJ1803 = "https://founders.archives.gov/documents/Jefferson/01-39-02-0433"
AVALON = "https://avalon.law.yale.edu/19th_century/jeffind2.asp"
S = "https://pennstreaty.tricolib.brynmawr.edu/page/hv_hs_journal_v2_1799_"
HJ1800 = "https://pennstreaty.haverford.edu/manuscripts/SW_HJ1800.pdf/"
HJ06 = "https://penn-treaty.dev-ds.haverford.edu/full_manuscript/swarthmore/SW_HJ1806.xml/SW_HJ1806_Page_"
APS_HJ = "https://indigenousguide.amphilsoc.org/entry/39374"
NEWB = "https://collections.newberry.org/archive/Translation-of-the-speech-made-by-jimmy-johnson-at-the-grand-council-of-the-confederacy-of-iroquois-held-at-the-indian-village-of-tonawanda-----this----2KXJ8ZSQAAVVC.html"
ROCH = "https://rbscpexhibits.lib.rochester.edu/scripto/transcribe/5157/15569"
PK_IDX = "https://sacred-texts.com/nam/iro/parker"
PK_INTRO = "https://neonvagabond.xyz/mirrors/sacred-texts/nam/iro/parker/cohl002.htm"
PK_TROUBLE = "https://sacred-texts.com/nam/iro/parker/cohl006.htm"
PK_FOUR = "https://sacred-texts.com/nam/iro/parker/cohl012.htm"
PK_END = "https://sacred-texts.com/nam/iro/parker/cohl141.htm"
NYSM = "https://www.nysm.nysed.gov/bibcite/reference/22734"
EHRAF = "https://ehrafworldcultures.yale.edu/cultures/nm09/documents/026"
LDS = "https://history.churchofjesuschrist.org/article/doctrine-and-covenants-lamanite-mission"

ALLEGANY_TOWN = (41.95, -79.05)   # Cornplanter's town (Jenuchshadago), Allegheny River
COLD_SPRING = (42.08, -78.88)
TONAWANDA = (43.08, -78.43)
ONONDAGA = (42.96, -76.15)
WASHINGTON = (38.90, -77.04)
BUFFALO_CK = (42.87, -78.80)
TUNESASSA = (42.02, -78.93)
CATTARAUGUS = (42.53, -79.00)
ROCHESTER = (43.16, -77.61)
ALBANY = (42.65, -73.75)
PHILA = (39.95, -75.16)

def wp(c, label):
    return {"lat": c[0], "lon": c[1], "label": label}

eyes = [
 {
  "id": "handsome-lake", "short": "Handsome Lake",
  "name": "Handsome Lake (Sganyodaiyo; Ganio'dai'io' in Parker's spelling; 'Conyatauyou' in the War Department's 1802 records; 'Connudia' in Quaker journals)",
  "life": "c. 1735–1815",
  "role": "Onöndowa'ga:' (Seneca) sachem living at his half-brother Cornplanter's town on the Allegheny; in 1799 a man in his sixties who had been ill for years; from 1799 the prophet of the Gaiwiio ('Good Message')",
  "side": "Onöndowa'ga:' (Seneca), Haudenosaunee Confederacy",
  "where": "Cornplanter's town on the Allegheny (1799–c. 1803); Cold Spring on the Allegany reservation (from c. 1803); Washington (March 1802); Tonawanda (from c. 1809–1812, dates differ); died at Onondaga, 10 August 1815",
  "lat": ALLEGANY_TOWN[0], "lon": ALLEGANY_TOWN[1],
  "waypoints": [
    wp(ALLEGANY_TOWN, "Cornplanter's town, first visions, 1799–1800"),
    wp(WASHINGTON, "Washington, addresses of 10 and 15 March 1802"),
    wp(COLD_SPRING, "Cold Spring, from c. 1803; council of Sept. 1806"),
    wp(TONAWANDA, "Tonawanda, from c. 1809–1812"),
    wp(ONONDAGA, "Onondaga, died 10 August 1815"),
  ],
  "vantage": 0, "vantage_label": "the visionary",
  "form": "speeches recorded by others (Quaker journals, War Department letterbook copies) and the later oral recitation of his teaching",
  "language": "Seneca (recorded in English by interpreters and missionaries)",
  "authenticity": "Nothing survives in his own hand. His visions of 1799–1800 reach the record through Henry Simmons's and Halliday Jackson's Quaker journals, written at the time from what he and his family told them through interpreters. His two Washington addresses of March 1802 survive as clerk's file copies in the War Department letterbook (National Archives, RG 75), edited in the Papers of Thomas Jefferson. His letters to Jefferson of 1802 and January 1803 are lost and known only from the replies. The Gaiwiio itself was carried by memory and recited by Longhouse preachers; the text printed by Arthur C. Parker in 1913 comes from Edward Cornplanter's written version of 1903.",
  "bio": "Half-brother of the war chief Cornplanter, Handsome Lake had lived through war, the loss of most Onöndowa'ga:' land and the hard years on the reservations when, in June 1799, he lay as if dead and on reviving told of messengers sent by the Creator. His teaching against liquor and witchcraft, for family duty and for keeping the old ceremonies, became the Gaiwiio, the core of the Longhouse religion still practised among the Haudenosaunee. His record also holds the witchcraft accusations of his early years, which divided his people.",
  "sources": [
    {"title": "Conference with Handsome Lake, editorial note (Papers of Thomas Jefferson, Founders Online)", "url": FO_NOTE},
    {"title": "Address of Handsome Lake, [10 March 1802] (Founders Online)", "url": FO_HL10},
    {"title": "Address of Handsome Lake, [15 March 1802] (Founders Online)", "url": FO_HL15a},
  ],
 },
 {
  "id": "simmons", "short": "Henry Simmons",
  "name": "Henry Simmons",
  "life": "fl. 1798–1799",
  "role": "Young Quaker schoolteacher and missionary sent by the Philadelphia Yearly Meeting's Indian Committee, living at Cornplanter's town in 1799",
  "side": "Society of Friends (Quakers), Philadelphia",
  "where": "Cornplanter's town (the journal's 'Coniscotago'), Allegheny River, 1798–October 1799",
  "lat": ALLEGANY_TOWN[0], "lon": ALLEGANY_TOWN[1],
  "waypoints": [wp(ALLEGANY_TOWN, "Cornplanter's town, 1799"), wp(TUNESASSA, "Genesinguhta, the Friends' settlement, Oct. 1799")],
  "vantage": 1, "vantage_label": "Quaker living in the prophet's town",
  "form": "journal",
  "language": "English",
  "authenticity": "Manuscript journal, vol. 2 (1799), Haverford College Quaker & Special Collections (HC.MC-975-01-072), transcribed page by page on the 'Beyond Penn's Treaty' site. Not printed before modern times; digested here, not quoted. The pages on the vision are partly undated and their order is the manuscript's.",
  "bio": "Simmons was the Friend on the spot on 15 June 1799 and wrote down within days what Handsome Lake said he had seen. He wrote as an evangelical Quaker who called the Onöndowa'ga:' ceremonies vanity and idolatry, yet his journal is the nearest record of the first visions and of the household that heard them.",
  "sources": [
    {"title": "Henry Simmons journal, vol. 2, 1799, p. 38 ('Sixth month 15th') (Beyond Penn's Treaty)", "url": S + "038"},
    {"title": "Henry Simmons journal, vol. 2, 1799, p. 85 (departure, Oct. 1799)", "url": S + "085"},
  ],
 },
 {
  "id": "jackson", "short": "H. Jackson",
  "name": "Halliday Jackson",
  "life": "fl. 1798–1830",
  "role": "Pennsylvania Quaker on the Indian Committee's mission to the Onöndowa'ga:', 1798–1800; returned with a visiting committee in 1806; author of Civilization of the Indian Natives (Philadelphia, 1830)",
  "side": "Society of Friends (Quakers)",
  "where": "Genesinguhta and Cornplanter's town (1798–1800); Tunesassa and Cold Spring (September 1806)",
  "lat": TUNESASSA[0], "lon": TUNESASSA[1],
  "waypoints": [wp(ALLEGANY_TOWN, "Cornplanter's town, March 1800"), wp(COLD_SPRING, "Cold Spring council, Sept. 1806"), wp(CATTARAUGUS, "Cattaraugus, Sept. 1806"), wp(PHILA, "Philadelphia, book of 1830")],
  "vantage": 1, "vantage_label": "Quaker witness, then visiting committee member",
  "form": "journal; later published account",
  "language": "English",
  "authenticity": "Manuscript journals at the Friends Historical Library, Swarthmore College ('Some account of my residence among the Indians', 1800; journal of 1806), transcribed on 'Beyond Penn's Treaty'. The 1806 journal was printed by George S. Snyderman (1957); Anthony F. C. Wallace edited his 1798–1800 journal (1952). Parts of the material went into his Civilization of the Indian Natives (1830).",
  "bio": "Jackson recorded the third vision being told in council in March 1800 and declined to say whether it was true when the council asked him. Returning six years later, he saw the new town at Cold Spring where Handsome Lake now led, and wrote down the speeches of a people who had changed how they lived.",
  "sources": [
    {"title": "Halliday Jackson, journal 1800 (PDF transcription, Beyond Penn's Treaty)", "url": HJ1800},
    {"title": "Halliday Jackson's Journal, 1806, p. 11 (Cold Spring council)", "url": HJ06 + "011"},
    {"title": "Halliday Jackson journals, 1805–1806 (American Philosophical Society guide)", "url": APS_HJ},
  ],
 },
 {
  "id": "cornplanter", "short": "Cornplanter",
  "name": "Cornplanter (Gaiänt'wakê; John O'Bail)",
  "life": "c. 1740s–1836",
  "role": "Onöndowa'ga:' war chief and Handsome Lake's half-brother; host of the Quaker mission on his own grant on the Allegheny",
  "side": "Onöndowa'ga:' (Seneca), Allegany band",
  "where": "His town on the Allegheny River, Pennsylvania; Washington, March 1802",
  "lat": ALLEGANY_TOWN[0], "lon": ALLEGANY_TOWN[1],
  "waypoints": [wp(ALLEGANY_TOWN, "his town, 1799–1806"), wp(WASHINGTON, "Washington, March 1802"), wp(BUFFALO_CK, "Buffalo Creek councils")],
  "vantage": 1, "vantage_label": "half-brother and host",
  "form": "speeches recorded by Quakers and the War Department",
  "language": "Seneca (recorded in English)",
  "authenticity": "No writings of his own survive for these events; his words and actions come through Simmons's and Jackson's journals and the War Department record of March 1802.",
  "bio": "Cornplanter had made peace with the United States after the Revolution and invited the Quakers in 1798. He was the one sent for when his brother lay as if dead, and he called the councils that first heard the message. By 1802 his standing among the Onöndowa'ga:' was under attack, and by 1806 he told the Quakers he was not then regarded as a chief.",
  "sources": [
    {"title": "Ki On Twog Ky (Cornplanter), portrait by F. Bartoli, 1796 (New-York Historical Society, via Google Arts & Culture)", "url": "https://artsandculture.google.com/asset/xgHTXGm2U5R8Cw"},
  ],
 },
 {
  "id": "blue-eyes", "short": "Blue Eyes",
  "name": "Blue Eyes ('the Blue Eyed Chief')",
  "life": "fl. 1802",
  "role": "Allegany Onöndowa'ga:' chief, specially deputed to the Washington delegation of 1802",
  "side": "Onöndowa'ga:' (Seneca), Allegany band; follower of Handsome Lake",
  "where": "Washington, March 1802",
  "lat": WASHINGTON[0], "lon": WASHINGTON[1],
  "vantage": 1, "vantage_label": "delegate and follower",
  "form": "speech recorded by the War Department",
  "language": "Seneca (recorded in English)",
  "authenticity": "Clerk's file copy in the War Department letterbook (RG 75, LSIA), date supplied by the editors of the Jefferson Papers.",
  "bio": "Blue Eyes is known almost only from this delegation. His short address is the earliest dated statement, by someone other than Handsome Lake, that the people had put their affairs in the prophet's hands.",
  "sources": [{"title": "Address of Blue Eyes, [15 March 1802] (Founders Online)", "url": FO_BE}],
 },
 {
  "id": "dearborn", "short": "Dearborn",
  "name": "Henry Dearborn",
  "life": "1751–1829",
  "role": "US Secretary of War, 1801–1809, responsible for Indian affairs",
  "side": "United States government",
  "where": "War Department, Washington",
  "lat": WASHINGTON[0], "lon": WASHINGTON[1],
  "vantage": 2, "vantage_label": "official across the table",
  "form": "official replies (letterbook copies)",
  "language": "English",
  "authenticity": "Clerk's file copies in the War Department letterbook (National Archives, RG 75), edited in the Papers of Thomas Jefferson; US government records.",
  "bio": "Dearborn ran the conferences with the Onöndowa'ga:' delegation after the first day and wrote the government's answers. His replies take Handsome Lake's message seriously as policy, promising a guarantee of lands and backing a ban on liquor, while steering clear of the quarrel over who led the Seneca.",
  "sources": [
    {"title": "Henry Dearborn's Reply, 13 March 1802 (Founders Online)", "url": FO_D13},
    {"title": "Henry Dearborn's Reply, 17 March 1802 (Founders Online)", "url": FO_D17},
  ],
 },
 {
  "id": "jefferson", "short": "Jefferson",
  "name": "Thomas Jefferson",
  "life": "1743–1826",
  "role": "President of the United States",
  "side": "United States government",
  "where": "Washington",
  "lat": WASHINGTON[0], "lon": WASHINGTON[1],
  "vantage": 2, "vantage_label": "the President, by letter",
  "form": "letters",
  "language": "English",
  "authenticity": "Letter of 3 Nov. 1802: recipient's copy, press copy (Library of Congress) and draft survive; printed in nineteenth-century collections of Jefferson's Indian addresses and on the Avalon Project. Letter of 12 Feb. 1803: press copy, Library of Congress. Both edited in the Papers of Thomas Jefferson.",
  "bio": "Jefferson met the delegation on 10 March 1802 and then left the talks to Dearborn. His November 1802 letter praising Handsome Lake's reform was kept by the prophet's followers; his February 1803 letter answered the prophet's objection to a land sale.",
  "sources": [
    {"title": "Thomas Jefferson to Handsome Lake, 3 November 1802 (Founders Online)", "url": FO_TJ1802},
    {"title": "To Brother Handsome Lake (Avalon Project)", "url": AVALON},
    {"title": "Thomas Jefferson to Handsome Lake, 12 February 1803 (Founders Online)", "url": FO_TJ1803},
  ],
 },
 {
  "id": "red-jacket", "short": "Red Jacket",
  "name": "Red Jacket (Sagoyewatha)",
  "life": "c. 1750–1830",
  "role": "Onöndowa'ga:' speaker and sachem at Buffalo Creek; Handsome Lake's chief rival",
  "side": "Onöndowa'ga:' (Seneca), Buffalo Creek",
  "where": "Buffalo Creek",
  "lat": BUFFALO_CK[0], "lon": BUFFALO_CK[1],
  "vantage": 2, "vantage_label": "rival, accused",
  "form": "speeches recorded by others",
  "language": "Seneca (recorded in English)",
  "authenticity": "His speeches survive in English versions by interpreters and listeners; his reply to the missionary at Buffalo Creek in 1805 is dated to the summer in Halliday Jackson's manuscript notes, while other printings give November; the versions differ in wording. Collected by Granville Ganter (2006).",
  "bio": "Red Jacket was the most famous Onöndowa'ga:' orator and the leader of the Buffalo Creek chiefs. In 1801 Handsome Lake accused him of witchcraft; in 1805 he answered a Christian missionary with a defence of his people's own way of worshipping the Great Spirit. He stands in this chapter as the prophet's opponent within the nation, not as a sceptic of the old religion.",
  "sources": [{"title": "Halliday Jackson, journal 1800, with later notes on Buffalo Creek (Beyond Penn's Treaty)", "url": HJ1800}],
 },
 {
  "id": "jimmy-johnson", "short": "Jimmy Johnson",
  "name": "Jimmy Johnson",
  "life": "1774–1854 (Newberry Library dates)",
  "role": "Onöndowa'ga:' preacher of the Gaiwiio at Tonawanda, in his 69th year in 1845",
  "side": "Longhouse (Gaiwiio) faithful, Tonawanda",
  "where": "Tonawanda, Grand Council of October 1845",
  "lat": TONAWANDA[0], "lon": TONAWANDA[1],
  "vantage": 3, "vantage_label": "preacher keeping the words",
  "form": "speech (translated and abridged in writing)",
  "language": "Seneca (English translation by Ely S. Parker)",
  "authenticity": "Newberry Library, Ayer MS 451: 'Translation of the speech made by Jimmy Johnson at the Grand Council ... Tonawanda', 12 pp., translated and abridged by Ely S. Parker, dated October 1845; a later note at the end reads 'Tonawanda August 18th 1852'. A copy in Lewis H. Morgan's papers (University of Rochester, manuscript vol. 1:16) gives the council as 12–13 October 1845.",
  "bio": "Thirty years after the prophet's death, Johnson recited the Gaiwiio to the assembled Haudenosaunee over two days. Ely Parker's abridged English translation is the earliest substantial written text of the teaching, made about 46 years after the first vision.",
  "sources": [
    {"title": "Ayer MS 451, Newberry Library", "url": NEWB},
    {"title": "Morgan papers, manuscript vol. 1:16 (University of Rochester)", "url": ROCH},
  ],
 },
 {
  "id": "ely-parker", "short": "Ely S. Parker",
  "name": "Ely S. Parker (Hasanoanda)",
  "life": "1828–1895",
  "role": "Tonawanda Onöndowa'ga:' youth of about seventeen in 1845, interpreter for his nation; later an engineer, Ulysses S. Grant's military secretary and US Commissioner of Indian Affairs",
  "side": "Onöndowa'ga:' (Seneca), Tonawanda",
  "where": "Tonawanda, October 1845",
  "lat": TONAWANDA[0], "lon": TONAWANDA[1],
  "vantage": 3, "vantage_label": "translator",
  "form": "translation (manuscript)",
  "language": "English from Seneca",
  "authenticity": "Translator named in the Newberry catalogue for Ayer MS 451; his papers are at the Newberry and the American Philosophical Society.",
  "bio": "Parker stood between two worlds: a Tonawanda Onöndowa'ga:' who put the Gaiwiio into English for Lewis Henry Morgan, and who later rose in the US Army and government. His abridgement shapes how English readers first met the teaching.",
  "sources": [{"title": "Ayer MS 451, Newberry Library", "url": NEWB}],
 },
 {
  "id": "morgan", "short": "L. H. Morgan",
  "name": "Lewis Henry Morgan",
  "life": "1818–1881",
  "role": "Rochester lawyer and ethnologist; adopted by the Tonawanda Onöndowa'ga:'; author of League of the Ho-dé-no-sau-nee, or Iroquois (Rochester, 1851)",
  "side": "American scholar, ally of Tonawanda in its land struggle",
  "where": "Rochester; Tonawanda councils",
  "lat": ROCHESTER[0], "lon": ROCHESTER[1],
  "waypoints": [wp(TONAWANDA, "Tonawanda council, Oct. 1845"), wp(ROCHESTER, "Rochester, League, 1851")],
  "vantage": 4, "vantage_label": "ethnologist",
  "form": "notes and a published book",
  "language": "English",
  "authenticity": "League of the Ho-dé-no-sau-nee (1851), dedicated to Ely S. Parker, prints a version of Johnson's preaching. The book places the council later than the manuscripts do; the Newberry and Rochester manuscripts date it October 1845.",
  "bio": "Morgan's League made Haudenosaunee institutions and the 'new religion' known to American readers. He depended on Ely Parker for language and access, and his account sets Handsome Lake's teaching among the nation's living ceremonies rather than as a curiosity.",
  "sources": [{"title": "Morgan papers, manuscript vol. 1:16 (University of Rochester)", "url": ROCH}],
 },
 {
  "id": "e-cornplanter", "short": "Ed. Cornplanter",
  "name": "Edward Cornplanter (Sosondowa)",
  "life": "fl. 1903",
  "role": "Onöndowa'ga:' preacher of the Gaiwiio at Cattaraugus",
  "side": "Longhouse (Gaiwiio) faithful, Cattaraugus",
  "where": "Newtown, Cattaraugus reservation",
  "lat": CATTARAUGUS[0], "lon": CATTARAUGUS[1],
  "vantage": 3, "vantage_label": "preacher who wrote it down",
  "form": "written recitation (Seneca), printed in English translation",
  "language": "Seneca (translated chiefly by William Bluesky)",
  "authenticity": "Parker's introduction says that Edward Cornplanter began rewriting the Gaiwiio in 1903 in an old minute book of the Seneca Lacrosse Club, after the earlier written Seneca text was lost, and later agreed to give it to New York State; the translation was made chiefly by William Bluesky. Printed 1913. The text is a sacred recitation transmitted orally for about a century before being written.",
  "bio": "Edward Cornplanter carried the recitation as a preacher and wrote it out so that it would not be lost. The version printed from his manuscript is the one most readers know, and its account of the first vision differs in detail from the Quaker journal written in 1799.",
  "sources": [
    {"title": "Parker, The Code of Handsome Lake, introduction (sacred-texts mirror)", "url": PK_INTRO},
    {"title": "The Code of Handsome Lake (sacred-texts.com index)", "url": PK_IDX},
  ],
 },
 {
  "id": "parker", "short": "A. C. Parker",
  "name": "Arthur Caswell Parker",
  "life": "1881–1955",
  "role": "Archaeologist at the New York State Museum, of Onöndowa'ga:' descent through his father (Cattaraugus); grand-nephew of Ely S. Parker",
  "side": "New York State Museum, Albany",
  "where": "Albany and Cattaraugus",
  "lat": ALBANY[0], "lon": ALBANY[1],
  "vantage": 4, "vantage_label": "editor of the printed Code",
  "form": "edited book with notes",
  "language": "English",
  "authenticity": "The Code of Handsome Lake, the Seneca Prophet, New York State Museum Bulletin 163 (Albany, 1913). A manuscript of 1912 is at Haverford. His footnotes add biographical dates, including the death on 10 August 1815 at Onondaga, without always naming their sources.",
  "bio": "Parker urged Edward Cornplanter to finish his written version and published it in English with notes on Longhouse ceremonies. His edition fixed the teaching in print a century after the prophet's death; its notes are those of a museum scholar, not a preacher.",
  "sources": [
    {"title": "The Code of Handsome Lake (New York State Museum bibliography)", "url": NYSM},
    {"title": "The Code of Handsome Lake, closing section with note on the death", "url": PK_END},
  ],
 },
]

def E(date_iso, date_display, precision, eye, place, headline, digest, quote, confidence, source_kind, source_note):
    return dict(date_iso=date_iso, date_display=date_display, precision=precision, eye=eye, place=place,
                headline=headline, digest=digest, quote=quote, confidence=confidence,
                source_kind=source_kind, source_note=source_note)

entries = [
 E("1799-03-26", "Third month 26th, 1799", "day", "simmons", "Cornplanter's town",
   "Nine men go to Buffalo for the annuity",
   "Simmons notes that Cornplanter sent nine of his men to Buffalo to collect the nation's annuity; they came back after fourteen days with $1,560 and some goods. On the same page he records his own harsh view of an elderly woman he calls a source of wickedness, and his sense that the town had long lived in a dark state. It is an ordinary entry in a hard spring, three months before the first vision.",
   "", "verified", "firsthand", "Simmons journal vol. 2 (1799), p. 26 (Beyond Penn's Treaty)."),
 E("1799-06", "June 1799, shortly before the 15th", "range", "simmons", "Cornplanter's town",
   "A woman accused of poisoning has been killed",
   "In the weeks before the vision, Simmons's pages show that a woman accused of poisoning others had recently been killed; the passage just before the 15 June entry ends on a cruel act committed amid drinking. When Handsome Lake reported his vision, the message he gave said that the Great Spirit knew of poisoners, that one had lately been killed, and that another, a man, was still living. The killing is the grim background against which the first message was heard.",
   "", "approx", "firsthand", "Simmons journal vol. 2, pp. 38 and 41; the exact day of the killing is not on the pages seen."),
 E("1799-06-15", "Sixth month 15th, 1799 (Saturday)", "day", "simmons", "Cornplanter's town",
   "The old man lies breathless; Cornplanter is sent for",
   "Simmons writes that Cornplanter was three-quarters of a mile away, where men were building him a house and the Friends a schoolhouse, when a messenger came: his brother, who had been declining for several years, was dying. Cornplanter found many people gathered and his brother lying without breath for about half an hour. About two hours later the sick man came to himself. This is the earliest dated record of the first vision, written by an eyewitness of the town within days.",
   "", "verified", "firsthand", "Simmons journal vol. 2 (1799), p. 38, entry headed 'Sixth month 15th' (Beyond Penn's Treaty)."),
 E("1799-06-15", "15 June 1799, as told to Simmons", "day", "handsome-lake", "Cornplanter's town",
   "Three messengers and a handful of berries",
   "As Simmons recorded what Handsome Lake told the town, three persons had come to him with a message: the Great Spirit saw what people did and thought, including those who poisoned others. He asked his brother to call the people into council and repeat his words, and asked that everyone at the council take some dried berries, at least one each. In this earliest telling the messengers are three; a fourth, he later said, had stayed behind.",
   "", "verified", "secondhand", "Simmons journal vol. 2 (1799), pp. 41–43; Handsome Lake's words reach the page through an interpreter and Simmons's pen."),
 E("1799-06-15", "15 June 1799, as recited in 1903 and printed in 1913", "day", "e-cornplanter", "Cattaraugus (recitation); Cornplanter's town (scene)",
   "The Code's version: four beings, a strawberry thanksgiving",
   "The recitation written down by Edward Cornplanter in 1903 tells the same awakening in its own sacred order: four beings bring the Creator's message, tie the sick man's recovery to a thanksgiving dance, and say the strawberry observance should be kept every year, its juice a medicine. They call on the people to repent of wrongdoing, strong drink among it. Simmons's 1799 journal speaks of three messengers with a fourth absent, and Handsome Lake told Washington in 1802 of four angels; the Code keeps four.",
   "whatsoever you think is evil is evil.", "verified", "secondhand",
   "Parker, Code of Handsome Lake (1913), 'The Message of the Four Beings', pp. 25–26; oral tradition written down c. 104 years after the event."),
 E("1799-06-15", "15 June 1799, later the same day (as recorded by Simmons)", "day", "cornplanter", "Cornplanter's town",
   "Cornplanter calls the council his brother asked for",
   "Simmons records that the sick man's request was carried out: his brother called the people together, repeated the message, and each person took some of the dried berries the same day. Cornplanter, already the town's leader and the Quakers' host, became the first public voice of the message. Which day the council sat is inferred from the journal's wording, not stated with a date.",
   "", "approx", "secondhand", "Simmons journal vol. 2, p. 41."),
 E("1799-06-16", "June 1799 (undated page after the vision)", "range", "simmons", "Cornplanter's town",
   "A council gathered faster than ever before",
   "At Cornplanter's request Simmons and his companion Joel Swayne attended a council that assembled on shorter notice than he had ever seen: men, women and children, many of them, he thought, solemn and weighty. He felt the love of God among them and spoke near the close, and the old chief's sister came afterwards to thank him. A note follows on what 'the three persons' had told the sick man.",
   "", "approx", "firsthand", "Simmons journal vol. 2, p. 42; page undated, placed by its position after the 15 June entry."),
 E("1799-08", "Summer 1799 (undated pages; dated to August by later historians)", "month", "handsome-lake", "Cornplanter's town",
   "The fourth messenger and a seven-hour trance",
   "Simmons recorded a second experience. Handsome Lake, ill for weeks, dreamed that a visitor who seemed like the Great Spirit asked whether he remembered the three men; there had been four, one had stayed behind, and that one had now come for him. He then lay seven hours, limbs cold and body warm, and was led by a guide in a sky-coloured garment carrying a bow and one arrow, meeting two people who had died, among them a grieving daughter whose family the journal ties to Cornplanter.",
   "", "approx", "secondhand", "Simmons journal vol. 2, pp. 43 and 46 (undated); the August date follows later historians' reading of the sequence."),
 E("1799-08", "Summer 1799, as recited 1903, printed 1913", "month", "e-cornplanter", "Cattaraugus (recitation)",
   "The Code's long 'Journey over the Great Sky-Road'",
   "The printed Code gives a long section, numbered 82 to 130, titled 'The Journey Over the Great Sky-Road', in which the prophet is guided along the road the dead travel. It corresponds to the journey Simmons heard about in 1799, but at far greater length, after a century of recitation. The two are set together here as two forms of one remembered experience, one written by an outsider within weeks, the other carried by the faithful.",
   "", "approx", "secondhand", "Parker, Code of Handsome Lake (1913), table of contents; the Simmons parallel is drawn from pp. 43–46 of his journal."),
 E("1799-09", "Late summer 1799 (undated)", "range", "simmons", "Cornplanter's town",
   "Writing down the sick man's sayings",
   "Simmons went to Cornplanter's to record the sayings of the sick man, now largely recovered. Cornplanter told him he liked some white ways and some Indian ways, that leading his people from their customs would take a long time, and that they meant to keep their Worship Dance twice a year because they could not read and knew no other way to worship the Great Spirit. The Quaker and the chief were negotiating what change would mean.",
   "", "approx", "firsthand", "Simmons journal vol. 2, p. 56 (undated)."),
 E("1799-09", "Late summer or autumn 1799 (undated)", "range", "simmons", "Cornplanter's town",
   "A ceremony the Quaker calls idolatry",
   "Simmons describes days of ceremony: men and boys standing in circles, silent, eyes on the ground; speeches between dances 'by way of preaching', one speaker called their Minister; shared food at sundown; on the second day a dog burned to ashes. He judged it vanity and idolatry and asked to speak with Cornplanter that evening. It is an outsider's hostile description of ceremonies that the Gaiwiio would keep.",
   "", "approx", "firsthand", "Simmons journal vol. 2, p. 62 (undated)."),
 E("1799-09", "Autumn 1799, before Simmons left (undated)", "range", "simmons", "Cornplanter's town",
   "Cornplanter: who will keep the whiskey out?",
   "At a council the chiefs said they had looked among themselves and found no fault in the Friends' conduct. Cornplanter thanked Simmons especially for trying to keep large quantities of whiskey out of the town and said he would have no one to help him if Simmons left. The Friends then asked the council to step aside so they could confer.",
   "", "approx", "firsthand", "Simmons journal vol. 2, p. 81 (undated); placed before the October departure."),
 E("1799-10-06", "First day, Tenth month 6th, 1799 (Sunday)", "day", "simmons", "Cornplanter's town to Genesinguhta",
   "Farewell at Cornplanter's town",
   "Simmons took leave of many people at the town, some of them sorry to see him go, and went about nine miles up the river by canoe to Genesinguhta, where his companions lived; some principal men came to see him off. The next day he parted from Halliday Jackson and Joel Swayne and set out with Cornplanter and others.",
   "", "verified", "firsthand", "Simmons journal vol. 2, p. 85."),
 E("1799-10-08", "Third day, [Tenth month] 8th, 1799", "day", "simmons", "Woods on the road east",
   "Rain on the road home, with Cornplanter",
   "Cornplanter, whom Simmons calls his old friend, gathered fern and grass for them to sleep on; rain woke them and fell until about noon. They pushed on through wet brush on a hard path through empty woods, and Simmons gave thanks to God for bringing them through. It is a quiet record of the two men together a few months after the vision.",
   "", "verified", "firsthand", "Simmons journal vol. 2, p. 87."),
 E("1800-02", "Early 1800 (dated to February by later historians)", "month", "handsome-lake", "Cornplanter's town",
   "A third vision, during the yearly ceremonies",
   "In the winter after Simmons left, Handsome Lake reported another vision, which he set out at a council at Cornplanter's town during the yearly ceremonies, at which, Jackson recorded, about twenty days of dancing and feasting took place. The content reaches the record only through Jackson's note that the old man described several strange things shown to him in a trance.",
   "", "approx", "secondhand", "Halliday Jackson journal 1800 (Swarthmore), as transcribed on Beyond Penn's Treaty; the February date follows later historians."),
 E("1800-03-02", "3rd month 2nd, 1800", "day", "jackson", "Cornplanter's town",
   "Asked whether the vision is true, the Quaker declines",
   "At the Onöndowa'ga:' request Jackson went to Cornplanter's village to write down a speech: Cornplanter's brother, 'the old man', set out what he had seen in a trance. Jackson recorded it but did not copy it into this account. The council asked him whether the things were true; he declined to give an opinion and went home the next day.",
   "", "verified", "firsthand", "Halliday Jackson, 'Some account of my residence among the Indians' (1800), PDF transcription, Beyond Penn's Treaty."),
 E("1800-05", "'Yai'kni [May], early in the moon, in the year 1800' (as the Code opens)", "month", "e-cornplanter", "Cattaraugus (recitation); Allegheny and Pittsburgh (scene)",
   "The Code opens in a time of trouble",
   "The printed recitation begins not with the vision but with its cause: in May 1800 by its reckoning, hunters go down the Allegheny to Pittsburgh, trade skins and meat for strong drink, and bring a barrel home. Quarrels follow, families flee to the bush, and hungry dogs cry in the village. The Code's year differs from the Quaker journal, which puts the first vision in June 1799.",
   "", "verified", "secondhand", "Parker, Code of Handsome Lake (1913), 'A Time of Trouble', pp. 20–21; recited from memory, written 1903."),
 E("1800-05-08", "5th month 8th, 1800", "day", "jackson", "Genesinguhta",
   "Killings blamed on drink at Buffalo Creek and Stump Creek",
   "Cornplanter came back from a council at Buffalo Creek and told the Friends of disunity among the nations and of a man stabbed to death there, his killer not arrested though whites were present; and of an elder brother who killed his younger brother in a hunting quarrel near Stump Creek. Cornplanter blamed strong drink and wrote to Congress about it. Jackson added his own criticism of Christians who defended drinking.",
   "", "verified", "firsthand", "Halliday Jackson journal 1800, pp. 5–6 and PDF transcription."),
 E("1800-06-12", "6th month 12th, 1800", "day", "jackson", "Cornplanter's town",
   "A young war chief: we will spill the traders' whisky",
   "At a council a young war chief spoke for the Onöndowa'ga:': they had resolved to refuse liquor and would pour out any whisky traders brought to sell. He thanked the Great Spirit for the fine day and for the Quakers' help. A year after the first vision, the temperance message had become a public resolution.",
   "", "verified", "firsthand", "Halliday Jackson journal 1800, PDF transcription."),
 E("1800-06-14", "6th month 14th and 17th, 1800", "range", "jackson", "Cornplanter's town ('Conishadaga')",
   "The Friends' presence 'ordered by the Great Spirit'",
   "Back from Pittsburgh, the chiefs met the Friends in council and said their coming had been ordered by the Great Spirit; Jackson spoke of their resolve against strong drink. On the 17th Cornplanter came to bid him farewell and said the Great Spirit was pleased with the Quakers' work. Jackson soon left for Pennsylvania after more than two years away.",
   "", "verified", "firsthand", "Halliday Jackson journal 1800, PDF transcription; APS guide entry 39374."),
 E("1801-06", "June 1801", "month", "handsome-lake", "Allegany and Buffalo Creek",
   "A council names him high priest",
   "The editors of the Jefferson Papers record that in June 1801 an Onöndowa'ga:' council named Handsome Lake high priest and principal sachem in all things civil and religious. Two years after the first vision, the prophet had become a political leader as well, at a time when the nation was divided between the Allegany people and the Buffalo Creek chiefs.",
   "", "approx", "secondhand", "Founders Online, editorial note to 'Conference with Handsome Lake' (Papers of Thomas Jefferson, vol. 37), citing contemporary records."),
 E("1801", "1801, a few months before November (spring by some accounts)", "year", "handsome-lake", "Buffalo Creek",
   "He accuses Red Jacket of witchcraft",
   "According to the Jefferson Papers editors, Handsome Lake accused Red Jacket of witchcraft, saying Red Jacket had made a member of Cornplanter's family ill; he also opposed a sale of land along the Niagara River that Red Jacket had proposed. Witchcraft was a capital charge in Onöndowa'ga:' communities of the time, and historians describe further accusations by the prophet in the following years that divided his people. Red Jacket was not harmed.",
   "", "approx", "secondhand", "Founders Online, editorial note to 'Conference with Handsome Lake'; the month is not given."),
 E("1802-03-10", "10 March 1802 (Wednesday)", "day", "handsome-lake", "Washington",
   "To the President: four angels, and a fifth on earth",
   "In the first conference, with Jefferson and Dearborn present, Handsome Lake said the Great Spirit had appointed four angels and himself as a fifth to guide his people, and that this was the third year since his appointment. He blamed liquor for his people's troubles, said the whites had erred in taking nearly all their land, asked for a written deed to what remained, warned of sickness if the business went unsettled, and named two sober young men, Charles O'Bail and Strong, for public business. He defended Cornplanter against the Buffalo Creek chiefs.",
   "", "verified", "official record", "Address of Handsome Lake, [10 March 1802], War Department letterbook copy (RG 75), Founders Online; date supplied by the editors."),
 E("1802-03-13", "13 March 1802", "day", "dearborn", "War Department, Washington",
   "Dearborn: Congress may ban liquor; your lands are yours",
   "Writing for the President, Dearborn called Handsome Lake the people's friend and teacher and urged them to follow his advice, noting that the four angels had asked him to choose two sober young men. He said the Great Council of the Sixteen Fires was considering a ban on selling spirits to Native peoples, which would please the Great Spirit, and promised a written paper assuring their lands could not be taken without consent.",
   "the Great Spirit will take care of you", "verified", "official record", "Henry Dearborn's Reply, 13 March 1802 (RG 75 letterbook), Founders Online; US government record."),
 E("1802-03-15", "15 March 1802", "day", "handsome-lake", "Washington",
   "Deeds 'so long as the sun shall shine'",
   "Handsome Lake relayed the four angels' instruction that the reserved lands be secured by a separate deed for each tract, kept by trustworthy young men. He recalled the 1797 sale, the lost deed for the Cattaraugus reservation and a 42-square-mile tract on the Allegany surveyed but never deeded, and feared dispossession once the bargains were forgotten. In a second short talk he said his loyalty to the Great Spirit made him press hard, and that once the business was done he would give the rest of his life to farming.",
   "", "verified", "official record", "Addresses of Handsome Lake, [15 March 1802], Documents III and V, Founders Online; dates supplied from a notation on Document VI."),
 E("1802-03-15", "15 March 1802", "day", "blue-eyes", "Washington",
   "'Perfect confidence in Handsome Lake'",
   "Blue Eyes, specially deputed, thanked the officials for the friendly conduct of business and said the delegation had come to support the man deputed by the four angels, to lighten his burdens and see the work done. The nation, he said, had full confidence in Handsome Lake and would follow his instructions.",
   "", "verified", "official record", "Address of Blue Eyes, [15 March 1802], Founders Online."),
 E("1802-03-15", "15 March 1802", "day", "cornplanter", "Washington",
   "Cornplanter presses his own land claim",
   "Cornplanter also spoke on the 15th, the editors note, and the government's replies show what he raised: a claim to ten square miles on the Allegany that Thomas Morris had promised him, and reports that he had lost the President's confidence. He came as the prophet's half-brother and as a chief whose standing at home was under attack.",
   "", "approx", "official record", "Founders Online footnote to Document VI; content inferred from Dearborn's reply of 17 March and Jefferson's letter of 12 Feb. 1803."),
 E("1802-03-17", "17 March 1802", "day", "dearborn", "War Department, Washington",
   "A general guarantee, $150 and a safe-conduct",
   "Dearborn answered the talk of the 15th: the President regretted the lost deeds and gave instead a written general guarantee of the Onöndowa'ga:' lands within the United States, not to be taken without consent. He rejected reports that Cornplanter had lost the President's confidence, promised an inquiry into his claim, urged Blue Eyes to follow Handsome Lake's counsel, and gave the delegation $150 with shirts, axes, hoes and provisions to be drawn at Fort Pitt, and a safe-conduct for the road.",
   "", "verified", "official record", "Henry Dearborn's Reply, 17 March 1802, and editorial note, Founders Online."),
 E("1802-11-03", "3 November 1802", "day", "jefferson", "Washington",
   "Jefferson: 'Go on then, brother'",
   "Answering a written message sent through the agent Callender Irvine, Jefferson praised the Onöndowa'ga:' campaign against liquor and promised the United States would help restrict its sale. He repeated that their lands were theirs unless they chose to sell, defended a sale to New York at Black Rock, and urged sobriety, farming and weaving. The editors, citing Anthony F. C. Wallace, note that the letter was treasured by Handsome Lake's followers and that a framed text has hung in Seneca council houses.",
   "Go on then, brother, in the great reformation you have undertaken.", "verified", "firsthand",
   "Jefferson to Handsome Lake, 3 Nov. 1802, Founders Online; text also on the Avalon Project. Handsome Lake's own message is lost."),
 E("1803-02-12", "12 February 1803", "day", "jefferson", "Washington",
   "Jefferson on the Great Spirit and land sales",
   "Replying to a lost letter of 18 January in which Handsome Lake objected that New York had bought land without the whole nation's consent, Jefferson argued that a nation must act by its great majority. If the people believed the Great Spirit forbade selling land, they should not sell and would not be forced to; but, he wrote, the Great Spirit had not forbidden the United States to buy. He promised an inquiry into Cornplanter's claim and welcomed the prophet's disapproval of chiefs who had broken into a storehouse at Buffalo Creek.",
   "the Great Spirit has not forbidden us to purchase", "verified", "firsthand", "Jefferson to Handsome Lake, 12 Feb. 1803, press copy, Library of Congress; Founders Online."),
 E("1805-07", "Summer 1805 (other printings give November)", "range", "red-jacket", "Buffalo Creek",
   "Red Jacket answers the Boston missionary",
   "At a council at Buffalo Creek, a missionary from Boston urged the Six Nations' chiefs to accept his religion. Red Jacket answered that the Great Spirit had ordered their meeting and defended his people's own way of worship, while condemning the strong liquor the whites had brought among them. Jackson's manuscript notes date the council to the summer of 1805; printed versions of the speech differ in date and wording.",
   "", "approx", "secondhand", "Halliday Jackson manuscript 1800 with later notes, pp. 31–39 (summary in APS guide 39374 and Beyond Penn's Treaty PDF)."),
 E("1806-09-13", "A few days before Second-day [15 September] 1806", "range", "jackson", "Allegany reservation",
   "Connudia sets the day; the town has moved upriver",
   "Returning with a Quaker committee, Jackson found that a spring flood had washed away much soil and that most of the people had moved farther up the river. Connudia, the Friends' spelling of Handsome Lake's name, came to arrange a council and, because many were soon leaving for a general council of the Six Nations at Buffalo Creek, agreed on the coming Second-day.",
   "", "approx", "firsthand", "Halliday Jackson's Journal, 1806, p. 8 (Beyond Penn's Treaty); month inferred from the weekday and the season."),
 E("1806-09-15", "Second-day [Monday] 15 [September] 1806", "day", "jackson", "Cold Spring, Allegany reservation",
   "A trumpet, a long council house, and melons",
   "At about eight in the morning the Friends walked up the river to the new town at Cold Spring; a trumpet was sounded several times and people gathered. About noon they were invited into a long building prepared for councils, and Connudia opened, after the customary ceremony, by thanking the Great Spirit for their safe journey. Earlier the women had served them cantaloupes and watermelons.",
   "", "approx", "firsthand", "Halliday Jackson's Journal, 1806, p. 11; the month is inferred (15 Sept. 1806 was a Monday)."),
 E("1806-09-15", "15 [September] 1806, as recorded by Jackson", "day", "handsome-lake", "Cold Spring",
   "The prophet opens the council at Cold Spring",
   "Seven years after the first vision, Handsome Lake appears in a Quaker journal not as a sick man but as the leader of a new town, opening a council in a long council house with thanks to the Great Spirit for his visitors' safe journey. Jackson's page breaks off as he begins to describe how the people had lived.",
   "", "approx", "secondhand", "Halliday Jackson's Journal, 1806, p. 11; identification of 'Connudia' with Handsome Lake follows the Quaker usage of the period."),
 E("1806-09-16", "16th–17th [September] 1806", "range", "cornplanter", "Allegany reservation",
   "Cornplanter: not regarded as a chief at this time",
   "At a large council attended by many principal women, Cornplanter urged the people to weigh the Friends' words, then left for Buffalo, saying he was not regarded as a chief at that time. Jackson also notes that Cornplanter's sister, a principal woman, said she was not satisfied with a speech Silverheels had made. The half-brother who had hosted the mission now stood aside.",
   "", "approx", "secondhand", "Halliday Jackson's Journal, 1806, pp. 25 and 44; exact days uncertain."),
 E("1806-09-19", "19th [September] 1806", "day", "jackson", "Tunesassa to Cattaraugus",
   "A two-storey house at the Cold Spring",
   "Leaving Tunesassa for Cattaraugus, the Friends rode up a valley on a new road cut by the Holland Land Company and passed John Peirce, whose name was Tus,sky, building a weather-boarded two-storey house at the Cold Spring with a carpenter. At the council on the 16th Peirce had said he had work in hand that he thought the Great Spirit would be well pleased with.",
   "", "approx", "firsthand", "Halliday Jackson's Journal, 1806, p. 49."),
 E("1815-08-10", "10 August 1815 (as given by Parker, 1913)", "day", "parker", "Onondaga",
   "Death at Onondaga",
   "In a footnote to the Code, Parker gives the date of Handsome Lake's death as 10 August 1815 at Onondaga: in a small cabin near a creek, with three attendants sworn to keep the details secret, while his nephew Henry Obeal did not reach him in time. The recitation reckons his ministry at sixteen years. Parker was writing almost a century later and does not name his source.",
   "", "verified", "secondhand", "Parker, Code of Handsome Lake (1913), closing section, footnote (sacred-texts cohl141)."),
 E("1815-08", "August 1815, as recited 1903, printed 1913", "month", "e-cornplanter", "Onondaga (scene)",
   "'I will soon go to my new home'",
   "The recitation closes with the prophet's farewell: he would soon leave for a new home on a path to the Creator's world; those who followed his teaching would follow in his footsteps; and he feared that smoke would blind many to the Gaiwiio. He asked that, after he was gone, people keep doing what he had taught. The preacher then gives thanks for the four messengers and the Creator.",
   "I will soon go to my new home", "verified", "secondhand", "Parker, Code of Handsome Lake (1913), p. 80, signed by Edward Cornplanter."),
 E("1830", "1830", "year", "jackson", "Philadelphia",
   "Jackson's mission account goes into print",
   "Fifteen years after the prophet's death, Jackson published Civilization of the Indian Natives in Philadelphia, a Quaker account of the mission to the Onöndowa'ga:' drawing on the journals kept on the Allegheny. It made the Friends' side of the story public long before the Quaker manuscripts or the Gaiwiio itself were printed.",
   "", "verified", "later firsthand", "APS guide, Halliday Jackson journals (entry 39374), noting that some of the material was printed as Civilization of the Indian Natives (Philadelphia, 1830)."),
 E("1845-10-12", "12–13 October 1845", "range", "jimmy-johnson", "Tonawanda, Grand Council of the Confederacy",
   "Two days of the Good Message at Tonawanda",
   "Before the Grand Council of the Haudenosaunee, Jimmy Johnson, in his 69th year, repeated the prophet's teaching, which the translation describes as precepts communicated from heaven about 46 years before. It recounts the long illness, how Handsome Lake resigned himself to the Creator, was thought dead and stirred again, and what the messengers taught against liquor and for the old customs and right conduct.",
   "", "verified", "secondhand", "Newberry Library, Ayer MS 451 (catalogue and volunteer transcription summary); Rochester, Morgan papers vol. 1:16 gives 12–13 Oct. 1845."),
 E("1845-10-12", "October 1845", "month", "ely-parker", "Tonawanda",
   "A seventeen-year-old translates and abridges",
   "Ely S. Parker, a young Tonawanda Onöndowa'ga:', put Johnson's speech into English in a twelve-page abridgement. A later note on the manuscript, 'Tonawanda August 18th 1852', records that the papers first passed into the hands of the Seneca chief Stephen Silver Smith. It is the earliest substantial written form of the Gaiwiio.",
   "", "verified", "secondhand", "Newberry Library, Ayer MS 451, catalogue record."),
 E("1845-10-12", "October 1845", "month", "morgan", "Tonawanda",
   "Morgan's copy of the speech",
   "Among Lewis Henry Morgan's papers at Rochester is a translation of Johnson's speech at the Grand Council held at Tonawanda on 12 and 13 October 1845, the raw material for what he would later publish. Morgan was working with Ely Parker on Haudenosaunee institutions at this time.",
   "", "approx", "secondhand", "University of Rochester, Morgan papers, manuscript vol. 1:16 (catalogue page)."),
 E("1851", "1851", "year", "morgan", "Rochester",
   "League of the Iroquois sets the teaching in print",
   "Morgan's League of the Ho-dé-no-sau-nee, dedicated to Ely S. Parker, gave American readers an account of Handsome Lake's 'new religion' and of Johnson's preaching at Tonawanda, treating it as a living part of Haudenosaunee life. The book places the council at a later date than the 1845 manuscripts, one source of the confusion over when Johnson spoke.",
   "", "approx", "secondhand", "Morgan, League of the Ho-dé-no-sau-nee (Rochester, 1851); dating compared with Ayer MS 451."),
 E("1903", "1903", "year", "e-cornplanter", "Cattaraugus",
   "The Gaiwiio rewritten in a lacrosse club minute book",
   "After the earlier written Seneca text was lost, Edward Cornplanter began writing the Gaiwiio out again in 1903 in an old minute book of the Seneca Lacrosse Club. Arthur Parker learned of it after he had begun and urged him to finish; Cornplanter later agreed to give it to New York State for preservation.",
   "", "verified", "secondhand", "Parker, Code of Handsome Lake (1913), introduction, pp. 5–8."),
 E("1913", "1913", "year", "parker", "Albany",
   "The Code printed as Museum Bulletin 163",
   "Parker published The Code of Handsome Lake, the Seneca Prophet as New York State Museum Bulletin 163, with the translation made chiefly by William Bluesky and his own notes on Longhouse ceremonies. He counts the teaching over sixteen years, ending with the prophet's death in 1815, and calls Cold Spring the old home of Handsome Lake.",
   "", "verified", "secondhand", "NYSM bibliography; Parker, introduction (sacred-texts mirror)."),
]

claims = [
 {"date_iso": "1799-06-15", "date_display": "15 June 1799", "eye": "simmons", "claim": "The sick man lay breathless about half an hour and revived two hours later; recorded within days", "form": "diary", "evidence": "Simmons journal vol. 2, p. 38", "confidence": "verified"},
 {"date_iso": "1799-06-15", "date_display": "15 June 1799", "eye": "handsome-lake", "claim": "Three persons brought the Great Spirit's message about poisoners and berries; told the same month", "form": "vision account", "evidence": "Simmons journal vol. 2, pp. 41–42", "confidence": "verified"},
 {"date_iso": "1799-06-15", "date_display": "15 June 1799 (written 1903)", "eye": "e-cornplanter", "claim": "Four beings brought the Creator's message and ordered a strawberry thanksgiving; first written c. 1845, rewritten 1903", "form": "scripture", "evidence": "Parker, Code of Handsome Lake (1913), pp. 25–26", "confidence": "verified"},
 {"date_iso": "1799-08", "date_display": "summer 1799", "eye": "handsome-lake", "claim": "A fourth messenger came for him; seven-hour trance and journey with a guide", "form": "vision account", "evidence": "Simmons journal vol. 2, pp. 43, 46", "confidence": "approx"},
 {"date_iso": "1799-09", "date_display": "1799", "eye": "simmons", "claim": "Judged the Onöndowa'ga:' ceremonies vanity and idolatry", "form": "diary", "evidence": "Simmons journal vol. 2, p. 62", "confidence": "approx"},
 {"date_iso": "1800-03-02", "date_display": "2 March 1800", "eye": "jackson", "claim": "Wrote down the old man's trance account; refused to say whether it was true", "form": "diary", "evidence": "Halliday Jackson journal 1800 (Swarthmore)", "confidence": "verified"},
 {"date_iso": "1800-06-12", "date_display": "12 June 1800", "eye": "jackson", "claim": "Council resolved to refuse liquor and spill traders' whisky", "form": "diary", "evidence": "Halliday Jackson journal 1800", "confidence": "verified"},
 {"date_iso": "1801-06", "date_display": "June 1801", "eye": "handsome-lake", "claim": "Named high priest and principal sachem in civil and religious matters", "form": "report", "evidence": "Jefferson Papers editorial note, vol. 37", "confidence": "approx"},
 {"date_iso": "1801", "date_display": "1801", "eye": "handsome-lake", "claim": "Accused Red Jacket of witchcraft in the illness of a Cornplanter relative", "form": "report", "evidence": "Jefferson Papers editorial note, vol. 37", "confidence": "approx"},
 {"date_iso": "1802-03-10", "date_display": "10 March 1802", "eye": "handsome-lake", "claim": "Told the President that four angels and he as a fifth were appointed to guide his people", "form": "other", "evidence": "War Department letterbook, RG 75 (Founders Online)", "confidence": "verified"},
 {"date_iso": "1802-03-15", "date_display": "15 March 1802", "eye": "blue-eyes", "claim": "The nation had full confidence in Handsome Lake, deputed by the four angels", "form": "other", "evidence": "War Department letterbook, RG 75", "confidence": "verified"},
 {"date_iso": "1802-03-17", "date_display": "17 March 1802", "eye": "dearborn", "claim": "Government issued a general guarantee of Seneca lands and urged following Handsome Lake's counsel", "form": "report", "evidence": "Dearborn reply, RG 75 (Founders Online)", "confidence": "verified"},
 {"date_iso": "1802-11-03", "date_display": "3 Nov. 1802", "eye": "jefferson", "claim": "Praised 'the great reformation' and pledged help against the liquor trade", "form": "letter", "evidence": "Jefferson Papers; Avalon Project", "confidence": "verified"},
 {"date_iso": "1803-02-12", "date_display": "12 Feb. 1803", "eye": "jefferson", "claim": "If the Great Spirit forbade selling land, the Seneca need not sell; the US would still buy", "form": "letter", "evidence": "Jefferson Papers, vol. 39", "confidence": "verified"},
 {"date_iso": "1815-08-10", "date_display": "10 Aug. 1815 (written 1913)", "eye": "parker", "claim": "Died at Onondaga, attendants sworn to secrecy; first printed 98 years later", "form": "other", "evidence": "Parker, Code of Handsome Lake, footnote", "confidence": "verified"},
 {"date_iso": "1845-10-12", "date_display": "12–13 Oct. 1845", "eye": "jimmy-johnson", "claim": "Recited the prophet's precepts as communicated from heaven 46 years before", "form": "sermon", "evidence": "Newberry Ayer MS 451; Rochester Morgan papers 1:16", "confidence": "verified"},
]

convergences = [
 {"date": "1799-06-15", "label": "The first vision, 15 June 1799", "eyes": ["simmons", "handsome-lake", "cornplanter", "e-cornplanter"],
  "note": "Simmons's journal, written within days, gives the breathless half hour, the revival and three messengers; the recitation written down in 1903 gives four beings and a strawberry thanksgiving. Cornplanter is the link in both, sent for in one and calling the council in the other. The earliest record is Simmons's; the fullest is the Code."},
 {"date": "1799-08", "label": "The second vision and the sky journey, summer 1799", "eyes": ["handsome-lake", "simmons", "e-cornplanter"],
  "note": "An outsider's few pages on a fourth messenger and a seven-hour trance stand beside the forty-nine numbered sections of the recited journey: the same experience at two distances, one of weeks and one of a century."},
 {"date": "1800-03-02", "label": "The third vision told in council, early 1800", "eyes": ["handsome-lake", "jackson"],
  "note": "The council asked the Quaker whether the vision was true; Jackson recorded it and declined to judge. His silence is the record's own refusal of a verdict."},
 {"date": "1802-03-10", "label": "First conference in Washington, 10–13 March 1802", "eyes": ["handsome-lake", "dearborn", "jefferson"],
  "note": "Handsome Lake spoke of four angels and lost lands; the government answered in policy, a liquor ban and a paper on land, calling him the people's teacher without remarking on the angels."},
 {"date": "1802-03-15", "label": "Second conference, 15–17 March 1802", "eyes": ["handsome-lake", "blue-eyes", "cornplanter", "dearborn"],
  "note": "Three Onöndowa'ga:' speakers on one day: the prophet asking for deeds, his follower declaring confidence, his half-brother pressing his own claim. Dearborn's answer of the 17th addresses all three and backs the prophet."},
 {"date": "1806-09-15", "label": "Council at Cold Spring, September 1806", "eyes": ["jackson", "handsome-lake", "cornplanter"],
  "note": "The prophet opens a council in a new town; the half-brother who once hosted the mission says he is not then regarded as a chief. The Quaker records the shift in power without comment."},
 {"date": "1815-08-10", "label": "Death at Onondaga, 10 August 1815", "eyes": ["parker", "e-cornplanter"],
  "note": "The recitation preserves the farewell; Parker's note supplies the date, the place and the secrecy of the attendants. No contemporary record of the death is among the sources here."},
 {"date": "1845-10-12", "label": "Grand Council at Tonawanda, 12–13 October 1845", "eyes": ["jimmy-johnson", "ely-parker", "morgan"],
  "note": "A preacher recites, a young Onöndowa'ga:' translates and abridges, and an ethnologist keeps a copy: the moment the Gaiwiio first passed into English at length."},
]

ties = [
 {"a": "handsome-lake", "b": "cornplanter", "kind": "relative", "note": "Half-brothers through their mother; Cornplanter was summoned when Handsome Lake lay as if dead and called the first council."},
 {"a": "simmons", "b": "cornplanter", "kind": "met", "note": "Simmons lived at Cornplanter's town, and the chief travelled with him when he left in October 1799."},
 {"a": "simmons", "b": "jackson", "kind": "met", "note": "Fellow Quaker missionaries on the Allegheny; Simmons took leave of Jackson and Joel Swayne on 7 October 1799."},
 {"a": "jackson", "b": "handsome-lake", "kind": "met", "note": "Jackson wrote down his vision speech in March 1800 and sat in his council at Cold Spring in 1806."},
 {"a": "handsome-lake", "b": "red-jacket", "kind": "opposite sides", "note": "Rivals for leadership; in 1801 Handsome Lake accused Red Jacket of witchcraft and opposed his proposed land sale."},
 {"a": "handsome-lake", "b": "dearborn", "kind": "met", "note": "Dearborn conducted the March 1802 conferences and wrote the government's replies."},
 {"a": "handsome-lake", "b": "jefferson", "kind": "met", "note": "Jefferson attended the first meeting on 10 March 1802 and wrote to him in November 1802 and February 1803."},
 {"a": "blue-eyes", "b": "handsome-lake", "kind": "influenced", "note": "Blue Eyes told Washington the nation had put its business in Handsome Lake's hands."},
 {"a": "jefferson", "b": "dearborn", "kind": "met", "note": "President and Secretary of War; Dearborn spoke for Jefferson in the later conferences."},
 {"a": "jimmy-johnson", "b": "ely-parker", "kind": "met", "note": "Parker translated and abridged Johnson's 1845 speech at Tonawanda."},
 {"a": "ely-parker", "b": "morgan", "kind": "influenced", "note": "Parker was Morgan's interpreter and collaborator; Morgan dedicated League of the Iroquois (1851) to him."},
 {"a": "parker", "b": "ely-parker", "kind": "relative", "note": "Arthur C. Parker was Ely S. Parker's grand-nephew; both put the Gaiwiio into English, sixty-eight years apart."},
 {"a": "e-cornplanter", "b": "parker", "kind": "met", "note": "Parker urged Edward Cornplanter to finish his 1903 written version and published it in 1913."},
]

threads_out = [
 {"to": "smith-1820", "note": "In autumn 1830 Oliver Cowdery, Parley P. Pratt and their companions, sent to carry the Book of Mormon to Native nations, called on 'an Indian nation at or near Buffalo', the Onöndowa'ga:' communities where the Gaiwiio was then being preached."},
 {"to": "v1:us-civil-war", "note": "Ely S. Parker, who translated Jimmy Johnson's 1845 recitation, served as Ulysses S. Grant's military secretary and wrote out the final copy of the surrender terms at Appomattox in April 1865."},
 {"to": "v12:greenville-1795", "note": "Little Turtle of the Miami, a principal signer at Greenville, held his own conference with Jefferson and Dearborn on 4 January 1802, two months before the Onöndowa'ga:' delegation; the Jefferson Papers editors set the two side by side, both pressing against the liquor trade."},
]

images = [
 {"url": S + "038", "title": "Henry Simmons journal, vol. 2, page 38", "caption": "Manuscript page with the entry headed 'Sixth month 15th' 1799, recording that Cornplanter's brother lay breathless and revived: the earliest dated record of the first vision. Page image and transcription.", "date": "June 1799", "credit": "Haverford College Quaker & Special Collections, via Beyond Penn's Treaty"},
 {"url": S + "043", "title": "Henry Simmons journal, vol. 2, page 43", "caption": "The undated page on which Simmons records the sick man's dream of the fourth messenger who had stayed behind.", "date": "1799", "credit": "Haverford College Quaker & Special Collections, via Beyond Penn's Treaty"},
 {"url": "https://artsandculture.google.com/asset/xgHTXGm2U5R8Cw", "title": "Ki On Twog Ky (Cornplanter)", "caption": "Oil portrait of Cornplanter, Handsome Lake's half-brother, by F. Bartoli, 1796, three years before the first vision. No portrait of Handsome Lake made in his lifetime is known.", "date": "1796", "credit": "New-York Historical Society (1867.314), via Google Arts & Culture"},
 {"url": FO_HL10, "title": "Address of Handsome Lake, [10 March 1802]", "caption": "Edited text of the War Department's letterbook copy of Handsome Lake's address to the President, with the editors' notes; the original is a clerk's copy in the National Archives.", "date": "1802", "credit": "Papers of Thomas Jefferson, Founders Online / National Archives RG 75"},
 {"url": HJ06 + "011", "title": "Halliday Jackson's Journal, 1806, page 11", "caption": "Page describing the council at the new town at Cold Spring, the trumpet, the long council house and Connudia's opening thanks.", "date": "September 1806", "credit": "Friends Historical Library, Swarthmore College, via Beyond Penn's Treaty"},
 {"url": NEWB, "title": "Translation of the speech made by Jimmy Johnson, Tonawanda", "caption": "Ely S. Parker's twelve-page translation and abridgement of Jimmy Johnson's recitation of the Gaiwiio at the Grand Council of October 1845.", "date": "1845", "credit": "Newberry Library, Ayer MS 451"},
]

further = [
 {"title": "Conference with Handsome Lake, editorial note (Papers of Thomas Jefferson)", "url": FO_NOTE},
 {"title": "Henry Simmons journals, vol. 2, 1799 (Beyond Penn's Treaty)", "url": S + "038"},
 {"title": "Halliday Jackson journals, 1805–1806 (American Philosophical Society, Indigenous Subject Guide)", "url": APS_HJ},
 {"title": "Arthur C. Parker, The Code of Handsome Lake, the Seneca Prophet (1913), sacred-texts.com", "url": PK_IDX},
 {"title": "The Code of Handsome Lake (eHRAF World Cultures record)", "url": EHRAF},
 {"title": "Jimmy Johnson's speech at Tonawanda, Ayer MS 451 (Newberry Library)", "url": NEWB},
 {"title": "Thomas Jefferson to Handsome Lake, 3 November 1802 (Founders Online)", "url": FO_TJ1802},
]

intro = [
 "On 15 June 1799, at Cornplanter's town on the Allegheny River, a man in his sixties who had been ill for years lay without breath for about half an hour and then revived. He was Handsome Lake (Sganyodaiyo), an Onöndowa'ga:' (Seneca) sachem and Cornplanter's half-brother. He said that messengers sent by the Creator had come to him. Over the next two years further visions followed, and from them came the Gaiwiio, the 'Good Message': a teaching against liquor and witchcraft, for family duty and the keeping of the old thanksgiving ceremonies. It became the core of the Longhouse religion, still practised among the Haudenosaunee today.",
 "The vision came at a low point. The Onöndowa'ga:' had lost most of their land in the treaties of the 1790s and lived on small reservations, and the record of these years includes heavy drinking, killings, and a woman put to death for poisoning in the weeks before the first vision. Quaker missionaries from Philadelphia had come to Cornplanter's town in 1798. Their journals, by Henry Simmons and Halliday Jackson, are the only accounts written at the time, and the earliest record of the vision is Simmons's entry for 'Sixth month 15th'. Within three years the prophet was in Washington, telling President Jefferson and Secretary of War Dearborn that four angels had appointed him, and asking for deeds to what land remained.",
 "The chapter sets these contemporary records beside the teaching as the faithful kept it. The Gaiwiio was carried by memory and recited by Longhouse preachers. Ely S. Parker translated and abridged Jimmy Johnson's recitation at Tonawanda in October 1845, Lewis Henry Morgan described it in 1851, and the text most readers know is Edward Cornplanter's written version of 1903, which Arthur C. Parker printed in 1913. The versions differ in detail. Simmons heard of three messengers, a fourth having stayed behind; Handsome Lake told Washington of four angels, with himself as a fifth; and the Code speaks of four beings and opens its story in May 1800 rather than June 1799. These are set side by side by date, with the earliest identified.",
 "Most of this record is not diary. It consists of missionaries' journals, a government letterbook, presidential letters, a translated speech and a sacred recitation written down a century after the events, and each entry is tagged by kind and by the time between the event and the writing. The witchcraft accusations of the prophet's early years, including his charge against his rival Red Jacket in 1801, are reported as the record gives them. No verdict is offered on whether the messengers came from beyond. The chapter records what each witness said they heard or saw, how believers, missionaries and officials responded, and what followed. It draws only on published texts of the Gaiwiio and goes no further into the religion's ceremonial knowledge.",
]

calendar_note = ("All dates are Gregorian. The Quaker journals use the Friends' plain style, numbering months and weekdays "
 "('Sixth month 15th' is 15 June; 'First day' is Sunday, 'Second day' Monday); 15 June 1799 was a Saturday. Several journal "
 "pages are undated and are placed by their order in the manuscript, with confidence 'approx'. The 1806 council at Cold Spring is "
 "dated only 'the 15th' of an unstated month on a 'Second day'; 15 September 1806 was a Monday, which fits that and the late-summer "
 "melons, but the month is inferred. The Code names Seneca moons ('Yai'kni', glossed by Parker as May) and dates its opening scene to "
 "1800, a year after the Quaker record of the first vision. Dates for the second and third visions (August 1799, February 1800), the move to "
 "Cold Spring (c. 1803) and to Tonawanda (1809 or 1812 in different accounts) follow later historians and are marked approximate.")

chapter = {
 "id": "handsome-lake-1799",
 "title": "The Good Message: Handsome Lake (Sganyodaiyo)",
 "short_title": "The Good Message: Handsome Lake",
 "subtitle": "Cornplanter's town on the Allegheny, Washington, Cold Spring and Onondaga, 1799–1815, with the Gaiwiio's later recitations to 1913",
 "span": "1799–1913",
 "intro": intro,
 "calendar_note": calendar_note,
 "eyes": eyes,
 "entries": sorted(entries, key=lambda e: e["date_iso"]),
 "claims": claims,
 "convergences": convergences,
 "ties": ties,
 "threads_out": threads_out,
 "images": images,
 "further": further,
 "vantage_key": "0 = Handsome Lake himself; 1 = kin, followers and Quakers in the room or the town; 2 = officials and rivals dealing with him in his lifetime; 3 = Longhouse preachers and translators carrying his words after his death; 4 = scholars editing and publishing at a remove.",
}

json.dump(chapter, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
ids = {e["id"] for e in eyes}
for coll in (chapter["entries"], claims):
    for x in coll:
        assert x["eye"] in ids, x
for c in convergences:
    for e in c["eyes"]:
        assert e in ids, c
for t in ties:
    assert t["a"] in ids and t["b"] in ids, t
for e in entries:
    assert len(e["quote"].split()) <= 12, e["quote"]
for e in eyes:
    assert len(e["short"]) <= 16, e["short"]
print(len(eyes), "eyes;", len(entries), "entries;", len(claims), "claims;", len(convergences), "conv;", len(ties), "ties;", len(images), "images")
