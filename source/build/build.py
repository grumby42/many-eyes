#!/usr/bin/env python3
"""Assemble Many Eyes: read ch-*.json, validate + normalise, inject into template."""
import json, re, sys, datetime, pathlib, base64, io
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import geo

SP = pathlib.Path("/tmp/claude-0/-home-claude/fa284f55-6839-573e-8ba4-d29a7355a349/scratchpad")
import os
VOL = os.environ.get("VOL", "1")
V1ORDER = ["heian", "thirty-years", "london-1666", "french-rev", "russia-1812", "us-civil-war",
         "ww1", "russia-1917", "nanjing-1937", "ww2-europe", "japan-1945", "long-threads"]
V2ORDER = ["merer", "babylon-331", "vesuvius-79", "black-death", "constantinople-1453", "first-contact", "imjin-war",
           "ming-qing", "vienna-1683", "lisbon-1755", "tambora-1816", "opium-war", "irish-famine", "black-ships",
           "delhi-1857", "krakatoa-1883", "spain-1936", "moscow-1937", "partition-1947", "apollo-11", "wall-1989"]
V3ORDER = ["treasure-fleets", "embassies-1403", "narrow-road", "endeavour", "humboldt", "corps-of-discovery",
           "nile-source", "livingstone-1871", "fram", "north-pole", "south-pole", "everest-1953"]
V4ORDER = ["telescope-1609", "transits-of-venus", "edo-dissection", "darwin-wallace", "curies", "fission", "double-helix"]
V5ORDER = ["florence-1504", "jahangir-1615", "grasmere", "ninth-1824", "impressionists-1874", "exposition-1889", "benin-1897", "vienna-1900", "gitanjali-1912", "rite-1913", "bauhaus", "harlem", "murals-1922", "mei-lanfang-1935"]
V6ORDER = ["worms-1521", "fatehpur-sikri", "philadelphia-1787", "vienna-1815", "seneca-falls", "paris-1919", "yalta", "bandung"]
V7ORDER = ["balloons-1783", "steam-water", "rainhill-1830", "oceans-1869", "the-road", "kitty-hawk", "channel-atlantic", "airships", "rockets", "jet-age", "shinkansen"]
_pf = pathlib.Path(__file__).resolve().parent.parent / "pron" / f"pron-v{os.environ.get('VOL', '1')}.json"
PRON = json.loads(_pf.read_text(encoding="utf-8")) if _pf.exists() else {}
V10ORDER = ["siam-1686", "mehmed-1720", "mai-1774", "abutaleb-1799", "tahtawi-1826", "embassy-1860", "iwakura-1871", "naser-1873", "guo-1877", "vivekananda-1893"]
V11ORDER = ["galileo-1633", "charles-1649", "salem-1692", "hastings-1788", "caroline-1820", "amistad-1839", "john-brown-1859", "dreyfus-1894", "nuremberg-1945", "tokyo-1946"]
V12ORDER = ["lancaster-1744", "greenville-1795", "dancing-rabbit-1830", "batman-1835", "waitangi-1840", "fort-laramie-1851", "medicine-lodge-1867", "treaty-six-1876", "berlin-1884", "rudd-1888"]
V16ORDER = ["constantine-312", "joan-1429", "loudun-1632", "djinn-1640", "sabbatai-1665", "handsome-lake-1799", "smith-1820", "hong-1837", "bab-1844", "nongqawuse-1856", "mahdi-1881", "wovoka-1889", "fatima-1917"]
V18ORDER = ["angkor-1586", "persepolis-1621", "palmyra-1691", "pompeii-1748", "egypt-1798", "petra-1812", "rosetta-1822", "maya-1839", "nineveh-1845", "troy-1871", "zimbabwe-1871", "dunhuang-1907", "machu-picchu-1911", "tutankhamun-1922"]
V17ORDER = ["derinkuyu-1963", "turtle-1776", "mammoth-cave-1838", "hunley-1864", "challenger-1872", "courrieres-1906", "bathysphere-1934", "lascaux-1940", "nautilus-1958", "trieste-1960", "vostok-1961", "apollo13-1970"]
V14ORDER = ["potosi-1545", "davy-1807", "kohinoor-1849", "california-1848", "kimberley-1867", "mendeleev-1869", "witwatersrand-1886", "argon-1894", "klondike-1896", "cullinan-1905"]
V9ORDER = ["tenochtitlan-1520", "boston-1721", "philadelphia-1793", "balmis-1803", "cholera-1832", "broad-street-1854", "scutari-1854", "bombay-1896", "influenza-1918", "polio-1954"]
V15ORDER = ["clean-slates", "dream-books", "hildegard-1141", "missing-days", "diodati-1816", "darwin-1837", "hidden-christians-1865", "waking-ideas", "inflation-1923", "whose-law-1938", "jerusalem-1948", "everett-1957", "berlin-1961", "dagen-h-1967", "gold-1971", "nicosia-1974", "private-books"]
V13ORDER = ["chappe-1794", "morse-1844", "cables-1858", "telephone-1876", "wireless-1901", "titanic-1912", "zimmermann-1917", "midway-1942", "arpanet-1969"]
V8ORDER = ["supernova-1054", "halley-1066", "eclipse-1715", "leonids-1833", "carrington-1859", "tunguska-1908", "halley-1910", "eclipse-1919"]
ORDER = {"1": V1ORDER, "2": V2ORDER, "3": V3ORDER, "4": V4ORDER, "5": V5ORDER, "6": V6ORDER, "7": V7ORDER, "8": V8ORDER, "13": V13ORDER, "15": V15ORDER, "9": V9ORDER, "14": V14ORDER, "10": V10ORDER, "11": V11ORDER, "12": V12ORDER, "16": V16ORDER, "17": V17ORDER, "18": V18ORDER}[VOL]
ROOT = {"1": SP / "vol1", "2": SP / "vol2", "3": SP / "vol3", "4": SP / "vol4", "5": SP / "vol5", "6": SP / "vol6", "7": SP / "vol7", "8": SP / "vol8", "13": SP / "vol13", "15": SP / "vol15", "9": SP / "vol9", "14": SP / "vol14", "10": SP / "vol10", "11": SP / "vol11", "12": SP / "vol12", "16": SP / "vol16", "17": SP / "vol17", "18": SP / "vol18"}[VOL]
out_path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else SP / "build" / "many-eyes.html"
stamp = sys.argv[2] if len(sys.argv) > 2 else datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
dt = datetime.datetime.strptime(stamp, "%Y-%m-%dT%H:%M:%SZ")
build = {"1": "EYES-", "2": "EYES2-", "3": "EYES3-", "4": "EYES4-", "5": "EYES5-", "6": "EYES6-", "7": "EYES7-", "8": "EYES8-", "13": "EYES13-", "15": "EYES15-", "9": "EYES9-", "14": "EYES14-", "10": "EYES10-", "11": "EYES11-", "12": "EYES12-", "16": "EYES16-", "17": "EYES17-", "18": "EYES18-"}[VOL] + dt.strftime("%Y%m%d-%H%MZ")

SHORT = {"Murasaki Shikibu": "Murasaki", "Sei Shōnagon": "Sei Shōnagon"}
SHORTS = json.loads((SP / "build" / "shorts.json").read_text(encoding="utf-8"))
FIXES, FIXLOG = [], []
for fp in sorted(((SP / "build") if VOL == "1" else ROOT).glob("manual-fixes.json")) + sorted(ROOT.glob("audit-*.json")):
    FIXES += json.loads(fp.read_text(encoding="utf-8"))
COORDS = json.loads((ROOT / "coords.json").read_text(encoding="utf-8")) if (ROOT / "coords.json").exists() else {}
PATCHES = {}
for fp in sorted(ROOT.glob("patch-*.json")):
    try:
        pj = json.loads(fp.read_text(encoding="utf-8")); pj["_file"] = fp.name; PATCHES.setdefault(pj["chapter"], []).append(pj)
    except Exception as ex:
        print("BAD PATCH", fp, ex)
AUDIT2 = []
for fp in sorted(ROOT.glob("audit2-*.json")):
    AUDIT2 += json.loads(fp.read_text(encoding="utf-8"))
