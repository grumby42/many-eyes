# Volume XVIII chapter spec (Already Ancient: travellers, armies and scholars reaching places that were already old to them) — "Many Eyes"

Read and follow /tmp/claude-0/-home-claude/fa284f55-6839-573e-8ba4-d29a7355a349/scratchpad/SPEC.md
(the Volume I rules: authentic only, verify dates, paraphrase digests in your own words, quotes ≤12 words
and only from English originals published before 1929 or famous phrases, real URLs only, form tags honest,
calendar honesty with date_iso as the sortable date). These additions and overrides apply:

1. SEARCH BUDGET: web searches are shared across many agents running at once. Use AT MOST the number of
   WebSearch calls in your task. Many sites are blocked (Wikimedia, archive.org, some national libraries):
   if a fetch fails, move on immediately; do not retry the same host.
2. ANCIENT / PRE-1582 DATES: date_iso uses the proleptic Julian calendar as historians cite it; for BC
   years use astronomical numbering with a leading minus (e.g. 331 BC = "-0330"; 2560 BC = "-2559") and put
   the conventional BC form in date_display. If only a year or reign-year is known, set precision "year".
3. Each eye MUST also carry "lat", "lon" (decimal degrees, where they mainly stood) and optional
   "waypoints": [{"lat":..,"lon":..,"label":".."}] (≤6, chronological) for eyes who travelled.
4. Each eye MUST carry "short": a display name of ≤16 characters (e.g. "Barbaro", "Yi Sun-sin").
5. threads_out may point to Volume XVIII chapter ids:
   angkor-1586, persepolis-1621, palmyra-1691, pompeii-1748, egypt-1798, petra-1812, rosetta-1822, maya-1839,
   nineveh-1845, troy-1871, zimbabwe-1871, machu-picchu-1911, dunhuang-1907, tutankhamun-1922
   or to Volume XVII with "v17:" (derinkuyu-1963, turtle-1776, mammoth-cave-1838, hunley-1864, challenger-1872,
   courrieres-1906, bathysphere-1934, lascaux-1940, nautilus-1958, trieste-1960, vostok-1961, apollo13-1970),
   or to Volume XVI with "v16:" (constantine-312, joan-1429, loudun-1632, djinn-1640, sabbatai-1665,
   handsome-lake-1799, smith-1820, hong-1837, bab-1844, nongqawuse-1856, mahdi-1881, wovoka-1889, fatima-1917),
   or to Volume XII with "v12:" (lancaster-1744, greenville-1795, dancing-rabbit-1830, batman-1835, waitangi-1840,
   fort-laramie-1851, medicine-lodge-1867, treaty-six-1876, berlin-1884, rudd-1888), or to Volume XI with "v11:" (galileo-1633, charles-1649, salem-1692, hastings-1788, caroline-1820, amistad-1839,
   john-brown-1859, dreyfus-1894, nuremberg-1945, tokyo-1946), or to Volume X with "v10:" (siam-1686, mehmed-1720, mai-1774, abutaleb-1799, tahtawi-1826, embassy-1860, iwakura-1871, naser-1873,
   guo-1877, vivekananda-1893)
   or to Volume XIV with "v14:" (potosi-1545, davy-1807, kohinoor-1849, california-1848, kimberley-1867,
   mendeleev-1869, witwatersrand-1886, argon-1894, klondike-1896, cullinan-1905), to Volume IX with "v9:" (tenochtitlan-1520, boston-1721, philadelphia-1793, balmis-1803, cholera-1832,
   broad-street-1854, scutari-1854, bombay-1896, influenza-1918, polio-1954), to Volume XIII with "v13:" (chappe-1794, morse-1844, cables-1858, telephone-1876, wireless-1901, titanic-1912,
   zimmermann-1917, midway-1942, arpanet-1969), Volume XV with "v15:" (clean-slates, dream-books, hildegard-1141,
   missing-days, diodati-1816, darwin-1837, hidden-christians-1865, waking-ideas, inflation-1923, jerusalem-1948,
   everett-1957, berlin-1961, gold-1971, private-books), or to earlier volumes with a prefix: "v1:" (heian, thirty-years, london-1666, french-rev, russia-1812,
   us-civil-war, ww1, russia-1917, nanjing-1937, ww2-europe, japan-1945, long-threads), "v2:" (merer,
   babylon-331, vesuvius-79, black-death, constantinople-1453, first-contact, imjin-war, ming-qing,
   vienna-1683, lisbon-1755, tambora-1816, opium-war, irish-famine, black-ships, delhi-1857, krakatoa-1883,
   spain-1936, moscow-1937, partition-1947, apollo-11, wall-1989), "v3:" (treasure-fleets, embassies-1403,
   narrow-road, endeavour, humboldt, corps-of-discovery, nile-source, livingstone-1871, fram, north-pole,
   south-pole, everest-1953), "v4:" (telescope-1609, transits-of-venus, edo-dissection, darwin-wallace,
   curies, fission, double-helix), "v5:" (florence-1504, jahangir-1615, grasmere, ninth-1824, impressionists-1874, exposition-1889,
   benin-1897, vienna-1900, gitanjali-1912, rite-1913, bauhaus, harlem, murals-1922, mei-lanfang-1935), "v6:" (worms-1521, fatehpur-sikri, philadelphia-1787, vienna-1815,
   seneca-falls, paris-1919, yalta, bandung), "v7:" (balloons-1783, steam-water, rainhill-1830, oceans-1869, the-road,
   kitty-hawk, channel-atlantic, airships, rockets, jet-age, shinkansen), "v8:" (supernova-1054, halley-1066,
   eclipse-1715, leonids-1833, carrington-1859, tunguska-1908, halley-1910, eclipse-1919)
   Real, specific links only (people, places, consequences, ideas, institutions, the epidemic/disaster threads).