for cid_, plist in PATCHES.items():
    for pj in plist:
        dels2 = {}
        for fx in AUDIT2:
            if fx.get("patch") != cid_ or not fx.get("fix"): continue
            if fx.get("file", f"patch-{cid_}.json") != pj.get("_file"): continue  # audit2 targets one patch file; default = the first-edition patch
            kind, _, key = str(fx.get("where", "")).partition(":")
            f = fx["fix"]
            try:
                def _tr0(o, f):
                    tr = f.get("text_replace")
                    if tr:
                        hit = False
                        for fld, val in list(o.items()):
                            if isinstance(val, str) and tr["old"] in val: o[fld] = val.replace(tr["old"], tr["new"]); hit = True
                        if not hit: raise ValueError("text_replace old not found")
                    o.update({k: v for k, v in f.items() if k not in ("delete", "text_replace")})
                if kind == "add_eyes" and not key.isdigit() and f.get("delete"):
                    pj["add_eyes"] = [e for e in pj.get("add_eyes", []) if e.get("id") != key]
                elif kind == "add_eyes" and not key.isdigit():
                    for e in pj.get("add_eyes", []):
                        if e.get("id") == key: _tr0(e, f)
                else:
                    arr = pj.get(kind, []); i = int(key)
                    if f.get("delete"): dels2.setdefault(kind, set()).add(i)
                    elif kind == "updates": _tr0(arr[i].setdefault("fix", {}), f)
                    else: _tr0(arr[i], f)
                FIXLOG.append(f"{cid_} audit2 {fx['where']} applied")
            except Exception as ex:
                FIXLOG.append(f"{cid_} audit2 {fx.get('where')} FAILED {ex}")
        for kind, idx in dels2.items():
            pj[kind] = [x for i, x in enumerate(pj.get(kind, [])) if i not in idx]
MANIFEST = json.loads((ROOT / "images" / "manifest.json").read_text(encoding="utf-8")) if (ROOT / "images" / "manifest.json").exists() else []
REJECT = set(json.loads((ROOT / "images" / "reject.json").read_text())) if (ROOT / "images" / "reject.json").exists() else set()

IMG_PROBLEMS = []
def embed_image(path):
    from PIL import Image
    im = Image.open(path)
    if im.format == "JPEG" and max(im.size) <= 1000 and im.mode == "RGB":
        # already at final size (e.g. recovered from a shipped volume): embed unchanged, no generation loss
        return "data:image/jpeg;base64," + base64.b64encode(pathlib.Path(path).read_bytes()).decode()
    im = im.convert("RGB")
    im.thumbnail((1000, 1000))
    buf = io.BytesIO(); im.save(buf, "JPEG", quality=78, optimize=True, progressive=True)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()
def _tr_obj(o, f):
    tr = f.get("text_replace")
    if tr:
        hit = False
        for fld, val in list(o.items()):
            if isinstance(val, str) and tr["old"] in val: o[fld] = val.replace(tr["old"], tr["new"]); hit = True
        if not hit: raise ValueError("text_replace old not found")
    o.update({k: v for k, v in f.items() if k not in ("delete", "text_replace")})