6. Treat violence (sieges, sacks, massacres, invasions) with sobriety: what the diarists recorded, the scale,
   their reactions — no graphic detail.
7. Where the honest record is mostly letters, chronicles, logs or administrative documents rather than
   diaries, include them with correct form tags; say so plainly in the intro.

Also give the chapter a top-level "short_title" (≤34 chars) if the title is long.

Write the chapter JSON (same shape as SPEC.md) to the path in your task, validate it with
python3 -c "import json;json.load(open(PATH))", and reply with a 3-line summary: eyes, entries, what you
could not verify.

TWENTIETH-CENTURY ADDITIONS (spain-1936, moscow-1937, partition-1947, apollo-11, wall-1989):
- Copyright: these diaries are modern publications, so NO quotes except a handful of world-famous phrases
  (e.g. Armstrong's first words from the NASA transcript, which is US-government public domain). Digests only.
- Privacy: use only diarists whose diaries are published under their own names or who were public figures;
  for archive collections (Mass Observation, Tagebucharchiv, Prozhito) cite the published edition or the
  archive's own public excerpt, never identify private living people beyond what the publication states.
- Political evenhandedness: describe what each side recorded; add no verdicts of your own on contested questions.

VOLUME XVIII ADDITIONS (Already Ancient):
- Each chapter follows one arrival at a place that was already ancient to the people arriving — ruins, tombs,
  buried cities, abandoned capitals, lost libraries — and lays the visitors' journals, letters and drawings beside
  the people who lived there or nearby, the officials who granted or refused access, the guides and workmen who did
  the finding and digging, rival scholars, and the press. The place's own deep past is background; the chapter's
  timeline is the encounter.
- Give the local people real weight: guides, landowners, villagers farming in the ruins, workmen and foremen,
  religious custodians, and the scholars of the country itself (e.g. al-Jabarti in Cairo, Hormuzd Rassam in Mosul,
  Wang Yuanlu and Luo Zhenyu for Dunhuang, Melchor Arteaga and the Richarte and Álvarez families at Machu Picchu).
  Where their words survive only through the visitors, say so.
- Removal of objects: record dated facts — what was taken, by whom, under what permit or none, and where it is now —
  and set repatriation debates out as dated positions, with no verdict of your own.
- Claims that a site was built by someone other than its builders' descendants (e.g. Great Zimbabwe, the Mound
  Builder myth, Maya "lost tribes" theories) are reported as dated positions of those who made them, with the
  evidence that answered them, plainly and without endorsing them.
- Add a top-level "claims" list — the FIND LEDGER (same field name as before):
  [{"date_iso": "", "date_display": "", "eye": "eye-id",
    "claim": "what was reached, seen, found, read, measured, taken or refused (one line)",
    "form": "journal | diary | letter | report | drawing | chronicle | permit | newspaper | memoir | oral history | other",
    "evidence": "where it is recorded", "confidence": "verified | approx"}]
  8–16 items, chronological, mixing visitors and locals.
- Quotes: English journals, letters, books and newspapers published before 1929, and English translations
  published before 1929, are quotable (≤12 words). Later material and modern translations → digests.
- Calendars: Hijri dates (al-Jabarti, Ottoman permits), French Republican dates (Bonaparte's army, e.g.
  3 thermidor an VI = 21 July 1798), Chinese reign years (Dunhuang) — convert and explain in calendar_note.