ROMAN = ['', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII', 'XIII', 'XIV', 'XV']
EXTERNAL = {}
def _roman(n):
    out = ""
    for k, sym in ((10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")):
        while n >= k: out += sym; n -= k
    return out
if VOL in ("2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18"):
    for i, cid0 in enumerate(V1ORDER):
        fp = SP / "vol1" / f"ch-{cid0}.json"
        if fp.exists():
            EXTERNAL["v1:" + cid0] = {"volume": "Volume I", "num": _roman(i + 1), "title": json.loads(fp.read_text(encoding="utf-8")).get("title", cid0)}
for _v, _vo, _vd, _vn in (("2", V2ORDER, "vol2", "Volume II"), ("3", V3ORDER, "vol3", "Volume III"), ("4", V4ORDER, "vol4", "Volume IV"), ("5", V5ORDER, "vol5", "Volume V"), ("6", V6ORDER, "vol6", "Volume VI"), ("7", V7ORDER, "vol7", "Volume VII"), ("8", V8ORDER, "vol8", "Volume VIII"), ("13", V13ORDER, "vol13", "Volume XIII"), ("15", V15ORDER, "vol15", "Volume XV"), ("9", V9ORDER, "vol9", "Volume IX"), ("14", V14ORDER, "vol14", "Volume XIV"), ("10", V10ORDER, "vol10", "Volume X"), ("11", V11ORDER, "vol11", "Volume XI"), ("12", V12ORDER, "vol12", "Volume XII"), ("16", V16ORDER, "vol16", "Volume XVI"), ("17", V17ORDER, "vol17", "Volume XVII"), ("18", V18ORDER, "vol18", "Volume XVIII")):
    if VOL == _v: continue
    for i, cid0 in enumerate(_vo):
        fp = SP / _vd / f"ch-{cid0}.json"
        if fp.exists():
            d0 = json.loads(fp.read_text(encoding="utf-8"))
            t0 = d0.get("short_title") if d0.get("short_title") and len(d0.get("title", "")) > 34 else d0.get("title", cid0)
            EXTERNAL[f"v{_v}:" + cid0] = {"volume": _vn, "num": _roman(i + 1), "title": t0}
OUTLINE_TITLE_OF = {"merer": "The Pyramid Logbook", "black-death": "The Great Mortality", "constantinople-1453": "The Last Days of Constantinople",
    "imjin-war": "The Imjin War", "vienna-1683": "Vienna Besieged", "lisbon-1755": "The Morning the Earth Moved",
    "tambora-1816": "The Year Without a Summer", "krakatoa-1883": "The Sound Heard Round the World",
    "babylon-331": "Written in the Stars", "first-contact": "First Contact", "ming-qing": "The Mandate Changes Hands",
    "opium-war": "Opium and Gunboats", "irish-famine": "The Great Hunger", "black-ships": "The Black Ships", "delhi-1857": "Delhi, 1857",
    "vesuvius-79": "Ash at Misenum", "spain-1936": "Spain Divided", "moscow-1937": "Moscow, 1937", "partition-1947": "The Sixth River",
    "apollo-11": "One Small Step", "wall-1989": "The Wall Opens"}
if VOL == "18":
    META = {"html_title": "Many Eyes, Volume XVIII — Already Ancient", "kicker": "A synoptic reader", "volume": "Volume XVIII · Already Ancient",
        "sub": "Travellers, armies and scholars reaching places that were already old to them",
        "preface": "Volume XVIII follows people arriving at places that were already ancient when they got there: ruined capitals, buried towns, painted tombs, sealed libraries and cities in the forest. Each chapter takes one arrival and lays the visitors' journals, letters and drawings beside the people who lived there or nearby, the guides and landowners who led them in, the foremen and workmen who did the digging, the officials who granted or refused permission, the rival scholars and the press. The chapters run from Angkor, where Khmer kings and pilgrims kept writing in the temple long after the court left and a Portuguese friar walked the ruins in the 1580s, through Persepolis seen by Persian princes and European envoys, the English merchants of Aleppo riding out to Palmyra, the excavations at Herculaneum and Pompeii, Bonaparte's army and savants in Egypt, Burckhardt at Petra, the reading of the Rosetta Stone, Stephens and Catherwood among the Maya cities, the digging of Nineveh, Schliemann at Hisarlık, the long argument over who built Great Zimbabwe, the Library Cave at Dunhuang and the Yale expedition at Machu Picchu, to the opening of Tutankhamun's tomb. The place's deep past is background; each timeline is the encounter. Local people are given real weight, and where their words survive only through the visitors, the book says who recorded them. What was taken, by whom, under what permit, and where it is now are given as dated facts; repatriation debates and claims that a site was built by someone other than its builders' descendants are set out as the dated positions of those who made them, with the evidence that answered them. Each chapter adds a find ledger: what was reached, seen, found, read, measured, taken or refused, when, by whom, and in what kind of record. Hijri, French Republican, Chinese reign-year and Old Style dates are converted and explained. English texts and translations printed before 1929 are quoted sparingly; later material is told in digests.",
        "outline_title": "The series plan", "ledger_title": "The find ledger", "ledger_col": "Reached, found or taken",
        "ledger_blurb": "What was reached, seen, found, read, measured, taken or refused, when, by whom, and in what kind of record. Where an object left the site, the ledger says who took it and under what permit; where it is now, and any request for its return, are dated facts."}
elif VOL == "17":
    META = {"html_title": "Many Eyes, Volume XVII — Below and Beyond", "kicker": "A synoptic reader", "volume": "Volume XVII · Below and Beyond",
        "sub": "The depths and the heights: underground cities, caves, mines, submarines, the deep sea and space",
        "preface": "Volume XVII goes where people were not built to go: underground, under the sea and above the air. Each chapter follows one descent or ascent and lays the travellers' own logs, letters, diaries and radio transcripts beside the people who built their vessels, sent them, waited for them, rescued them, studied them or opposed them. The chapters run from the underground cities of Cappadocia, through the Turtle in New York Harbor in 1776, Stephen Bishop's Mammoth Cave, the H. L. Hunley off Charleston, HMS Challenger's soundings of the deep ocean, the Courrières mine disaster, Beebe and Barton's bathysphere off Bermuda, the painted cave at Lascaux, the Nautilus under the North Pole, the Trieste at the bottom of the Challenger Deep, and Yuri Gagarin's single orbit, to Apollo 13's long way home. The poles, the rockets and the first Moon landing already have chapters in Volumes III, VII and II; this book threads to them rather than retelling them. Each chapter adds a depth ledger: what was reached, measured, seen, risked, lost or found, with the figure as the record gives it and a conversion beside it; where later measurement corrected a figure, both are given with their dates. Miners, enslaved guides, ratings, ground crews and families are given voice wherever the record allows. Disasters are told soberly, with the toll as recorded. English texts printed before 1929 and United States government records, including Navy and NASA transcripts, are quoted sparingly; later material is told in digests.",
        "outline_title": "The series plan", "ledger_title": "The depth ledger", "ledger_col": "Reached, measured or lost",
        "ledger_blurb": "What was reached, measured, seen, risked, lost or found, when, by whom, and in what kind of record, with each figure as the record gives it and a conversion beside it. Later corrections are dated."}
elif VOL == "16":
    META = {"html_title": "Many Eyes, Volume XVI — Voices and Visions", "kicker": "A synoptic reader", "volume": "Volume XVI · Voices and Visions",
        "sub": "Djinn, spirits, angels and demons, and messages taken as from God that began movements, ended states, or raised and removed leaders",
        "preface": "Volume XVI gathers the records of people who said they had seen or heard something from beyond, and of everyone around them who wrote down what they made of it. Each chapter follows one vision, voice, apparition, possession or prophecy and lays side by side the visionary's own words where they survive, the believers, the opponents, the officials, the physicians, the missionaries and the reporters. The chapters run from Constantine's sign before the Milvian Bridge, through Jeanne d'Arc's voices, the possessed nuns of Loudun, the djinn and saints of Evliya Çelebi's Ottoman world, the messianic year of Sabbatai Zevi, Handsome Lake's Good Message, Joseph Smith's visions, Hong Xiuquan's heavenly journey and the Taiping, the Báb in Shiraz and Tabriz, Nongqawuse's prophecy and the Xhosa cattle-killing, the Mahdi of the Sudan, Wovoka and the Ghost Dance, and the children of Fátima. The book does not say whether anything supernatural happened, and it treats every faith in the same voice, with no mockery and no endorsement. Many famous visions survive only in later or secondhand tellings, so every entry carries a label saying how close its record stands to the event: firsthand, later firsthand, secondhand, official record or legend. Where one vision was told several times, the versions are set side by side by date, earliest first. Each chapter adds a witness ledger: what was seen, heard, foretold, believed, denied or done because of it, when, by whom, and in what kind of record. Prophecies that failed are reported as dated facts. Famine, war and execution are told soberly. No historical person is diagnosed; medical explanations appear only as the dated positions of those who offered them. English texts and translations printed before 1929 and government records are quoted sparingly; later material is told in digests.",
        "outline_title": "The series plan", "ledger_title": "The witness ledger", "ledger_col": "Seen, heard or done",
        "ledger_blurb": "What was seen, heard, foretold, believed, denied or done because of it, when, by whom, and in what kind of record. Where the telling came long after the event, the gap is part of the record; the book gives no verdict on the supernatural."}
elif VOL == "12":
    META = {"html_title": "Many Eyes, Volume XII — The Treaty Ground", "kicker": "A synoptic reader", "volume": "Volume XII · The Treaty Ground",
        "sub": "Councils between states and Indigenous nations, and one table where Africa was divided with no Africans present, told from both sides' records",
        "preface": "Volume XII goes to the treaty ground. Each chapter follows one council between a state and an Indigenous nation, or between empires deciding the fate of peoples who were not in the room, and lays side by side what each side recorded: the commissioners' journals and printed minutes, the treaty texts, the dispatches home, and, wherever they survive, the nations' own words, letters, petitions, winter counts and later oral history. The chapters run from the Haudenosaunee council at Lancaster in 1744, through Greenville after Fallen Timbers, the Choctaw council at Dancing Rabbit Creek on the eve of removal, John Batman's deeds at Port Phillip, Te Tiriti o Waitangi, the great council at Horse Creek near Fort Laramie, Medicine Lodge Creek, Treaty 6 at Fort Carlton and Fort Pitt, the Berlin Conference, and the Rudd Concession at Bulawayo. Almost every Indigenous speech here survives only as an interpreter's English taken down by the other side, and the book says so each time, naming the interpreter where it can. Oral history recorded later is included and labelled with the date it was recorded. Where two texts of a treaty differ, or where promises spoken aloud never reached the written page, the versions are set side by side as positions. Each chapter adds a council ledger: what was said, offered, promised, demanded, signed or understood, when, by whom, and in what kind of record. Nations are named in their own languages first. The book gives no verdict of its own on contested land questions; later court rulings, tribunal reports and apologies are reported as dated facts. English texts printed before 1929 and government records are quoted sparingly; later material is told in digests.",
        "outline_title": "The series plan", "ledger_title": "The council ledger", "ledger_col": "Said, promised or signed",
        "ledger_blurb": "What was said, offered, promised, demanded, signed or understood, when, by whom, and in what kind of record. Indigenous speeches are marked as interpreted; differing versions are shown side by side; the book does not rule between them."}
elif VOL == "11":
    META = {"html_title": "Many Eyes, Volume XI — The Courtroom", "kicker": "A synoptic reader", "volume": "Volume XI · The Courtroom",
        "sub": "Trials, with the record of the court laid beside the diaries, letters, press and crowd outside",
        "preface": "Volume XI takes the reader into the courtroom. Each chapter follows one trial and lays the court's own record (the depositions, the clerk's journal, the transcript, the sentence) beside what the accused, the judges, the lawyers, the witnesses, the reporters and the people outside wrote on the same days. The chapters run from Galileo before the Holy Office in 1633, through Charles I in Westminster Hall, the court at Salem, the seven-year impeachment of Warren Hastings, Queen Caroline before the House of Lords, the Mende captives of the Amistad, John Brown at Charles Town, and the Dreyfus Affair, to the international tribunals at Nuremberg and Tokyo. Each chapter adds a testimony ledger: what was charged, testified, argued, ruled or reported, when, by whom, and in what kind of record. Many famous courtroom lines survive only in later or one-sided versions; those are labelled, or left out. The book gives no verdict of its own where guilt is contested, and reports later reversals and pardons as dated facts. English dates before 1752 are kept in the Old Style the records use, and each calendar note explains it. Evidence of atrocities is told soberly. English texts printed before 1929 and United States government records are quoted sparingly; later material is told in digests.",
        "outline_title": "The series plan", "ledger_title": "The testimony ledger", "ledger_col": "Charged, testified or ruled",
        "ledger_blurb": "What was charged, testified, argued, ruled or reported, when, by whom, and in what kind of record. The court's own record and the voices outside it share one timeline; the book does not give its own verdict."}
elif VOL == "10":
    META = {"html_title": "Many Eyes, Volume X — The Return Gaze", "kicker": "A synoptic reader", "volume": "Volume X · The Return Gaze",
        "sub": "Travellers from Asia, Africa and the Pacific looking at Europe and America, and their hosts looking back at them",
        "preface": "Most of the earlier volumes watch Europeans and Americans looking out at the world. Volume X turns the gaze around. Each chapter follows a traveller or an embassy from Siam, the Ottoman Empire, the Pacific, India, Egypt, Japan, Persia or China into Europe or America, and lays beside their own record the record their hosts kept of them: court journals, newspapers, scientists' notes, society diaries and cartoons. The chapters run from the Siamese envoys in the Hall of Mirrors in 1686, through an Ottoman ambassador touring the France of the boy king Louis XV, Mai of Raiatea in Georgian London, a Persian-speaking Indian gentleman in the drawing rooms of 1800, an Egyptian scholar watching the July Revolution of 1830, the first Japanese embassy to the United States, the Iwakura Mission, the Shah of Persia on his first European tour, China's first minister in London, and Vivekananda at the Parliament of the World's Religions in Chicago. Each chapter adds a gaze ledger: what each side saw, admired, criticised or misunderstood about the other, when, and in what kind of record. Prejudice on both sides is reported plainly as what was written, without repeating slurs. Many of the travellers' books exist only in modern translations, so they are told in digests; English texts printed before 1929 are quoted sparingly. Islamic, Thai, Japanese, Chinese and Persian dates are converted to the Western calendar, and each chapter's calendar note explains how.",
        "outline_title": "The series plan", "ledger_title": "The gaze ledger", "ledger_col": "Seen or remarked",
        "ledger_blurb": "What each side saw, admired, criticised or misunderstood about the other, when, and in what kind of record. Both directions are mixed on one timeline; the book does not judge between them."}
elif VOL == "14":
    META = {"html_title": "Many Eyes, Volume XIV — The Assay", "kicker": "A synoptic reader", "volume": "Volume XIV · The Assay",
        "sub": "Precious metals, gems and elements: the strike, the rush, the stone and the laboratory, seen by finders, workers, owners, chemists and the people whose land it was",
        "preface": "Volume XIV follows the things people dig for and the things chemists pull out of the world. Each chapter takes a strike, a rush, a famous stone or a laboratory discovery and lays side by side the people who lived it: the finders and prospectors, the labourers who did the digging, many of them conscripted, enslaved or driven off their own land, the owners and officials, the assayers and chemists, the rulers who lost or gained the treasure, and the newspapers that spread the news. The chapters run from the silver mountain of Potosí and the Andean men drafted to work it, through Humphry Davy pulling potassium out of potash with a great battery, the Koh-i-Noor taken from a boy maharaja and cut down in London, the California gold rush, the Kimberley diamond fields, Mendeleev's table and its rivals, the Witwatersrand gold reef, the discovery of argon and the other noble gases, the Klondike, and the Cullinan diamond. Each chapter adds an assay ledger: what was found, weighed, valued, claimed or announced, when, by whom, and in what kind of record. Disputes over who found something first, and over whose land and whose stone it was, are set out as positions with each side's evidence. Forced labour and dispossession are named plainly. English texts printed before 1929 and United States government records are quoted sparingly; later material is told in digests.",
        "outline_title": "The series plan", "ledger_title": "The assay ledger", "ledger_col": "Found, weighed or claimed",
        "ledger_blurb": "What was found, assayed, weighed, valued, claimed or announced, when, by whom, and in what kind of record. Rival claims are shown with the evidence each side relied on; the book does not rule."}
elif VOL == "9":
    META = {"html_title": "Many Eyes, Volume IX — The Ward", "kicker": "A synoptic reader", "volume": "Volume IX · The Ward",
        "sub": "Medicine and epidemics, from bedside to inquiry: the sick, the people who nursed them, the doctors and their rivals, and the officials who counted",
        "preface": "Volume IX goes into the ward. Each chapter takes an epidemic or a turning point in medicine and lays side by side the people who lived through it: the sick and the bereaved, the nurses, the physicians and their opponents, the clerks who kept the bills of mortality, and the inquiries that came after. The chapters run from smallpox in Tenochtitlan in 1520, told by Nahua survivors and Spanish soldiers, through Boston's quarrel over inoculation in 1721, Philadelphia's yellow fever summer of 1793, the expedition that carried the smallpox vaccine around the world in the arms of orphan boys, the first cholera pandemic to reach Europe and America, the Broad Street pump, the hospitals of the Crimean War, plague in Bombay, the influenza of 1918, and the field trial of the polio vaccine in 1954. Each chapter adds a case ledger: what was observed, counted, tried or concluded, when, by whom, and in what kind of record. Arguments about cause and cure are set out as the people of the time held them, with what later evidence showed beside them. People used in experiments are named plainly. Illness and death are told soberly, without clinical detail beyond what the record needs. Most of the twentieth-century material is still in copyright, so it is told in digests; official United States records and English texts printed before 1929 are quoted sparingly. Nothing here is medical advice.",
        "outline_title": "The series plan", "ledger_title": "The case ledger", "ledger_col": "Observed or concluded",
        "ledger_blurb": "What was observed, counted, tried or concluded, when, by whom, and in what kind of record. Disputes about cause and cure are shown as positions with their evidence; the book does not rule."}
elif VOL == "15":
    META = {"html_title": "Many Eyes, Volume XV — Hidden Worlds", "kicker": "A synoptic reader", "volume": "Volume XV · Hidden Worlds",
        "sub": "Dreams, agreements and other realities: the dated records of people who saw a new idea of reality arrive, or watched a society's shared agreement change",
        "preface": "This volume began with a dream: the same world and the same people became a different society simply because they agreed to live differently. Debts were forgotten, care was given freely, and the new way could last only if the people outside it never found out. The chapters that follow do not prove or test that dream. They lay beside it the dated records of people who lived through something like its parts. Some watched a shared agreement change: debts cancelled by decree, ten or eleven days removed from the calendar, money that stopped meaning anything, a currency cut loose from gold. Some lived in a city cut in two, or kept a forbidden faith hidden for two and a half centuries. Others woke with a new idea of the world, in a dream, a vision or a private notebook, and then had to decide whom to tell. Very old thinkers asked the same questions without leaving a dated record, so they stand here rather than on a timeline. Zhuangzi, writing in China in the fourth century BC, told of dreaming he was a butterfly and waking unsure whether he was a man who had dreamed of being a butterfly or a butterfly now dreaming it was a man. The Upanishads and later Vedanta teachers called the world of appearances maya, a real experience that is not the final reality. Aboriginal Australian peoples speak of the Dreaming, a living law and history that holds the land, the people and their ancestors together; it is theirs to tell, and this volume does not try to tell it. Aboriginal authors have described it in their own published words, among them the Ngarrindjeri writer David Unaipon in the 1920s. This second edition adds a chapter built only from such public records: Whose Law, 1937–1975, which sets dated public acts by Aboriginal people (petitions, a pamphlet, bark petitions, a strike and its petition) beside the government papers and court judgment they answered, and describes no ceremony, sacred story or restricted knowledge. The second edition also adds two more agreements that shifted: Sweden's overnight change to driving on the right in 1967, and the green-pencil line through Nicosia that became a border. Several novels have imagined these questions, among them Le Guin's The Lathe of Heaven and The Ones Who Walk Away from Omelas, Miéville's The City & the City, Crouch's Dark Matter and the series Counterpart. They appear here only in the short seam notes, never as evidence. Every entry names its record. Each chapter's record ledger shows when something happened and when it was first written down, because many of these stories were told years after the night they describe. Secondhand, reconstructed and legendary accounts carry a label, and where a voice is missing the book says so.",
        "outline_title": "The series plan", "ledger_title": "The record ledger", "ledger_col": "What happened",
        "ledger_blurb": "When it happened, when it was first written down, by whom, and what kind of record it is. The gap between the event and the telling is part of the story."}
elif VOL == "13":
    META = {"html_title": "Many Eyes, Volume XIII — Signals", "kicker": "A synoptic reader", "volume": "Volume XIII · Signals",
        "sub": "Messages at a distance, from semaphore to network: the senders, the operators and codebreakers in between, and the people at the far end",
        "preface": "Volume XIII follows messages at a distance. Each chapter takes a message in transit and lays its whole path on one timeline: the person who sent it, the clerks, operators, linemen and codebreakers who handled it on the way, the rivals who were building the same thing, the press that reported it, and the people at the far end who had to act on it. The chapters run from the arms of Chappe's towers carrying war news to Paris in 1794, through Morse's line to Baltimore, the Atlantic cables that failed and then held, the first telephone calls, and the race to send a wireless signal across the ocean, to the night of the Titanic heard by ships and shore stations, the German telegram decoded in London in 1917, the broken naval code before Midway, and the first message between two computers in 1969. Each chapter adds a message log: what was sent, from where to where, when it left and when it arrived, and in what form. Rival claims to have invented, heard or decoded something first are set out as positions with their evidence. Most of the twentieth-century material is still in copyright, so it is told in digests; official United States records and English texts printed before 1929 are quoted sparingly.",
        "outline_title": "The series plan", "ledger_title": "The message log", "ledger_col": "Channel",
        "ledger_blurb": "What was sent or received, from where to where, when, and how long it took, with the form it travelled in. Rival claims are shown with the evidence each side relied on; the book does not rule."}
elif VOL == "8":
    META = {"html_title": "Many Eyes, Volume VIII — The Same Sky", "kicker": "A synoptic reader", "volume": "Volume VIII · The Same Sky",
        "sub": "One sky event, seen and dated on several continents: court astronomers, monks, sailors, telegraph clerks, farmers, newspapers and scientists who did not know of each other",
        "preface": "Volume VIII is the purest form of the method. The sky is the one thing everyone shares, so a single night can be written down in Kaifeng and Kyoto, in a monastery chronicle and a ship's log, by a telegraph clerk and a herdsman, by people who never knew of each other. The chapters follow a guest star in 1054, the comet of 1066, the eclipse Halley mapped in advance in 1715, the night the stars fell in 1833, the solar storm that set telegraph lines sparking in 1859, the blast over Siberia in 1908, Halley's comet again in 1910, and the eclipse that tested Einstein in 1919. Each chapter adds an observing ledger: what was seen or measured, where, by whom, with the figures the record gives. Dates in Chinese, Japanese, Islamic, Julian and Old Style calendars are converted and explained. Where people read the same sight differently, as omen or as phenomenon, the book gives each reading as its writers did; it does not decide. This second edition widens each room to the people it decided for: the Frankfurt and Augsburg delegates at Worms, Akbar's aunt Gulbadan on the women's pilgrimage, the Free African Society founded in Philadelphia the month the Convention gathered, Czartoryski, Stein and Kościuszko at Vienna, the Seneca Nation and the women of Paris in 1848, the Beijing students, Zaghlul and the Korean petitioner in 1919, Chiang Kai-shek and Prince Konoe at the time of Yalta, and the African observers at Bandung.",
        "outline_title": "The series plan", "ledger_title": "The observing ledger", "ledger_col": "Seen, measured or explained",
        "ledger_blurb": "What was seen, measured, predicted or explained, when, where and by whom, with the figures the record gives. Rival readings are shown with the evidence each side relied on; the book does not rule."}
elif VOL == "7":
    META = {"html_title": "Many Eyes, Volume VII — Getting There", "kicker": "A synoptic reader", "volume": "Volume VII · Getting There",
        "sub": "Transportation from first idea to mastery: the notebooks, logs, letters and dispatches of the people who built, tested, rode and watched",
        "preface": "Volume VII follows ways of getting there from the first idea through the trials to everyday mastery: paper and hydrogen balloons over Paris, steam on the Hudson and the Atlantic, the locomotive trials at Rainhill, the canal at Suez and the last spike in Utah, bicycles and the first motorcars, the dunes at Kitty Hawk, the Channel and the Atlantic by air, the airships, the rockets, the jets and the bullet train. In each chapter the inventors' notebooks and letters sit beside the test logs, the witnesses on the field or the dock, the passengers, the press, the crews and the workers, and the inquiries when things went wrong. Each chapter adds a trials ledger: a dated list of what was tried, achieved, recorded or lost, with the measured distances, heights, speeds and times where the record gives them. Rival claims to be first are set out as positions with their evidence; accidents are stated plainly. Most of the twentieth-century material is still in copyright, so it is told in digests, not quotations; official United States records are quoted sparingly. This second edition adds the people beside the machines: the women who flew in the first balloon years, Franklin and the villagers of Gonesse, boatmen on the old river and the Canton officials who refused the steamer, the Commons opponents and workmen of the Liverpool and Manchester line, the Cheyenne and Lakota on the Union Pacific's path and the forced labour at Suez, Horatio Nelson Jackson's 1903 drive, the Life-Saving Station and Weather Bureau at Kitty Hawk, Portuguese and women aviators over the Atlantic, the Japanese press at Kasumigaura, the prisoners who built the V-2, the people under the sonic booms, and the Nagoya residents beside the bullet train.",
        "outline_title": "The series plan", "ledger_title": "The trials ledger", "ledger_col": "Tried, achieved or lost",
        "ledger_blurb": "What was tried, achieved, recorded or lost, when, by whom, and where it is recorded, with the measured figures where the record gives them. Rival claims are shown with the evidence each side relied on; the book does not rule."}
elif VOL == "6":
    META = {"html_title": "Many Eyes, Volume VI — The Room", "kicker": "A synoptic reader", "volume": "Volume VI · The Room",
        "sub": "Meetings of minds over critical issues: the minutes, diaries, dispatches and spy reports of people in the same room, and of those kept outside it",
        "preface": "Volume VI turns the method on rooms where people argued over what to do: an imperial diet at Worms, an emperor's hall of debate at Fatehpur Sikri, a closed convention in Philadelphia, a congress of diplomats in Vienna watched by the emperor's police, a chapel in Seneca Falls, the peace conference in Paris in 1919, a palace in the Crimea in 1945 and an assembly of Asian and African nations at Bandung. In each chapter the official record (minutes, protocols, journals of proceedings) sits beside the private notes of the people in the room, the dispatches sent out of it and the petitions of those left outside the door. Each chapter adds a decision ledger: a dated list of what was proposed, debated, voted, signed or refused, with the counts where the record gives them. Religious, political and national positions are reported as what each side said and did, with the evidence; the book does not decide who was right. Most of the twentieth-century material is still in copyright, so it is told in digests, not quotations; official United States records are quoted sparingly.",
        "outline_title": "The series plan", "ledger_title": "The decision ledger", "ledger_col": "Proposed, decided or refused",
        "ledger_blurb": "What was proposed, debated, voted, signed or refused, when, by whom, and where it is recorded. Where accounts disagree, the entries show the evidence each side relied on; the book does not rule."}
elif VOL == "5":
    META = {"html_title": "Many Eyes, Volume V — The Studio", "kicker": "A synoptic reader", "volume": "Volume V · The Studio",
        "sub": "The arts: the diaries, letters, notebooks and reviews of people in the same rooms as the work was made, shown and judged",
        "preface": "Volume V turns the method on the arts. The convergences here are rooms: a committee of painters deciding where Michelangelo's giant should stand, a cottage where a sister's journal became her brother's poems, a theatre in Vienna where a deaf composer could not hear the applause, a photographer's old studio full of paintings the critics mocked, a city of cafés and diaries around 1900, a Paris premiere that turned into an uproar, a school of design that politics closed, and a decade of Harlem salons, magazines and dinners. Each chapter adds a work ledger: a dated list of what was begun, finished, shown, performed, published or judged, and by whom. Where accounts disagree (who influenced whom, how big the riot was, which conversation-book entries were forged) the ledger and the eye cards set out the positions and the evidence; the book does not decide. Collaborators, sisters, wives, performers and patrons whose part shows in the record have eyes of their own wherever the record allows. Most of the twentieth-century material is still in copyright, so it is told in digests, not quotations. This second edition widens the studio beyond Europe and the United States. Six new chapters stand at the Mughal court where an English ambassador and the emperor's painters watched each other in 1615, the Paris Exposition of 1889 where a Javanese gamelan, a tower and a colonial display shared one ground, Benin City in 1897 and the long afterlife of the objects taken from it, the London summer of 1912 when Tagore's own translations were read aloud, the walls of Mexico City and Detroit given to the muralists, and Mei Lanfang's 1935 season in Moscow before Eisenstein, Stanislavsky, Meyerhold and Brecht. The original eight chapters gain new eyes and dated records: a rival chronicler and Isabella d'Este in Florence, John Thelwall and Sara Hutchinson at Grasmere, Schubert and the London Philharmonic around the Ninth, more critics of 1874, Herzl and a Japanese exhibition in Vienna, a drawing made at the Rite's rehearsals, Japanese students and a Calcutta exhibition at the Bauhaus, and Nella Larsen and Paulette Nardal in Harlem and Paris.",
        "outline_title": "The series plan", "ledger_title": "The work ledger",
        "ledger_blurb": "What was begun, finished, shown, performed, published or judged, when, and by whom. Where accounts disagree, the entries show the evidence each side relied on; the book does not rule."}
elif VOL == "4":
    META = {"html_title": "Many Eyes, Volume IV — The Notebook", "kicker": "A synoptic reader", "volume": "Volume IV · The Notebook",
        "sub": "Discovery: the notebooks, letters and sealed claims of people racing toward the same result",
        "preface": "Volume IV follows discovery the way the earlier books followed wars and journeys: by laying the private records side by side. Here the records are observing logs, laboratory notebooks, letters that established who saw something first, manuscripts with their received dates, and the published papers themselves. Seven chapters run from the first telescopes turned on the Moon in 1609 to the double helix in 1953, through the worldwide watch on the transits of Venus, a dissection in Edo that changed Japanese medicine, the letter from Ternate that reached Darwin, the Curies' radioactive notebooks, and the Christmas walk in Sweden where fission was understood. Each chapter adds a priority ledger: a dated list of who claimed or first recorded what, and in what form. Where credit was disputed, the ledger and the eye cards set out the evidence and the positions; the book does not award prizes of its own. Women, assistants and translators whose work shows in the record have eyes of their own wherever the record allows. This second edition adds the rivals and the people at the edges of each discovery: Scheiner and Fabricius on the sunspots, observers at Harvard, Batavia and Mexico City for the transits, the second generation of Dutch learning in Edo and Wang Qingren in China, Patrick Matthew's priority claim and the Oxford meeting of 1860, the newspapers that broke the X-ray story and the factory chemist who made radium, Harteck's letter that began the German uranium project and Flerov in Leningrad, and Chargaff and Donohue at the double helix.",
        "outline_title": "The series plan"}
elif VOL == "3":
    META = {"html_title": "Many Eyes, Volume III — Edges of the Map", "kicker": "A synoptic reader", "volume": "Volume III · Edges of the Map",
        "sub": "Exploration and encounter: the journals of those who travelled, set beside the records of the people they met",
        "preface": "Volume III changes the question the series asks. The first two volumes followed things that happened to people: wars, sieges, plagues, eruptions. This one follows people who went somewhere — a Ming admiral's fleet, a Castilian ambassador riding to Timur, a poet walking Japan's back roads with a friend who kept a plainer diary, Cook's Endeavour, Humboldt in the Andes, the Corps of Discovery on the Missouri, Burton and Speke at the great lakes, Livingstone and Stanley at Ujiji, Nansen's drift across the Arctic, the rival claims to both Poles, and the first ascent of Everest — and, wherever the record allows, it sets their journals beside the records of the people who received them. Those hosts' voices are often thinner, later or carried only in the travellers' own pages; each eye card says which, and the book does not pretend to a balance the sources cannot give. Every travelling diarist's route is drawn on the chapter map. Threads at the end of each chapter point back into Volumes I and II where the stories connect, and the back of the book sets out the plan for the whole series. This second edition adds the people the first edition saw only from the ship or the tent: the master and midshipmen of the Endeavour, a French trader living among the Arikara and a Lakota winter count, York, the Cuban planters and the enslaved, the Ryukyu archive and the Sinhala chronicles of the captured king, an Armenian chronicler of Timur's captives, the Zanzibar sultan and the men who carried Livingstone's body to the coast, the three Inughuit who went to the Pole with Peary and Henson, the stoker of Scott's last supporting party, and a Sherpa porter of 1953.",
        "outline_title": "The series plan"}
elif VOL == "2":
    META = {"html_title": "Many Eyes, Volume II — Diaries Across History", "kicker": "A synoptic reader", "volume": "Volume II",
        "sub": "From a pyramid logbook to the night the Wall opened: forty-five centuries of the same days, written down by people on every side of them",
        "preface": "Volume II follows the method of the first book further back in time and across more of the world. It opens with the oldest dated diary we have, a boat inspector's logbook from the reign of Khufu, and Babylonian astronomers recording the night sky over Alexander's battles. It then runs through plague, siege, first contact between continents, the fall of a dynasty, invasion, three natural catastrophes recorded on several continents at once, the nineteenth century's collisions of empire (the Opium War, the Irish Famine, Perry's black ships in Edo Bay and the uprising of 1857), and finally the twentieth century: Spain divided, the Moscow purges, the Partition of India, the first landing on the Moon and the year the Wall came down. The modern chapters quote almost nothing, because their diaries are still in copyright; they are told in digests, with the famous public phrases as the only exceptions. As before, every chapter lays the records of people inside one stretch of history on a single timeline, and where two or more of them wrote about the same day the timeline places their entries side by side and marks the row in gold. Threads at the end of each chapter point back into Volume I where the stories connect. This second edition adds the records the first left out: the Korean and Ming court annals for the Imjin War, the rebel court's own petitions at Delhi, the Bima sultan's record of Tambora, a Malay survivor's poem on Krakatoa, the Zamorin of Calicut's palm-leaf history, Ibn Kathir in Damascus beside Ibn Battuta, Irish petitioners and workhouse minutes, the Stasi's own reports in 1989, and the Soviet decree that deported the Far Eastern Koreans.",
        "outline_title": "Still to come"}
else:
    META = {"html_title": "Many Eyes — Diaries Across History", "kicker": "A synoptic reader", "volume": "",
        "sub": "The same days of history, written down by the people who lived them — across courts, armies, cities and continents",
        "preface": "Every chapter takes one stretch of history and lays the private records of the people inside it on a single timeline: court ladies and the regent they served; a mercenary and the burgher whose city he burned; a bookseller, a king and an American diplomat on the same July days in Paris; a missionary, her Chinese colleague, a German Nazi Party member and a Japanese general inside the same captured city. Where two or more of them wrote about the same day, the timeline places their entries side by side and marks the row in gold. This second edition adds people the first edition left outside: the Saint-Domingue insurgent leaders writing to the French commissioners, a Black corporal of the 54th Massachusetts writing to Lincoln about pay, censored letters of Indian soldiers in France, the American consul at Harput and the ambassador at Constantinople in 1915, a Polish country doctor and a Kyiv diarist in 1941–42, a hussar officer on the Riga front, a prioress in Bavaria, the Japanese ministers and admirals of August 1945, and the Korean annals and returned captives of the 1019 raids on Japan. Several chapters gain new shared days: Thermidor 1794, the week of the New York draft riots and Fort Wagner, Easter 1916, the July Days of 1917, and 9 August 1945.",
        "outline_title": "Volume II — contents"}

_VOICE = [
    (r"\bNOT RE-VERIFIED in this session\b", "Not re-checked for this edition"),
    (r"\bnot re-verified this session\b", "not re-checked for this edition"),
    (r"\s*\((read|fetched|seen) this session\)", ""),
    (r"\b(could not|couldn't) be (opened|consulted|reached|confirmed|checked) in this session\b", r"could not be \2 for this edition"),
    (r"\bwas not (confirmed|consulted|examined|checked) (in )?this session\b", r"was not \1 for this edition"),
    (r"\bwere not (confirmed|consulted|examined|checked) (in )?this session\b", r"were not \1 for this edition"),
    (r"\bwas reachable this session\b", "was reachable for this edition"),
    (r"\bin this (session|pass)\b", "for this edition"),
    (r"\bthis session\b", "this edition"),
    (r"\bI could not consult\b", "this edition could not consult"),
    (r"\bI could not (see|open|check|confirm|verify)\b", r"this edition could not \1"),
    (r"\bI could verify\b", "this edition could verify"),
    (r"\bI did not (see|verify|check|confirm|consult)\b", r"this edition did not \1"),
    (r"\bThe online text I could reach\b", "The online text available"),
    (r"\bI could reach\b", "available"),
]
def neutral_voice(txt):
    for a, c in _VOICE:
        txt = re.sub(a, c, txt)
    # capitalise sentence starts that now begin with 'this edition'
    txt = re.sub(r"(^|[.;:]\s+)this edition", lambda m: m.group(1) + "This edition", txt)
    return txt
def scrub(o, key=""):
    if isinstance(o, dict):
        return {k: (v if k in ("quote", "url", "embed", "svg", "map_svg") else scrub(v, k)) for k, v in o.items()}
    if isinstance(o, list):
        return [scrub(v, key) for v in o]
    if isinstance(o, str) and key not in ("quote", "url"):
        return neutral_voice(o)
    return o
log = []
chapters = []
for cid in ORDER:
    p = pathlib.Path(os.environ.get("CHDIR", str(ROOT))) / f"ch-{cid}.json"
    if not p.exists():
        log.append(f"MISSING chapter {cid}")
        continue
    ch = json.loads(p.read_text(encoding="utf-8"))
    ch["id"] = cid
    # ---- apply audit + manual fixes (indices refer to the raw file) ----
    dels = set()
    for fx in FIXES:
        if fx.get("chapter") != cid or not fx.get("fix"):
            continue
        kind, _, key = str(fx.get("where", "")).partition(":")
        f = fx["fix"]
        try:
            if kind == "entry":
                i = int(key)
                if f.get("delete"): dels.add(i)
                else: _tr_obj(ch["entries"][i], f)
            elif kind == "eye":
                for e in ch["eyes"]:
                    if e.get("id") == key:
                        tr = f.get("text_replace")
                        if tr:
                            hit = False
                            for fld, val in list(e.items()):
                                if isinstance(val, str) and tr["old"] in val: e[fld] = val.replace(tr["old"], tr["new"]); hit = True
                            if not hit: raise ValueError("eye text_replace old not found")
                        e.update({k: v for k, v in f.items() if k != "text_replace"})
            elif kind == "intro":
                i = int(key); v = f.get("text") or f.get("intro") or f.get("paragraph")
                if v: ch["intro"][i] = v
                tr = f.get("text_replace")
                if tr:
                    if tr["old"] not in ch["intro"][i]: raise ValueError("text_replace old not found")
                    ch["intro"][i] = ch["intro"][i].replace(tr["old"], tr["new"])
            elif kind == "threads_out":
                tr = f.get("text_replace")
                if tr:
                    t0 = ch["threads_out"][int(key)]
                    if tr["old"] not in t0.get("note", ""): raise ValueError("text_replace old not found")
                    t0["note"] = t0["note"].replace(tr["old"], tr["new"])
                else:
                    ch["threads_out"][int(key)].update(f)
            elif kind in ("calendar_note", "vantage_key", "subtitle", "title", "seam"):
                tr = f.get("text_replace")
                if tr:
                    if tr["old"] not in ch.get(kind, ""): raise ValueError("text_replace old not found")
                    ch[kind] = ch[kind].replace(tr["old"], tr["new"])
                else:
                    ch[kind] = f.get("text", f.get(kind, ch.get(kind)))
            elif kind in ("convergence", "image", "claim", "tie"):
                arr = ch[{"convergence": "convergences", "image": "images", "claim": "claims", "tie": "ties"}[kind]]; i = int(key)
                if f.get("delete"): arr[i] = None
                else:
                    tr = f.get("text_replace")
                    if tr:
                        hit = False
                        for fld, val in list(arr[i].items()):
                            if isinstance(val, str) and tr["old"] in val: arr[i][fld] = val.replace(tr["old"], tr["new"]); hit = True
                        if not hit: raise ValueError("text_replace old not found")
                    arr[i].update({k: v for k, v in f.items() if k != "text_replace"})
            else:
                continue
            FIXLOG.append(f"{cid} {fx['where']} [{fx.get('severity')}] applied")
        except Exception as ex:
            FIXLOG.append(f"{cid} {fx.get('where')} FAILED {ex}")
    for pj in PATCHES.get(cid, []):
        for up in pj.get("updates", []):
            kind, _, key = str(up.get("where", "")).partition(":")
            try:
                if kind == "entry": _tr_obj(ch["entries"][int(key)], up.get("fix") or {})
                elif kind == "eye":
                    for e in ch["eyes"]:
                        if e.get("id") == key: e.update(up.get("fix") or {})
                elif kind == "convergence": _tr_obj(ch["convergences"][int(key)], up.get("fix") or {})
                elif kind == "chapter": ch.update({k: v for k, v in (up.get("fix") or {}).items() if k in ("calendar_note", "vantage_key", "intro", "subtitle", "span", "seam")})
                else: raise ValueError("unknown update kind")
                FIXLOG.append(f"{cid} patch-update {up.get('where')} applied")
            except Exception as ex:
                FIXLOG.append(f"{cid} patch-update {up.get('where')} FAILED {ex}")
    ch["entries"] = [e for i, e in enumerate(ch["entries"]) if i not in dels]
    known = {e.get("id") for e in ch["eyes"]}
    for pj in PATCHES.get(cid, []):
        for e in pj.get("add_eyes", []):
            if e.get("id") in known: continue
            ch["eyes"].append(e); known.add(e.get("id"))
            if e.get("lat") is not None: COORDS.setdefault(f"{cid}:{e['id']}", {"lat": e["lat"], "lon": e["lon"], "label": e.get("where", "")[:40]})
        ch["entries"] += pj.get("add_entries", [])
        ch.setdefault("convergences", []).extend(pj.get("add_convergences", []))
        ch.setdefault("ties", []).extend(pj.get("add_ties", []))
        ch.setdefault("images", []).extend(pj.get("add_images", []))
        ch.setdefault("further", []).extend(pj.get("add_further", []))
        ch.setdefault("claims", []).extend(pj.get("add_claims", []))
        ch.setdefault("threads_out", []).extend(pj.get("add_threads_out", []))
    for k in ("convergences", "images", "claims", "ties"):
        ch[k] = [x for x in ch.get(k, []) or [] if x]
    eyes = ch.get("eyes", [])
    ids = set()
    for e in eyes:
        e["id"] = re.sub(r"[^a-z0-9-]+", "-", str(e.get("id", "")).lower()).strip("-") or "eye"
        if e["id"] in ids:
            e["id"] += "-2"
        ids.add(e["id"])
        try:
            e["vantage"] = max(0, min(4, int(e.get("vantage", 2))))
        except Exception:
            e["vantage"] = 2
        e["sources"] = [s for s in e.get("sources", []) if isinstance(s, dict)]
        nm = str(e.get("name", ""))
        if e.get("lat") is not None and f"{cid}:{e['id']}" not in COORDS:
            try: COORDS[f"{cid}:{e['id']}"] = {"lat": float(e["lat"]), "lon": float(e["lon"]), "label": (e.get("coord_label") or e.get("where") or "")[:40], "waypoints": e.get("waypoints") or []}
            except Exception: pass
        if f"{cid}:{e['id']}" in SHORTS: e["short"] = SHORTS[f"{cid}:{e['id']}"]
        if not e.get("short"):
            base = re.sub(r"\s*\(.*?\)", "", nm).split(",")[0].strip() or nm
            if nm in SHORT: e["short"] = SHORT[nm]
            elif base in SHORT: e["short"] = SHORT[base]
            elif " no " in base and len(base) > 15: e["short"] = base.split(" no ")[-1]
            elif len(base) <= 12: e["short"] = base
            elif len(nm) <= 15: e["short"] = nm
            else: e["short"] = base.split()[-1]
    # remap entry eye ids with the same slugging
    def slug(x):
        return re.sub(r"[^a-z0-9-]+", "-", str(x).lower()).strip("-")
    good = []
    for en in ch.get("entries", []):
        en["eye"] = slug(en.get("eye", ""))
        if en["eye"] not in ids:
            log.append(f"{cid}: entry eye '{en['eye']}' not in eyes -> dropped ({en.get('headline')})")
            continue
        if not re.match(r"^-?\d{1,4}(-\d{2}){0,2}", str(en.get("date_iso", ""))):
            log.append(f"{cid}: bad date_iso {en.get('date_iso')!r} -> dropped")
            continue
        q = (en.get("quote") or "").strip().strip('"“”')
        QMAX = 60 if VOL == "15" else 12
        if q and len(q.split()) > QMAX:
            log.append(f"{cid}: quote over {QMAX} words removed ({en['eye']} {en['date_iso']})")
            q = ""
        en["quote"] = q
        en.setdefault("precision", "day")
        good.append(en)
    ch["entries"] = good
    for c in ch.get("convergences", []):
        c["eyes"] = [slug(x) for x in c.get("eyes", []) if slug(x) in ids]
    ch["ties"] = [t for t in ch.get("ties", []) if slug(t.get("a")) in ids and slug(t.get("b")) in ids]
    _pr = PRON.get(cid) or []
    if _pr:
        _seen, _keep = set(), []
        for x in _pr:
            if not x.get("t") or not x.get("p") or x["t"] in _seen: continue
            _seen.add(x["t"]); _keep.append({k: x.get(k) for k in ("t", "p", "kind", "lang", "conf", "note")})
        ch["pron"] = sorted(_keep, key=lambda x: x["t"].lower())
        _bym = {x["t"]: x for x in _keep}
        for e in ch["eyes"]:
            x = _bym.get(e.get("name")) or _bym.get(e.get("short") or "")
            if x: e["pron"] = x["p"]; e["pron_conf"] = x.get("conf")
    _cl = []
    for c in ch.get("claims", []) or []:
        c["eye"] = slug(c.get("eye", ""))
        if c["eye"] in ids and re.match(r"^-?\d{1,4}", str(c.get("date_iso", ""))): _cl.append(c)
        else: log.append(f"{cid}: claim dropped ({c.get('claim','')[:40]})")
    ch["claims"] = _cl
    for t in ch["ties"]:
        t["a"], t["b"] = slug(t["a"]), slug(t["b"])
    _drop = [t.get("to") for t in ch.get("threads_out", []) if t.get("to") and not (t.get("to") in ORDER or t.get("to") in EXTERNAL)]
    if _drop: log.append(f"{cid}: WARNING threads to unknown targets dropped: {_drop}")
    ch["threads_out"] = [t for t in ch.get("threads_out", []) if (t.get("to") in ORDER or t.get("to") in EXTERNAL) and t.get("to") != cid]
    # ---- map of where they stood ----
    pts = []
    for i, e in enumerate(ch["eyes"]):
        c = COORDS.get(f"{cid}:{e['id']}")
        if c: pts.append({"id": e["id"], "name": e["name"], "short": e.get("short", e["name"]), "idx": i, "lat": c["lat"], "lon": c["lon"], "label": c.get("label", ""), "waypoints": c.get("waypoints", [])})
    missing = [e["id"] for e in ch["eyes"] if f"{cid}:{e['id']}" not in COORDS]
    if missing: log.append(f"{cid}: no coords for {missing}")
    _lats = [p["lat"] for p in pts] + [w["lat"] for p in pts for w in (p.get("waypoints") or [])]
    _pole = ("N" if _lats and max(_lats) > 80 else "S" if _lats and min(_lats) < -70 else None)
    if pts and _pole:
        ch["map_svg"] = geo.polar_svg(pts, _pole, title=f"Polar map of where the diarists of {ch.get('title','')} stood")
    else:
        ch["map_svg"] = geo.locator_svg(pts, title=f"Map of where the diarists of {ch.get('title','')} stood") if pts else ""
    # ---- data figures ----
    ch["figures"] = []
    if cid == "russia-1812":
        ch["figures"].append({"svg": geo.minard_svg(), "title": "Minard's march, redrawn from his data",
            "caption": "Charles Joseph Minard's 1869 chart of the campaign is often called the best statistical graphic ever drawn. This is a fresh drawing from the numbers he used: the tan band is the army going east, the dark band the army coming back, each as wide as the number of men still alive, with the cold of the retreat plotted beneath. The diarists in this chapter are inside those bands."})
    if cid == "long-threads":
        ch["figures"].append({"svg": geo.snow_svg(), "title": "John Snow's Soho, 1854, redrawn from his data",
            "caption": "Snow marked every cholera death around Broad Street and every public pump. The deaths cluster on one pump. A fresh drawing from the coordinates digitised from his map; his dated letter of 1854 is one of the eyes in this chapter."})
    # ---- embedded public-domain images ----
    for m in MANIFEST:
        if m.get("chapter") != cid or m.get("file") in REJECT: continue
        fpth = ROOT / "images" / "raw" / pathlib.Path(m["file"]).name
        if not fpth.exists():
            log.append(f"{cid}: image {m.get('file')} MISSING from images/raw"); IMG_PROBLEMS.append(m.get('file')); continue
        try:
            ch["images"].insert(0, {"embed": embed_image(fpth), "title": m.get("title", ""), "caption": m.get("caption", ""),
                "date": m.get("date", ""), "credit": " · ".join(x for x in [m.get("creator", ""), ("original: " + m["original_holder"]) if m.get("original_holder") else "", "public domain"] if x),
                "url": ""})
        except Exception as ex:
            log.append(f"{cid}: image {m.get('file')} failed {ex}"); IMG_PROBLEMS.append(m.get('file'))
    ch = scrub(ch)
    chapters.append(ch)
    log.append(f"{cid}: {len(eyes)} eyes, {len(good)} entries, {len(ch.get('convergences', []))} convergences, {len(ch.get('images', []))} plates")

V2 = json.loads((SP / "build" / "volume2.json").read_text(encoding="utf-8")) if (SP / "build" / "volume2.json").exists() else None
if VOL == "2" and V2:
    done_titles = {c.get("outline_title", "") for c in chapters} | {OUTLINE_TITLE_OF.get(c["id"], "") for c in chapters}
    V2 = json.loads(json.dumps(V2))
    for pt in V2["parts"]:
        pt["chapters"] = [c for c in pt["chapters"] if c["title"] not in done_titles]
    V2["parts"] = [pt for pt in V2["parts"] if pt["chapters"]]
    V2["subtitle"] = "The rest of the proposed table of contents, to be researched in later batches"
    V2["intro"] = ["These chapters from the Volume II outline are still to come. The names under each are leads chosen because the records are known to exist; none of it has been verified yet, and every date and claim will be checked the way the chapters in this book were."]
    if not V2["parts"]:
        V2 = None
if VOL in ("3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18"):
    SER = json.loads((SP / "build" / "series.json").read_text(encoding="utf-8"))
    built = {c["id"] for c in chapters}
    for pt in SER["parts"]:
        for c in pt["chapters"]:
            if c.get("id") in built: c["status"] = "in this book"
            elif int(VOL) >= 4 and c.get("id") in V3ORDER and (SP / "vol3" / f"ch-{c['id']}.json").exists(): c["status"] = "published in Volume III"
            elif int(VOL) >= 5 and c.get("id") in V4ORDER and (SP / "vol4" / f"ch-{c['id']}.json").exists(): c["status"] = "published in Volume IV"
            elif int(VOL) >= 6 and c.get("id") in V5ORDER and (SP / "vol5" / f"ch-{c['id']}.json").exists(): c["status"] = "published in Volume V"
            elif int(VOL) >= 7 and c.get("id") in V6ORDER and (SP / "vol6" / f"ch-{c['id']}.json").exists(): c["status"] = "published in Volume VI"
            elif int(VOL) >= 8 and c.get("id") in V7ORDER and (SP / "vol7" / f"ch-{c['id']}.json").exists(): c["status"] = "published in Volume VII"
            elif VOL != "8" and int(VOL) >= 9 and c.get("id") in V8ORDER and (SP / "vol8" / f"ch-{c['id']}.json").exists(): c["status"] = "published in Volume VIII"
            elif int(VOL) >= 15 and c.get("id") in V13ORDER and (SP / "vol13" / f"ch-{c['id']}.json").exists(): c["status"] = "published in Volume XIII"
            elif c.get("id") in V13ORDER and VOL in ("9", "10", "14") and (SP / "vol13" / f"ch-{c['id']}.json").exists(): c["status"] = "published in Volume XIII"
            elif c.get("id") in V15ORDER and VOL in ("9", "10", "14") and (SP / "vol15" / f"ch-{c['id']}.json").exists(): c["status"] = "published in Volume XV"
            elif c.get("id") in V9ORDER and VOL in ("10", "14") and (SP / "vol9" / f"ch-{c['id']}.json").exists(): c["status"] = "published in Volume IX"
            elif c.get("id") in V14ORDER and VOL in ("10",) and (SP / "vol14" / f"ch-{c['id']}.json").exists(): c["status"] = "published in Volume XIV"
            if not c.get("status") and VOL in ("11", "12", "16", "17", "18"):
                for _vo2, _vd2, _vn2 in ((V9ORDER, "vol9", "IX"), (V10ORDER, "vol10", "X"), (V13ORDER, "vol13", "XIII"), (V14ORDER, "vol14", "XIV"), (V15ORDER, "vol15", "XV"), (V8ORDER, "vol8", "VIII"), (V11ORDER, "vol11", "XI"), (V12ORDER, "vol12", "XII"), (V16ORDER, "vol16", "XVI"), (V17ORDER, "vol17", "XVII")):
                    if c.get("id") in _vo2 and (SP / _vd2 / f"ch-{c['id']}.json").exists(): c["status"] = "published in Volume " + _vn2; break
    V2 = SER
data = json.dumps({"chapters": chapters, "volume2": V2, "meta": META, "external": EXTERNAL}, ensure_ascii=False)
data = data.replace("</", "<\\/").replace("<!--", "<\\!--")
tpl = (SP / "build" / "template.html").read_text(encoding="utf-8")
html = tpl.replace("__TITLE__", META["html_title"]).replace("__DATA__", data).replace("__BUILD__", build).replace("__STAMP__", stamp)
out_path.write_text(html, encoding="utf-8")
print("\n".join(log)); print(f"fixes applied: {sum(1 for x in FIXLOG if 'applied' in x)}, failed: {[x for x in FIXLOG if 'FAILED' in x]}")
print(f"wrote {out_path} ({len(html)//1024} KB) build={build} stamp={stamp}")
if IMG_PROBLEMS: print(f"WARNING: {len(IMG_PROBLEMS)} image(s) missing or failed and NOT embedded: {IMG_PROBLEMS}")
